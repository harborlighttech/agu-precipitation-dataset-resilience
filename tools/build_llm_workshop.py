#!/usr/bin/env python3
"""Build plain-text files that let an AI assistant answer questions about the workshop graph, data/precip.jsonld.

The web page draws itself with JavaScript, so an assistant that fetches it gets no data. This script writes
the same information as Markdown, using the same rules as the page (index.html):

  llm/workshop/overview.md       counts, scored datasets ranked by R*, the records most datasets depend on
  llm/workshop/interpret.md      what the scores, tiers, dependencies and counts mean, and their limits
  llm/workshop/datasets.md       one row per dataset with every R* and UReDI score; links to its own file
  llm/workshop/scores.md         every assessment: who (pseudonym), experience, score, tier, components
  llm/workshop/dependencies.md   every dependency as "X depends on Y", with its derived strength
  llm/workshop/criticality.md    for every record with something downstream: the datasets that depend on it
  llm/workshop/other-records.md  the records that are not datasets (people, organizations, instruments ...)
  llm/workshop/records/<id>.md   one file per dataset: facts, scores, what it depends on, what depends on it
  llm/workshop/graph.json        nodes with scores and dependencies in a compact form

tools/build_llm_files.py calls this and puts the files in llms.txt, llms-full.txt and the sitemap, so run that:
  python tools/build_llm_files.py
Requires Python 3.9+.  Nothing here reads the score files or the secret key; it only reads the published graph.
"""
import argparse, glob, json, os, re, statistics
from collections import defaultdict, deque

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_BASE = "https://harborlighttech.github.io/agu-precipitation-dataset-resilience/"
CREDIT = "All the metadata used for this knowledge graph came from research done by Lynne Merchant."
# The next definitions mirror index.html so the text files agree with the page.
LD_TYPES = {"Dataset": "datasets", "Person": "people", "Organization": "organizations", "FundingAgency": "organizations", "pdr:System": "systems",
            "pdr:Instrument": "instruments", "pdr:Platform": "platforms", "pdr:ProcessingStep": "steps", "pdr:ObservingSystem": "obsSystems",
            "pdr:ObservingNetwork": "networks", "pdr:ReferenceSource": "references"}
LABEL = {"datasets": "Dataset", "people": "Person", "organizations": "Organization", "archives": "Archive", "systems": "System", "instruments": "Instrument",
         "platforms": "Platform", "steps": "Processing step", "obsSystems": "Observing system", "networks": "Observing network", "references": "Reference source"}
PROVIDES = re.compile(r"^(funds|produces|calibrates|validates|provides|supports|feeds)", re.I)
CRIT_RANK = {"critical": 4, "high": 3, "important": 3, "medium": 2, "low": 1, "helpful": 1, "supplementary": 1}
CRIT_MIN = 3                                   # the page follows dependencies rated high or critical
EXPERIENCE = ["expert", "heavy user", "light user", "never used"]
COMPONENTS = ["D", "P", "RRS", "DIRS"]
FACTS = [("Kind", "pdr:datasetKind"), ("Owner", "pdr:ownerStatement"), ("Curator", "pdr:curatorStatement"), ("Archive", "pdr:archiveStatement"), ("Provider", "provider"),
         ("Version", "version"), ("Period of record", "pdr:periodOfRecord"), ("Update status", "pdr:updateStatus"), ("Precipitation basis", "pdr:precipitationBasis"),
         ("Coverage", "pdr:coverageGroup"), ("Spatial resolution", "pdr:spatialResolution"), ("Temporal resolution", "pdr:temporalResolution"), ("Notes", "pdr:additionalNotes")]


def arr(v):
    return [] if v is None else v if isinstance(v, list) else [v]


def val(v):
    x = arr(v)[0] if arr(v) else None
    return x["@value"] if isinstance(x, dict) and "@value" in x else x


def text(v):
    """Every plain value of a property, joined."""
    out = []
    for x in arr(v):
        x = x.get("@value", x.get("name", x.get("@id"))) if isinstance(x, dict) else x
        if x not in (None, "") and str(x) not in out:
            out.append(str(x))
    return "; ".join(out)


def cell(s):
    return str(s).replace("|", "/").replace("\n", " ").strip()


def num(x):
    return str(int(x)) if isinstance(x, (int, float)) and float(x).is_integer() else str(round(x, 1)) if isinstance(x, float) else str(x)


def round1(x):
    """Round half up to one decimal, as the page does."""
    return int(x * 10 + 0.5) / 10


def short_note(dep, G):
    """The note on a dependency, shortened. Notes on people are left out so no text sits beside a pseudonym."""
    if not dep["note"] or G.by_id[dep["provider"]]["type"] == "people" or G.by_id[dep["dependent"]]["type"] == "people":
        return ""
    t = dep["note"].strip()
    return ". " + (t if len(t) <= 220 else t[:217].rsplit(" ", 1)[0] + "…")


def record_id(node):
    for i in arr(node.get("identifier")):
        if isinstance(i, dict) and i.get("name") == "Record id":
            return i.get("value")
    return None


def tier_of(score):
    return "Mirror now" if score >= 70 else "Stabilize and mirror" if score >= 40 else "Monitor"


class Graph:
    def __init__(self, doc):
        self.index = {}
        self._collect(doc["@graph"])
        self.nodes, self.by_id, self.by_iri = [], {}, {}
        for node in doc["@graph"]:
            t, i = LD_TYPES.get(arr(node.get("@type"))[0] if node.get("@type") else None), record_id(node)
            if t == "organizations" and val(node.get("pdr:isDataArchive")) is True:
                t = "archives"
            if not t or not i or i in self.by_id:
                continue
            name = val(node.get("name")) or i
            n = {"id": i, "iri": node["@id"], "type": t, "name": name, "short": val(node.get("pdr:shortName")) or name, "node": node,
                 "needs": [], "needed_by": []}
            self.nodes.append(n); self.by_id[i] = n; self.by_iri[n["iri"]] = i
        self.about = next((x for x in doc["@graph"] if arr(x.get("@type"))[:1] == ["Dataset"] and not record_id(x) and x.get("schemaVersion")), {})
        self._dependencies(); self._reach(); self._reviews()

    def _collect(self, v):
        if isinstance(v, list):
            for x in v:
                self._collect(x)
        elif isinstance(v, dict):
            if v.get("@id") and len(v) > 1:
                self.index[v["@id"]] = v
            for x in v.values():
                self._collect(x)

    def _dependencies(self):
        self.deps, self.dependents = [], defaultdict(set)
        for d in self.index.values():
            if arr(d.get("@type"))[:1] != ["pdr:Dependency"]:
                continue
            s, t = self.by_iri.get(d.get("pdr:dependencySource")), self.by_iri.get(d.get("pdr:dependencyTarget"))
            if not s or not t or s == t:
                continue
            rel, crit = val(d.get("pdr:relationshipType")) or "depends on", val(d.get("pdr:criticality")) or ""
            provider = s if PROVIDES.match(rel) else t
            dependent = t if provider == s else s
            traced = CRIT_RANK.get(crit.lower(), 2) >= CRIT_MIN
            dep = {"dependent": dependent, "provider": provider, "rel": rel, "criticality": crit, "traced": traced, "note": val(d.get("description")) or "",
                   "derived": bool(d.get("pdr:criticalityBasis"))}
            self.deps.append(dep)
            self.by_id[dependent]["needs"].append(dep); self.by_id[provider]["needed_by"].append(dep)
            if traced:
                self.dependents[provider].add(dependent)

    def _walk(self, start, skip_steps):
        seen, queue = {start}, deque([start])
        while queue:
            for nxt in self.dependents.get(queue.popleft(), ()):
                if nxt in seen or (skip_steps and self.by_id[nxt]["type"] == "steps"):
                    continue
                seen.add(nxt); queue.append(nxt)
        seen.discard(start)
        return sorted(i for i in seen if self.by_id[i]["type"] == "datasets")

    def _reach(self):
        for n in self.nodes:
            n["downstream"] = self._walk(n["id"], False)          # the page's "datasets downstream"
            n["cascade"] = self._walk(n["id"], True)              # the page's cascade view: paths through a processing step left out
            n["direct"] = len(self.dependents.get(n["id"], ()))

    def _reviews(self):
        for n in self.nodes:
            n["reviews"] = []
            for r in arr(n["node"].get("review")):
                r = self.index.get(r if isinstance(r, str) else (r or {}).get("@id"))
                if not r:
                    continue
                fw = self.index.get(val(r.get("pdr:usesFramework")), {})
                kind = "uredi" if re.match("uredi", val(fw.get("alternateName")) or val(fw.get("name")) or "R*", re.I) else "rstar"
                score = val((arr(r.get("reviewRating")) or [{}])[0].get("ratingValue"))
                who = self.index.get((arr(r.get("author")) or [{}])[0].get("@id") if arr(r.get("author")) else None, {})
                source = val(r.get("pdr:assessmentSource")) or ""
                n["reviews"].append({"kind": kind, "source": source, "suggestion": bool(re.search("suggestion", source, re.I)), "scorer": val(who.get("name")) or "",
                                     "experience": [str(x) for x in arr(r.get("pdr:scorerExperience"))], "score": score if isinstance(score, (int, float)) else None,
                                     "tier": val(r.get("pdr:triageTier")) or val(r.get("pdr:priorityTier")) or "", "date": str(val(r.get("dateCreated")) or "")[:10],
                                     "triplet": val(r.get("pdr:urediTriplet")) or "",
                                     "components": {val(c.get("reviewAspect")): val(c.get("ratingValue")) for c in arr(r.get("pdr:componentRating"))}})
            for kind in ("rstar", "uredi"):
                vals = sorted(r["score"] for r in n["reviews"] if r["kind"] == kind and not r["suggestion"] and r["score"] is not None)
                n[kind + "_all"] = vals
                n[kind] = round1(statistics.median(vals)) if vals else None
            n["tier"] = tier_of(n["rstar"]) if n["rstar"] is not None else ""

    def of(self, t):
        return [n for n in self.nodes if n["type"] == t]


def scores(vals):
    return ", ".join(num(v) for v in vals) if vals else "none"


INTERPRET = """# How to interpret the workshop graph

{credit}

## What this is
- Real precipitation datasets assessed at a workshop, with the people, organizations, archives, instruments, platforms, processing steps, observing systems and networks, and reference sources they are linked to.
- {n_ds} datasets are in the graph. 35 were researched in depth; the rest appear because a researched dataset uses them or feeds them. Only some have scores: {n_r} have at least one scored R* assessment and {n_u} at least one scored UReDI assessment.
- People are pseudonymized. A person appears as a role label and a short code, for example "Team member at NOAA NWS (person C847)". Scorers appear as "Scorer XXXX". Do not try to work out who they are. Free text kept from the sources can still name people.

## R* (vulnerability)
- R* = 0.40·D + 0.30·P + 0.20·(100 − RRS) + 0.10·DIRS, from 0 to 100. A higher R* means a more vulnerable dataset.
- D = data risk, P = people risk, DIRS = dependent infrastructure resilience (for these three a higher value is worse). RRS = repository resilience (a higher value is better, which is why the formula uses 100 − RRS).
- Triage tiers: Mirror now (70 and above), Stabilize and mirror (40 to 69), Monitor (below 40).
- A dataset can have several R* assessments, from different scorers and from two forms (the "R* Scoring Calculator" and the "R* scoring page"). They can disagree widely. Always report every value, or the lowest and highest, and say how many there are. Where one number is needed the page uses the median of the scored assessments, and the tier is the tier of that median. That is a display rule, not a consensus the scorers reached.
- The two forms treat unanswered conditions differently (the scoring page leaves the score empty, the calculator counts them as zero), so scores from different forms are not strictly comparable.
- "Not scored" assessments are forms that were saved without a composite score. They never count.
- "Web-research suggestion" entries are pre-filled suggestions from web research, not a scorer's judgment. They are listed but never counted in any score here.

## UReDI (priority)
- Urgency, Recoverability Difficulty and Importance: 15 components scored 1 to 5, combined into a priority score from 0 to 100. Higher means higher priority. Tiers: Critical Priority 65–100, High 40–64, Moderate 20–39, Low 0–19.
- As with R*, a dataset can have several, and all are listed.

## Scorer experience
- Each scorer said how well they know the dataset they scored: expert, heavy user, light user, or never used. A few assessments list two levels and are counted in both groups; a few have none recorded.
- scores.md gives the experience for every assessment, so you can compare, for example, experts' scores with those of light users.

## Dependencies
- Every dependency is written "X depends on Y". If Y fails or leaves, X is affected.
- The strength (high, medium or low) was NOT judged by a person. It is derived from the kind of relationship: a direct input, processing method, quality control, observing system, instrument, contributing network, producer, maintainer, funder, team member or derived product is high; other kinds are medium; a link the source marks as weak drops one level. Nothing is rated critical. Say this whenever you use the strength.
- Only high dependencies are followed when counting what is downstream. Medium and low ones are listed but not followed.
- "Datasets downstream" of a record: the datasets that depend on it directly or through a chain of high dependencies. It says what is recorded as depending on what. It does not say a failure is likely.
- Many dataset-to-dataset dependencies are recorded as a chain of processing steps (dataset → step → step → dataset). The page's "Cascading impact" view leaves out paths that go through a processing step, so it can show fewer datasets than the downstream count. criticality.md gives both numbers.
- A missing dependency means nothing was recorded, not that there is none.

## Limits
- Coverage is uneven: the 35 researched datasets have far more detail than the others.
- Scores are the opinions of individual scorers at a workshop, some of whom had never used the dataset. They are not an official rating by the agencies that run the datasets.
- Some records may be duplicates under different names (especially people named only in a dataset's metadata, and instrument groups such as "Rain gauges").
- For detail beyond these files (evidence, every checklist answer), use the JSON-LD graph and its evidence file; reuse.md explains how.
"""


def dataset_md(G, n, u):
    node = n["node"]
    out = [f"# {n['name']}", "", f"Dataset in the workshop graph. Id `{n['id']}`. Short name: {text(node.get('pdr:shortName')) or n['short']}.", ""]
    if val(node.get("description")):
        out += [str(val(node["description"])), ""]
    facts = [(k, text(node.get(p))) for k, p in FACTS]
    out += [f"- {k}: {v}" for k, v in facts if v]
    doi = next((i.get("url") for i in arr(node.get("identifier")) if isinstance(i, dict) and i.get("name") == "DOI"), None)
    if doi:
        out.append(f"- DOI: {doi}")
    out += ["", "## Scores", ""]
    if n["reviews"]:
        out += [f"- R* (0–100, higher = more vulnerable): {scores(n['rstar_all'])}" + (f". Median {num(n['rstar'])}, tier {n['tier']}." if n["rstar"] is not None else ". No scored assessment."),
                f"- UReDI priority (0–100, higher = higher priority): {scores(n['uredi_all'])}" + (f". Median {num(n['uredi'])}." if n["uredi"] is not None else ". No scored assessment."), "",
                "| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in n["reviews"]:
            comp = [num(r["components"].get(k)) if isinstance(r["components"].get(k), (int, float)) else "" for k in COMPONENTS] if r["kind"] == "rstar" else ["", "", "", ""]
            out.append(f"| {'R*' if r['kind'] == 'rstar' else 'UReDI'} | {cell(r['source'])} | {cell(r['scorer']) or ('not a scorer' if r['suggestion'] else '')} | {', '.join(r['experience'])} | "
                       f"{num(r['score']) if r['score'] is not None else 'not scored'}{' (not counted)' if r['suggestion'] else ''} | {cell(r['tier'])} | {' | '.join(comp)} | {r['date']} |")
    else:
        out.append("No R* or UReDI assessment is recorded for this dataset.")
    name = lambda i: f"{G.by_id[i]['short']} (`{i}`, {LABEL[G.by_id[i]['type']].lower()})"
    out += ["", "## What it depends on", ""]
    out += [f"- {name(d['provider'])}: {d['rel'].lower()}, {d['criticality'].lower() or 'unrated'}" + short_note(d, G)
            for d in sorted(n["needs"], key=lambda d: (-CRIT_RANK.get(d["criticality"].lower(), 2), G.by_id[d["provider"]]["type"], G.by_id[d["provider"]]["short"]))] or ["Nothing recorded."]
    out += ["", "## What depends on it directly", ""]
    out += [f"- {name(d['dependent'])}: {d['rel'].lower()}, {d['criticality'].lower() or 'unrated'}"
            for d in sorted(n["needed_by"], key=lambda d: (-CRIT_RANK.get(d["criticality"].lower(), 2), G.by_id[d["dependent"]]["short"]))] or ["Nothing recorded."]
    out += ["", "## Datasets downstream", "",
            (f"{len(n['downstream'])} dataset(s) depend on it directly or through a chain of high dependencies: " + ", ".join(f"{G.by_id[i]['short']} (`{i}`)" for i in n["downstream"]) + "."
             if n["downstream"] else "No dataset is recorded as depending on it."),
            (f"Leaving out paths through a processing step (the page's cascade view): {len(n['cascade'])}." if n["downstream"] else ""), "",
            f"Strengths are derived from the kind of relationship, not judged by a person. See {u('llm/workshop/interpret.md')}.", ""]
    return "\n".join(out)


def build(doc, base, outdir):
    """Write llm/workshop/*. Returns (graph, files, index_lines, sitemap_paths) for build_llm_files.py."""
    G = Graph(doc)
    u = lambda p: base.rstrip("/") + "/" + p
    ds = G.of("datasets")
    scored = sorted([n for n in ds if n["rstar"] is not None], key=lambda n: -n["rstar"])
    counts = {t: len(G.of(t)) for t in LABEL if G.of(t)}
    n_rev = sum(len(n["reviews"]) for n in ds)
    scorers = {r["scorer"] for n in ds for r in n["reviews"] if r["scorer"]}
    tiers = {t: sum(1 for n in scored if n["tier"] == t) for t in ("Mirror now", "Stabilize and mirror", "Monitor")}
    traced = sum(1 for d in G.deps if d["traced"])
    updated = val(G.about.get("dateModified")) or "?"
    rfile = lambda n: u(f"llm/workshop/records/{n['id']}.md")
    files = {}

    o = ["# Workshop graph: overview", "", "REAL DATA from a workshop, not the synthetic test graph. " + CREDIT, "",
         f"Source: {val(G.about.get('schemaVersion')) or 'precip-dataset-export'}, export dated {updated}. People are pseudonymized.", "",
         "## Counts", ""] + [f"- {LABEL[t]}: {c}" for t, c in counts.items()]
    o += [f"- Dependencies: {len(G.deps)} ({traced} rated high and followed when counting what is downstream)",
          f"- Assessments: {n_rev} ({sum(1 for n in ds for r in n['reviews'] if r['suggestion'])} web-research suggestions, which are never counted; the rest from {len(scorers)} scorers)",
          f"- Datasets with a scored R*: {len(scored)}. With a scored UReDI: {sum(1 for n in ds if n['uredi'] is not None)}.",
          f"- R* tiers by median: Mirror now {tiers['Mirror now']}, Stabilize and mirror {tiers['Stabilize and mirror']}, Monitor {tiers['Monitor']}. The other {len(ds) - len(scored)} datasets have no R* score.", "",
          "## Datasets ranked by R* (median of the scored assessments; higher = more vulnerable)", "",
          "Report every value, not only the median: scorers often disagree.", "",
          "| Dataset | Id | All R* values | Median | Tier | All UReDI values |", "|---|---|---|---|---|---|"]
    o += [f"| [{cell(n['short'])}]({rfile(n)}) | `{n['id']}` | {scores(n['rstar_all'])} | {num(n['rstar'])} | {n['tier']} | {scores(n['uredi_all'])} |" for n in scored]
    only_u = sorted([n for n in ds if n["rstar"] is None and n["uredi"] is not None], key=lambda n: -n["uredi"])
    if only_u:
        o += ["", "Datasets with a UReDI score but no R* score: " + "; ".join(f"{n['short']} (`{n['id']}`) UReDI {scores(n['uredi_all'])}" for n in only_u) + "."]
    top = sorted([n for n in G.nodes if n["downstream"]], key=lambda n: (-len(n["downstream"]), n["short"]))[:30]
    o += ["", "## Records the most datasets depend on", "", "Datasets downstream = datasets that depend on the record directly or through a chain of high dependencies.", "",
          "| Record | Id | Type | Datasets downstream | Direct dependents |", "|---|---|---|---|---|"]
    o += [f"| {cell(n['short'])} | `{n['id']}` | {LABEL[n['type']]} | {len(n['downstream'])} | {n['direct']} |" for n in top]
    o += ["", f"Full list: {u('llm/workshop/criticality.md')}. How to read all this: {u('llm/workshop/interpret.md')}.", ""]
    files["overview.md"] = "\n".join(o)

    files["interpret.md"] = INTERPRET.format(credit=CREDIT, n_ds=len(ds), n_r=len(scored), n_u=sum(1 for n in ds if n["uredi"] is not None))

    t = ["# Workshop graph: datasets", "", f"{len(ds)} datasets. Scored ones first, by median R*. Each short name links to the dataset's own file.", "",
         "| Dataset | Id | Full name | Kind | All R* values | Median R* | Tier | All UReDI values | Depends on | Datasets downstream |", "|---|---|---|---|---|---|---|---|---|---|"]
    for n in scored + sorted([n for n in ds if n["rstar"] is None], key=lambda n: n["short"].lower()):
        t.append(f"| [{cell(n['short'])}]({rfile(n)}) | `{n['id']}` | {cell(n['name'])} | {cell(text(n['node'].get('pdr:datasetKind')))} | {scores(n['rstar_all']) if n['rstar_all'] else ''} | "
                 f"{num(n['rstar']) if n['rstar'] is not None else ''} | {n['tier']} | {scores(n['uredi_all']) if n['uredi_all'] else ''} | {len(n['needs'])} | {len(n['downstream'])} |")
    files["datasets.md"] = "\n".join(t) + "\n"

    s = ["# Workshop graph: every assessment", "",
         "One row per assessment. Web-research suggestions and rows marked not scored never count toward a dataset's values. Scorers are pseudonyms. "
         "For R*, D, P and DIRS are worse when higher; RRS is better when higher.", "",
         "| Dataset | Id | Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | UReDI U, RD*, I* | Date |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n in sorted([n for n in ds if n["reviews"]], key=lambda n: n["short"].lower()):
        for r in sorted(n["reviews"], key=lambda r: (r["kind"], r["suggestion"], r["date"])):
            comp = [num(r["components"].get(k)) if r["kind"] == "rstar" and isinstance(r["components"].get(k), (int, float)) else "" for k in COMPONENTS]
            s.append(f"| {cell(n['short'])} | `{n['id']}` | {'R*' if r['kind'] == 'rstar' else 'UReDI'} | {cell(r['source'])} | {cell(r['scorer'])} | {', '.join(r['experience'])} | "
                     f"{num(r['score']) if r['score'] is not None else 'not scored'} | {cell(r['tier'])} | {' | '.join(comp)} | {cell(r['triplet'])} | {r['date']} |")
    s += ["", "## Scored R* assessments by scorer experience", "", "| Experience | Scored R* assessments | Datasets | Lowest | Median | Highest |", "|---|---|---|---|---|---|"]
    for e in EXPERIENCE + [""]:
        rows = [(n["id"], r["score"]) for n in ds for r in n["reviews"] if r["kind"] == "rstar" and not r["suggestion"] and r["score"] is not None
                and (e in r["experience"] if e else not r["experience"])]
        if rows:
            v = sorted(x[1] for x in rows)
            s.append(f"| {e or 'not recorded'} | {len(v)} | {len({x[0] for x in rows})} | {num(v[0])} | {num(round1(statistics.median(v)))} | {num(v[-1])} |")
    files["scores.md"] = "\n".join(s) + "\n"

    d = ["# Workshop graph: dependencies", "", f"{len(G.deps)} dependencies, each written \"X depends on Y\". The strength is derived from the kind of relationship, not judged by a person. "
         "Only high ones are followed when counting what is downstream.", ""]
    for level in ("high", "medium", "low"):
        rows = sorted([x for x in G.deps if x["criticality"].lower() == level], key=lambda x: (G.by_id[x["dependent"]]["short"].lower(), G.by_id[x["provider"]]["short"].lower()))
        d += [f"## {level.capitalize()} ({len(rows)})", ""]
        d += [f"- {G.by_id[x['dependent']]['short']} (`{x['dependent']}`) depends on {G.by_id[x['provider']]['short']} (`{x['provider']}`, {LABEL[G.by_id[x['provider']]['type']].lower()}): {x['rel'].lower()}" for x in rows] + [""]
    files["dependencies.md"] = "\n".join(d)

    c = ["# Workshop graph: what is downstream of each record", "",
         "Every record that at least one dataset depends on, directly or through a chain of high dependencies. \"Without processing-step paths\" is what the page's cascade view shows.", "",
         "| Record | Id | Type | Datasets downstream | Without processing-step paths | Direct dependents | Downstream dataset ids |", "|---|---|---|---|---|---|---|"]
    for n in sorted([n for n in G.nodes if n["downstream"]], key=lambda n: (-len(n["downstream"]), n["short"].lower())):
        c.append(f"| {cell(n['short'])} | `{n['id']}` | {LABEL[n['type']]} | {len(n['downstream'])} | {len(n['cascade'])} | {n['direct']} | {', '.join(n['downstream'])} |")
    files["criticality.md"] = "\n".join(c) + "\n"

    r = ["# Workshop graph: records that are not datasets", "", "People are pseudonyms. \"Datasets downstream\" counts datasets that depend on the record directly or through a chain.", ""]
    for tkey in [k for k in LABEL if k != "datasets" and G.of(k)]:
        r += [f"## {LABEL[tkey]} ({counts[tkey]})", "", "| Name | Id | Datasets downstream | Direct dependents |", "|---|---|---|---|"]
        r += [f"| {cell(n['name'])} | `{n['id']}` | {len(n['downstream'])} | {n['direct']} |" for n in sorted(G.of(tkey), key=lambda n: (-len(n["downstream"]), n["name"].lower()))] + [""]
    files["other-records.md"] = "\n".join(r)

    records = {n["id"]: dataset_md(G, n, u) for n in ds}
    graph = {"note": "Workshop graph in compact form. Real data; people are pseudonymized. " + CREDIT, "source": u("data/precip.jsonld"), "updated": updated,
             "nodes": [{"id": n["id"], "type": LABEL[n["type"]], "name": n["name"], "shortName": n["short"],
                        **({"rStarValues": n["rstar_all"], "rStarMedian": n["rstar"], "tier": n["tier"] or None, "urediValues": n["uredi_all"]} if n["type"] == "datasets" else {}),
                        "datasetsDownstream": len(n["downstream"]), "downstreamDatasetIds": n["downstream"], "directDependents": n["direct"]} for n in G.nodes],
             "dependencies": [{"dependent": x["dependent"], "dependsOn": x["provider"], "relationship": x["rel"], "strength": x["criticality"], "followed": x["traced"]} for x in G.deps]}

    wdir = os.path.join(outdir, "llm", "workshop")
    os.makedirs(os.path.join(wdir, "records"), exist_ok=True)
    for name, body in files.items():
        open(os.path.join(wdir, name), "w", encoding="utf-8").write(body)
    json.dump(graph, open(os.path.join(wdir, "graph.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for old in glob.glob(os.path.join(wdir, "records", "*.md")):
        os.remove(old)
    for name, body in records.items():
        open(os.path.join(wdir, "records", name + ".md"), "w", encoding="utf-8").write(body)

    index = ["## The workshop graph (real data): start here", "",
             f"Real precipitation datasets assessed at a workshop: {len(ds)} datasets and {len(G.nodes) - len(ds)} other records, {len(G.deps)} dependencies, and {n_rev} R* and UReDI assessments. "
             f"{len(scored)} datasets have a scored R*. This is what the web page opens on. People are pseudonymized. {CREDIT}", "",
             f"- [Overview]({u('llm/workshop/overview.md')}): counts, the scored datasets ranked by R* with every score, the records most datasets depend on",
             f"- [How to interpret]({u('llm/workshop/interpret.md')}): R*, tiers, UReDI, scorer experience, how dependency strength was derived, and the limits. Read this before drawing conclusions.",
             f"- [Datasets]({u('llm/workshop/datasets.md')}): one row per dataset with all its R* and UReDI values; each links to that dataset's own file",
             f"- [Every assessment]({u('llm/workshop/scores.md')}): each scorer's score, experience level, tier and R* components, and a summary by experience level",
             f"- [Dependencies]({u('llm/workshop/dependencies.md')}): every dependency as \"X depends on Y\"",
             f"- [What is downstream]({u('llm/workshop/criticality.md')}): for each record, the datasets that depend on it",
             f"- [Other records]({u('llm/workshop/other-records.md')}): people, organizations, archives, instruments, platforms, processing steps, observing systems and networks",
             f"- Each dataset has its own file at `{u('llm/workshop/records/')}<id>.md`: facts, every score, what it depends on, what depends on it",
             f"- [Compact graph (JSON)]({u('llm/workshop/graph.json')}); the full graph as [JSON-LD]({u('data/precip.jsonld')}) (about 5 MB) with its [evidence file]({u('data/precip-evidence.jsonld')})", ""]
    pages = [f"llm/workshop/{f}" for f in files] + ["llm/workshop/graph.json"] + [f"llm/workshop/records/{k}.md" for k in sorted(records)]
    files["records"] = records
    return G, files, index, pages


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default=os.path.join(ROOT, "data", "precip.jsonld"))
    ap.add_argument("--out", default=ROOT)
    ap.add_argument("--base-url", default=DEFAULT_BASE)
    a = ap.parse_args()
    G, files, _, _ = build(json.load(open(a.data, encoding="utf-8")), a.base_url, a.out)
    print(f"wrote {len(files) - 1} files in llm/workshop/ and {len(files['records'])} in llm/workshop/records/ ({len(G.nodes)} records, {len(G.deps)} dependencies). "
          "Run tools/build_llm_files.py to refresh llms.txt, llms-full.txt and the sitemap.")


if __name__ == "__main__":
    main()
