"""Shared loader for the ontology term table and the JSON-path mapping.

terms.txt and schema_map.txt are the single source for both the RDF ontology
file (build_ontology.py) and the JSON to JSON-LD conversion (json_to_jsonld.py).
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
VOCAB = "urn:org:agu:precip-dataset-risk:vocab:"
PFX = "pdr"
COLL = {"ds": "datasets", "pe": "people", "org": "organizations", "sys": "systems",
        "ins": "instruments", "pf": "platforms", "fund": "fundingSources",
        "dep": "dependencies", "doc": "documentation", "ev": "events"}
CLASS_OF = {"datasets": "schema:Dataset", "people": "schema:Person", "organizations": "schema:Organization",
            "systems": "pdr:System", "instruments": "pdr:Instrument", "platforms": "pdr:Platform",
            "fundingSources": "schema:FundingAgency", "dependencies": "pdr:Dependency",
            "documentation": "schema:DigitalDocument", "events": "schema:Event"}
CONCEPT = {"datasets": "dataset", "people": "person", "organizations": "organization", "systems": "system",
           "instruments": "instrument", "platforms": "platform", "fundingSources": "funding-source",
           "dependencies": "dependency", "documentation": "document", "events": "event"}

# Places where a nested JSON object becomes a node of its own.
#   node: (link property, class, concept for the URN)
#   role: schema.org Role pattern; (property, key holding the id)
#   dep : a Dependency node; (key holding the id, shortcut property on the parent or None, reverse)
NODE_RULES = {
    ("datasets", "temporalCoverage.dataGaps[]"): ("node", "pdr:hasDataGap", "pdr:DataGap", "data-gap"),
    ("datasets", "preservationAndArchiving.storageLocations.primary"): ("node", "pdr:hasStorageLocation", "pdr:StorageLocation", "storage-location"),
    ("datasets", "preservationAndArchiving.storageLocations.backup"): ("node", "pdr:hasStorageLocation", "pdr:StorageLocation", "storage-location"),
    ("datasets", "preservationAndArchiving.formatMigration"): ("node", "pdr:hasFormatMigration", "pdr:FormatMigration", "format-migration"),
    ("datasets", "riskAssessment.singlePointsOfFailure[]"): ("node", "pdr:hasSinglePointOfFailure", "pdr:SinglePointOfFailure", "single-point-of-failure"),
    ("datasets", "dependencies.externalDependencies[]"): ("node", "pdr:hasExternalDependency", "pdr:ExternalDependency", "external-dependency"),
    ("datasets", "processingAndQuality.reprocessingHistory[]"): ("node", "pdr:hasReprocessingEvent", "pdr:ReprocessingEvent", "reprocessing-event"),
    ("datasets", "preservationAndArchiving.primaryArchive"): ("role", "pdr:primaryArchive", "organizationId"),
    ("datasets", "preservationAndArchiving.secondaryArchives[]"): ("role", "pdr:secondaryArchive", "organizationId"),
    ("datasets", "internationalContext.internationalPartners[]"): ("role", "pdr:internationalPartner", "organizationId"),
    ("datasets", "dependencies.inputDatasets[]"): ("dep", "datasetId", "schema:isBasedOn", False),
    ("datasets", "dependencies.requiredPeople[]"): ("dep", "personId", "pdr:requiresPerson", False),
    ("datasets", "dependencies.requiredSystems[]"): ("dep", "systemId", "pdr:requiresSystem", False),
    ("datasets", "dependencies.requiredFunding[]"): ("dep", "fundingId", "pdr:requiresFunding", False),
    ("people", "professionalAffiliation.secondaryAffiliations[]"): ("role", "schema:affiliation", "organizationId"),
    ("people", "responsibilitiesAndRoles.criticalDatasets[]"): ("role", "pdr:criticalToDataset", "datasetId"),
    ("people", "responsibilitiesAndRoles.criticalSystems[]"): ("role", "pdr:criticalToSystem", "systemId"),
    ("people", "responsibilitiesAndRoles.governance[]"): ("node", "pdr:governanceAppointment", "schema:Role", "governance-appointment"),
    ("organizations", "partnerships.mous[]"): ("node", "pdr:hasMemorandumOfUnderstanding", "pdr:MemorandumOfUnderstanding", "memorandum-of-understanding"),
    ("systems", "dependencies.externalDependencies[]"): ("node", "pdr:hasExternalDependency", "pdr:ExternalDependency", "external-dependency"),
    ("systems", "riskAssessment.riskFactors[]"): ("node", "pdr:hasRiskFactor", "pdr:RiskFactor", "risk-factor"),
    ("systems", "dependencies.upstreamSystems[]"): ("dep", "systemId", "pdr:upstreamSystem", False),
    ("systems", "dependencies.downstreamSystems[]"): ("dep", "systemId", "pdr:downstreamSystem", True),
    ("fundingSources", "recipients.amountAllocations[]"): ("node", "pdr:hasFundingAllocation", "pdr:FundingAllocation", "funding-allocation"),
    ("events", "outcome.actionItems[]"): ("node", "pdr:hasActionItem", "pdr:ActionItem", "action-item"),
}

# Fields the converter handles with its own code, or leaves out on purpose.
SPECIAL = {
    "datasets": ["id", "type", "federalContext.contributingAgencies[]", "federalContext.agencyAccessionNumber.",
                 "persistentIdentifiers.doi", "persistentIdentifiers.otherPIDs.", "persistentIdentifiers.pidProvider",
                 "dataGovernance.dataManagementPlan.url", "dataGovernance.dataManagementPlan.lastUpdated",
                 "accessAndLicensing.license", "accessAndLicensing.licenseURL", "accessAndLicensing.accessMethods.endpoints[]",
                 "technicalCharacteristics.dataFormat.primary", "technicalCharacteristics.dataFormat.versions[]",
                 "technicalCharacteristics.dataVolume.size", "technicalCharacteristics.dataVolume.units",
                 "temporalCoverage.startDate", "temporalCoverage.endDate",
                 "spatialCoverage.type", "spatialCoverage.description", "spatialCoverage.latitude.", "spatialCoverage.longitude.",
                 "spatialCoverage.altitude.min", "spatialCoverage.altitude.max",
                 "instrumentsAndPlatforms.instruments[]", "instrumentsAndPlatforms.platforms[]",
                 "preservationAndArchiving.primaryArchive.archiveName", "preservationAndArchiving.primaryArchive.archiveURL",
                 "preservationAndArchiving.secondaryArchives[].archiveName",
                 "riskAssessment.rStarCompositeScore.", "riskAssessment.rStarComponents.",
                 "riskAssessment.contingencyPlan.url", "riskAssessment.contingencyPlan.lastUpdated",
                 "citationAndProvenance.datasetDOI", "citationAndProvenance.keyPublications[]",
                 "userCommunity.downloadStatistics.averageMonthlyDownloads", "userCommunity.userSupport.email",
                 "metadata.metadataURL", "metadata.metadataLastUpdated"],
    "people": ["id", "type", "persistentIdentifiers."],
    "organizations": ["id", "type", "persistentIdentifiers.ror", "persistentIdentifiers.grid", "persistentIdentifiers.wikidata",
                      "persistentIdentifiers.otherIds[]", "federalContext.parentAgency", "address.", "organizationalCapacity.staffCount"],
    "systems": ["id", "type"], "instruments": ["id", "type"], "platforms": ["id", "type"],
    "fundingSources": ["id", "type", "persistentIdentifiers.ror", "persistentIdentifiers.doi", "persistentIdentifiers.otherIds[]"],
    "dependencies": ["id", "type", "dependencyDetails.sourceType", "dependencyDetails.targetType"],
    "documentation": ["id", "type", "access.doi"],
    "events": ["id", "type"],
}

# Domain of the properties that have no JSON path of their own (linking and R* terms).
MANUAL_DOMAIN = {
    "dataManagementPlan": ["schema:Dataset"], "contingencyPlan": ["schema:Dataset"], "metadataRecord": ["schema:Dataset"],
    "pidProvider": ["schema:PropertyValue"],
    "hasDataGap": ["schema:Dataset"], "hasStorageLocation": ["schema:Dataset"], "storageRole": ["pdr:StorageLocation"],
    "hasFormatMigration": ["schema:Dataset"], "hasSinglePointOfFailure": ["schema:Dataset"],
    "hasExternalDependency": ["schema:Dataset", "pdr:System"], "hasReprocessingEvent": ["schema:Dataset"],
    "usesFramework": ["schema:Review"], "componentRating": ["schema:Review"], "factorRating": ["schema:Rating"],
    "ratedVariable": ["schema:Rating"], "variableWeight": ["schema:Rating", "pdr:FrameworkVariable"],
    "weightedContribution": ["schema:Rating"], "invertedScore": ["schema:Rating"], "scoringMethod": ["schema:Rating"],
    "factorPresent": ["schema:Rating"], "formalScorecardUsed": ["schema:Rating"], "rapidAssessmentUsed": ["schema:Rating"],
    "rapidAssessmentTotal": ["schema:Rating"], "rcsScore": ["schema:Rating"], "rcsAssessmentDate": ["schema:Rating"],
    "rcsAssessedBy": ["schema:Rating"], "rcsDocument": ["schema:Rating"], "rcsCrisisScenarioTested": ["schema:Rating"],
    "rcsScopeNotes": ["schema:Rating"], "confidenceLevel": ["schema:Review"], "overallRiskLevel": ["schema:Review"],
    "frameworkVariable": ["pdr:VulnerabilityFramework"], "formula": ["pdr:VulnerabilityFramework"],
    "scoreRange": ["pdr:VulnerabilityFramework"], "variableRange": ["pdr:FrameworkVariable"],
    "rationale": ["pdr:FrameworkVariable"], "variableNote": ["pdr:FrameworkVariable"],
    "preferredScoringInstrument": ["pdr:FrameworkVariable"], "preferredScoringReference": ["pdr:FrameworkVariable"],
    "preferredScoringBasis": ["pdr:FrameworkVariable"], "preferredScoringContact": ["pdr:FrameworkVariable"],
    "fallbackScoringInstrument": ["pdr:FrameworkVariable"], "fallbackScoringCondition": ["pdr:FrameworkVariable"],
    "assessmentType": ["pdr:VulnerabilityFramework"], "empiricalBasis": ["pdr:VulnerabilityFramework"],
    "scorePrecision": ["pdr:VulnerabilityFramework"], "frameworkUpdateFrequency": ["pdr:VulnerabilityFramework"],
    "scope": ["schema:Dataset"], "isSyntheticData": ["schema:Dataset"],
    "governanceAppointment": ["schema:Person"], "hasMemorandumOfUnderstanding": ["schema:Organization"],
    "hasRiskFactor": ["pdr:System"], "hasFundingAllocation": ["schema:FundingAgency"], "hasActionItem": ["schema:Event"],
}
EXTRA_DOMAIN = {"purpose": ["schema:Dataset"]}
# R* fields land on Review / Rating nodes built by code, not on the dataset.
DOMAIN_OVERRIDE = {"confidenceLevel": ["schema:Review"], "overallRiskLevel": ["schema:Review"]}


def template_paths():
    t = json.load(open(os.path.join(HERE, "..", "template.json")))
    def walk(o, p=""):
        if isinstance(o, dict):
            for k, v in o.items():
                yield from walk(v, p + "." + k if p else k)
        elif isinstance(o, list):
            if o and isinstance(o[0], (dict, list)):
                yield from walk(o[0], p + "[]")
            else:
                yield p + "[]"
        else:
            yield p
    return {c: list(walk(v[0])) for c, v in t.items() if c != "metadata"}


def _rows(name):
    for line in open(os.path.join(HERE, name), encoding="utf-8"):
        line = line.rstrip("\n")
        if line and not line.startswith("#"):
            yield [x.strip() for x in line.split("|")]


def load():
    """Returns (terms, pathmap). terms: name -> dict. pathmap: (collection, path) -> (key, kind, range)."""
    paths = template_paths()
    terms, pathmap, problems, explicit = {}, {}, [], {}

    def expand(spec, key, kind, rng):
        hits = []
        for one in filter(None, (s.strip() for s in spec.split(";"))):
            if one.startswith("@"):                      # an explicit domain class, for terms that no template field maps to
                explicit.setdefault(key.split(":", 1)[1], []).append(one[1:] if ":" in one else PFX + ":" + one[1:])
                continue
            c, suffix = one.split(":", 1)
            if c == "kg":
                continue
            colls = list(paths) if c == "*" else [COLL[c]]
            found = 0
            for coll in colls:
                for p in paths[coll]:
                    if p == suffix or p.endswith("." + suffix):
                        if (coll, p) in pathmap and pathmap[(coll, p)][0] != key:
                            problems.append(f"{coll}:{p} mapped twice: {pathmap[(coll, p)][0]} and {key}")
                        pathmap[(coll, p)] = (key, kind, rng)
                        hits.append((coll, p)); found += 1
            if not found and c != "*":
                problems.append(f"no field matches {one} ({key})")
        return hits

    for name, kind, parent, rng, definition, spec in _rows("terms.txt"):
        terms[name] = dict(name=name, kind=kind, parent=parent, range=rng, definition=definition, hits=[])
        if kind != "C":
            terms[name]["hits"] = expand(spec, PFX + ":" + name, kind, rng)
    for name, classes in explicit.items():
        MANUAL_DOMAIN.setdefault(name, [])
        MANUAL_DOMAIN[name] += [c for c in classes if c not in MANUAL_DOMAIN[name]]
    for term, spec in _rows("schema_map.txt"):
        key = term if ":" in term else "schema:" + term
        expand(spec, key, "S", "")
    return terms, pathmap, paths, problems


def node_class(coll, path):
    """The class of the node a leaf path lands on."""
    best = None
    for (c, prefix), rule in NODE_RULES.items():
        if c == coll and (path.startswith(prefix + ".") or path.startswith(prefix + "[") or path == prefix):
            if best is None or len(prefix) > len(best[0]):
                best = (prefix, rule)
    if not best:
        return CLASS_OF[coll]
    rule = best[1]
    return {"node": lambda: rule[2], "role": lambda: "schema:Role", "dep": lambda: "pdr:Dependency"}[rule[0]]()


def is_special(coll, path):
    return any(path == s or (s.endswith(".") and path.startswith(s)) or path.startswith(s + ".") or
               (s.endswith("[]") and path.startswith(s)) for s in SPECIAL[coll])


def coverage():
    terms, pathmap, paths, problems = load()
    un = [(c, p) for c in paths for p in paths[c] if (c, p) not in pathmap and not is_special(c, p)]
    return un, problems


if __name__ == "__main__":
    un, problems = coverage()
    print("problems:", *problems, sep="\n  ")
    print("unmapped:", *[f"{c}:{p}" for c, p in un], sep="\n  ")
