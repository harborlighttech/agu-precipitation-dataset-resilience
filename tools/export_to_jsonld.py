#!/usr/bin/env python3
"""Convert the workshop's dataset export and scores to JSON-LD.

    PDR_ID_KEY=... python3 tools/export_to_jsonld.py --export <dataset-export folder> --scores <all-scores folder>

Writes data/precip.jsonld (the graph the page reads) and data/precip-evidence.jsonld (evidence items, gap
items, research runs and the long data-flow text, linked to the graph by @id).

Identifiers are stable from one export to the next:
  * datasets, organizations and other things: a DOI where the export gives one, otherwise
    urn:org:agu:precip-dataset-risk:{concept}:{uuid5 of the export's own entity id};
  * people and scorers: a keyed UUID (HMAC-SHA256 of the export's person id or the scorer ID with a secret key),
    so the same person keeps the same id but the id cannot be recomputed from a name. The key is read from the
    environment variable PDR_ID_KEY or --key-file and must never be committed.

People are pseudonymized: person nodes carry a role label, not a name. Scorers appear by keyed id and experience
only; names, emails and ORCIDs in the score files are not read into the output. Free text (notes, evidence,
titles, status) is kept as the export has it and can name people.
"""
import argparse, collections, glob, hashlib, hmac, json, os, re, sys, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "ontology"))
import mapping as M
import build_ontology as B
from json_to_jsonld import urn, add, is_url, num, URN, BASE_URL, PROVIDES

ROOT = os.path.abspath(os.path.join(HERE, ".."))
EMPTY = ("", None, [], {})
KIND = {"dataset": ("Dataset", "dataset"), "person": ("Person", "person"), "organization": ("Organization", "organization"),
        "team": ("Organization", "organization"), "algorithm": ("pdr:ProcessingStep", "processing-step"),
        "observing-system": ("pdr:ObservingSystem", "observing-system"), "network": ("pdr:ObservingNetwork", "observing-network"),
        "instrument": ("pdr:Instrument", "instrument"), "reference": ("pdr:ReferenceSource", "reference-source")}
# Relation types that are plain links, not dependencies, and the property that carries each.
PLAIN = {"related": "pdr:relatedTo", "companion-dataset": "pdr:companionOf", "predecessor": "pdr:predecessor",
         "previous-version": "prov:wasRevisionOf", "former-team-member": "pdr:formerTeamMember", "mirror": "pdr:mirroredAt",
         "contributor": "contributor"}
HIGH = {"direct-input", "processing-method", "quality-control", "observing-system", "instrument", "contributing-network",
        "producer", "maintained-by", "funder", "team-member", "derived-product"}
LEVELS = ["Low", "Medium", "High"]
HELD_BY = {"maintained-by", "access-service"}
SOURCE_LABEL = {"app_score_page": "R* Vulnerability Scoring page", "calculator": "R* Scoring Calculator", "uredi_calculator": "UReDI Calculator"}
SUGGESTION = "Web-research suggestion"
HIGHER_IS_BETTER = {"RRS"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def snake(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


class Build:
    def __init__(self, export_dir, scores_dir, key):
        self.dir, self.scores_dir, self.key = export_dir, scores_dir, key.encode()
        self.load = lambda rel: json.load(open(os.path.join(export_dir, rel), encoding="utf-8"))
        self.index, self.net, self.fw = self.load("index.json"), self.load("connections.json"), self.load("framework.json")
        self.files = {d["id"]: self.load(d["file"]) for d in self.index["datasets"]}
        self.nodes, self.extra, self.evidence = {}, [], []     # record id -> node; other top-level nodes; evidence-file nodes
        self.iri = {}                                           # network node id -> @id
        self.ds_iri = {}                                        # dataset file id -> @id
        self.report = collections.Counter()

    # ---- identifiers
    def keyed(self, concept, name):
        d = bytearray(hmac.new(self.key, f"{concept}/{name}".encode(), hashlib.sha256).digest()[:16])
        d[6] = (d[6] & 0x0F) | 0x80; d[8] = (d[8] & 0x3F) | 0x80            # UUID version 8 (custom), RFC 9562 variant
        return f"{URN}{concept}:{uuid.UUID(bytes=bytes(d))}"

    @staticmethod
    def record_id(node, rid):
        add(node, "identifier", {"@type": "PropertyValue", "propertyID": "Record id", "name": "Record id", "value": rid})

    @staticmethod
    def sources(src):
        out = []
        for s in src if isinstance(src, list) else [src] if src else []:
            if isinstance(s, str):
                out.append({"@type": "CreativeWork", "name": s})
            elif isinstance(s, dict):
                c = {"@type": "CreativeWork"}
                add(c, "name", s.get("label") or s.get("title") or s.get("text")); add(c, "url", s.get("url"))
                rp = s.get("research_part")
                if rp:
                    c["isPartOf"] = {"@id": urn("research-run", rp["folder"])}
                if len(c) > 1:
                    out.append(c)
        return out

    # ---- the network's entities
    def entities(self):
        funders = {e["from"] for e in self.net["edges"] if set(e["relation_types"]) & {"funder", "minor-funder"}}
        roles = collections.defaultdict(list)
        for e in self.net["edges"]:
            if e["layer"] == "hub":
                for c in e["claims"]:
                    roles[e["from"]].append(c["relation"])
        for n in self.net["nodes"]:
            typ, concept = KIND[n["kind"]]
            f = self.files.get(n.get("dataset_id") or "")
            if n["kind"] == "person":
                iri = self.keyed("person", n["id"]); rid = "person-" + iri.rsplit(":", 1)[1][:8]
            elif f is not None:
                rid = n["dataset_id"]; iri = self.dataset_iri(rid)
            else:
                rid = n["id"]; iri = urn(concept, n["id"])
            types = [typ]
            if f is not None and typ != "Dataset":
                types = ["Dataset", typ]                        # for example ASOS: a network that is also an exported dataset
            if n["id"] in funders and typ == "Organization":
                types.append("FundingAgency")
            node = {"@id": iri, "@type": types if len(types) > 1 else typ}
            self.record_id(node, rid)
            details = n.get("in_datasets") or []
            if n["kind"] == "person":
                code = iri.rsplit(":", 1)[1][:4].upper()
                role = next((r for r in ("Team member", "Former team member", "Contributor") if r in roles[n["id"]]), "Person")
                org = n.get("organization")
                node["name"] = f"{role}{' at ' + org if org else ''} (person {code})"
                node["pdr:shortName"] = f"Person {code}"
                for d in details:
                    add(node, "pdr:teamRole", d.get("title")); add(node, "pdr:personStatusNote", d.get("status"))
                    bg = d.get("branch_group")
                    if bg and bg != "none":
                        node.setdefault("_affil", set()).add(bg)
            else:
                add(node, "name", n.get("name")); add(node, "pdr:shortName", n.get("label"))
                for d in details:
                    if d.get("step") is not None and "pdr:processingOrder" not in node:
                        node["pdr:processingOrder"] = d["step"]; add(node, "pdr:processingStage", d.get("step_label"))
            add(node, "pdr:ownerStatement", n.get("organization"))
            self.nodes[rid] = node; self.iri[n["id"]] = iri
        for node in self.nodes.values():                        # a person's organization, where the network has a node for it
            for bg in sorted(node.pop("_affil", [])):
                if bg in self.iri:
                    add(node, "affiliation", {"@id": self.iri[bg]})

    def dataset_iri(self, did):
        if did not in self.ds_iri:
            doi = (self.files[did]["dataset"].get("doi") or "").strip()
            self.ds_iri[did] = "https://doi.org/" + doi if doi else urn("dataset", did)
        return self.ds_iri[did]

    # ---- links
    def links(self):
        focus = {did: f["dataset_connections"].get("focus") for did, f in self.files.items() if f["dataset_connections"].get("available")}
        in_flow = collections.defaultdict(set)
        for e in self.net["edges"]:
            if e["layer"] == "flow":
                for c in e["claims"]:
                    in_flow[c["dataset_id"]].update((e["from"], e["to"]))
        by_iri = {n["@id"]: n for n in self.nodes.values()}
        deps = {}
        for e in self.net["edges"]:
            used = []
            for c in e["claims"]:
                claim = {"@id": urn("link-claim", f"{c['dataset_id']}/{c['edge_id']}"), "@type": "pdr:LinkClaim",
                         "pdr:claimSource": self.iri[e["from"]], "pdr:claimTarget": self.iri[e["to"]], "pdr:relationshipType": c["relation"],
                         "pdr:linkLayer": e["layer"], "pdr:linkStrength": c.get("strength")}
                add(claim, "pdr:claimedFor", self.dataset_iri(c["dataset_id"]) if c["dataset_id"] in self.files else None)
                add(claim, "pdr:relationGroup", c.get("group")); add(claim, "pdr:graphBranch", c.get("branch"))
                add(claim, "description", c.get("note"))
                for s in self.sources(c.get("source")):
                    add(claim, "citation", s)
                self.extra.append(claim); self.report["link claims"] += 1
                rt = c["relation_type"]
                if rt in PLAIN:
                    if e["layer"] == "hub":
                        f = focus.get(c["dataset_id"])
                        a, b = self.iri[e["from"]], self.iri[e["to"]]
                        subj, obj = (b, a) if e["to"] == f or e["from"] != f else (a, b)
                        add(by_iri[subj], PLAIN[rt], {"@id": obj} if not PLAIN[rt].startswith("pdr:") else obj)
                        self.report["plain links"] += 1
                    continue
                if e["layer"] == "hub":
                    other = e["from"] if e["to"] == focus.get(c["dataset_id"]) else e["to"]
                    if other in in_flow[c["dataset_id"]]:
                        self.report["hub claims covered by the flow chain"] += 1
                        continue
                used.append((c, claim["@id"]))
            for c, claim_id in used:
                # An edge runs the way the data flow: from what is relied on to what relies on it. The exception is a
                # dataset handed on to whoever keeps or serves it: there the dataset relies on the far end.
                held = c["relation_type"] in HELD_BY and c.get("direction") == "out"
                prov, dep = (self.iri[e["to"]], self.iri[e["from"]]) if held else (self.iri[e["from"]], self.iri[e["to"]])
                level = (2 if c["relation_type"] in HIGH else 1) - (1 if c.get("strength") == "dashed" else 0)
                wording = re.sub(r"^Uses it: ", "", c["relation"])
                d = deps.get((prov, dep))
                if d is None:
                    src, dst = (prov, dep) if PROVIDES.match(wording) else (dep, prov)
                    d = deps[(prov, dep)] = {"@id": urn("dependency", f"{prov}>{dep}"), "@type": "pdr:Dependency",
                                              "pdr:dependencySource": src, "pdr:dependencyTarget": dst, "pdr:relationshipType": wording,
                                              "_level": level, "pdr:criticalityBasis": "Derived from the relation type and link strength; not assessed by a person"}
                elif level > d["_level"]:
                    d["_level"] = level
                    if bool(PROVIDES.match(wording)) == bool(PROVIDES.match(d["pdr:relationshipType"])):
                        d["pdr:relationshipType"] = wording
                add(d, "pdr:dependencyRole", wording if wording != d["pdr:relationshipType"] else None)
                add(d, "pdr:linkLayer", e["layer"]); add(d, "pdr:linkStrength", c.get("strength"))
                add(d, "pdr:relationGroup", c.get("group")); add(d, "pdr:hasLinkClaim", claim_id)
                if "description" not in d:
                    add(d, "description", c.get("note"))
        for d in deps.values():
            d["pdr:criticality"] = LEVELS[max(0, d.pop("_level"))]
            self.extra.append(d)
        self.report["dependencies"] = len(deps)

    # ---- the 35 dataset files
    def datasets(self):
        for did, f in self.files.items():
            iri = self.dataset_iri(did)
            node = self.nodes.get(did)
            if node is None:
                node = self.nodes[did] = {"@id": iri, "@type": "Dataset"}
                self.record_id(node, did)
            card, md, g = f["dataset"], f["metadata"], lambda o, *ks: self.dig(o, *ks)
            ident, temporal, spatial, fmt, status = (md.get(k) or {} for k in ("identification", "temporal", "spatial", "data_format", "status"))
            node["name"] = card["name"]
            add(node, "pdr:fullName", ident.get("full_name"))
            for a in ident.get("abbreviations") or []:
                add(node, "pdr:shortName", a)
            add(node, "description", ident.get("description")); add(node, "pdr:additionalNotes", card.get("notes"))
            add(node, "url", card.get("about_url"))
            if card.get("doi"):
                pv = {"@type": "PropertyValue", "propertyID": "https://registry.identifiers.org/registry/doi", "name": "DOI",
                      "value": "doi:" + card["doi"], "url": "https://doi.org/" + card["doi"]}
                add(node, "identifier", pv)
            elif card.get("identifier"):
                add(node, "identifier", {"@type": "PropertyValue", "name": "Identifier", "value": card["identifier"]})
            for o in ident.get("other_dois") or []:
                pv = {"@type": "PropertyValue", "propertyID": "https://registry.identifiers.org/registry/doi", "name": "DOI",
                      "value": "doi:" + o["doi"], "url": "https://doi.org/" + o["doi"]}
                add(pv, "pdr:pidProvider", o.get("issuer")); add(pv, "description", o.get("note"))
                add(node, "identifier", pv)
            for k, p in (("precipitation_basis", "pdr:precipitationBasis"), ("data_source", "pdr:dataSourceGroup"), ("coverage_group", "pdr:coverageGroup"),
                         ("update_status", "pdr:updateStatus"), ("period_of_record", "pdr:periodOfRecord"), ("curator", "pdr:curatorStatement"),
                         ("data_archive", "pdr:archiveStatement"), ("resolution", "pdr:spatialResolution"), ("temporal_frequency", "pdr:temporalResolution")):
                add(node, p, card.get(k))
            node["pdr:hasWebResearch"] = bool(card.get("has_research"))
            node["pdr:isClimateDataRecord"] = bool(card.get("formal_cdr")) and str(card["formal_cdr"]).upper().startswith("YES")
            add(node, "pdr:cdrStatus", card.get("formal_cdr"))
            for k, p in (("version", "version"), ("data_provider", "provider"), ("dataset_type", "pdr:datasetKind"), ("project", "pdr:project"),
                         ("product", "pdr:productName"), ("publisher", "publisher"), ("publication_date", "datePublished"),
                         ("processing_level", "pdr:processingLevel"), ("citation", "citation"), ("doi_note", "pdr:doiNote"),
                         ("doi_source", "pdr:doiSource"), ("citation_source", "pdr:citationSource")):
                add(node, p, ident.get(k))
            for v in (ident.get("short_names") or {}).values():
                add(node, "alternateName", v)
            # time
            start, end = temporal.get("start"), temporal.get("end")
            if start and re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", str(start)):
                node["temporalCoverage"] = f"{start}/{end if end and re.match(r'^[0-9]{4}', str(end)) else '..'}"
            for k in ("start_note", "end_note", "note"):
                add(node, "pdr:temporalCoverageNote", temporal.get(k))
            for k, p in (("earliest_observation", "pdr:earliestObservation"), ("record_length", "pdr:recordLength"), ("update_frequency", "pdr:updateFrequency"),
                         ("latency", "pdr:latency"), ("input_frequency", "pdr:inputTemporalResolution"), ("accumulation_period", "pdr:accumulationPeriod")):
                add(node, p, temporal.get(k))
            for o in temporal.get("other_frequencies") or []:
                add(node, "pdr:otherTemporalResolution", ", ".join(x for x in (o.get("frequency"), o.get("availability")) if x))
            chk = temporal.get("latest_data_check") or {}
            add(node, "pdr:latestDataCheck", " ".join([chk.get("note") or ""] + (chk.get("urls") or [])).strip())
            # space
            place = {"@type": "Place"}
            add(place, "name", spatial.get("coverage") or card.get("spatial_coverage"))
            ext = spatial.get("extent") or {}
            box = [num(ext.get(k)) for k in ("lat_min", "lon_min", "lat_max", "lon_max")]
            if all(b is not None for b in box):
                place["geo"] = {"@type": "GeoShape", "box": " ".join(str(b) for b in box)}
            if len(place) > 1:
                node["spatialCoverage"] = place
            grid = spatial.get("grid") or {}
            for k, p in (("land_ocean", "pdr:landOceanCoverage"), ("station_count", "pdr:stationCount"), ("countries", "pdr:countriesCovered"),
                         ("swath_width", "pdr:swathWidth"), ("note", "pdr:spatialCoverageNote"), ("vertical", "pdr:verticalResolution")):
                add(node, p, spatial.get(k))
            if spatial.get("resolution") and spatial["resolution"] != card.get("resolution"):
                add(node, "pdr:spatialResolution", spatial["resolution"])
            add(node, "pdr:gridType", grid.get("type")); add(node, "pdr:gridDimensions", grid.get("dimensions"))
            add(node, "pdr:gridSpacingDegrees", None if grid.get("spacing_deg") is None else str(grid["spacing_deg"]))
            for k in ("approx_km", "approx_km_at_equator", "native_approx_km", "spacing"):
                if grid.get(k) not in EMPTY:
                    add(node, "pdr:gridSpacingKm", f"{grid[k]}" + ("" if k == "spacing" else f" ({k.replace('_', ' ')})"))
            # format
            add(node, "encodingFormat", fmt.get("format")); add(node, "pdr:formatNote", fmt.get("note"))
            add(node, "pdr:conformsToConvention", fmt.get("conventions")); add(node, "license", fmt.get("license"))
            if fmt.get("variable") or fmt.get("units"):
                pv = {"@type": "PropertyValue"}; add(pv, "name", fmt.get("variable") or "Precipitation"); add(pv, "unitText", fmt.get("units"))
                node["variableMeasured"] = pv
            for o in fmt.get("formats") or []:
                mo = {"@type": "MediaObject"}; add(mo, "encodingFormat", o.get("format")); add(mo, "pdr:fileExtension", o.get("extension"))
                add(mo, "pdr:formatDescription", o.get("description")); add(node, "pdr:hasFileFormat", mo)
            if fmt.get("file_size"):                                     # typical size of one file, on the first format
                first = (node["pdr:hasFileFormat"] if isinstance(node.get("pdr:hasFileFormat"), dict) else (node.get("pdr:hasFileFormat") or [None])[0])
                if first is None:
                    first = {"@type": "MediaObject"}; add(first, "encodingFormat", fmt.get("format")); node["pdr:hasFileFormat"] = first
                first["contentSize"] = fmt["file_size"]
            # status and history
            add(node, "pdr:datasetStatus", status.get("state")); add(node, "pdr:datasetStatusLabel", status.get("label"))
            add(node, "pdr:purpose", status.get("purpose"))
            node["pdr:isActive"] = str(status.get("state") or "").lower().startswith("ongoing")
            for x in status.get("evidence") or []:
                add(node, "pdr:statusEvidence", x)
            for i, v in enumerate(md.get("versions") or []):
                dv = {"@id": urn("dataset-version", f"{did}/{v.get('version') or i}"), "@type": "pdr:DatasetVersion"}
                add(dv, "name", f"{card['name']}: {v.get('version')}" if v.get("version") else None); add(dv, "version", v.get("version"))
                add(dv, "pdr:versionStatus", v.get("status")); add(dv, "description", v.get("note")); add(dv, "pdr:spatialResolution", v.get("resolution"))
                if v.get("doi"):
                    add(dv, "identifier", {"@type": "PropertyValue", "propertyID": "https://registry.identifiers.org/registry/doi", "name": "DOI",
                                           "value": "doi:" + v["doi"], "url": "https://doi.org/" + v["doi"]})
                if v.get("start"):
                    dv["temporalCoverage"] = f"{v['start']}/{v.get('end') or '..'}"
                add(node, "pdr:hasVersion", dv)
            for rp in md.get("related_products") or []:
                r = {"@type": "pdr:RelatedProduct"}; add(r, "name", rp.get("name")); add(r, "pdr:productDifference", rp.get("difference"))
                add(node, "pdr:hasRelatedProduct", r)
            for ref in md.get("references") or []:
                c = {"@type": "CreativeWork"}; add(c, "name", ref.get("title")); add(c, "url", ref.get("url")); add(c, "additionalType", ref.get("type"))
                add(c, "identifier", "doi:" + ref["doi"] if ref.get("doi") else None); add(node, "citation", c)
            # provenance of the metadata
            pr = md.get("provenance") or {}
            add(node, "pdr:metadataSource", pr.get("file")); add(node, "pdr:metadataSourceSection", pr.get("section")); add(node, "pdr:metadataConvertedDate", pr.get("converted"))
            for fu in pr.get("followups") or []:
                m = {"@type": "pdr:MetadataFollowUp"}; add(m, "name", fu.get("file")); add(m, "dateCreated", fu.get("date")); add(m, "description", fu.get("from"))
                add(node, "pdr:hasMetadataFollowUp", m)
            for x in md.get("review_notes") or []:
                add(node, "pdr:reviewNote", x)
            self.people(did, f, node); self.access(f, node); self.archives(did, f, node); self.instruments(did, f, node)
            flow = f.get("data_flow") or {}
            if flow.get("available"):
                add(node, "pdr:dataFlowSummary", flow.get("summary")); add(node, "pdr:dataFlowCheckedDate", flow.get("checked_on"))
            self.report["datasets"] += 1

    @staticmethod
    def dig(o, *keys):
        for k in keys:
            o = (o or {}).get(k)
        return o

    def person(self, name, org, role_word):
        """A pseudonymized person node for someone named only in a dataset's metadata."""
        key = slug(name)
        if key in self.iri:
            return self.iri[key]
        iri = self.keyed("person", key); rid = "person-" + iri.rsplit(":", 1)[1][:8]
        if rid not in self.nodes:
            code = iri.rsplit(":", 1)[1][:4].upper()
            n = self.nodes[rid] = {"@id": iri, "@type": "Person", "name": f"{role_word}{' at ' + org if org else ''} (person {code})", "pdr:shortName": f"Person {code}"}
            self.record_id(n, rid); add(n, "pdr:ownerStatement", org)
            self.report["people named only in metadata"] += 1
        return iri

    def people(self, did, f, node):
        p = f.get("people") or {}
        add(node, "pdr:peopleNote", p.get("note"))
        cur = p.get("curator") or {}
        if cur.get("name"):
            add(node, "pdr:curatorStatement", "; ".join(x for x in (cur.get("name"), cur.get("organization"), cur.get("role")) if x))
        have = {(d["pdr:dependencySource"], d["pdr:dependencyTarget"]) for d in self.extra if d.get("@type") == "pdr:Dependency"}
        for lead in p.get("leads") or []:
            if not lead.get("name"):
                continue
            iri = self.person(lead["name"], lead.get("organization"), "Lead")
            add(self.by_iri(iri), "pdr:teamRole", lead.get("role"))
            if (node["@id"], iri) not in have:
                self.extra.append({"@id": urn("dependency", f"lead/{did}/{iri}"), "@type": "pdr:Dependency", "pdr:dependencySource": node["@id"],
                                   "pdr:dependencyTarget": iri, "pdr:relationshipType": "Lead", "pdr:criticality": "High",
                                   "pdr:criticalityBasis": "Derived from the relation type and link strength; not assessed by a person",
                                   "description": lead.get("role")})
                self.report["dependencies on leads named in metadata"] += 1
        for name in p.get("contributors") or []:
            if isinstance(name, str) and name.strip():
                add(node, "contributor", {"@id": self.person(name, None, "Contributor")})

    def by_iri(self, iri):
        return next(n for n in self.nodes.values() if n["@id"] == iri)

    def access(self, f, node):
        a = f.get("access") or {}
        add(node, "pdr:accessNote", a.get("note"))
        for ep in a.get("endpoints") or []:
            d = {"@type": "DataDownload"}
            add(d, "name", ep.get("name")); add(d, "contentUrl", ep.get("url")); add(d, "pdr:accessRole", ep.get("role"))
            add(d, "pdr:endpointType", ep.get("type")); add(d, "pdr:endpointPurpose", ep.get("purpose"))
            det = ep.get("details")
            if isinstance(det, str):
                add(d, "pdr:endpointDetails", det)
            elif isinstance(det, dict):
                for k, p in (("bucket", "pdr:cloudBucket"), ("region", "pdr:cloudRegion"), ("container", "pdr:cloudContainer"),
                             ("storage_account", "pdr:cloudStorageAccount"), ("dataset", "pdr:cloudDataset"), ("formats", "pdr:endpointFormats"),
                             ("status", "pdr:endpointStatus"), ("update_frequency", "pdr:endpointUpdateFrequency"), ("access", "pdr:endpointAccess")):
                    add(d, p, det.get(k))
                rest = {k: v for k, v in det.items() if k not in ("bucket", "region", "container", "storage_account", "dataset", "formats", "status", "update_frequency", "access")}
                add(d, "pdr:endpointDetails", "; ".join(f"{k}: {v}" for k, v in rest.items()) if rest else None)
            add(node, "distribution", d)

    def archive_node(self, aid):
        """The Organization node for an archive file, made from the file if the network has no node for it."""
        for n in self.net["nodes"]:
            if n.get("archive_id") == aid and n["kind"] in ("organization", "team"):
                return self.by_iri(self.iri[n["id"]])
        rid = aid if aid not in self.nodes else aid + "-archive"
        if rid not in self.nodes:
            n = self.nodes[rid] = {"@id": urn("organization", "archive/" + aid), "@type": "Organization"}
            self.record_id(n, rid)
        return self.nodes[rid]

    def shared(self):
        """Archive and instrument-group files: research shared by the datasets that use them."""
        for a in self.index["archives"]:
            f = self.load(a["file"]); n = self.archive_node(f["id"])
            n.setdefault("name", f.get("full_name") or f["name"]); add(n, "pdr:shortName", f["name"]); add(n, "alternateName", f.get("full_name"))
            for x in f.get("data_archive_names") or []:
                add(n, "alternateName", x)
            for u in f.get("urls") or []:
                add(n, "url", u.get("url"))
            n["pdr:isDataArchive"] = True; n["pdr:hasArchivePage"] = bool(f.get("on_site"))
            self.runs(f.get("runs"), n["@id"])
        for g in self.index["instruments"]:
            f = self.load(g["file"]); rid = f["id"]
            n = self.nodes[rid] = {"@id": urn("instrument", "group/" + rid), "@type": "pdr:Instrument", "name": f.get("full_name") or f["name"],
                                   "pdr:shortName": f["name"], "pdr:instrumentKind": "Instrument group", "pdr:hasArchivePage": bool(f.get("on_site"))}
            self.record_id(n, rid); self.runs(f.get("runs"), n["@id"])

    def archives(self, did, f, node):
        a = f.get("archives") or {}
        add(node, "pdr:producerStatement", a.get("producer"))
        if a.get("producer_is_repository") is not None:
            node["pdr:producerIsRepository"] = bool(a["producer_is_repository"])
        for x in a.get("data_archive_names") or []:
            if x.get("archive_id"):
                add(node, "pdr:listedArchive", self.archive_node(x["archive_id"])["@id"])
        for x in a.get("metadata_archives") or []:
            role = {"@type": "Role", "pdr:describedArchive": {"@type": "Organization", "name": x.get("name")}}
            add(role, "pdr:archiveRole", x.get("role")); add(role, "pdr:archiveDescription", x.get("description"))
            add(node, "pdr:describedArchive", role)
        for x in a.get("rstar_repositories") or []:
            role = {"@type": "Role", "pdr:rstarRepository": {"@type": "Organization", "name": x.get("name")}}
            add(role, "pdr:repositoryRole", x.get("role")); add(node, "pdr:rstarRepository", role)

    def instruments(self, did, f, node):
        ins = f.get("instruments") or {}
        add(node, "pdr:instrumentSummary", ins.get("summary")); add(node, "pdr:instrumentNote", ins.get("note")); add(node, "pdr:gaugeAdjustment", ins.get("gauge_adjustment"))
        for k, p in (("input_products", "pdr:inputProductStatement"), ("processing_chain", "pdr:processingChainStatement"), ("examples", "pdr:instrumentExample")):
            for x in ins.get(k) or []:
                add(node, p, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))
        leg = ins.get("legacy_inputs") or {}
        for x in leg.get("items") or []:
            add(node, "pdr:legacyInput", f"{x} ({leg['version']})" if leg.get("version") else x)
        for c in ins.get("categories") or []:
            rid = f"{did}-instrument-{slug(c.get('name') or '')[:40]}"
            n = self.nodes[rid] = {"@id": urn("instrument", rid), "@type": "pdr:Instrument", "name": c.get("name"), "pdr:instrumentKind": "Instrument category"}
            self.record_id(n, rid); add(n, "pdr:instrumentType", c.get("type")); add(n, "pdr:instrumentRole", c.get("role"))
            add(node, "measurementTechnique", {"@id": n["@id"]})
        for pl in ins.get("platforms") or []:
            if isinstance(pl, str):
                pl = {"platform": pl}
            pname, iname = pl.get("platform"), pl.get("instrument")
            pnode = None
            if pname:
                rid = "platform-" + slug(pname)
                pnode = self.nodes.setdefault(rid, {"@id": urn("platform", slug(pname)), "@type": "pdr:Platform", "name": pname})
                if "identifier" not in pnode:
                    self.record_id(pnode, rid)
            if iname:
                rid = "sensor-" + slug((pname or "") + "-" + iname)
                inode = self.nodes.setdefault(rid, {"@id": urn("instrument", rid), "@type": "pdr:Instrument", "name": iname, "pdr:instrumentKind": "Sensor"})
                if "identifier" not in inode:
                    self.record_id(inode, rid)
                add(inode, "pdr:instrumentType", pl.get("type"))
                if pnode:
                    add(inode, "pdr:mountedOnPlatform", pnode["@id"]); add(pnode, "pdr:carriesInstrument", inode["@id"])
                add(node, "measurementTechnique", {"@id": inode["@id"]})
            elif pnode:
                add(node, "measurementTechnique", {"@id": pnode["@id"]})
        for g in ins.get("groups") or []:
            if g.get("group_id") in self.nodes:
                add(node, "measurementTechnique", {"@id": self.nodes[g["group_id"]]["@id"]})

    # ---- frameworks
    def frameworks(self):
        r = self.fw["rstar"]
        self.rstar = urn("framework", "rstar/" + r["version"]); self.cond, self.var, self.points, self.by_key = {}, {}, {}, {}
        f = {"@id": self.rstar, "@type": "pdr:VulnerabilityFramework", "name": r["name"], "alternateName": "R*", "version": r["version"],
             "pdr:formula": r["formula"], "pdr:frameworkDefinitionVersion": r.get("framework_version"),
             "pdr:scoreRange": "0 to 100; a higher score means a more vulnerable dataset",
             "pdr:triageThresholds": "; ".join(f"{k.replace('_', ' ')}: {v}" for k, v in (r.get("triage_thresholds") or {}).items())}
        for a in r.get("authors") or []:
            add(f, "author", {"@type": "Person", "name": a})
        add(f, "citation", r.get("rcs_reference"))
        for c in r["categories"]:
            v = {"@id": urn("framework-variable", "rstar/" + c["prefix"]), "@type": "pdr:FrameworkVariable", "termCode": c["prefix"], "name": c["title"],
                 "description": " ".join([c.get("definition") or ""] + (c.get("definition_more") or [])).strip(), "pdr:variableWeight": c["weight"],
                 "pdr:variableRange": "0 to 100; a higher score is " + ("better (more resilient)" if c["prefix"] in HIGHER_IS_BETTER else "worse (more vulnerable)")}
            self.var[c["prefix"]] = v["@id"]
            for s in c["subcategories"]:
                k = {"@id": urn("framework-condition", "rstar/" + s["id"]), "@type": "pdr:FrameworkCondition", "termCode": s["id"], "name": s["title"],
                     "alternateName": snake(s["title"]), "pdr:conditionPoints": s["points"]}
                add(k, "description", s.get("description")); add(k, "pdr:howToFindEvidence", s.get("how_to_find")); add(k, "pdr:whatCounts", s.get("what_counts"))
                self.cond[s["id"]] = k["@id"]; self.points[s["id"]] = s["points"]; self.by_key[snake(s["title"])] = s["id"]
                self.extra.append(k); add(v, "pdr:hasCondition", k["@id"])
            self.extra.append(v); add(f, "pdr:frameworkVariable", v["@id"])
        self.extra.append(f)
        u = self.fw["uredi"]
        self.uredi = urn("framework", "uredi/v3"); self.ucond = {}
        uf = {"@id": self.uredi, "@type": "pdr:VulnerabilityFramework", "name": "UReDI v3", "alternateName": "UReDI",
              "description": "Urgency, Recoverability Difficulty and Importance: 15 components scored from 1 to 5 against a rubric, combined into a priority score from 0 to 100.",
              "pdr:formula": "RDc = (ETC + SC + PC) / 3; RD = 2/3 Rs + 1/3 RDc; RD* = round(RD); I* = round(sum of the ten Importance levels / 10); priority = round(U x RD* x I* / 125 x 100)",
              "pdr:tierBands": "Critical Priority 65-100; High 40-64; Moderate 20-39; Low 0-19"}
        dims = {}
        for d in u["dimensions"]:
            dims[d["id"]] = {"@id": urn("framework-variable", "uredi/" + d["id"]), "@type": "pdr:FrameworkVariable", "termCode": d["id"], "name": d["name"]}
        for c in u["components"]:
            k = {"@id": urn("framework-condition", "uredi/" + c["key"]), "@type": "pdr:FrameworkCondition", "termCode": c["key"], "name": c["name"],
                 "description": " ".join(x for x in (c.get("question"), c.get("definition")) if x)}
            for i, lvl in enumerate(c.get("levels") or [], 1):
                add(k, "pdr:rubricLevel", f"{i}: {lvl}")
            self.ucond[c["key"]] = k["@id"]; self.extra.append(k); add(dims[c["dimension"]], "pdr:hasCondition", k["@id"])
        for d in dims.values():
            self.extra.append(d); add(uf, "pdr:frameworkVariable", d["@id"])
        self.extra.append(uf)

    @staticmethod
    def scale(rating, key, top=100):
        better = key in HIGHER_IS_BETTER
        rating["bestRating"], rating["worstRating"] = (top, 0) if better else (0, top)

    def value(self, rating, v):
        n = num(v)
        if n is None:
            rating["pdr:isNotAssessed"] = True
        else:
            rating["ratingValue"] = n

    # ---- assessments
    def suggestions(self):
        for did, f in self.files.items():
            ds = self.nodes[did]
            r = f.get("rstar") or {}
            if r.get("available"):
                rev = {"@id": urn("review", f"suggestion/rstar/{did}"), "@type": "Review", "name": "R* suggestion from web research",
                       "itemReviewed": {"@id": ds["@id"]}, "pdr:assessmentSource": SUGGESTION, "pdr:usesFramework": self.rstar,
                       "pdr:frameworkDefinitionVersion": f["export"].get("rstar_framework_version"), "dateCreated": f["export"]["built_at"][:10]}
                total = {"@type": "Rating", "name": "R* composite score", "bestRating": 0, "worstRating": 100}
                self.value(total, r.get("total")); rev["reviewRating"] = total
                if "pdr:isNotAssessed" in total:
                    rev["pdr:isNotAssessed"] = True
                for c in r["categories"]:
                    cr = {"@type": "Rating", "reviewAspect": c["prefix"], "pdr:ratedVariable": self.var[c["prefix"]], "pdr:variableWeight": c.get("weight")}
                    self.value(cr, c.get("total")); self.scale(cr, c["prefix"])
                    for s in c["subcategories"]:
                        fr = {"@type": "Rating", "reviewAspect": s["id"], "pdr:ratedVariable": self.cond[s["id"]]}
                        self.value(fr, s.get("score")); self.scale(fr, c["prefix"], self.points[s["id"]])
                        add(fr, "pdr:scoreBasis", s.get("basis")); add(fr, "pdr:evidenceStatus", s.get("status"))
                        st = collections.Counter(e.get("stance") for e in s.get("evidence") or [])
                        fr["pdr:evidenceForCount"], fr["pdr:evidenceAgainstCount"], fr["pdr:evidenceContextCount"] = st["for"], st["against"], st["context"]
                        add(cr, "pdr:factorRating", fr)
                        self.evidence_items(did, ds["@id"], s)
                    add(rev, "pdr:componentRating", cr)
                self.extra.append(rev); add(ds, "review", {"@id": rev["@id"]}); self.report["web-research R* reviews"] += 1
            u = f.get("uredi") or {}
            if u.get("components"):
                rev = {"@id": urn("review", f"suggestion/uredi/{did}"), "@type": "Review", "name": "UReDI suggestion from web research",
                       "itemReviewed": {"@id": ds["@id"]}, "pdr:assessmentSource": SUGGESTION, "pdr:usesFramework": self.uredi, "dateCreated": f["export"]["built_at"][:10]}
                n = 0
                for c in u["components"]:
                    cr = {"@type": "Rating", "reviewAspect": c["key"], "pdr:ratedVariable": self.ucond[c["key"]]}
                    if c.get("suggested") and c.get("score") is not None:
                        cr["ratingValue"] = c["score"]; cr["bestRating"], cr["worstRating"] = 1, 5; n += 1
                    else:
                        cr["pdr:isNotAssessed"] = True
                    add(cr, "pdr:suggestionEvidence", c.get("evidence")); add(cr, "ratingExplanation", c.get("reasoning"))
                    add(cr, "pdr:prefillSource", c.get("source")); add(cr, "pdr:pointsToWeigh", c.get("to_weigh"))
                    add(rev, "pdr:componentRating", cr)
                rev["pdr:componentsScored"] = f"{n}/{len(u['components'])}"; rev["pdr:isComplete"] = n == len(u["components"])
                self.extra.append(rev); add(ds, "review", {"@id": rev["@id"]}); self.report["web-research UReDI reviews"] += 1

    def scorer(self, sid):
        iri = self.keyed("scorer", sid)
        if not any(n.get("@id") == iri for n in self.extra):
            self.extra.append({"@id": iri, "@type": "Person", "name": f"Scorer {iri.rsplit(':', 1)[1][:4].upper()}",
                               "description": "A workshop scorer, identified only by a keyed pseudonymous id."})
            self.report["scorers"] += 1
        return iri

    def scores(self):
        path = glob.glob(os.path.join(self.scores_dir, "all-scorers_all-scored-datasets_*.json"))
        if not path:
            sys.exit("no all-scorers_all-scored-datasets_*.json in " + self.scores_dir)
        for rec in json.load(open(sorted(path)[-1], encoding="utf-8")):
            meta = rec["record"]; did, sid = meta["dataset_id"], meta["scorer_id"]
            if did not in self.nodes:
                self.report["score records for a dataset not in the export"] += 1; continue
            ds, who = self.nodes[did], self.scorer(sid)
            for form_key, saved in rec["forms"].items():
                sub, form, sup = saved["submission"], saved["form"], saved.get("supplement") or {}
                rev = {"@id": self.keyed("review", f"{sid}/{did}/{form_key}"), "@type": "Review", "itemReviewed": {"@id": ds["@id"]}, "author": {"@id": who},
                       "pdr:assessmentSource": SOURCE_LABEL.get(sub.get("source"), sub.get("source"))}
                for x in (sup.get("scorer") or {}).get("experience") or meta["scorer"].get("experience") or []:
                    add(rev, "pdr:scorerExperience", x.replace("_", " "))
                if form_key == "uredi_calculator":
                    self.uredi_form(rev, form, sup)
                else:
                    self.rstar_form(rev, sub, form, sup)
                self.extra.append(rev); add(ds, "review", {"@id": rev["@id"]}); self.report[f"scorer reviews: {form_key}"] += 1

    def rstar_form(self, rev, sub, form, sup):
        rev["name"] = "R* assessment by a workshop scorer"; rev["pdr:usesFramework"] = self.rstar
        add(rev, "dateCreated", form.get("assessmentTimestamp")); add(rev, "pdr:frameworkDefinitionVersion", sub.get("framework_version"))
        add(rev, "pdr:triageTier", form.get("triageTier"))
        total = {"@type": "Rating", "name": "R* composite score", "bestRating": 0, "worstRating": 100}
        self.value(total, form.get("rStarCompositeScore")); rev["reviewRating"] = total
        if "pdr:isNotAssessed" in total:
            rev["pdr:isNotAssessed"] = True
        prefill = sup.get("web_evidence_prefill") or {}
        zeroed = set(sup.get("na_set_to_zero") or [])
        for key, c in (form.get("components") or {}).items():
            cr = {"@type": "Rating", "reviewAspect": key, "pdr:ratedVariable": self.var.get(key), "pdr:variableWeight": c.get("weight")}
            self.value(cr, c.get("rawScore")); self.scale(cr, key)
            add(cr, "pdr:weightedContribution", num(c.get("weightedContribution"))); add(cr, "pdr:scoringMethod", c.get("scoringMethod"))
            add(cr, "ratingExplanation", c.get("justification")); add(cr, "pdr:rcsScore", num(c.get("rcsScore")))
            for fkey, fct in (c.get("factors") or {}).items():
                cid = self.by_key.get(fkey)
                if cid is None:
                    self.report["checklist answers with an unknown condition"] += 1; continue
                fr = {"@type": "Rating", "reviewAspect": cid, "pdr:ratedVariable": self.cond[cid]}
                self.value(fr, fct.get("points")); self.scale(fr, key, self.points[cid])
                if fct.get("present") is not None:
                    fr["pdr:factorPresent"] = bool(fct["present"])
                p = prefill.get(cid) or {}
                add(fr, "pdr:prefilledScore", num(p.get("prefilled_score"))); add(fr, "pdr:scoreSetBy", (p.get("score_from") or "").replace("_", " "))
                if cid in zeroed:
                    fr["pdr:naSetToZero"] = True
                add(cr, "pdr:factorRating", fr)
            add(rev, "pdr:componentRating", cr)

    def uredi_form(self, rev, form, sup):
        rev["name"] = "UReDI assessment by a workshop scorer"; rev["pdr:usesFramework"] = self.uredi
        op, res = form.get("operator") or {}, form.get("results") or {}
        add(rev, "dateCreated", form.get("exported_at")); add(rev, "pdr:toolBuild", form.get("tool_build"))
        add(rev, "pdr:experienceSelfRating", num(op.get("experience_self_rating"))); add(rev, "description", op.get("notes"))
        if res.get("priority_score") is not None:
            rev["reviewRating"] = {"@type": "Rating", "name": "UReDI priority score", "ratingValue": res["priority_score"], "ratingExplanation": res.get("priority_tier")}
            rev["pdr:priorityScore"] = res["priority_score"]
        else:
            rev["pdr:isNotAssessed"] = True
        add(rev, "pdr:priorityTier", res.get("priority_tier"))
        add(rev, "pdr:urediTriplet", ", ".join(str(x) for x in res["uredi_triplet"]) if res.get("uredi_triplet") else None)
        for k, p in (("U", "pdr:urgencyLevel"), ("RDc", "pdr:recoveryCostMean"), ("RD", "pdr:recoverabilityDifficulty"), ("RD_star", "pdr:recoverabilityDifficultyRounded"),
                     ("I_raw", "pdr:importanceSum"), ("I_star", "pdr:importanceRounded"), ("raw_product", "pdr:rawProduct")):
            add(rev, p, num(res.get(k)))
        if res.get("complete") is not None:
            rev["pdr:isComplete"] = bool(res["complete"])
        add(rev, "pdr:componentsScored", res.get("components_scored"))
        pre = sup.get("components") or {}
        for key, c in (form.get("components") or {}).items():
            cr = {"@type": "Rating", "reviewAspect": key, "pdr:ratedVariable": self.ucond.get(key)}
            if c.get("score") is not None:
                cr["ratingValue"] = c["score"]; cr["bestRating"], cr["worstRating"] = 1, 5
            else:
                cr["pdr:isNotAssessed"] = True
            add(cr, "pdr:rubricLevelChosen", c.get("rubric_level")); add(cr, "ratingExplanation", c.get("reasoning"))
            p = pre.get(key) or {}
            add(cr, "pdr:prefilledScore", num(p.get("prefilled_score"))); add(cr, "pdr:prefillSource", p.get("source"))
            if p.get("changed") is not None:
                cr["pdr:changedFromPrefill"] = bool(p["changed"])
            add(rev, "pdr:componentRating", cr)

    # ---- the evidence file
    def evidence_items(self, did, ds_iri, s):
        for i, e in enumerate(s.get("evidence") or [], 1):
            it = {"@id": urn("evidence", f"{did}/{s['id']}/{i}"), "@type": "pdr:EvidenceItem", "about": {"@id": ds_iri}, "pdr:concernsCondition": self.cond[s["id"]],
                  "pdr:itemNumber": i, "pdr:evidenceStance": e.get("stance"), "pdr:evidenceConfidence": e.get("confidence"),
                  "pdr:countsTowardScore": e.get("confidence") in ("high", "moderate"), "text": e.get("text")}
            add(it, "pdr:concernsRepository", e.get("repository"))
            add(it, "pdr:fromResearchRun", urn("research-run", e["source_run"]) if e.get("source_run") else None)
            for l in e.get("links") or []:
                c = {"@type": "WebPage"}; add(c, "name", l.get("text")); add(c, "url", l.get("url")); add(it, "citation", c)
            self.evidence.append(it); self.report["evidence items"] += 1
        for i, gp in enumerate(s.get("gaps") or [], 1):
            it = {"@id": urn("gap", f"{did}/{s['id']}/{i}"), "@type": "pdr:GapItem", "about": {"@id": ds_iri}, "pdr:concernsCondition": self.cond[s["id"]],
                  "pdr:gapStatus": gp.get("status"), "text": gp.get("text")}
            for l in gp.get("links") or []:
                c = {"@type": "WebPage"}; add(c, "name", l.get("text")); add(c, "url", l.get("url")); add(it, "citation", c)
            self.evidence.append(it); self.report["gap items"] += 1

    def runs(self, runs, subject):
        seen = getattr(self, "_runs", None)
        if seen is None:
            seen = self._runs = set()
        for r in runs or []:
            if r["folder"] in seen:
                continue
            seen.add(r["folder"])
            n = {"@id": urn("research-run", r["folder"]), "@type": "pdr:ResearchRun", "name": r["folder"], "pdr:researchSubject": subject}
            add(n, "query", r.get("question")); add(n, "startTime", r.get("date")); add(n, "pdr:researchPart", num(r.get("part")))
            add(n, "pdr:researchTopic", r.get("topic") or self.dig(r, "page", "title")); add(n, "pdr:claimCount", num(r.get("claim_count")))
            for q in r.get("subquestions") or []:
                add(n, "pdr:subQuestion", q.get("question") if isinstance(q, dict) else q)
            for q in r.get("searched_on") or []:
                add(n, "pdr:searchedOn", q)
            for s in r.get("sources") or []:
                c = {"@type": "CreativeWork"}; add(c, "name", s.get("title")); add(c, "url", s.get("url")); add(c, "publisher", s.get("author_org"))
                add(n, "citation", c); self.report["research-run sources"] += 1
            self.evidence.append(n); self.report["research runs"] += 1

    def evidence_extras(self):
        for did, f in self.files.items():
            ds = self.nodes[did]["@id"]
            res = f.get("research") or {}
            if res.get("available"):
                self.runs(res.get("runs"), ds); self.runs(res.get("cited_from_elsewhere"), ds)
            stub = {"@id": ds}
            gaps = f.get("gaps") or {}
            if gaps.get("available"):
                add(stub, "pdr:gapsNote", gaps.get("note_markdown"))
            flow = f.get("data_flow") or {}
            if flow.get("available"):
                for s in flow.get("sections") or []:
                    add(stub, "pdr:dataFlowSection", {"@type": "CreativeWork", "headline": s.get("heading"), "text": s.get("markdown")})
                for s in flow.get("sources") or []:
                    c = {"@type": "CreativeWork"}; add(c, "name", s.get("title")); add(c, "url", s.get("url")); add(c, "description", s.get("note"))
                    add(stub, "citation", c)
            if len(stub) > 1:
                self.evidence.append(stub)

    # ---- the two files
    def about(self, name, file, description, part_of=None):
        ex = self.index["export"]
        me = {"@id": BASE_URL + "data/" + file, "@type": "Dataset", "name": name, "description": description, "url": BASE_URL,
              "version": ex.get("format_version"), "schemaVersion": f"{ex.get('format')} {ex.get('format_version')}", "dateModified": ex.get("built_at", "")[:10],
              "pdr:isSyntheticData": False, "license": "https://creativecommons.org/publicdomain/zero/1.0/",
              "subjectOf": {"@id": BASE_URL + "ontology/precip-dataset-risk.ttl"}}
        if part_of:
            me["isPartOf"] = {"@id": BASE_URL + "data/" + part_of}
        else:
            me["hasPart"] = {"@id": BASE_URL + "data/precip-evidence.jsonld"}
            add(me, "pdr:frameworkDefinitionVersion", ex.get("rstar_framework_version"))
        return me

    def run(self):
        self.entities(); self.shared(); self.links(); self.frameworks(); self.datasets(); self.suggestions(); self.scores(); self.evidence_extras()
        ctx = B.data_context(M.load()[0])
        main = [self.about("Precipitation dataset risk knowledge graph", "precip.jsonld",
                           "Precipitation datasets assessed at the NYCE workshop, with the people, organizations, observing systems, processing steps and "
                           "funding they depend on, and every R* and UReDI assessment. People are pseudonymized; free text is kept as the sources have it.")]
        main += list(self.nodes.values()) + self.extra
        ev = [self.about("Precipitation dataset risk knowledge graph: evidence", "precip-evidence.jsonld",
                         "Web-research evidence items, gap items, research runs and the written data-flow explanations behind the precipitation "
                         "dataset risk knowledge graph. Each item points at a dataset and a framework condition in the main graph.", "precip.jsonld")]
        ev += self.evidence
        return {"@context": ctx, "@graph": main}, {"@context": ctx, "@graph": ev}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--export", required=True, help="the dataset-export folder (holds index.json)")
    ap.add_argument("--scores", required=True, help="the all-scores folder (holds all-scorers_all-scored-datasets_*.json)")
    ap.add_argument("--key-file", help="a file holding the secret key; otherwise the PDR_ID_KEY environment variable is used")
    ap.add_argument("--out", default=os.path.join(ROOT, "data", "precip.jsonld"))
    ap.add_argument("--evidence-out", default=os.path.join(ROOT, "data", "precip-evidence.jsonld"))
    a = ap.parse_args()
    key = open(a.key_file, encoding="utf-8").read().strip() if a.key_file else os.environ.get("PDR_ID_KEY", "")
    if len(key) < 16:
        sys.exit("a secret key of at least 16 characters is needed (PDR_ID_KEY or --key-file); person and scorer ids depend on it")
    b = Build(a.export, a.scores, key)
    main_doc, ev_doc = b.run()
    for doc, path in ((main_doc, a.out), (ev_doc, a.evidence_out)):
        json.dump(doc, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print(f"{os.path.relpath(path, ROOT)}: {len(doc['@graph'])} top-level nodes, {os.path.getsize(path) / 1e6:.1f} MB")
    for k, v in sorted(b.report.items()):
        print(f"  {v:>6}  {k}")


if __name__ == "__main__":
    main()
