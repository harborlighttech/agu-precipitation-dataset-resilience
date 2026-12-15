#!/usr/bin/env python3
"""Convert the knowledge graph JSON (data/kg.json) to JSON-LD (data/kg.jsonld).

    python3 tools/json_to_jsonld.py [--in data/kg.json] [--out data/kg.jsonld]

schema.org is the default vocabulary; fields with no good schema.org match use the
project ontology (ontology/precip-dataset-risk.ttl, prefix pdr). Which field goes to
which term is read from tools/ontology/terms.txt and schema_map.txt. Dataset fields
follow Science-on-Schema.org where it has a recommendation.

Record ids: a DOI or ROR becomes the node's @id where one exists; otherwise the id is
urn:org:agu:precip-dataset-risk:{concept}:{uuid}, with the uuid derived from the record's
spreadsheet id so it stays the same from one run to the next.
"""
import argparse, json, os, re, sys, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ontology"))
import mapping as M
import build_ontology as B

ROOT = os.path.abspath(os.path.join(HERE, ".."))
URN = "urn:org:agu:precip-dataset-risk:"
NS = uuid.uuid5(uuid.NAMESPACE_URL, URN)
BASE_URL = "https://harborlighttech.github.io/agu-precipitation-dataset-resilience/"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
EMPTY = ("", None, [], {})
YES, NO = {"yes", "true", "y"}, {"no", "false", "n"}
# Same rule as the viewer: for these relationship types the source provides and the target depends on it.
PROVIDES = re.compile(r"^(funds|produces|calibrates|validates|provides|supports|feeds)", re.I)
VARS = {"D_dataVulnerability": "D", "P_peopleVulnerability": "P", "RRS_repositoryResilience": "RRS", "DIRS_dataIntegrityRisk": "DIRS"}


def urn(concept, key):
    return f"{URN}{concept}:{uuid.uuid5(NS, concept + '/' + str(key))}"


def is_url(v):
    return isinstance(v, str) and re.match(r"^(https?|s3|ftp)://\S+$", v) is not None


def num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    try:
        f = float(str(v).replace(",", ""))
        return int(f) if f.is_integer() else f
    except ValueError:
        return None


def add(node, key, value):
    if value in EMPTY:
        return
    if key in node:
        if not isinstance(node[key], list):
            node[key] = [node[key]]
        if value not in node[key]:
            node[key].append(value)
    else:
        node[key] = value


class Converter:
    def __init__(self, kg):
        self.kg = kg
        self.terms, self.pathmap, _, problems = M.load()
        if problems:
            sys.exit("mapping problems:\n  " + "\n  ".join(problems))
        self.graph, self.unmapped, self.ids = [], {}, {}
        self.embedded, self.merge_report = [], {"merged": 0, "added": 0, "conflicts": 0}
        for coll, concept in M.CONCEPT.items():
            for rec in kg.get(coll, []):
                self.ids[rec["id"]] = self.record_iri(coll, rec)

    # ---- identifiers
    def record_iri(self, coll, rec):
        pid = rec.get("persistentIdentifiers", {}) if isinstance(rec.get("persistentIdentifiers"), dict) else {}
        for key in ("doi", "ror"):
            if coll != "people" and is_url(pid.get(key)):
                return pid[key]
        if coll == "documentation" and is_url(rec.get("access", {}).get("doi")):
            return rec["access"]["doi"]
        return urn(M.CONCEPT[coll], rec["id"])

    def ref(self, v):
        return {"@id": self.ids[v]} if v in self.ids else None

    @staticmethod
    def pid(scheme, value, registry=None, url=None):
        node = {"@type": "PropertyValue", "propertyID": registry or scheme, "name": scheme, "value": value}
        if url:
            node["url"] = url
        return node

    def doi_identifier(self, doi_url):
        bare = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi_url)
        return self.pid("DOI", "doi:" + bare, "https://registry.identifiers.org/registry/doi", doi_url)

    # ---- values
    def value(self, key, kind, rng, v):
        """Shape one JSON value for a property. Returns None to skip it."""
        if v in EMPTY:
            return None
        if kind == "O" or (kind == "S" and v in self.ids):
            r = self.ref(v)
            if r:
                return r["@id"] if kind == "O" else r
            if isinstance(v, str) and v.strip().lower() in ("none", "n/a"):
                return None
            return {"@id": v} if (is_url(v) and kind == "S") else (v if is_url(v) else {"@value": v})
        if kind == "D":
            if rng == "b":
                s = str(v).strip().lower()
                return True if s in YES else False if s in NO else {"@value": v}
            if rng == "d":
                return v if isinstance(v, str) and DATE.match(v) else {"@value": str(v)}
            if rng == "u":
                return v if is_url(v) else {"@value": str(v)}
            if rng in ("n", "i"):
                n = num(v)
                return n if n is not None else v
        return v

    # ---- generic walk
    def walk(self, coll, obj, path, node, owner):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else k
            if v in EMPTY:
                continue
            if isinstance(v, list) and v and isinstance(v[0], dict):
                rule = M.NODE_RULES.get((coll, p + "[]"))
                for i, item in enumerate(v):
                    if rule:
                        self.child(coll, p + "[]", rule, item, node, owner, i)
                    elif not M.is_special(coll, p + "[]"):
                        self.walk(coll, item, p + "[]", node, owner)
            elif isinstance(v, dict):
                rule = M.NODE_RULES.get((coll, p))
                if rule:
                    self.child(coll, p, rule, v, node, owner, k)
                else:
                    self.walk(coll, v, p, node, owner)
            else:
                leaf = p + "[]" if isinstance(v, list) else p
                if M.is_special(coll, leaf):
                    continue
                m = self.pathmap.get((coll, leaf))
                if not m:
                    self.unmapped[f"{coll}:{leaf}"] = self.unmapped.get(f"{coll}:{leaf}", 0) + 1
                    continue
                for one in (v if isinstance(v, list) else [v]):
                    add(node, self.key(m[0]), self.value(*m, one))

    @staticmethod
    def key(term):
        return term[7:] if term.startswith("schema:") else term

    def child(self, coll, p, rule, item, node, owner, n):
        kind = rule[0]
        if all(v in EMPTY for v in item.values()):
            return
        if kind == "node":
            _, link, cls, concept = rule
            sub = {"@id": urn(concept, f"{owner}/{p}/{n}"), "@type": self.key(cls)}
            if cls == "pdr:StorageLocation":
                sub["pdr:storageRole"] = p.rsplit(".", 1)[-1]
            self.walk(coll, item, p, sub, owner)
            if len(sub) > (3 if cls == "pdr:StorageLocation" else 2):
                add(node, link, sub)
        elif kind == "role":
            _, prop, idkey = rule
            target = self.ref(item.get(idkey))
            if not target:
                name = item.get("archiveName")
                if not name:
                    return
                target = {"@type": "Organization", "name": name}
                if is_url(item.get("archiveURL")):
                    target["url"] = item["archiveURL"]
            role = {"@type": "Role", self.key(prop): target}
            self.walk(coll, {k: v for k, v in item.items() if k != idkey}, p, role, owner)
            add(node, self.key(prop), role)
        elif kind == "dep":
            _, idkey, shortcut, reverse = rule
            target = self.ref(item.get(idkey))
            if not target:
                return
            if shortcut:
                add(node, self.key(shortcut), target if shortcut.startswith("schema:") else target["@id"])
            me = node["@id"]
            dependent, provider = (target["@id"], me) if reverse else (me, target["@id"])
            dep = {"@id": urn("dependency", f"{owner}/{p}/{item.get(idkey)}"), "@type": "pdr:Dependency"}
            self.walk(coll, {k: v for k, v in item.items() if k != idkey}, p, dep, owner)
            # Write the two ends so the direction rule in the definition of pdr:dependencySource holds.
            src, dst = (provider, dependent) if PROVIDES.match(str(dep.get("pdr:relationshipType", ""))) else (dependent, provider)
            dep["pdr:dependencySource"], dep["pdr:dependencyTarget"] = src, dst
            self.embedded.append(((dependent, provider), dep))

    # ---- record types
    def record(self, coll, rec):
        node = {"@id": self.ids[rec["id"]], "@type": self.key(M.CLASS_OF[coll])}
        add(node, "identifier", self.pid("Record id", rec["id"]))
        self.walk(coll, rec, "", node, rec["id"])
        getattr(self, "extra_" + coll, lambda r, n: None)(rec, node)
        self.graph.append(node)

    def extra_datasets(self, rec, node):
        g = lambda path, d=None: self.get(rec, path, d)
        doi = g("persistentIdentifiers.doi") or g("citationAndProvenance.datasetDOI")
        if is_url(doi):
            ident = self.doi_identifier(doi)
            add(ident, "pdr:pidProvider", g("persistentIdentifiers.pidProvider"))
            add(node, "identifier", ident)
            add(node, "sameAs", doi) if node["@id"] != doi else None
        for scheme, val in (g("persistentIdentifiers.otherPIDs", {}) or {}).items():
            add(node, "identifier", self.pid(scheme, val) if val not in EMPTY else None)
        for agency, val in (g("federalContext.agencyAccessionNumber", {}) or {}).items():
            add(node, "identifier", self.pid(f"{agency.upper()} accession number", val) if val not in EMPTY else None)
        for agency in g("federalContext.contributingAgencies", []) or []:
            add(node, "contributor", {"@type": "Organization", "name": agency})
        # licence: Science-on-Schema.org asks for a URL where there is one
        lic, lic_url = g("accessAndLicensing.license"), g("accessAndLicensing.licenseURL")
        add(node, "license", lic_url if is_url(lic_url) else lic)
        # distribution: one DataDownload per access endpoint, carrying format and size
        fmt = [x for x in [g("technicalCharacteristics.dataFormat.primary")] + (g("technicalCharacteristics.dataFormat.versions", []) or []) if x not in EMPTY]
        add(node, "encodingFormat", fmt if len(fmt) != 1 else fmt[0])
        size, units = g("technicalCharacteristics.dataVolume.size"), g("technicalCharacteristics.dataVolume.units")
        size_text = f"{size} {units}".strip() if size not in EMPTY else None
        endpoints = g("accessAndLicensing.accessMethods.endpoints", []) or [None]
        for ep in endpoints:
            dist = {"@type": "DataDownload"}
            add(dist, "contentUrl", ep if is_url(ep) else None)
            add(dist, "encodingFormat", fmt if len(fmt) != 1 else fmt[0])
            add(dist, "contentSize", size_text)
            if len(dist) > 1:
                add(node, "distribution", dist)
        # time and space
        start, end = g("temporalCoverage.startDate"), g("temporalCoverage.endDate")
        if isinstance(start, str) and DATE.match(start):
            add(node, "temporalCoverage", f"{start}/{end if isinstance(end, str) and DATE.match(end) else '..'}")
        box = [num(g("spatialCoverage." + k)) for k in ("latitude.min", "longitude.min", "latitude.max", "longitude.max")]
        place = {"@type": "Place"}
        add(place, "name", g("spatialCoverage.description"))
        if all(b is not None for b in box):
            place["geo"] = {"@type": "GeoShape", "box": " ".join(str(b) for b in box)}
        lo, hi = num(g("spatialCoverage.altitude.min")), num(g("spatialCoverage.altitude.max"))
        if lo is not None or hi is not None:
            add(place.setdefault("geo", {"@type": "GeoShape"}), "elevation", " ".join(str(x) for x in (lo, hi) if x is not None))
        if len(place) > 1:
            node["spatialCoverage"] = place
        # instruments: a link to the Instrument record, else its name
        for ins in g("instrumentsAndPlatforms.instruments", []) or []:
            add(node, "measurementTechnique", self.ref(ins.get("instrumentId")) or ins.get("instrumentName"))
        # plans and the metadata record, as documents
        for prop, url, mod in (("pdr:dataManagementPlan", "dataGovernance.dataManagementPlan.url", "dataGovernance.dataManagementPlan.lastUpdated"),
                               ("pdr:contingencyPlan", "riskAssessment.contingencyPlan.url", "riskAssessment.contingencyPlan.lastUpdated"),
                               ("pdr:metadataRecord", "metadata.metadataURL", "metadata.metadataLastUpdated")):
            u, m = g(url), g(mod)
            if u in EMPTY and m in EMPTY:
                continue
            doc = {"@type": "DigitalDocument"}
            add(doc, "url" if is_url(u) else "description", u)
            add(doc, "dateModified", m)
            add(node, prop, doc)
        for pub in g("citationAndProvenance.keyPublications", []) or []:
            art = {"@type": "ScholarlyArticle"}
            if is_url(pub.get("doi")):
                art["@id"] = pub["doi"]
            add(art, "name", pub.get("title"))
            add(art, "pdr:publicationType", pub.get("type"))
            if len(art) > 1:
                add(node, "citation", art)
        dl = num(g("userCommunity.downloadStatistics.averageMonthlyDownloads"))
        if dl is not None:
            add(node, "interactionStatistic", {"@type": "InteractionCounter", "interactionType": {"@type": "DownloadAction"},
                                               "userInteractionCount": dl, "description": "Average downloads per month"})
        add(node, "contactPoint", {"@type": "ContactPoint", "contactType": "user support", "email": g("userCommunity.userSupport.email")}
            if g("userCommunity.userSupport.email") not in EMPTY else None)
        self.review(rec, node)

    def review(self, rec, node):
        ra = rec.get("riskAssessment", {})
        comp, parts = ra.get("rStarCompositeScore", {}) or {}, ra.get("rStarComponents", {}) or {}
        if comp.get("score") in EMPTY and not parts:
            return
        rid = rec["id"]
        review = {"@id": urn("review", rid), "@type": "Review", "name": "R* vulnerability assessment",
                  "itemReviewed": {"@id": node["@id"]}, "reviewAspect": "Vulnerability (R* Composite Priority Index)",
                  "pdr:usesFramework": self.framework_id}
        add(review, "dateCreated", comp.get("assessmentDate"))
        add(review, "author", self.ref(comp.get("assessedBy")))
        add(review, "pdr:confidenceLevel", comp.get("confidenceLevel"))
        add(review, "pdr:overallRiskLevel", ra.get("overallRiskLevel"))
        if num(comp.get("score")) is not None:
            review["reviewRating"] = {"@id": urn("rating", rid + "/R*"), "@type": "Rating", "name": "R* composite score",
                                      "ratingValue": num(comp["score"]), "bestRating": 0, "worstRating": 100,
                                      "ratingExplanation": "0 to 100; a higher score means a more vulnerable dataset."}
        for key, short in VARS.items():
            c = parts.get(key) or {}
            if not c:
                continue
            higher_is_better = short == "RRS"
            r = {"@id": urn("rating", f"{rid}/{short}"), "@type": "Rating", "name": f"{short} component score", "reviewAspect": short,
                 "pdr:ratedVariable": urn("framework-variable", short),
                 "bestRating": 100 if higher_is_better else 0, "worstRating": 0 if higher_is_better else 100}
            add(r, "ratingValue", num(c.get("score")))
            add(r, "ratingExplanation", c.get("justification"))
            add(r, "pdr:variableWeight", num(c.get("weight")))
            add(r, "pdr:weightedContribution", num(c.get("weightedContribution")))
            add(r, "pdr:invertedScore", num(c.get("invertedForFormula")))
            add(r, "pdr:scoringMethod", c.get("scoringMethod"))
            t1, t2 = c.get("tier1_formalRCS") or {}, c.get("tier2_rapidAssessment") or {}
            add(r, "pdr:formalScorecardUsed", self.value("", "D", "b", t1.get("used")))
            add(r, "pdr:rapidAssessmentUsed", self.value("", "D", "b", t2.get("used")))
            add(r, "pdr:rapidAssessmentTotal", num(t2.get("rapidAssessmentTotal")))
            for src, prop, rng in (("rcsScore", "pdr:rcsScore", "n"), ("rcsAssessmentDate", "pdr:rcsAssessmentDate", "d"),
                                   ("rcsAssessedBy", "pdr:rcsAssessedBy", "s"), ("rcsDocumentURL", "pdr:rcsDocument", "s"),
                                   ("rcsCrisisScenarioTested", "pdr:rcsCrisisScenarioTested", "s"), ("rcsScopeNotes", "pdr:rcsScopeNotes", "s")):
                add(r, prop, self.value("", "D", rng, t1.get(src)))
            for fname, f in ((c.get("factors") or t2.get("factors") or {}).items()):
                if f.get("present") in EMPTY:
                    continue
                fr = {"@id": urn("rating", f"{rid}/{short}/{fname}"), "@type": "Rating", "name": fname, "reviewAspect": f"{short}: {fname}",
                      "bestRating": 0 if not higher_is_better else num(f.get("points")),
                      "worstRating": num(f.get("points")) if not higher_is_better else 0}
                add(fr, "description", f.get("condition"))
                add(fr, "ratingValue", num(f.get("earnedPoints")))
                add(fr, "pdr:factorPresent", self.value("", "D", "b", f.get("present")))
                add(fr, "ratingExplanation", f.get("notes"))
                add(r, "pdr:factorRating", fr)
            add(review, "pdr:componentRating", r)
        node["review"] = {"@id": review["@id"]}
        self.graph.append(review)

    def extra_organizations(self, rec, node):
        g = lambda path, d=None: self.get(rec, path, d)
        pid = rec.get("persistentIdentifiers", {}) or {}
        if is_url(pid.get("ror")):
            add(node, "identifier", self.pid("ROR", "ror:" + pid["ror"].rstrip("/").rsplit("/", 1)[-1], "https://registry.identifiers.org/registry/ror", pid["ror"]))
        add(node, "identifier", self.pid("GRID", pid["grid"], "https://registry.identifiers.org/registry/grid") if pid.get("grid") not in EMPTY else None)
        if pid.get("wikidata") not in EMPTY:
            w = pid["wikidata"]
            add(node, "sameAs", w if is_url(w) else "http://www.wikidata.org/entity/" + w)
        for other in pid.get("otherIds", []) or []:
            add(node, "identifier", other)
        parent = g("federalContext.parentAgency")
        if parent not in EMPTY:
            add(node, "parentOrganization", self.ref(parent) or {"@type": "Organization", "name": parent})
        a = rec.get("address", {}) or {}
        addr = {"@type": "PostalAddress"}
        for src, prop in (("street", "streetAddress"), ("city", "addressLocality"), ("stateProvince", "addressRegion"),
                          ("postalCode", "postalCode"), ("country", "addressCountry")):
            add(addr, prop, a.get(src))
        if len(addr) > 1:
            node["address"] = addr
        lat, lon = num((a.get("geolocation") or {}).get("latitude")), num((a.get("geolocation") or {}).get("longitude"))
        if lat is not None and lon is not None:
            node["geo"] = {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon}
        staff = num(g("organizationalCapacity.staffCount"))
        if staff is not None:
            node["numberOfEmployees"] = {"@type": "QuantitativeValue", "value": staff}

    def extra_fundingSources(self, rec, node):
        pid = rec.get("persistentIdentifiers", {}) or {}
        if is_url(pid.get("ror")):
            add(node, "identifier", self.pid("ROR", "ror:" + pid["ror"].rstrip("/").rsplit("/", 1)[-1], "https://registry.identifiers.org/registry/ror", pid["ror"]))
        if is_url(pid.get("doi")):
            add(node, "identifier", self.doi_identifier(pid["doi"]))
        for other in pid.get("otherIds", []) or []:
            add(node, "identifier", other)

    def extra_documentation(self, rec, node):
        doi = (rec.get("access") or {}).get("doi")
        if is_url(doi):
            add(node, "identifier", self.doi_identifier(doi))

    @staticmethod
    def get(rec, path, default=None):
        cur = rec
        for part in path.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur

    # ---- the file itself and the R* framework
    def about(self):
        md = self.kg.get("metadata", {}) or {}
        fw = md.get("vulnerabilityFramework", {}) or {}
        self.framework_id = urn("framework", fw.get("name", "R*"))
        me = {"@id": BASE_URL + "data/kg.jsonld", "@type": "Dataset"}
        add(me, "name", md.get("templateName"))
        desc = " ".join(x for x in (md.get("syntheticNotice"), md.get("purpose")) if x)
        add(me, "description", desc)
        add(me, "pdr:purpose", md.get("purpose"))
        add(me, "pdr:scope", md.get("scope"))
        add(me, "version", md.get("version"))
        add(me, "schemaVersion", md.get("schemaVersion"))
        add(me, "dateModified", md.get("lastUpdated"))
        add(me, "maintainer", {"@type": "Organization", "name": md["maintainedBy"]} if md.get("maintainedBy") else None)
        add(me, "license", md.get("license"))
        if "synthetic" in md:
            me["pdr:isSyntheticData"] = bool(md["synthetic"])
        me["url"] = BASE_URL
        me["subjectOf"] = {"@id": BASE_URL + "ontology/precip-dataset-risk.ttl"}
        self.graph.append(me)
        if not fw:
            return
        f = {"@id": self.framework_id, "@type": "pdr:VulnerabilityFramework"}
        add(f, "name", fw.get("name")); add(f, "version", fw.get("version")); add(f, "description", fw.get("description"))
        for a in fw.get("authors", []) or []:
            add(f, "author", {"@type": "Person", "name": a} if isinstance(a, str) else a)
        add(f, "pdr:formula", fw.get("formula")); add(f, "pdr:scoreRange", fw.get("scoreRange"))
        notes = fw.get("methodologicalNotes", {}) or {}
        for src, prop in (("assessmentType", "pdr:assessmentType"), ("empiricalBasis", "pdr:empiricalBasis"),
                          ("precision", "pdr:scorePrecision"), ("updateFrequency", "pdr:frameworkUpdateFrequency")):
            add(f, prop, notes.get(src))
        for short, v in (fw.get("variables", {}) or {}).items():
            var = {"@id": urn("framework-variable", short), "@type": "pdr:FrameworkVariable", "termCode": short}
            add(var, "name", v.get("name")); add(var, "pdr:variableWeight", num(v.get("weight")))
            add(var, "pdr:variableRange", v.get("range")); add(var, "pdr:rationale", v.get("rationale")); add(var, "pdr:variableNote", v.get("note"))
            src = v.get("scoringSources", {}) or {}
            t1, t2 = src.get("tier1_preferred", {}) or {}, src.get("tier2_fallback", {}) or {}
            for k, prop in (("instrument", "pdr:preferredScoringInstrument"), ("reference", "pdr:preferredScoringReference"),
                            ("basedOn", "pdr:preferredScoringBasis"), ("contact", "pdr:preferredScoringContact")):
                add(var, prop, t1.get(k))
            add(var, "pdr:fallbackScoringInstrument", t2.get("instrument")); add(var, "pdr:fallbackScoringCondition", t2.get("useWhen"))
            add(f, "pdr:frameworkVariable", var["@id"])
            self.graph.append(var)
        self.graph.append(f)

    def merge_dependencies(self):
        """One Dependency node per pair of records. A row of the dependencies tab is kept as it is;
        a nested entry that describes the same pair only fills in what the row leaves empty."""
        index = {}
        for n in self.graph:
            if n.get("@type") == "pdr:Dependency":
                s, t = n.get("pdr:dependencySource"), n.get("pdr:dependencyTarget")
                provides = PROVIDES.match(str(n.get("pdr:relationshipType", "")))
                index.setdefault((t, s) if provides else (s, t), n)
        for key, dep in self.embedded:
            kept = index.get(key)
            if kept is None:
                index[key] = dep
                self.graph.append(dep)
                self.merge_report["added"] += 1
                continue
            self.merge_report["merged"] += 1
            for k, v in dep.items():
                if k in ("@id", "@type", "pdr:dependencySource", "pdr:dependencyTarget"):
                    continue
                if k not in kept:
                    kept[k] = v
                elif kept[k] != v:
                    self.merge_report["conflicts"] += 1

    def run(self):
        self.about()
        for coll in M.CONCEPT:
            for rec in self.kg.get(coll, []):
                self.record(coll, rec)
        self.merge_dependencies()
        return {"@context": B.data_context(self.terms), "@graph": self.graph}


def convert(src, out):
    conv = Converter(json.load(open(src, encoding="utf-8")))
    doc = conv.run()
    json.dump(doc, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"json-ld: {len(doc['@graph'])} top-level nodes -> {out}")
    r = conv.merge_report
    print(f"dependencies: {r['merged']} nested entries merged into an existing record, {r['added']} kept as new records, "
          f"{r['conflicts']} values left out because the existing record already had a different one")
    if conv.unmapped:
        print("fields with data but no mapping (left out):")
        for k, n in sorted(conv.unmapped.items()):
            print(f"  {k} ({n})")
    return doc


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="src", default=os.path.join(ROOT, "data", "kg.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "kg.jsonld"))
    a = ap.parse_args()
    convert(a.src, a.out)
