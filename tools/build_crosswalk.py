#!/usr/bin/env python3
"""Write the crosswalk from every field of the JSON (data/kg.json) to where it is in the JSON-LD (data/kg.jsonld).

    python3 tools/build_crosswalk.py

Output: crosswalk/index.html (searchable table) and crosswalk/crosswalk.csv.
The rows come from the same tables the converter uses (tools/ontology/terms.txt, schema_map.txt and the
rules in mapping.py), plus the notes below for the fields the converter handles with its own code.
"""
import csv, datetime, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ontology"))
import mapping as M

ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "crosswalk")
TAB = {"datasets": "Datasets", "people": "People", "organizations": "Organizations", "systems": "Systems",
       "instruments": "Instruments", "platforms": "Platforms", "fundingSources": "Funding sources",
       "dependencies": "Dependencies", "documentation": "Documentation", "events": "Events", "metadata": "File metadata"}
VALUE = {"s": "Text", "b": "true / false (other text kept as text)", "d": "Date (other text kept as text)", "n": "Number",
         "i": "Whole number", "u": "Web address"}
OUT_MSG = "Left out"
ID_NOTE = ("The spreadsheet id is kept as an identifier named \"Record id\". The node's @id is a DOI or ROR where the record has one, "
           "otherwise urn:org:agu:precip-dataset-risk:{concept}:{uuid}, with the uuid derived from this id.")
DOC = "{0} → schema:DigitalDocument"
REVIEW = "schema:Review, reached from the dataset by schema:review"
COMP = "schema:Rating for the variable, reached from the Review by pdr:componentRating"
FACT = "schema:Rating for the checklist condition, reached from the variable's Rating by pdr:factorRating"

# Fields handled by the converter's own code: (collection, path or path prefix, property, where it lands, note)
NOTES = [
    ("*", "id", "schema:identifier → schema:PropertyValue", "The record", ID_NOTE),
    ("*", "type", "@type", "The record", "The type comes from the tab the record is on, not from this field."),
    ("datasets", "federalContext.contributingAgencies[]", "schema:contributor", "Dataset → schema:Organization (schema:name)", "Each agency name becomes a small Organization node."),
    ("datasets", "federalContext.agencyAccessionNumber.", "schema:identifier → schema:PropertyValue", "Dataset", "Named \"NOAA accession number\", \"NASA accession number\" and so on; the number is the value."),
    ("datasets", "persistentIdentifiers.doi", "@id, and schema:identifier → schema:PropertyValue", "Dataset", "The DOI address is the dataset's @id. The identifier follows Science-on-Schema.org: propertyID is the identifiers.org DOI registry, value is \"doi:10…\", url is the DOI address."),
    ("datasets", "persistentIdentifiers.otherPIDs.", "schema:identifier → schema:PropertyValue", "Dataset", "Named by its scheme (ark, handle, earthdata_uuid)."),
    ("datasets", "persistentIdentifiers.pidProvider", "pdr:pidProvider", "The DOI's schema:PropertyValue", "Written only when the dataset has a DOI."),
    ("datasets", "dataGovernance.dataManagementPlan.url", "schema:url", DOC.format("Dataset → pdr:dataManagementPlan"), "If the value is not a web address it is kept as schema:description."),
    ("datasets", "dataGovernance.dataManagementPlan.lastUpdated", "schema:dateModified", DOC.format("Dataset → pdr:dataManagementPlan"), ""),
    ("datasets", "accessAndLicensing.license", "schema:license", "Dataset", "Used only when licenseURL is empty; Science-on-Schema.org prefers the address."),
    ("datasets", "accessAndLicensing.licenseURL", "schema:license", "Dataset", ""),
    ("datasets", "accessAndLicensing.accessMethods.endpoints[]", "schema:contentUrl", "Dataset → schema:distribution → schema:DataDownload", "One DataDownload per endpoint."),
    ("datasets", "technicalCharacteristics.dataFormat.primary", "schema:encodingFormat", "Dataset, and each schema:DataDownload", ""),
    ("datasets", "technicalCharacteristics.dataFormat.versions[]", "schema:encodingFormat", "Dataset, and each schema:DataDownload", ""),
    ("datasets", "technicalCharacteristics.dataVolume.size", "schema:contentSize", "Dataset → schema:distribution → schema:DataDownload", "Size and units are joined, for example \"33 GB\"."),
    ("datasets", "technicalCharacteristics.dataVolume.units", "schema:contentSize", "Dataset → schema:distribution → schema:DataDownload", "Joined with size."),
    ("datasets", "temporalCoverage.startDate", "schema:temporalCoverage", "Dataset", "Start and end are joined as \"start/end\"; an open end (\"ongoing\") is written \"start/..\"."),
    ("datasets", "temporalCoverage.endDate", "schema:temporalCoverage", "Dataset", "Joined with startDate."),
    ("datasets", "spatialCoverage.type", OUT_MSG, "", "Always \"GeoShape\"; the shape's own @type says so."),
    ("datasets", "spatialCoverage.description", "schema:name", "Dataset → schema:spatialCoverage → schema:Place", ""),
    ("datasets", "spatialCoverage.latitude.", "schema:box", "Dataset → schema:spatialCoverage → schema:Place → schema:geo → schema:GeoShape", "The four limits are joined as \"south west north east\". Written only when all four are numbers."),
    ("datasets", "spatialCoverage.longitude.", "schema:box", "Dataset → schema:spatialCoverage → schema:Place → schema:geo → schema:GeoShape", "Joined with the latitude limits."),
    ("datasets", "spatialCoverage.altitude.min", "schema:elevation", "Dataset → schema:spatialCoverage → schema:Place → schema:geo → schema:GeoShape", "Written only when it is a number."),
    ("datasets", "spatialCoverage.altitude.max", "schema:elevation", "Dataset → schema:spatialCoverage → schema:Place → schema:geo → schema:GeoShape", "Written only when it is a number."),
    ("datasets", "instrumentsAndPlatforms.instruments[].instrumentId", "schema:measurementTechnique", "Dataset", "A link to the Instrument record."),
    ("datasets", "instrumentsAndPlatforms.instruments[].instrumentName", "schema:measurementTechnique", "Dataset", "Used as text only when there is no instrumentId; otherwise the name is on the Instrument record."),
    ("datasets", "instrumentsAndPlatforms.instruments[].instrumentType", OUT_MSG, "", "Read it from the Instrument record (pdr:instrumentType)."),
    ("datasets", "instrumentsAndPlatforms.instruments[].platformId", OUT_MSG, "", "Read it from the Instrument record (pdr:mountedOnPlatform)."),
    ("datasets", "instrumentsAndPlatforms.platforms[]", OUT_MSG, "", "Read the platform from the Instrument record (pdr:mountedOnPlatform) and its details from the Platform record."),
    ("datasets", "preservationAndArchiving.primaryArchive.archiveName", "schema:name", "Dataset → pdr:primaryArchive → schema:Role → schema:Organization", "Used only when there is no organizationId; otherwise the name is on the Organization record."),
    ("datasets", "preservationAndArchiving.primaryArchive.archiveURL", "schema:url", "Dataset → pdr:primaryArchive → schema:Role → schema:Organization", "Used only when there is no organizationId."),
    ("datasets", "preservationAndArchiving.secondaryArchives[].archiveName", "schema:name", "Dataset → pdr:secondaryArchive → schema:Role → schema:Organization", "Used only when there is no organizationId."),
    ("datasets", "riskAssessment.rStarCompositeScore.score", "schema:ratingValue", REVIEW + " → schema:reviewRating → schema:Rating", "bestRating is 0 and worstRating is 100: a higher R* means a more vulnerable dataset."),
    ("datasets", "riskAssessment.rStarCompositeScore.formula", OUT_MSG, "", "Held once, on the framework (pdr:formula), which the Review points at with pdr:usesFramework."),
    ("datasets", "riskAssessment.rStarCompositeScore.assessmentDate", "schema:dateCreated", REVIEW, ""),
    ("datasets", "riskAssessment.rStarCompositeScore.assessedBy", "schema:author", REVIEW, "A link to the Person record."),
    ("datasets", "riskAssessment.rStarCompositeScore.confidenceLevel", "pdr:confidenceLevel", REVIEW, ""),
    ("datasets", "riskAssessment.overallRiskLevel", "pdr:overallRiskLevel", REVIEW, ""),
    ("datasets", "riskAssessment.contingencyPlan.url", "schema:url", DOC.format("Dataset → pdr:contingencyPlan"), "If the value is not a web address it is kept as schema:description."),
    ("datasets", "riskAssessment.contingencyPlan.lastUpdated", "schema:dateModified", DOC.format("Dataset → pdr:contingencyPlan"), ""),
    ("datasets", "citationAndProvenance.datasetDOI", "@id, and schema:identifier → schema:PropertyValue", "Dataset", "Used only when persistentIdentifiers.doi is empty; handled the same way."),
    ("datasets", "citationAndProvenance.keyPublications[].doi", "@id", "Dataset → schema:citation → schema:ScholarlyArticle", "The DOI address is the article's @id."),
    ("datasets", "citationAndProvenance.keyPublications[].title", "schema:name", "Dataset → schema:citation → schema:ScholarlyArticle", ""),
    ("datasets", "citationAndProvenance.keyPublications[].type", "pdr:publicationType", "Dataset → schema:citation → schema:ScholarlyArticle", ""),
    ("datasets", "userCommunity.downloadStatistics.averageMonthlyDownloads", "schema:userInteractionCount", "Dataset → schema:interactionStatistic → schema:InteractionCounter", "The counter's interactionType is schema:DownloadAction."),
    ("datasets", "userCommunity.userSupport.email", "schema:email", "Dataset → schema:contactPoint → schema:ContactPoint", "contactType is \"user support\"."),
    ("datasets", "metadata.metadataURL", "schema:url", DOC.format("Dataset → pdr:metadataRecord"), "If the value is not a web address it is kept as schema:description."),
    ("datasets", "metadata.metadataLastUpdated", "schema:dateModified", DOC.format("Dataset → pdr:metadataRecord"), ""),
    ("people", "persistentIdentifiers.", OUT_MSG, "", "People are pseudonymized, so ORCID and other personal identifiers are not published."),
    ("organizations", "persistentIdentifiers.ror", "@id, and schema:identifier → schema:PropertyValue", "Organization", "The ROR address is the organization's @id; the identifier has value \"ror:…\"."),
    ("organizations", "persistentIdentifiers.grid", "schema:identifier → schema:PropertyValue", "Organization", ""),
    ("organizations", "persistentIdentifiers.wikidata", "schema:sameAs", "Organization", "A bare Q-number is written as the Wikidata entity address."),
    ("organizations", "persistentIdentifiers.otherIds[]", "schema:identifier", "Organization", ""),
    ("organizations", "federalContext.parentAgency", "schema:parentOrganization", "Organization", "A link when the value is an organization id; otherwise a small Organization node with that name."),
    ("organizations", "address.street", "schema:streetAddress", "Organization → schema:address → schema:PostalAddress", ""),
    ("organizations", "address.city", "schema:addressLocality", "Organization → schema:address → schema:PostalAddress", ""),
    ("organizations", "address.stateProvince", "schema:addressRegion", "Organization → schema:address → schema:PostalAddress", ""),
    ("organizations", "address.postalCode", "schema:postalCode", "Organization → schema:address → schema:PostalAddress", ""),
    ("organizations", "address.country", "schema:addressCountry", "Organization → schema:address → schema:PostalAddress", ""),
    ("organizations", "address.geolocation.latitude", "schema:latitude", "Organization → schema:geo → schema:GeoCoordinates", "Written only when both are numbers."),
    ("organizations", "address.geolocation.longitude", "schema:longitude", "Organization → schema:geo → schema:GeoCoordinates", "Written only when both are numbers."),
    ("organizations", "organizationalCapacity.staffCount", "schema:value", "Organization → schema:numberOfEmployees → schema:QuantitativeValue", ""),
    ("fundingSources", "persistentIdentifiers.ror", "@id, and schema:identifier → schema:PropertyValue", "FundingAgency", ""),
    ("fundingSources", "persistentIdentifiers.doi", "@id, and schema:identifier → schema:PropertyValue", "FundingAgency", ""),
    ("fundingSources", "persistentIdentifiers.otherIds[]", "schema:identifier", "FundingAgency", ""),
    ("dependencies", "dependencyDetails.sourceType", OUT_MSG, "", "The linked record states its own type."),
    ("dependencies", "dependencyDetails.targetType", OUT_MSG, "", "The linked record states its own type."),
    ("documentation", "access.doi", "@id, and schema:identifier → schema:PropertyValue", "DigitalDocument", "The DOI address is the document's @id."),
]
# R* component fields, matched on the end of the path
RSTAR = [
    (r"\.factors\.[^.]+\.condition$", "schema:description", FACT, "The Rating's schema:name is the condition's key (for example irreplaceableRecord)."),
    (r"\.factors\.[^.]+\.points$", "schema:worstRating (schema:bestRating for RRS)", FACT, "The points the condition can earn. For D, P and DIRS earning them is bad, so they are the worstRating; for RRS they are the bestRating."),
    (r"\.factors\.[^.]+\.present$", "pdr:factorPresent", FACT, "A condition with no answer is not written."),
    (r"\.factors\.[^.]+\.earnedPoints$", "schema:ratingValue", FACT, ""),
    (r"\.factors\.[^.]+\.notes$", "schema:ratingExplanation", FACT, ""),
    (r"\.tier1_formalRCS\.used$", "pdr:formalScorecardUsed", COMP, ""),
    (r"\.tier1_formalRCS\.rcsScore$", "pdr:rcsScore", COMP, ""),
    (r"\.tier1_formalRCS\.rcsAssessmentDate$", "pdr:rcsAssessmentDate", COMP, ""),
    (r"\.tier1_formalRCS\.rcsAssessedBy$", "pdr:rcsAssessedBy", COMP, ""),
    (r"\.tier1_formalRCS\.rcsDocumentURL$", "pdr:rcsDocument", COMP, ""),
    (r"\.tier1_formalRCS\.rcsCrisisScenarioTested$", "pdr:rcsCrisisScenarioTested", COMP, ""),
    (r"\.tier1_formalRCS\.rcsScopeNotes$", "pdr:rcsScopeNotes", COMP, ""),
    (r"\.tier2_rapidAssessment\.used$", "pdr:rapidAssessmentUsed", COMP, ""),
    (r"\.tier2_rapidAssessment\.rapidAssessmentTotal$", "pdr:rapidAssessmentTotal", COMP, ""),
    (r"\.note$", OUT_MSG, "", "The same instruction text on every dataset; the framework describes the method once."),
    (r"\.score$", "schema:ratingValue", COMP, "The Rating's schema:reviewAspect is D, P, RRS or DIRS, and pdr:ratedVariable links to the variable. bestRating is 0 for D, P and DIRS and 100 for RRS."),
    (r"\.weight$", "pdr:variableWeight", COMP, ""),
    (r"\.weightedContribution$", "pdr:weightedContribution", COMP, ""),
    (r"\.invertedForFormula$", "pdr:invertedScore", COMP, ""),
    (r"\.scoringMethod$", "pdr:scoringMethod", COMP, ""),
    (r"\.totalScore$", OUT_MSG, "", "Equal to the component's score, which is kept."),
    (r"\.justification$", "schema:ratingExplanation", COMP, ""),
]
KG = "The schema:Dataset that describes the whole file"
FW = "pdr:VulnerabilityFramework, linked from each Review by pdr:usesFramework"
VAR = "pdr:FrameworkVariable, reached from the framework by pdr:frameworkVariable"
META = [
    (r"^version$", "schema:version", KG, ""), (r"^templateName$", "schema:name", KG, ""),
    (r"^purpose$", "pdr:purpose, and schema:description", KG, "The description also starts with the synthetic-data notice when there is one."),
    (r"^scope$", "pdr:scope", KG, ""), (r"^lastUpdated$", "schema:dateModified", KG, ""),
    (r"^maintainedBy$", "schema:maintainer", KG + " → schema:Organization (schema:name)", ""),
    (r"^license$", "schema:license", KG, ""), (r"^schemaVersion$", "schema:schemaVersion", KG, ""),
    (r"^vulnerabilityFramework\.name$", "schema:name", FW, ""), (r"^vulnerabilityFramework\.version$", "schema:version", FW, ""),
    (r"^vulnerabilityFramework\.authors\[\]$", "schema:author", FW + " → schema:Person (schema:name)", ""),
    (r"^vulnerabilityFramework\.description$", "schema:description", FW, ""),
    (r"^vulnerabilityFramework\.formula$", "pdr:formula", FW, ""), (r"^vulnerabilityFramework\.scoreRange$", "pdr:scoreRange", FW, ""),
    (r"\.variables\.[^.]+\.name$", "schema:name", VAR, "The variable's key (D, P, RRS, DIRS) is its schema:termCode."),
    (r"\.variables\.[^.]+\.weight$", "pdr:variableWeight", VAR, ""), (r"\.variables\.[^.]+\.range$", "pdr:variableRange", VAR, ""),
    (r"\.variables\.[^.]+\.rationale$", "pdr:rationale", VAR, ""), (r"\.variables\.[^.]+\.note$", "pdr:variableNote", VAR, ""),
    (r"\.tier1_preferred\.instrument$", "pdr:preferredScoringInstrument", VAR, ""), (r"\.tier1_preferred\.reference$", "pdr:preferredScoringReference", VAR, ""),
    (r"\.tier1_preferred\.basedOn$", "pdr:preferredScoringBasis", VAR, ""), (r"\.tier1_preferred\.contact$", "pdr:preferredScoringContact", VAR, ""),
    (r"\.tier2_fallback\.instrument$", "pdr:fallbackScoringInstrument", VAR, ""), (r"\.tier2_fallback\.useWhen$", "pdr:fallbackScoringCondition", VAR, ""),
    (r"\.methodologicalNotes\.assessmentType$", "pdr:assessmentType", FW, ""), (r"\.methodologicalNotes\.empiricalBasis$", "pdr:empiricalBasis", FW, ""),
    (r"\.methodologicalNotes\.precision$", "pdr:scorePrecision", FW, ""), (r"\.methodologicalNotes\.updateFrequency$", "pdr:frameworkUpdateFrequency", FW, ""),
    (r"^synthetic$", "pdr:isSyntheticData", KG, ""), (r"^syntheticNotice$", "schema:description", KG, "Placed at the start of the description."),
]
LINKS = {"schema:creator", "schema:worksFor", "schema:affiliation", "schema:funder", "schema:publisher", "schema:provider",
         "schema:maintainer", "schema:isBasedOn", "schema:author", "prov:wasDerivedFrom"}
DEP_NOTE = ("One Dependency per pair of records. If a row of the dependencies tab describes the same pair, this entry is merged into it: "
            "the row's values are kept and this field only fills a gap.")


def short(cls):
    return cls.replace("schema:", "")


def where(coll, path):
    """Where a mapped leaf lands, in words, and a note about the pattern."""
    best = None
    for (c, prefix), rule in M.NODE_RULES.items():
        if c == coll and (path == prefix or path.startswith(prefix + ".")):
            if best is None or len(prefix) > len(best[0]):
                best = (prefix, rule)
    rec = short(M.CLASS_OF[coll])
    if not best:
        return rec, ""
    prefix, rule = best
    key = path[len(prefix) + 1:]
    if rule[0] == "node":
        return f"{rec} → {rule[1]} → {rule[2]}", ""
    if rule[0] == "role":
        if key == rule[2]:
            return f"{rec} → {rule[1]} → schema:Role → {rule[1]}", "A link to the other record, wrapped in a schema:Role so the fields beside it can describe the link."
        return f"{rec} → {rule[1]} → schema:Role", ""
    idkey, shortcut = rule[1], rule[2]
    if key == idkey:
        ends = "pdr:dependencyTarget; this record is the pdr:dependencySource" if not rule[3] else "pdr:dependencySource; this record is the pdr:dependencyTarget"
        return f"{rec} (direct link), and pdr:Dependency → {ends}", DEP_NOTE + " Where the relationship says the other record provides something (for example \"Provides data\"), source and target are swapped so the direction rule in the vocabulary holds."
    return "pdr:Dependency", DEP_NOTE


def rows():
    terms, pathmap, paths, problems = M.load()
    template = json.load(open(os.path.join(HERE, "template.json"), encoding="utf-8"))
    out = []
    def note_for(coll, path):
        for c, p, prop, wh, note in NOTES:
            if c in ("*", coll) and (path == p or ((p.endswith(".") or p.endswith("[]")) and path.startswith(p))):
                return prop, wh, note
        return None
    for coll in paths:
        for path in paths[coll]:
            special = note_for(coll, path)
            if special and special[0] == "@type":
                special = (special[0], short(M.CLASS_OF[coll]), special[2])
            elif special and special[1] == "The record":
                special = (special[0], short(M.CLASS_OF[coll]), special[2])
            if not special and coll == "datasets" and path.startswith("riskAssessment.rStarComponents."):
                for rx, prop, wh, note in RSTAR:
                    if re.search(rx, path):
                        special = (prop, wh, note); break
            if special:
                prop, wh, note = special
                value = ""
            else:
                key, kind, rng = pathmap[(coll, path)]
                prop = key if ":" in key else "schema:" + key
                wh, note = where(coll, path)
                value = "Link to a record (text kept if it is not a known id)" if kind == "O" else VALUE.get(rng, "As in the JSON")
                if kind == "S":
                    value = "Link to a record (text kept if it is not a known id)" if key in LINKS else "As in the JSON"
            status = OUT_MSG if prop == OUT_MSG else "Project vocabulary" if "pdr:" in prop else "PROV" if prop.startswith("prov:") else "schema.org"
            out.append([TAB[coll], path, "" if prop == OUT_MSG else prop, status, wh, value, note])
    def walk(o, p=""):
        if isinstance(o, dict):
            for k, v in o.items():
                yield from walk(v, p + "." + k if p else k)
        else:
            yield p + ("[]" if isinstance(o, list) else "")
    meta_paths = list(walk(template["metadata"])) + ["synthetic", "syntheticNotice"]
    for path in meta_paths:
        for rx, prop, wh, note in META:
            if re.search(rx, path):
                out.append([TAB["metadata"], path, prop, "Project vocabulary" if "pdr:" in prop else "schema.org", wh, "", note]); break
        else:
            raise SystemExit("no crosswalk row for metadata." + path)
    return out


HEAD = ["Record type", "JSON field", "JSON-LD property", "Vocabulary", "Where it is in the JSON-LD", "Value", "Notes"]


def build():
    data = rows()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "crosswalk.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(HEAD); w.writerows(data)
    e = html.escape
    counts = {}
    for r in data:
        counts[r[3]] = counts.get(r[3], 0) + 1
    body = "\n".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in data)
    types = "".join(f"<option>{e(t)}</option>" for t in dict.fromkeys(r[0] for r in data))
    vocabs = "".join(f"<option>{e(t)}</option>" for t in dict.fromkeys(r[3] for r in data))
    today = datetime.date.today().isoformat()
    summary = ", ".join(f"{n} {k.lower() if k != 'PROV' else k}" for k, n in sorted(counts.items(), key=lambda x: -x[1]))
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Crosswalk: JSON fields to JSON-LD</title>
<link rel="alternate" type="text/csv" href="crosswalk.csv">
<style>
@font-face{{font-family:Montserrat;src:url(../lib/fonts/montserrat-latin-wght-normal.woff2) format("woff2");font-weight:100 900}}
@font-face{{font-family:Lora;src:url(../lib/fonts/lora-latin-wght-normal.woff2) format("woff2");font-weight:400 700}}
body{{font-family:Lora,Georgia,serif;color:#244C5A;margin:0;line-height:1.5}}
main{{max-width:1400px;margin:0 auto;padding:24px 20px 60px}}
h1,h2,th,nav,label,select,input{{font-family:Montserrat,system-ui,sans-serif}} h1{{font-size:1.7rem;margin:.2em 0}} h2{{font-size:1.15rem;margin-top:1.6em}}
a{{color:#007DBA}} code{{background:#F5F7F8;padding:1px 5px;border-radius:3px;font-size:.9em}}
.bar{{display:flex;flex-wrap:wrap;gap:12px;align-items:end;position:sticky;top:0;background:#fff;padding:10px 0;border-bottom:1px solid #D5DFE3;z-index:2}}
label{{font-size:.78rem;font-weight:600;display:flex;flex-direction:column;gap:3px}}
input,select{{font-size:.9rem;padding:6px 8px;border:1px solid #D5DFE3;border-radius:4px;color:#244C5A;background:#fff}} input{{min-width:280px}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:.88rem}}
th,td{{text-align:left;vertical-align:top;padding:6px 9px;border-bottom:1px solid #E8EEF0}}
thead th{{background:#E4F2FA}} td:nth-child(2),td:nth-child(3){{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.8rem;overflow-wrap:anywhere}}
td:nth-child(2){{min-width:230px}} td:nth-child(5){{min-width:200px}} td:nth-child(7){{min-width:220px}}
#count{{font-family:Montserrat,system-ui,sans-serif;font-size:.85rem;color:#587380}}
</style></head><body><main>
<nav><a href="../">Back to the knowledge graph</a></nav>
<h1>Crosswalk: where each JSON field is in the JSON-LD</h1>
<p>The knowledge graph used to be published only as <a href="../data/kg.json">data/kg.json</a>. It is now also published as linked data,
<a href="../data/kg.jsonld">data/kg.jsonld</a>, which is the file the page reads. This table lists every field of the JSON (schema 4.0.0)
and says which property holds it in the JSON-LD, on which node, and anything that changed on the way.
{len(data)} fields: {summary}. Generated {today}. <a href="crosswalk.csv">Download as CSV</a>.</p>
<h2>How to read it</h2>
<ul>
<li><b>JSON field</b> is the path inside one record; <code>[]</code> marks a list. In <b>JSON-LD property</b>, <code>schema:</code> is schema.org, <code>pdr:</code> is the project vocabulary (<a href="../ontology/">definitions</a>), <code>prov:</code> is W3C PROV.</li>
<li><b>Where it is</b> starts at the record and follows arrows to the node that holds the value. Groupings in the JSON such as <code>basicInformation</code> or <code>riskAssessment</code> are gone: their fields sit directly on the record unless an arrow says otherwise.</li>
<li>Records refer to each other by <code>@id</code>, not by spreadsheet id. Every record keeps its spreadsheet id as a <code>schema:identifier</code> named "Record id", so you can still look a record up by it.</li>
<li>Yes/No fields are written as <code>true</code> / <code>false</code>. Empty fields are not written.</li>
<li>"Left out" fields are not in the JSON-LD; the note says where to find the same information. <a href="../data/kg.json">data/kg.json</a> still holds every field.</li>
</ul>
<div class="bar">
<label>Search fields, properties and notes <input id="q" type="search" placeholder="for example doi, successor, pdr:criticality"></label>
<label>Record type <select id="t"><option value="">All</option>{types}</select></label>
<label>Vocabulary <select id="v"><option value="">All</option>{vocabs}</select></label>
<span id="count"></span>
</div>
<div class="wrap"><table><thead><tr>{''.join(f'<th>{e(h)}</th>' for h in HEAD)}</tr></thead><tbody id="rows">
{body}
</tbody></table></div>
</main>
<script>
const rows = [...document.querySelectorAll("#rows tr")].map(tr => ({{ tr, type: tr.cells[0].textContent, vocab: tr.cells[3].textContent, text: tr.textContent.toLowerCase() }}));
function apply() {{
  const q = document.getElementById("q").value.trim().toLowerCase(), t = document.getElementById("t").value, v = document.getElementById("v").value;
  let n = 0;
  for (const r of rows) {{ const show = (!t || r.type === t) && (!v || r.vocab === v) && (!q || r.text.includes(q)); r.tr.hidden = !show; n += show; }}
  document.getElementById("count").textContent = n + " of " + rows.length + " fields";
}}
["q", "t", "v"].forEach(id => document.getElementById(id).addEventListener("input", apply)); apply();
</script></body></html>"""
    page = page.replace("<h2>How to read it</h2>", '<p><b>Looking for the workshop data?</b> <a href="workshop.html">The second crosswalk</a> covers the '
                        "dataset export and score files behind <code>data/precip.jsonld</code>.</p>\n<h2>How to read it</h2>", 1)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
    print(f"crosswalk: {len(data)} fields ({summary}) -> {OUT}")
    build_workshop(page, today)
    return data


def workshop_rows():
    out = []
    for line in open(os.path.join(HERE, "ontology", "export_map.txt"), encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        src, field, prop, where_, note = [x.strip() for x in line.split("|")]
        left_out = prop.startswith("Left out")
        vocab = OUT_MSG if left_out else "Project vocabulary" if "pdr:" in prop else "PROV" if prop.startswith("prov:") else "schema.org"
        out.append([src, field, "" if prop == "Left out" else prop, vocab, where_, note])
    return out


def build_workshop(template, today):
    """The second crosswalk: the workshop's dataset export and score files to data/precip.jsonld and its evidence file.
    It reuses the first page's layout and swaps the heading, the introduction and the rows."""
    data, e = workshop_rows(), html.escape
    head = ["Source", "Field", "JSON-LD property", "Vocabulary", "Where it is in the JSON-LD", "Notes"]
    with open(os.path.join(OUT, "workshop.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(data)
    counts = {}
    for r in data:
        counts[r[3]] = counts.get(r[3], 0) + 1
    summary = ", ".join(f"{n} {k.lower() if k != 'PROV' else k}" for k, n in sorted(counts.items(), key=lambda x: -x[1]))
    intro = f"""<h1>Crosswalk: the workshop export and scores to JSON-LD</h1>
<p>The workshop graph, <a href="../data/precip.jsonld">data/precip.jsonld</a>, and its evidence file,
<a href="../data/precip-evidence.jsonld">data/precip-evidence.jsonld</a>, are built from the NYCE precipitation workshop's dataset export
(format <code>precip-dataset-export</code> 1.1) and its score files (format 3.0). This table lists the fields of those files and says which
property holds each one, on which node, and what changed on the way. {len(data)} rows (a row can cover several closely related fields):
{summary}. Generated {today}. <a href="workshop.csv">Download as CSV</a>. The crosswalk for the earlier JSON and the synthetic graph is
<a href="./">here</a>.</p>
<h2>How to read it</h2>
<ul>
<li><b>Source</b> is the file and section a field is in. In <b>JSON-LD property</b>, <code>schema:</code> is schema.org, <code>pdr:</code> is the project vocabulary (<a href="../ontology/">definitions</a>), <code>prov:</code> is W3C PROV.</li>
<li><b>Where it is</b> names the node that holds the value, with arrows from the record where it is nested. "Evidence file" means the value is in <code>precip-evidence.jsonld</code>, not the main graph.</li>
<li><b>Ids.</b> A dataset's <code>@id</code> is its DOI address where it has one. Every other thing that is not a person has <code>urn:org:agu:precip-dataset-risk:{{concept}}:{{uuid}}</code>, with the uuid derived from the export's own id, which is also kept as the identifier named "Record id". The ids are the same from one export to the next.</li>
<li><b>People are pseudonymized.</b> A person node has a role label, not a name, and an id derived from a secret key; scorers appear as "Scorer XXXX". Names, emails and ORCIDs in the score files are never read. Free text is kept as written and can name people.</li>
<li><b>Assessments.</b> Every web-research suggestion and every scorer's form is its own <code>schema:Review</code>, linked from the dataset by <code>schema:review</code>. "NA" is written as <code>pdr:isNotAssessed</code>, not as a missing value.</li>
<li>"Left out" fields are not in the JSON-LD; the note says why or where the same information is.</li>
</ul>
"""
    page = re.sub(r"<h1>.*?(?=<div class=\"bar\">)", lambda m: intro, template, count=1, flags=re.S)
    page = page.replace("<title>Crosswalk: JSON fields to JSON-LD</title>", "<title>Crosswalk: workshop export and scores to JSON-LD</title>")
    page = page.replace('href="crosswalk.csv"', 'href="workshop.csv"')
    body = "\n".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in data)
    page = re.sub(r"(<thead><tr>).*?(</tr></thead><tbody id=\"rows\">).*?(</tbody>)",
                  lambda m: m.group(1) + "".join(f"<th>{e(h)}</th>" for h in head) + m.group(2) + "\n" + body + "\n" + m.group(3), page, count=1, flags=re.S)
    types = "".join(f"<option>{e(t)}</option>" for t in dict.fromkeys(r[0] for r in data))
    vocabs = "".join(f"<option>{e(t)}</option>" for t in dict.fromkeys(r[3] for r in data))
    page = re.sub(r'(<select id="t"><option value="">All</option>).*?(</select>)', lambda m: m.group(1) + types + m.group(2), page, count=1, flags=re.S)
    page = re.sub(r'(<select id="v"><option value="">All</option>).*?(</select>)', lambda m: m.group(1) + vocabs + m.group(2), page, count=1, flags=re.S)
    page = page.replace(">Record type <select", ">Source <select").replace("td:nth-child(7){{min-width:220px}}", "").replace("td:nth-child(7){min-width:220px}", "td:nth-child(6){min-width:260px}")
    open(os.path.join(OUT, "workshop.html"), "w", encoding="utf-8").write(page)
    print(f"crosswalk (workshop): {len(data)} rows ({summary}) -> {os.path.join(OUT, 'workshop.html')}")


if __name__ == "__main__":
    build()
