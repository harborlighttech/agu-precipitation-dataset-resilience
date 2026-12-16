#!/usr/bin/env python3
"""Build plain-text files that let an AI assistant answer questions about data/kg.json.

An assistant that fetches the web page gets no data, because the page draws itself
with JavaScript. This script writes the same information as Markdown and compact JSON:

  llms.txt            index for assistants: what this is, which file answers what
  llms-full.txt       everything below in one file
  llm/overview.md     counts, the datasets ranked by R*, the most critical records
  llm/interpret.md    what the fields, scores and groups mean, and their limits
  llm/reuse.md        how to reuse the JSON-LD graph: addresses, vocabulary, patterns, examples
  llm/datasets.md     one table row per dataset, linking to its own file (also people,
  llm/....md          organizations, systems, instruments, platforms, funding)
  llm/records/<id>.md one small file per record: key facts, criticality, every link
  llm/dependencies.md every dependency record as a sentence
  llm/criticality.md  downstream reach and risk-weighted ranking for every record
  llm/communities.md  groups found with the Louvain method (needs networkx)
  llm/graph.json      nodes and links in a compact form
  sitemap.xml         list of these addresses for search engines

Every file stays small as the data grows: an assistant reads the index, then a table,
then only the record files it needs.

Run it after every data update:
  python tools/build_llm_files.py --base-url https://<user>.github.io/<repo>/
(tools/sheet_to_json.py runs it for you.)  Requires Python 3.9+; networkx is optional.
"""
import argparse, glob, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_BASE = "https://harborlighttech.github.io/agu-precipitation-dataset-resilience/"
TYPES = {"datasets": "Dataset", "people": "Person", "organizations": "Organization", "systems": "System",
         "instruments": "Instrument", "platforms": "Platform", "fundingSources": "Funding source"}
FILES = {"datasets": "datasets.md", "people": "people.md", "organizations": "organizations.md", "systems": "systems.md",
         "instruments": "instruments.md", "platforms": "platforms.md", "fundingSources": "funding.md"}
# The next four definitions mirror index.html so the text files agree with the page.
PROVIDES = re.compile(r"^(funds|produces|calibrates|validates|provides|supports|feeds)", re.I)
CRIT_RANK = {"critical": 4, "high": 3, "important": 3, "medium": 2, "low": 1, "helpful": 1, "supplementary": 1}
LEVEL = {"critical": 0.9, "high": 0.7, "medium": 0.4, "low": 0.15}
GENERIC = re.compile(r"^(dataset|person|system|organization|org|funding|platform|instrument|partner|recipient)$", re.I)


def g(obj, path, default=None):
    for k in path.split("."):
        if not isinstance(obj, dict) or obj.get(k) in (None, "", []):
            return default
        obj = obj[k]
    return obj


def humanize(k):
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", k).replace("_", " ").lower()


def low(v):
    return str(v or "").strip().lower()


class Graph:
    def __init__(self, data, ld=None):
        """data: the JSON (field text for the record files). ld: the same data as JSON-LD, which is
        what the page reads; links and dependencies are taken from it so the two always agree."""
        self.data, self.nodes, self.pairs = data, {}, {}
        for t in TYPES:
            for e in data.get(t) or []:
                if e and e.get("id") and e["id"] not in self.nodes:
                    b = e.get("basicInformation") or {}
                    self.nodes[e["id"]] = {"id": e["id"], "type": t, "name": b.get("name") or e["id"],
                                           "short": b.get("shortName") or b.get("name") or e["id"], "entity": e}
        if ld is None:
            import json_to_jsonld
            ld = json_to_jsonld.Converter(data).run()
        self._from_jsonld(ld)
        self.links = list(self.pairs.values())
        self.adj = defaultdict(list)
        for l in self.links:
            self.adj[l["source"]].append(l)
            self.adj[l["target"]].append(l)
        self._criticality()

    def _add(self, a, b, label, **extra):
        if a == b or a not in self.nodes or b not in self.nodes:
            return
        key = tuple(sorted((a, b)))
        link = self.pairs.setdefault(key, {"source": a, "target": b, "relations": []})
        if not any(r["from"] == a and r["label"] == label for r in link["relations"]):
            link["relations"].append({"from": a, "to": b, "label": label, **{k: v for k, v in extra.items() if v}})

    def _from_jsonld(self, ld):
        """Mirrors fromJsonLd() in index.html: a link is any property of a record that points at another
        record, directly or through a nested node; pdr:Dependency nodes are links that carry criticality."""
        index, rid = {}, {}
        def collect(v):
            if isinstance(v, list):
                for x in v:
                    collect(x)
            elif isinstance(v, dict):
                if "@id" in v and len(v) > 1:
                    index[v["@id"]] = v
                for x in v.values():
                    collect(x)
        collect(ld.get("@graph") or [])
        for iri, n in index.items():
            ids = n.get("identifier")
            for i in ids if isinstance(ids, list) else [ids]:
                if isinstance(i, dict) and i.get("name") == "Record id":
                    rid[iri] = i.get("value")
        is_dep = lambda n: n.get("@type") == "pdr:Dependency"
        def scan(owner, v, key, seen):
            if isinstance(v, list):
                for x in v:
                    scan(owner, x, key, seen)
                return
            iri = v if isinstance(v, str) else v.get("@id") if isinstance(v, dict) else None
            if iri in rid and rid[iri] in self.nodes:
                self._add(owner, rid[iri], humanize(key.split(":")[-1]))
                return
            node = v if isinstance(v, dict) and len(v) > 1 else index.get(iri) if isinstance(v, (str, dict)) else None
            if isinstance(v, dict) and "@id" in v and len(v) == 1:
                node = index.get(iri)
            if node is None or is_dep(node) or id(node) in seen or (node.get("@id") in rid and rid[node["@id"]] in self.nodes):
                return
            seen.add(id(node))
            for k, x in node.items():
                if not k.startswith("@"):
                    scan(owner, x, k, seen)
        for iri, n in index.items():
            if rid.get(iri) in self.nodes:
                for k, x in n.items():
                    if not k.startswith("@"):
                        scan(rid[iri], x, k, {id(n)})
        self.deps = []
        for n in index.values():
            if not is_dep(n):
                continue
            s, t = rid.get(n.get("pdr:dependencySource")), rid.get(n.get("pdr:dependencyTarget"))
            rel, crit = n.get("pdr:relationshipType") or "", n.get("pdr:criticality") or ""
            role = n.get("pdr:dependencyRole") or ""
            did = rid.get(n["@id"]) or "nested"
            self.deps.append({"id": did, "kind": n.get("pdr:dependencyKind"), "source": s, "target": t, "rel": rel, "role": role, "crit": crit})
            label = low(rel) or "depends on"
            self._add(s, t, label + (f" as {low(role)}" if role else ""), dependency=did, criticality=crit)

    def rstar(self, n):
        s = g(n["entity"], "riskAssessment.rStarCompositeScore.score")
        return s if isinstance(s, (int, float)) else None

    def likelihood(self, n):
        e, t = n["entity"], n["type"]
        if t == "datasets":
            s = self.rstar(n)
            return None if s is None else (s / 100, f"R* score {s}")
        if t == "people":
            lvl = low(g(e, "careerStatus.separationRisk.level"))
            if lvl not in LEVEL:
                return None
            no_succ = low(g(e, "successionPlanning.successorIdentified")) != "yes"
            return (min(1, LEVEL[lvl] + (0.2 if no_succ else 0)), f"separation risk {lvl}, " + ("no successor identified" if no_succ else "successor identified"))
        if t == "fundingSources":
            st = low(g(e, "stabilityAssessment.fundingStability"))
            p = {"stable": 0.15, "uncertain": 0.5, "at risk": 0.8}.get(st)
            return None if p is None else (p, f"funding {st}")
        field = {"systems": "riskAssessment.overallRiskLevel", "organizations": "continuityAndRisk.organizationalRiskLevel"}.get(t)
        lvl = low(g(e, field)) if field else ""
        return (LEVEL[lvl], f"risk level {lvl}") if lvl in LEVEL else None

    def _criticality(self, minimum=3):
        dependents = defaultdict(set)
        self.dep_sentences = []
        for d in self.deps:
            s, t, rel = d["source"], d["target"], d["rel"] or "depends on"
            if s not in self.nodes or t not in self.nodes:
                continue
            crit = low(d["crit"])
            provider, dependent = (s, t) if PROVIDES.match(rel) else (t, s)
            stated = rel + (f" ({d['role']})" if d["role"] else "")
            self.dep_sentences.append((d["id"] if d["id"] != "nested" else "", d["kind"], dependent, provider, stated, crit or "unstated"))
            if CRIT_RANK.get(crit, 2) >= minimum:
                dependents[provider].add(dependent)
        for n in self.nodes.values():
            seen, queue = {n["id"]}, [n["id"]]
            while queue:
                for nxt in dependents.get(queue.pop(0), ()):
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
            seen.discard(n["id"])
            n["downstream"] = sorted(i for i in seen if self.nodes[i]["type"] == "datasets")
            n["reach"], n["direct"] = len(n["downstream"]), len(dependents.get(n["id"], ()))
            like = self.likelihood(n)
            n["chance"], n["chance_from"] = (like if like else (None, None))
            n["risk_weighted"] = None if like is None else round(n["reach"] * like[0], 1)

    def communities(self, deps_only):
        try:
            import networkx as nx
        except ImportError:
            return None
        G = nx.Graph()
        for l in self.links:
            if deps_only:
                w = sum(CRIT_RANK.get(low(r.get("criticality")), 2) for r in l["relations"] if r.get("dependency"))
            else:
                w = len(l["relations"])
            if w:
                G.add_edge(l["source"], l["target"], weight=w)
        if not G.number_of_edges():
            return None
        groups = sorted(nx.community.louvain_communities(G, weight="weight", resolution=1, seed=42), key=lambda c: (-len(c), sorted(c)[0]))
        return groups, nx.community.modularity(G, groups, weight="weight"), G


def ref(G, i):
    n = G.nodes[i]
    return f"{n['short']} (`{i}`)"


def record_md(G, n):
    e, t = n["entity"], n["type"]
    out = [f"## {n['name']}", "", f"- id: `{n['id']}`", f"- type: {TYPES[t]}" + (f" ({e['subtype']})" if e.get("subtype") else "")]

    def add(label, path):
        v = g(e, path)
        if v is not None:
            out.append(f"- {label}: {'; '.join(map(str, v)) if isinstance(v, list) else v}")

    if t == "datasets":
        add("short name", "basicInformation.shortName"); add("description", "basicInformation.description")
        add("primary agency", "federalContext.primaryAgency"); add("division", "federalContext.primaryAgencyDivision")
        add("DOI", "persistentIdentifiers.doi"); add("landing page", "persistentIdentifiers.landingPage")
        add("essential climate variable", "basicInformation.essentialClimateVariable")
        add("temporal coverage start", "temporalCoverage.startDate"); add("temporal coverage end", "temporalCoverage.endDate")
        add("processing level", "technicalCharacteristics.processingLevel"); add("format", "technicalCharacteristics.dataFormat.primary")
        add("access level", "accessAndLicensing.accessLevel"); add("license", "accessAndLicensing.license")
        add("preservation status", "preservationAndArchiving.preservationStatus"); add("primary archive", "preservationAndArchiving.primaryArchive.archiveName")
        add("preservation priority", "criticalityAssessment.preservationPriority")
        ra = e.get("riskAssessment") or {}
        if G.rstar(n) is not None:
            out += ["", f"**R\\* vulnerability: {G.rstar(n)} of 100** (higher = more vulnerable); assessor's risk level: {ra.get('overallRiskLevel') or 'not stated'}; "
                        f"assessed {g(ra, 'rStarCompositeScore.assessmentDate', 'date not stated')}, confidence {g(ra, 'rStarCompositeScore.confidenceLevel', 'not stated')}.", "",
                    "| Component | Score | Weight | Contribution to R* | Checklist factors present |", "|---|---|---|---|---|"]
            names = {"D_dataVulnerability": "Data (D), higher is worse", "P_peopleVulnerability": "People (P), higher is worse",
                     "RRS_repositoryResilience": "Repository resilience (RRS), higher is better", "DIRS_dataIntegrityRisk": "Data integrity risk (DIRS), higher is worse"}
            for key, label in names.items():
                c = (ra.get("rStarComponents") or {}).get(key) or {}
                factors = (c.get("tier2_rapidAssessment") or c).get("factors") or {}
                present = [humanize(k) for k, f in factors.items() if low(f.get("present")) == "yes"]
                out.append(f"| {label} | {c.get('score')} | {c.get('weight')} | {c.get('weightedContribution')} | {', '.join(present) or 'none'} |")
            spof = ra.get("singlePointsOfFailure") or []
            if spof:
                out += ["", "Single points of failure recorded: " + "; ".join(f"{s.get('type')}: {s.get('description')}" for s in spof) + "."]
    elif t == "people":
        add("job title", "professionalAffiliation.primaryEmployer.jobTitle"); add("career status", "careerStatus.currentStatus")
        add("retirement eligible", "careerStatus.retirementEligibility.eligible"); add("retirement eligibility date", "careerStatus.retirementEligibility.eligibilityDate")
        add("separation risk", "careerStatus.separationRisk.level"); add("succession plan exists", "successionPlanning.successionPlanExists")
        add("successor identified", "successionPlanning.successorIdentified"); add("successor", "successionPlanning.successorId")
        add("institutional knowledge level", "expertise.institutionalKnowledgeLevel"); add("criticality if lost", "successionPlanning.criticalityIfLost")
    elif t == "organizations":
        add("short name", "basicInformation.shortName"); add("description", "basicInformation.description"); add("parent agency", "federalContext.parentAgency")
        add("federal agency", "federalContext.isFederalAgency"); add("funding stability", "fundingAndStability.fundingStability")
        add("organizational risk level", "continuityAndRisk.organizationalRiskLevel")
    elif t == "systems":
        add("short name", "basicInformation.shortName"); add("description", "basicInformation.description"); add("status", "operationalStatus.status")
        add("deployment", "deployment.location"); add("overall risk level", "riskAssessment.overallRiskLevel"); add("single point of failure", "riskAssessment.singlePointOfFailure")
        add("disaster recovery plan", "resilienceAndRecovery.disasterRecoveryPlan"); add("replacement identified", "lifecycle.replacementSystem.identified")
    elif t == "instruments":
        add("short name", "basicInformation.shortName"); add("instrument type", "basicInformation.instrumentType"); add("status", "deployment.operationalStatus")
    elif t == "platforms":
        add("platform type", "basicInformation.platformType"); add("status", "deployment.operationalStatus")
    elif t == "fundingSources":
        add("description", "basicInformation.description"); add("funding type", "fundingDetails.fundingType"); add("stability", "stabilityAssessment.fundingStability")
        add("political sensitivity", "stabilityAssessment.politicalSensitivity"); add("end date", "fundingDetails.endDate")
    out += ["", f"Criticality: {n['reach']} dataset(s) downstream" + (" (" + ", ".join(ref(G, i) for i in n["downstream"]) + ")" if n["downstream"] else "")
            + f"; {n['direct']} direct dependent(s); chance of failure "
            + (f"{n['chance']:.2f} (from {n['chance_from']}); risk-weighted {n['risk_weighted']}." if n["chance"] is not None else "not estimated (no field to base it on).")]
    out += ["", f"Links ({len(G.adj[n['id']])}):"]
    for l in sorted(G.adj[n["id"]], key=lambda l: (G.nodes[l["target"] if l["source"] == n["id"] else l["source"]]["type"], l["source"], l["target"])):
        other = l["target"] if l["source"] == n["id"] else l["source"]
        rels = []
        for r in l["relations"]:
            crit = f" [{low(r.get('criticality')) or 'unstated'} dependency]" if r.get("dependency") else ""
            rels.append((f"this → {r['label']}" if r["from"] == n["id"] else f"other → {r['label']}") + crit)
        out.append(f"- {TYPES[G.nodes[other]['type']]} {ref(G, other)}: " + "; ".join(rels))
    return "\n".join(out) + "\n"


REUSE = """# Reusing the graph as linked data (JSON-LD)

{banner}The whole knowledge graph is one public JSON-LD file. Anyone may load it into an RDF store, a graph
library or a script. This page says where it is and how to read it.

## Addresses
- The graph described by the files beside this one: {base}data/kg.jsonld  ({n_records} records, {n_deps} dependencies)
- The workshop graph (real precipitation datasets, pseudonymized people, every R* and UReDI assessment): {base}data/precip.jsonld
- The evidence behind the workshop graph (evidence items, gap items, research runs; large): {base}data/precip-evidence.jsonld
- The vocabulary (definitions of this project's own classes and properties):
  - as a page: {base}ontology/
  - as a diagram of the classes, their superclasses and subclasses, and the properties that connect them (needs JavaScript): {base}ontology/diagram.html
  - as Turtle: {base}ontology/precip-dataset-risk.ttl
  - as JSON-LD: {base}ontology/precip-dataset-risk.jsonld
- The JSON-LD context on its own: {base}ontology/context.jsonld
- Crosswalk from the earlier JSON fields to the JSON-LD properties: {base}crosswalk/ (CSV: {base}crosswalk/crosswalk.csv)
- Crosswalk from the workshop's dataset export and score files to the workshop graph: {base}crosswalk/workshop.html (CSV: {base}crosswalk/workshop.csv)
- The earlier plain JSON, still published: {base}data/kg.json

## Vocabularies
- schema.org is the default: a term with no prefix is `https://schema.org/<term>`.
- `pdr:` is this project's vocabulary, namespace `urn:org:agu:precip-dataset-risk:vocab:`. It is used only where
  schema.org has no good match. The namespace is a URN and cannot be opened; read the definitions in the vocabulary files.
- `prov:` is W3C PROV (`prov:wasDerivedFrom` between datasets).
- Dataset fields follow Science-on-Schema.org 1.3.0 where it has a recommendation.

## Record types
| Record | @type |
|---|---|
| Dataset | `Dataset` (schema.org) |
| Person | `Person` |
| Organization | `Organization` |
| Funding source | `FundingAgency` |
| System | `pdr:System` |
| Instrument | `pdr:Instrument` |
| Platform | `pdr:Platform` |
| Dependency | `pdr:Dependency` |

One more `Dataset` node, with the address of the file as its `@id`, describes the knowledge graph itself
(name, version, schemaVersion, dateModified, license, `pdr:isSyntheticData`).

## Identifiers
- A record's `@id` is its DOI or ROR where it has one, otherwise `urn:org:agu:precip-dataset-risk:{{concept}}:{{uuid}}`.
- Every record has `identifier` entries of type `PropertyValue`. The one with `name` "Record id" holds the short id
  used in the other files here (`ds-...`, `p-...`, `sys-...`). A DOI entry has `propertyID`
  `https://registry.identifiers.org/registry/doi`, `value` `doi:10...`, and `pdr:pidProvider`.
- Records point at each other by `@id`. Properties of this vocabulary that hold a link are declared `@id`-typed in
  the context, so their values are plain strings in the file but IRIs once parsed.

## Patterns to know
- Dependencies: a `pdr:Dependency` has `pdr:dependencySource`, `pdr:dependencyTarget`, `pdr:relationshipType`,
  `pdr:criticality`, and sometimes `pdr:dependencyRole`. The source depends on the target, except when the relationship
  type starts with funds, produces, calibrates, validates, provides, supports or feeds; then the target depends on the source.
  There is one Dependency per pair of records.
- R* assessment: each dataset has `review` pointing to a `Review`. `reviewRating` is the composite score
  (`ratingValue`, 0 to 100, higher means more vulnerable). `pdr:componentRating` holds four `Rating` nodes with
  `reviewAspect` D, P, RRS or DIRS. Each of those has `pdr:factorRating` nodes, one per checklist condition, with
  `pdr:factorPresent`. `bestRating` and `worstRating` say which end is good (for RRS, 100 is best).
  `pdr:overallRiskLevel` on the Review is the assessor's label. `pdr:usesFramework` points to the description of the method.
- Links that need extra facts are wrapped in a `Role`: for example `pdr:primaryArchive` → `Role` → `pdr:primaryArchive`
  (the organization) with `pdr:archiveLevel` beside it. The same is done for secondary archives, international partners,
  a person's secondary affiliations and the datasets and systems a person is critical to.
- Yes/No facts are `true` / `false`. Empty fields are absent.
- People are pseudonymized: role labels as names, no personal identifiers.

## Example: load and query with Python (rdflib)
```python
from rdflib import Graph
g = Graph()
g.parse("{base}data/kg.jsonld", format="json-ld")
g.parse("{base}ontology/precip-dataset-risk.ttl", format="turtle")   # optional: labels and definitions

q = \"\"\"
PREFIX schema: <https://schema.org/>
PREFIX pdr: <urn:org:agu:precip-dataset-risk:vocab:>
SELECT ?name ?score ?level WHERE {{
  ?ds a schema:Dataset ; schema:name ?name ; schema:review ?r .
  ?r schema:reviewRating/schema:ratingValue ?score ; pdr:overallRiskLevel ?level .
}} ORDER BY DESC(?score)
\"\"\"
for name, score, level in g.query(q):
    print(name, score, level)
```

What a dataset critically depends on (remember the direction rule above):
```sparql
PREFIX schema: <https://schema.org/>
PREFIX pdr: <urn:org:agu:precip-dataset-risk:vocab:>
SELECT ?dataset ?needs ?relationship WHERE {{
  ?d a pdr:Dependency ; pdr:dependencySource ?s ; pdr:dependencyTarget ?t ; pdr:criticality "Critical" .
  OPTIONAL {{ ?d pdr:relationshipType ?relationship }}
  ?s a schema:Dataset ; schema:name ?dataset . ?t schema:name ?needs .
  FILTER(!BOUND(?relationship) || !REGEX(?relationship, "^(funds|produces|calibrates|validates|provides|supports|feeds)", "i"))
}}
```

In JavaScript the file is ordinary JSON: `(await (await fetch(url)).json())["@graph"]` is the list of nodes, and the
web page at {base} reads it that way. Use a JSON-LD library (jsonld.js) if you need expanded IRIs.

## When helping someone reuse it
- Point them to the graph and the vocabulary addresses above, and to the crosswalk if they know the earlier JSON.
- Look terms up in the vocabulary before explaining them; do not guess what a `pdr:` property means.
- The figures in criticality.md and communities.md (datasets downstream, risk-weighted, communities) are computed by
  this site from the graph; they are not stored in the JSON-LD.
{synthetic_line}"""


INTERPRET = """# How to interpret this knowledge graph

## What it is
A graph of what it takes to keep a set of climate datasets alive. Records are datasets, people,
organizations, systems, instruments, platforms and funding sources. A link exists when one record
refers to another in any field, or when a dependency joins them. The page and these files are both
built from the linked-data file `data/kg.jsonld`.

## R* score (datasets only)
R* = 0.40·D + 0.30·P + 0.20·(100 − RRS) + 0.10·DIRS, on a 0–100 scale. Higher = more vulnerable.
- D, data vulnerability (higher is worse): irreplaceable record, critical downstream uses, sole source, long continuous record, essential climate variable.
- P, people vulnerability (higher is worse): no succession plan, key staff retirement-eligible, undocumented knowledge, single person as point of failure.
- RRS, repository resilience (higher is BETTER; it lowers R*): geographic redundancy, verified backups, tested disaster recovery, stable funding, format migration.
- DIRS, data integrity risk (higher is worse): at-risk format, no archival plan, poor documentation, no persistent identifier, signs of bit rot.
Each component is a checklist; a factor marked present earns its points. R* is for ranking datasets assessed the same way. It is not a probability of loss.
The risk level label (critical/high/medium/low) is entered by the assessor, not computed.

## Dependencies and direction
A dependency record reads "source relationship target". With `Requires` the source depends on the target.
With Funds, Produces, Calibrates, Validates, Provides, Supports or Feeds, the target depends on the source.
In `dependencies.md` every record is already rewritten as "X depends on Y".
A dependency comes from a row of the `dependencies` tab, from a list inside a record (a dataset's required
people, systems, funding and input datasets; a system's upstream and downstream systems), or both. Where
both describe the same pair there is one dependency, and the row's relationship and criticality are used.
Criticality words are read as: critical; high or important; medium; low, helpful or supplementary.

## Criticality
- Datasets downstream: how many datasets would be affected if a record failed, following dependency records of high or critical criticality through any number of steps.
- Direct dependents: records that depend on it in one step.
- Chance of failure: a rough 0–1 figure from fields already recorded. Datasets: R*/100. People: separation risk high 0.7 / medium 0.4 / low 0.15, plus 0.2 when no successor is identified. Funding: at risk 0.8 / uncertain 0.5 / stable 0.15. Systems and organizations: risk level critical 0.9 / high 0.7 / medium 0.4 / low 0.15. These scales are a convention of this tool.
- Risk-weighted: datasets downstream × chance of failure. High means much rests on the record and it is fragile.

## Communities
Groups of records more connected to each other than to the rest, found with the Louvain method. Read a
community as records that share a fate. A community shows what is connected, not what is at risk: a
healthy dataset can share a community with a vulnerable one. When that happens, check whether they rely
on the same people, systems or funding.

## Limits
- Only recorded facts are present. Zero downstream datasets, or no links, means nothing has been entered, not that nothing depends on the record.
- Criticality uses dependencies only, not other links between records.
- Community membership can change with small edits to the data.
- Scores are a snapshot as of the metadata `lastUpdated` date.
"""


def build(data, base, outdir):
    G = Graph(data)
    meta = data.get("metadata") or {}
    synthetic = meta.get("syntheticNotice")
    banner = f"> **{synthetic}** Do not present any of it as fact about real datasets, organizations or people.\n\n" if synthetic else ""
    nodes = sorted(G.nodes.values(), key=lambda n: (list(TYPES).index(n["type"]), n["id"]))
    files = {}

    # ---- overview
    plural = lambda t: "people" if t == "people" else TYPES[t].lower() + "s"
    counts = ", ".join(f"{sum(1 for n in nodes if n['type'] == t)} {plural(t)}" for t in TYPES)
    o = [f"# Overview: {meta.get('templateName', 'Knowledge graph')}", "", banner + f"Schema {meta.get('schemaVersion', '?')}, data last updated {meta.get('lastUpdated', '?')}.",
         "", f"Records: {counts}; {len(G.deps)} dependencies; {len(G.links)} links in total.", "",
         "## Datasets by R* vulnerability (0–100, higher = more vulnerable)", "", "| Dataset | id | R* | Risk level | D | P | RRS | DIRS | Datasets downstream |", "|---|---|---|---|---|---|---|---|---|"]
    for n in sorted((n for n in nodes if n["type"] == "datasets"), key=lambda n: -(G.rstar(n) or -1)):
        c = g(n["entity"], "riskAssessment.rStarComponents", {})
        sc = lambda k: (c.get(k) or {}).get("score")
        o.append(f"| {n['name']} | `{n['id']}` | {G.rstar(n)} | {g(n['entity'], 'riskAssessment.overallRiskLevel', '')} | {sc('D_dataVulnerability')} | {sc('P_peopleVulnerability')} | {sc('RRS_repositoryResilience')} | {sc('DIRS_dataIntegrityRisk')} | {n['reach']} |")
    o += ["", "## Most critical records (by datasets downstream)", "", "| Record | id | Type | Datasets downstream | Chance of failure | Risk-weighted |", "|---|---|---|---|---|---|"]
    ranked = sorted((n for n in nodes if n["reach"]), key=lambda n: (-n["reach"], -(n["risk_weighted"] or -1), n["id"]))
    for n in ranked[:15]:
        o.append(f"| {n['name']} | `{n['id']}` | {TYPES[n['type']]} | {n['reach']} | {'' if n['chance'] is None else format(n['chance'], '.2f')} | {'' if n['risk_weighted'] is None else n['risk_weighted']} |")
    files["overview.md"] = "\n".join(o) + "\n"
    files["interpret.md"] = INTERPRET

    # ---- one table per record type, and one small file per record
    u = lambda p: base.rstrip("/") + "/" + p
    safe = lambda i: re.sub(r"[^A-Za-z0-9._-]", "_", i)
    rec_url = lambda n: u(f"llm/records/{safe(n['id'])}.md")
    fact = {"people": ("Job title", "professionalAffiliation.primaryEmployer.jobTitle"), "organizations": ("Parent agency", "federalContext.parentAgency"),
            "systems": ("Status", "operationalStatus.status"), "instruments": ("Instrument type", "basicInformation.instrumentType"),
            "platforms": ("Platform type", "basicInformation.platformType"), "fundingSources": ("Stability", "stabilityAssessment.fundingStability")}
    records = {}
    for t, fname in FILES.items():
        recs = sorted((n for n in nodes if n["type"] == t), key=lambda n: (-(G.rstar(n) or 0), -n["reach"], n["id"]))
        rows = [f"# {plural(t).capitalize()} ({len(recs)})", "", banner + "One row per record. Open a record's own file for all its facts and links.", ""]
        if t == "datasets":
            rows += ["| Dataset | id | R* | Risk level | D | P | RRS | DIRS | Datasets downstream | Risk-weighted | Full record |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        else:
            rows += [f"| {TYPES[t]} | id | {fact[t][0]} | Datasets downstream | Chance of failure | Risk-weighted | Full record |", "|---|---|---|---|---|---|---|"]
        for n in recs:
            ch = "" if n["chance"] is None else format(n["chance"], ".2f")
            rw = "" if n["risk_weighted"] is None else n["risk_weighted"]
            if t == "datasets":
                c = g(n["entity"], "riskAssessment.rStarComponents", {})
                sc = lambda k: (c.get(k) or {}).get("score")
                rows.append(f"| {n['name']} | `{n['id']}` | {G.rstar(n)} | {g(n['entity'], 'riskAssessment.overallRiskLevel', '')} | {sc('D_dataVulnerability')} | {sc('P_peopleVulnerability')} | {sc('RRS_repositoryResilience')} | {sc('DIRS_dataIntegrityRisk')} | {n['reach']} | {rw} | [{n['id']}]({rec_url(n)}) |")
            else:
                rows.append(f"| {n['name']} | `{n['id']}` | {g(n['entity'], fact[t][1], '')} | {n['reach']} | {ch} | {rw} | [{n['id']}]({rec_url(n)}) |")
            records[safe(n["id"])] = banner + record_md(G, n).replace("## ", "# ", 1)
        files[fname] = "\n".join(rows) + "\n"

    # ---- reuse guide
    files["reuse.md"] = REUSE.format(base=base if base.endswith("/") else base + "/", banner=banner, n_records=len(nodes), n_deps=len(G.deps),
                                     synthetic_line="- The current file holds synthetic test data. Say so; the structure and vocabulary are what can be reused.\n" if synthetic else "")

    # ---- dependencies
    d = ["# Dependencies", "", banner + f"{len(G.dep_sentences)} records. Each line is rewritten so the dependent comes first.", "",
         "| Record | Category | Dependent | depends on | Stated relationship | Criticality |", "|---|---|---|---|---|---|"]
    for did, sub, dependent, provider, rel, crit in G.dep_sentences:
        d.append(f"| {('`' + did + '`') if did else 'from the record itself'} | {sub or ''} | {ref(G, dependent)} | {ref(G, provider)} | {rel} | {crit} |")
    files["dependencies.md"] = "\n".join(d) + "\n"

    # ---- criticality
    c = ["# Criticality of every record", "", banner + "Traced through dependency records of high or critical criticality. See interpret.md for definitions.", "",
         "| Record | id | Type | Datasets downstream | Direct dependents | Chance of failure | Basis | Risk-weighted | Downstream dataset ids |", "|---|---|---|---|---|---|---|---|---|"]
    for n in sorted(nodes, key=lambda n: (-n["reach"], -(n["risk_weighted"] or -1), n["id"])):
        c.append(f"| {n['name']} | `{n['id']}` | {TYPES[n['type']]} | {n['reach']} | {n['direct']} | {'' if n['chance'] is None else format(n['chance'], '.2f')} | {n['chance_from'] or ''} | {'' if n['risk_weighted'] is None else n['risk_weighted']} | {', '.join(n['downstream'])} |")
    files["criticality.md"] = "\n".join(c) + "\n"

    # ---- communities
    m = ["# Communities (Louvain method, resolution 1)", "", banner]
    community_of = {}
    for label, deps_only in (("All links", False), ("Dependency records only, weighted by criticality", True)):
        res = G.communities(deps_only)
        m += [f"## {label}", ""]
        if res is None:
            m += ["Not computed (install networkx and rebuild, or no links of this kind exist).", ""]
            continue
        groups, modularity, nxg = res
        cross = [(a, b) for a, b in nxg.edges() if next(i for i, grp in enumerate(groups) if a in grp) != next(i for i, grp in enumerate(groups) if b in grp)]
        m += [f"{len(groups)} communities, modularity {modularity:.2f}, {len(cross)} of {nxg.number_of_edges()} links cross between communities. "
              "Computed here with networkx; the web page uses a different implementation and can differ slightly.", ""]
        for i, grp in enumerate(groups, 1):
            ds = sorted((x for x in grp if G.nodes[x]["type"] == "datasets"), key=lambda x: -(G.rstar(G.nodes[x]) or 0))
            if not deps_only:
                for x in grp:
                    community_of[x] = i
            m += [f"### Community {i} ({len(grp)} records)", "",
                  "Datasets (with R*): " + (", ".join(f"{ref(G, x)} {G.rstar(G.nodes[x])}" for x in ds) or "none"), "",
                  "Other members: " + (", ".join(f"{TYPES[G.nodes[x]['type']].lower()} {ref(G, x)}" for x in sorted(grp, key=lambda x: (list(TYPES).index(G.nodes[x]['type']), x)) if x not in ds) or "none"), ""]
        if deps_only:
            loose = [n["id"] for n in nodes if n["id"] not in nxg]
            m += [f"Records with no dependency record ({len(loose)}): " + ", ".join(f"`{x}`" for x in loose), ""]
        m += ["Links that cross between communities: " + "; ".join(f"{ref(G, a)} – {ref(G, b)}" for a, b in sorted(cross)), ""]
    files["communities.md"] = "\n".join(m) + "\n"

    # ---- compact graph
    graph = {"note": synthetic or "", "schemaVersion": meta.get("schemaVersion"), "lastUpdated": meta.get("lastUpdated"),
             "nodes": [{"id": n["id"], "type": TYPES[n["type"]], "name": n["name"], "shortName": n["short"], "rStar": G.rstar(n) if n["type"] == "datasets" else None,
                        "community": community_of.get(n["id"]), "datasetsDownstream": n["reach"], "downstreamDatasetIds": n["downstream"], "directDependents": n["direct"],
                        "chanceOfFailure": n["chance"], "riskWeighted": n["risk_weighted"]} for n in nodes],
             "links": [{"source": l["source"], "target": l["target"], "relations": l["relations"]} for l in G.links]}

    os.makedirs(os.path.join(outdir, "llm"), exist_ok=True)
    for name, text in files.items():
        open(os.path.join(outdir, "llm", name), "w", encoding="utf-8").write(text)
    json.dump(graph, open(os.path.join(outdir, "llm", "graph.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    rdir = os.path.join(outdir, "llm", "records")
    os.makedirs(rdir, exist_ok=True)
    for old in glob.glob(os.path.join(rdir, "*.md")):          # drop files of records that no longer exist
        os.remove(old)
    for name, text in records.items():
        open(os.path.join(rdir, name + ".md"), "w", encoding="utf-8").write(text)
    # the workshop graph (real data) has its own files, written by build_llm_workshop.py
    wpath, wshop, wfiles, wpages = os.path.join(outdir, "data", "precip.jsonld"), [], {}, []
    if os.path.exists(wpath):
        sys.path.insert(0, HERE)
        import build_llm_workshop
        _, wfiles, wshop, wpages = build_llm_workshop.build(json.load(open(wpath, encoding="utf-8")), base, outdir)
    head = ["# Precipitation dataset risk knowledge graph", "",
            "> Knowledge graphs of climate datasets and the people, organizations, systems, instruments, platforms and funding they depend on, with vulnerability scores (R*, UReDI) for datasets. "
            "Use the files below to answer questions; the web page itself needs JavaScript and contains no data in its HTML.", "",
            "This site holds TWO graphs. Do not mix them." + (" (1) The workshop graph: real precipitation datasets, the one the web page opens on. Use it unless the question is about the test data." if wshop else ""),
            " (2) The synthetic test graph: invented data for trying the tools out." if wshop else "", ""]
    index = head + wshop + ([
             "### Which workshop file answers which question", "",
             "- Which datasets are most at risk, and how much do scorers agree? workshop/overview.md, then workshop/scores.md.",
             "- Why does a dataset have the score it has, and what does it depend on? That dataset's own file in workshop/records/.",
             "- How do scores differ by scorer experience (expert, heavy user, light user, never used)? workshop/scores.md.",
             "- If an organization, archive, person, instrument or network failed, which datasets are affected? workshop/criticality.md.",
             "- How do the scores of a dataset compare with those of the datasets it is built from? Its record file lists what it depends on; look up each one's scores in workshop/datasets.md.",
             "- What is not known or not recorded? workshop/interpret.md (limits), and datasets with no score in workshop/datasets.md.", ""] if wshop else []) + [
             "## The synthetic test graph", "",
             (synthetic + " Say so when you answer from it.\n" if synthetic else ""),
             f"Data last updated {meta.get('lastUpdated', '?')}, schema {meta.get('schemaVersion', '?')}. Records are identified by ids such as `ds-...` (dataset), `p-...` (person), `sys-...`, `org-...`, `fund-...`.", "",
             "### Start here (synthetic)", "",
             f"- [Overview]({u('llm/overview.md')}): record counts, datasets ranked by R*, the most critical records",
             f"- [How to interpret]({u('llm/interpret.md')}): the R* formula, dependency direction, criticality, communities, and the limits of the data. Read this before drawing conclusions.", "",
             "### Records (synthetic)", ""]
    for t, fname in FILES.items():
        index.append(f"- [{plural(t).capitalize()}]({u('llm/' + fname)}): table of {sum(1 for n in nodes if n['type'] == t)} records with their main figures; each row links to that record's own file")
    index += ["", f"Each record also has its own file at `{u('llm/records/')}<id>.md` with its key facts, criticality and every link to other records. "
              "Open those for detail on a specific record; you do not need to read them all."]
    index += ["", "### Relationships and analysis (synthetic)", "",
              f"- [Dependencies]({u('llm/dependencies.md')}): every dependency as \"X depends on Y\" with its criticality",
              f"- [Criticality]({u('llm/criticality.md')}): datasets downstream, chance of failure and risk-weighted rank for every record",
              f"- [Communities]({u('llm/communities.md')}): groups found with the Louvain method, and the links that cross between them", "",
              "## The graphs themselves: linked data anyone can reuse", "",
              f"- [The workshop graph (JSON-LD)]({u('data/precip.jsonld')}): the real precipitation datasets assessed at the workshop, what they depend on, and every R* and UReDI assessment, as RDF. This is what the web page opens on. People are pseudonymized. Large (about 5 MB); prefer the workshop text files above.",
              f"- [Evidence for the workshop graph (JSON-LD)]({u('data/precip-evidence.jsonld')}): evidence items, gap items and research runs; large (about 5 MB)",
              f"- [The synthetic graph (JSON-LD)]({u('data/kg.jsonld')}): every record, dependency and R* assessment of the test data as RDF, using schema.org and the project vocabulary. The web page shows it when \"Synthetic test data\" is chosen. Large; read reuse.md first.",
              f"- [How to reuse the graph]({u('llm/reuse.md')}): where the graph and vocabulary are, how ids, dependencies and R* scores are written, and worked Python and SPARQL examples",
              f"- [Vocabulary (Turtle)]({u('ontology/precip-dataset-risk.ttl')}): definitions of the project's own classes and properties (prefix pdr); also as [a page]({u('ontology/')}) and [JSON-LD]({u('ontology/precip-dataset-risk.jsonld')})",
              f"- [Crosswalk]({u('crosswalk/crosswalk.csv')}): where each field of the earlier JSON is in the JSON-LD; also as [a page]({u('crosswalk/')}). For the workshop files: [crosswalk]({u('crosswalk/workshop.csv')}), [page]({u('crosswalk/workshop.html')})", "",
              "## Which synthetic file answers which question", "",
              "- How can I use this graph in my own tools, or what does a term in it mean? reuse.md, then the vocabulary.",
              "- Which datasets are most at risk, and why? overview.md, then that dataset's own record file for its four components and checklist factors.",
              "- If a person leaves, or a system or funding source fails, what is affected? criticality.md (\"Downstream dataset ids\"), or that record's own file.",
              "- What does a dataset rely on? The \"Links\" list in its record file, and dependencies.md.",
              "- Where would one fix protect the most data? criticality.md, sorted by risk-weighted.",
              "- Which records share a fate, and where could a failure spread? communities.md.", "",
              "## Optional", "",
              f"- [Everything in one file]({u('llms-full.txt')}): the workshop summary files, then the synthetic files",
              f"- [Compact synthetic graph (JSON)]({u('llm/graph.json')}): nodes with scores, links with relationship labels",
              f"- [Full synthetic source data (JSON)]({u('data/kg.json')}): every field of every record; large",
              f"- [JSON-LD context]({u('ontology/context.jsonld')})",
              f"- [Interactive viewer]({u('')}): for people; requires JavaScript", ""]
    open(os.path.join(outdir, "llms.txt"), "w", encoding="utf-8").write("\n".join(index))
    order = ["overview.md", "interpret.md", "reuse.md", *FILES.values(), "dependencies.md", "criticality.md", "communities.md"]
    worder = ["overview.md", "interpret.md", "datasets.md", "scores.md", "criticality.md", "dependencies.md"]
    wfull = ["# PART 1. THE WORKSHOP GRAPH (REAL DATA)"] + [wfiles[f] for f in worder] + ["# PART 2. THE SYNTHETIC TEST GRAPH (INVENTED DATA)"] if wfiles else []
    full = "\n".join(head) + "\n\n" + "\n\n---\n\n".join(wfull + [files[f] for f in order] + ["# All records in full"] + [records[k] for k in sorted(records)])
    open(os.path.join(outdir, "llms-full.txt"), "w", encoding="utf-8").write(full)
    pages = ["", "llms.txt", "llms-full.txt", "llm/graph.json", "data/kg.json", "data/kg.jsonld", "data/precip.jsonld", "data/precip-evidence.jsonld", "ontology/", "ontology/diagram.html", "ontology/precip-dataset-risk.ttl", "ontology/precip-dataset-risk.jsonld", "ontology/context.jsonld", "crosswalk/", "crosswalk/crosswalk.csv", "crosswalk/workshop.html", "crosswalk/workshop.csv"] + ["llm/" + f for f in order] + [f"llm/records/{k}.md" for k in sorted(records)]
    pages += wpages
    stamp = f"<lastmod>{meta['lastUpdated']}</lastmod>" if meta.get("lastUpdated") else ""
    open(os.path.join(outdir, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u(p)}</loc>{stamp}</url>\n" for p in pages) + "</urlset>\n")
    files["records"] = records
    return G, files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=os.path.join(ROOT, "data", "kg.json"))
    ap.add_argument("--out", default=ROOT, help="site folder to write llms.txt, llms-full.txt and llm/ into")
    ap.add_argument("--base-url", default=DEFAULT_BASE, help="public address of the site, used for links in llms.txt")
    a = ap.parse_args()
    G, files = build(json.load(open(a.data, encoding="utf-8")), a.base_url, a.out)
    if os.path.exists(os.path.join(a.out, "llm", "workshop")):
        print("wrote llm/workshop/ from data/precip.jsonld")
    print(f"wrote llms.txt, llms-full.txt, sitemap.xml, {len(files)} files in llm/ and {len(files['records'])} in llm/records/ ({len(G.nodes)} records, {len(G.links)} links)")


if __name__ == "__main__":
    main()
