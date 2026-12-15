#!/usr/bin/env python3
"""Generate a SYNTHETIC knowledge graph in the template's JSON shape.

Everything here is invented for testing the visualization: the organizations,
datasets, people, scores and relationships do not describe real entities.
Run:  python tools/generate_synthetic.py  (writes data/kg.json and data/kg-workbook.xlsx)
"""
import copy, datetime, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sheet_to_json as S

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
R = random.Random(20261215)
T = json.load(open(os.path.join(HERE, "template.json"), encoding="utf-8"))
TODAY = datetime.date(2026, 12, 15)

# ---------------- the synthetic world: (id, name, short, cluster, extra) ----------------
ORGS = [
    ("org-saoc", "Satellite Applications and Observation Center", "SAOC", "SAT", ("Federal Agency", "NASA")),
    ("org-usri", "University Space Research Institute", "USRI", "SAT", ("University", None)),
    ("org-ipmo", "International Precipitation Mission Office", "IPMO", "SAT", ("International", None)),
    ("org-nwrc", "National Water Resources Center", "NWRC", "GAUGE", ("Federal Agency", "USGS")),
    ("org-cdac", "Climate Data Archive Center", "CDAC", "CLIM", ("Federal Agency", "NOAA")),
    ("org-hmrl", "Hydrometeorological Research Laboratory", "HMRL", "RADAR", ("Federal Agency", "NOAA")),
    ("org-armf", "Atmospheric Measurement Facility", "ARMF", "RADAR", ("Federal Agency", "DOE")),
    ("org-ccp", "Commercial Cloud Provider", "CCP", "CLIM", ("Private", None)),
]
PLATFORMS = [
    ("pf-core", "Core Precipitation Observatory", "SAT", ("Satellite", "org-saoc", "Operational")),
    ("pf-polar", "Polar Orbiter B", "SAT", ("Satellite", "org-ipmo", "Operational")),
    ("pf-geo", "Geostationary Imager East", "SAT", ("Satellite", "org-saoc", "Operational")),
    ("pf-gauge", "Cooperative Gauge Network", "GAUGE", ("Ground station", "org-nwrc", "Operational")),
    ("pf-radar", "Weather Radar Network", "RADAR", ("Ground station", "org-hmrl", "Operational")),
    ("pf-site", "Southern Plains Supersite", "RADAR", ("Tower", "org-armf", "Operational")),
]
INSTRUMENTS = [
    ("ins-dfr", "Dual-Frequency Precipitation Radar", "DFR", "SAT", ("Radar", "pf-core", ["ds-sat-radar-l1"])),
    ("ins-mwi", "Microwave Imager", "MWI", "SAT", ("Radiometer", "pf-core", ["ds-sat-pmw-l2"])),
    ("ins-mws", "Microwave Sounder", "MWS", "SAT", ("Radiometer", "pf-polar", ["ds-sat-pmw-l2"])),
    ("ins-iri", "Infrared Imager", "IRI", "SAT", ("Radiometer", "pf-geo", ["ds-geo-ir"])),
    ("ins-tbg", "Tipping-Bucket Rain Gauge", "TBG", "GAUGE", ("In-situ sensor", "pf-gauge", ["ds-gauge-hourly", "ds-gauge-daily"])),
    ("ins-wgg", "Weighing Precipitation Gauge", "WGG", "GAUGE", ("In-situ sensor", "pf-gauge", ["ds-gauge-daily"])),
    ("ins-sbr", "S-band Doppler Radar", "SBR", "RADAR", ("Radar", "pf-radar", ["ds-radar-qpe"])),
    ("ins-dsd", "Laser Disdrometer", "DSD", "RADAR", ("In-situ sensor", "pf-site", ["ds-site-dsd"])),
]
SYSTEMS = [
    ("sys-satproc", "Satellite Precipitation Processing System", "SPPS", "SAT", ("Processing System", "org-saoc", "p-07", [])),
    ("sys-satdist", "Satellite Data Distribution Service", "SDDS", "SAT", ("Distribution System", "org-saoc", "p-08", ["sys-satproc"])),
    ("sys-gaugeqc", "Gauge Ingest and Quality Control System", "GIQC", "GAUGE", ("Processing System", "org-nwrc", "p-11", [])),
    ("sys-mosaic", "Radar Mosaic and QPE System", "RMQS", "RADAR", ("Processing System", "org-hmrl", "p-14", ["sys-gaugeqc"])),
    ("sys-cdr", "Climate Record Production Pipeline", "CRPP", "CLIM", ("Processing System", "org-cdac", "p-02", ["sys-satdist", "sys-gaugeqc"])),
    ("sys-archive", "Deep Archive Tape Library", "DATL", "CLIM", ("Archive", "org-cdac", "p-03", [])),
    ("sys-cloud", "Cloud Object Store", "COS", "CLIM", ("Storage System", "org-ccp", "p-04", ["sys-archive"])),
    ("sys-portal", "Climate Data Portal", "CDP", "CLIM", ("Distribution System", "org-cdac", "p-04", ["sys-cloud"])),
]
FUNDING = [
    ("fund-mission", "Precipitation Mission Operations Appropriation", "SAT", ("Federal appropriation", "org-saoc", "org-saoc", "Stable")),
    ("fund-intl", "International Mission Partnership Agreement", "SAT", ("International agreement", "org-ipmo", "org-saoc", "Uncertain")),
    ("fund-univ", "Algorithm Development Research Grant", "SAT", ("Grant", "org-saoc", "org-usri", "At risk")),
    ("fund-coop", "Cooperative Observer Network Program", "GAUGE", ("Federal appropriation", "org-nwrc", "org-nwrc", "At risk")),
    ("fund-radar", "Radar Operations and Research Line", "RADAR", ("Federal appropriation", "org-hmrl", "org-hmrl", "Stable")),
    ("fund-cdr", "Climate Data Record Sustainment Program", "CLIM", ("Federal appropriation", "org-cdac", "org-cdac", "Uncertain")),
]
#            id, role label, org, cluster, retirement-eligible, successor id
PEOPLE = [
    ("p-01", "CDR Principal Investigator", "org-cdac", "CLIM", True, None),
    ("p-02", "CDR Production Lead", "org-cdac", "CLIM", False, None),
    ("p-03", "Archive Manager", "org-cdac", "CLIM", True, "p-04"),
    ("p-04", "Cloud and Portal Engineer", "org-cdac", "CLIM", False, None),
    ("p-05", "Mission Project Scientist", "org-saoc", "SAT", True, "p-06"),
    ("p-06", "Merged Product Algorithm Lead", "org-saoc", "SAT", False, None),
    ("p-07", "Processing System Engineer", "org-saoc", "SAT", False, "p-08"),
    ("p-08", "Distribution Service Manager", "org-saoc", "SAT", False, None),
    ("p-09", "Radiometer Calibration Specialist", "org-usri", "SAT", True, None),
    ("p-10", "Gauge Network Coordinator", "org-nwrc", "GAUGE", True, None),
    ("p-11", "Gauge QC Lead", "org-nwrc", "GAUGE", False, "p-12"),
    ("p-12", "Gridded Analysis Scientist", "org-nwrc", "GAUGE", False, None),
    ("p-13", "Radar QPE Scientist", "org-hmrl", "RADAR", False, "p-14"),
    ("p-14", "Mosaic System Developer", "org-hmrl", "RADAR", False, None),
    ("p-15", "Supersite Instrument Mentor", "org-armf", "RADAR", True, None),
    ("p-16", "Drought Products Analyst", "org-cdac", "CLIM", False, None),
    ("p-17", "International Data Liaison", "org-ipmo", "SAT", False, None),
    ("p-18", "Reanalysis Evaluation Scientist", "org-usri", "CLIM", False, None),
]
#  id, name, short, cluster, subtype, agency org, people[(id, role, criticality)], systems, funding,
#  inputs[(dataset, relationship, criticality)], start year, level
DATASETS = [
    ("ds-sat-radar-l1", "Spaceborne Radar Reflectivity Profiles, Level 1", "SRR-L1", "SAT", "Observation", "org-saoc",
     [("p-05", "PI", "Critical"), ("p-07", "Data Manager", "Important")], ["sys-satproc", "sys-satdist"], ["fund-mission", "fund-intl"], [], 2014, "Level 1B"),
    ("ds-sat-pmw-l2", "Passive Microwave Precipitation Retrievals, Level 2", "PMW-L2", "SAT", "Product", "org-saoc",
     [("p-09", "Calibration Specialist", "Critical"), ("p-07", "Data Manager", "Important")], ["sys-satproc", "sys-satdist"], ["fund-mission", "fund-univ"],
     [("ds-sat-radar-l1", "Calibration", "Critical")], 1998, "Level 2"),
    ("ds-geo-ir", "Geostationary Infrared Brightness Temperatures", "GEO-IR", "SAT", "Observation", "org-saoc",
     [("p-08", "Data Manager", "Important")], ["sys-satdist"], ["fund-mission"], [], 1983, "Level 1B"),
    ("ds-sat-merged", "Multi-Satellite Merged Precipitation, Half-Hourly", "MSMP", "SAT", "Product", "org-saoc",
     [("p-06", "PI", "Critical"), ("p-05", "Co-I", "Important"), ("p-17", "Data Manager", "Helpful")], ["sys-satproc", "sys-satdist"], ["fund-mission", "fund-intl"],
     [("ds-sat-pmw-l2", "Source", "Critical"), ("ds-geo-ir", "Source", "Critical"), ("ds-gauge-monthly", "Calibration", "Important")], 2000, "Level 3"),
    ("ds-gauge-hourly", "Hourly Station Precipitation Observations", "HSPO", "GAUGE", "Observation", "org-nwrc",
     [("p-10", "PI", "Critical"), ("p-11", "QC Lead", "Critical")], ["sys-gaugeqc"], ["fund-coop"], [], 1948, "QC"),
    ("ds-gauge-daily", "Daily Station Precipitation Record", "DSPR", "GAUGE", "Observation", "org-nwrc",
     [("p-10", "PI", "Critical"), ("p-11", "QC Lead", "Critical")], ["sys-gaugeqc", "sys-archive"], ["fund-coop"],
     [("ds-gauge-hourly", "Source", "Important")], 1895, "QC"),
    ("ds-gauge-monthly", "Gridded Monthly Gauge Analysis", "GMGA", "GAUGE", "Derived", "org-nwrc",
     [("p-12", "PI", "Critical"), ("p-11", "QC Lead", "Important")], ["sys-gaugeqc"], ["fund-coop", "fund-cdr"],
     [("ds-gauge-daily", "Source", "Critical")], 1901, "Gridded"),
    ("ds-radar-qpe", "Radar Quantitative Precipitation Estimates", "RQPE", "RADAR", "Product", "org-hmrl",
     [("p-13", "PI", "Critical"), ("p-14", "Data Manager", "Important")], ["sys-mosaic"], ["fund-radar"],
     [("ds-site-dsd", "Validation", "Supplementary")], 2001, "Level 2"),
    ("ds-radar-gauge", "Radar-Gauge Merged Hourly Precipitation", "RGMH", "RADAR", "Product", "org-hmrl",
     [("p-13", "PI", "Critical"), ("p-14", "Data Manager", "Critical")], ["sys-mosaic", "sys-gaugeqc"], ["fund-radar"],
     [("ds-radar-qpe", "Source", "Critical"), ("ds-gauge-hourly", "Calibration", "Critical")], 2002, "Level 3"),
    ("ds-site-dsd", "Supersite Drop Size Distribution Record", "SDSD", "RADAR", "Observation", "org-armf",
     [("p-15", "PI", "Critical")], ["sys-mosaic"], ["fund-radar"], [], 2006, "Calibrated"),
    ("ds-global-monthly", "Global Monthly Precipitation Climate Data Record", "GMP-CDR", "CLIM", "Product", "org-cdac",
     [("p-01", "PI", "Critical"), ("p-02", "Data Manager", "Critical"), ("p-03", "Archive Manager", "Important")], ["sys-cdr", "sys-archive", "sys-portal"], ["fund-cdr"],
     [("ds-sat-merged", "Source", "Critical"), ("ds-gauge-monthly", "Source", "Critical"), ("ds-geo-ir", "Source", "Important")], 1979, "Level 3"),
    ("ds-global-daily", "Global Daily Precipitation Climate Data Record", "GDP-CDR", "CLIM", "Product", "org-cdac",
     [("p-01", "PI", "Critical"), ("p-02", "Data Manager", "Important")], ["sys-cdr", "sys-cloud", "sys-portal"], ["fund-cdr"],
     [("ds-global-monthly", "Calibration", "Critical"), ("ds-geo-ir", "Source", "Critical")], 1996, "Level 3"),
    ("ds-reanalysis", "Regional Reanalysis Precipitation Fields", "RRPF", "CLIM", "Reanalysis", "org-cdac",
     [("p-18", "PI", "Important"), ("p-04", "Data Manager", "Helpful")], ["sys-cloud", "sys-portal"], ["fund-cdr", "fund-univ"],
     [("ds-global-monthly", "Validation", "Important"), ("ds-gauge-daily", "Validation", "Supplementary")], 1980, "Level 4"),
    ("ds-drought", "Standardized Precipitation Drought Index", "SPDI", "CLIM", "Derived", "org-cdac",
     [("p-16", "PI", "Critical")], ["sys-cdr", "sys-portal"], ["fund-cdr"],
     [("ds-global-monthly", "Source", "Critical"), ("ds-gauge-monthly", "Source", "Important")], 1950, "Derived"),
]
POOL = {"datasets": [(d[0], d[3]) for d in DATASETS], "people": [(p[0], p[3]) for p in PEOPLE],
        "organizations": [(o[0], o[3]) for o in ORGS], "systems": [(s[0], s[3]) for s in SYSTEMS],
        "instruments": [(i[0], i[3]) for i in INSTRUMENTS], "platforms": [(p[0], p[2]) for p in PLATFORMS],
        "fundingSources": [(f[0], f[2]) for f in FUNDING]}


def pick(kind, cluster, exclude=None):
    """Prefer an entity of the same cluster so that invented links keep the cluster structure."""
    same = [i for i, c in POOL[kind] if c == cluster and i != exclude]
    return R.choice(same) if same else R.choice([i for i, _ in POOL[kind] if i != exclude])


def ref_kind(placeholder):
    p = placeholder.lower()
    for word, kind in (("person", "people"), ("org", "organizations"), ("dataset", "datasets"), ("system", "systems"),
                       ("funding", "fundingSources"), ("platform", "platforms"), ("instrument", "instruments")):
        if word in p:
            return kind
    return None


def human(key):
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", key).replace("_", " ").lower()


def rdate(key):
    k = key.lower()
    if any(w in k for w in ("next", "planned", "until", "due", "expiration", "endoflife")):
        return (TODAY + datetime.timedelta(days=R.randint(30, 900))).isoformat()
    return (TODAY - datetime.timedelta(days=R.randint(20, 1500))).isoformat()


def fill_scalar(v, key, ctx):
    if not isinstance(v, str):
        return v
    if v.startswith("YYYY"):
        return rdate(key)
    if v.startswith("http"):
        return f"https://example.org/{ctx['id']}/{human(key).replace(' ', '-')}"
    m = re.match(r"^\[(.*)\]$", v)
    if m:
        inner = re.split(r" [—-] ", m.group(1))[0].strip()
        if re.match(r"^0-100", inner):
            return R.randint(10, 95) if "%" not in inner else f"{R.randint(5, 60)}%"
        if inner.lower().startswith(("number", "years", "months", "hours", "usd", "%")) or inner in ("TB", "PB", "Percentage", "TB/PB"):
            return R.randint(2, 60)
        opts = [o.strip() for o in inner.split("/")]
        if len(opts) >= 2 and all(0 < len(o) <= 30 for o in opts) and not any(ch.isdigit() for ch in inner[:2]):
            opts = [o for o in opts if o.lower() not in ("other", "etc.", "none", "not applicable")] or opts
            return R.choice(opts)
        return f"Synthetic {human(key)} for {ctx['short']}"
    kind = ref_kind(v)
    if kind:
        if "null" in v or "None" in v:
            return None
        return pick(kind, ctx["cluster"], ctx["id"])
    return f"Synthetic {human(key)} for {ctx['short']}"


def fill(node, ctx, key=""):
    if isinstance(node, dict):
        return {k: fill(v, ctx, k) for k, v in node.items()}
    if isinstance(node, list):
        if not node:
            return []
        if isinstance(node[0], dict):
            return [fill(node[0], ctx, key)]
        first = node[0]
        if isinstance(first, str) and ref_kind(first) and not first.startswith("["):
            return [pick(ref_kind(first), ctx["cluster"], ctx["id"])]
        if isinstance(first, str) and first.startswith("["):
            return [fill_scalar(first, key, ctx)]
        return [x for x in node if isinstance(x, str) and x.lower() not in ("other", "keyword2", "keyword3", "doi1", "doi2", "none")
                and "example.gov" not in x and not x.startswith("http")]
    return fill_scalar(node, key, ctx)


def base(coll, ident, short, cluster):
    e = fill(copy.deepcopy(T[coll][0]), {"id": ident, "short": short, "cluster": cluster})
    e["id"], e["type"] = ident, T[coll][0]["type"]
    return e


def risk_level(score):
    return "Critical" if score >= 70 else "High" if score >= 50 else "Medium" if score >= 30 else "Low"


out = {"metadata": copy.deepcopy(T["metadata"])}
out["metadata"].update({"lastUpdated": TODAY.isoformat(), "version": "4.0", "schemaVersion": "4.0.0",
                        "synthetic": True,
                        "syntheticNotice": "SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented."})
orgname = {o[0]: o[1] for o in ORGS}
person_role = {p[0]: p[1] for p in PEOPLE}

# ---- organizations
out["organizations"] = []
for oid, name, short, cl, (subtype, agency) in ORGS:
    e = base("organizations", oid, short, cl)
    e["subtype"] = subtype
    e["basicInformation"].update(name=name, shortName=short, alternativeNames=[], description=f"Synthetic organization: {name}.", website=f"https://example.org/{oid}")
    e["persistentIdentifiers"] = {"ror": None, "grid": None, "wikidata": None, "lei": None, "otherIds": []}
    e["federalContext"].update(isFederalAgency="Yes" if agency else "No", parentAgency=agency,
                               governmentLevel="Federal" if agency else ("International" if subtype == "International" else "Private"))
    e["fundingAndStability"]["primaryFundingSource"] = next((f[0] for f in FUNDING if f[3][2] == oid), pick("fundingSources", cl))
    others = [o[0] for o in ORGS if o[0] != oid]
    e["partnerships"]["domesticPartners"] = [o for o in others if any(x[0] == o and x[3] == cl for x in ORGS)][:2]
    e["partnerships"]["internationalPartners"] = ["org-ipmo"] if cl == "SAT" and oid != "org-ipmo" else []
    e["partnerships"]["mous"] = [{"partnerId": p, "purpose": "Data exchange", "startDate": "2021-10-01", "endDate": "2027-09-30"} for p in e["partnerships"]["domesticPartners"][:1]]
    out["organizations"].append(e)

# ---- funding
out["fundingSources"] = []
for fid, name, cl, (subtype, agency, recipient, stability) in FUNDING:
    e = base("fundingSources", fid, name.split()[0], cl)
    e["subtype"] = subtype
    e["basicInformation"].update(name=name, description=f"Synthetic funding line: {name}.")
    e["persistentIdentifiers"] = {"ror": None, "doi": None, "grantNumber": f"SYN-{fid[5:].upper()}-{R.randint(1000, 9999)}", "otherIds": []}
    e["fundingDetails"]["fundingAgencyId"] = agency
    e["stabilityAssessment"]["fundingStability"] = stability
    e["recipients"].update(primaryRecipient=recipient, secondaryRecipients=[],
                           amountAllocations=[{"recipientId": recipient, "amount": R.randint(4, 60) * 100000, "purpose": "Operations"}])
    e["supportedActivities"] = {"datasets": [d[0] for d in DATASETS if fid in d[8]],
                                "systems": [s[0] for s in SYSTEMS if s[3] == cl][:2],
                                "people": [p[0] for p in PEOPLE if p[3] == cl][:3]}
    e["contingency"]["alternativeFundingSources"] = [f[0] for f in FUNDING if f[2] == cl and f[0] != fid][:1]
    out["fundingSources"].append(e)

# ---- platforms and instruments
out["platforms"] = []
for pid, name, cl, (ptype, owner, status) in PLATFORMS:
    e = base("platforms", pid, name, cl)
    e["subtype"] = ptype
    e["basicInformation"].update(name=name, alternativeNames=[], description=f"Synthetic platform: {name}.", platformType=ptype)
    e["ownership"] = {"owner": owner, "operator": owner}
    e["deployment"]["operationalStatus"] = status
    e["instruments"] = [i[0] for i in INSTRUMENTS if i[4][1] == pid]
    if ptype != "Satellite":
        e["orbit"] = {k: "N/A" for k in e["orbit"]}
    out["platforms"].append(e)
out["instruments"] = []
for iid, name, short, cl, (itype, platform, produced) in INSTRUMENTS:
    e = base("instruments", iid, short, cl)
    e["subtype"] = "Satellite sensor" if platform in ("pf-core", "pf-polar", "pf-geo") else "Ground sensor"
    e["basicInformation"].update(name=name, shortName=short, description=f"Synthetic instrument: {name}.", instrumentType=itype)
    e["deployment"]["platformId"] = platform
    e["dataProduction"]["producedDatasets"] = produced
    e["calibration"]["calibrationFacility"] = "org-usri" if cl == "SAT" else next(p[3][1] for p in PLATFORMS if p[0] == platform)
    e["maintenance"]["responsible"] = pick("people", cl)
    out["instruments"].append(e)

# ---- systems
out["systems"] = []
for sid, name, short, cl, (subtype, owner, maintainer, upstream) in SYSTEMS:
    e = base("systems", sid, short, cl)
    e["subtype"] = subtype
    e["basicInformation"].update(name=name, shortName=short, description=f"Synthetic system: {name}.", website=f"https://example.org/{sid}")
    e["ownership"] = {"ownerOrganizationId": owner, "operatorOrganizationId": owner, "maintainerPersonId": maintainer,
                      "fundingSourceId": next(f[0] for f in FUNDING if f[2] == cl)}
    e["dependencies"]["upstreamSystems"] = [{"systemId": u, "relationship": "Provides data", "criticalityLevel": "Critical"} for u in upstream]
    e["dependencies"]["downstreamSystems"] = [{"systemId": s[0], "relationship": "Consumes data", "criticalityLevel": "Important"} for s in SYSTEMS if sid in s[4][3]]
    e["dependencies"]["externalDependencies"] = [{"name": "netCDF library", "type": "Library", "version": "4.9", "criticality": "Critical"}]
    e["lifecycle"]["replacementSystem"].update(identified="No", systemId=None, migrationPlanExists="No", migrationPlanURL=None)
    e["monitoring"]["alertingContacts"] = [f"{sid}-alerts@example.org"]
    out["systems"].append(e)

# ---- people (pseudonymized role labels, no personal identifiers)
out["people"] = []
for pid, role, org, cl, retire, successor in PEOPLE:
    e = base("people", pid, pid.upper(), cl)
    e["basicInformation"] = {"name": f"{role} ({pid.upper()})", "nameVariants": [], "biography": "Pseudonymized synthetic person; identified by role only."}
    e["persistentIdentifiers"] = {"orcid": None, "researcherId": None, "scopusId": None, "googleScholarId": None, "otherIds": []}
    e["professionalAffiliation"]["primaryEmployer"].update(organizationId=org, jobTitle=role)
    e["professionalAffiliation"]["secondaryAffiliations"] = []
    mine = [(d[0], r) for d in DATASETS for (p, r, c) in d[6] if p == pid]
    e["responsibilitiesAndRoles"]["criticalDatasets"] = [
        {"datasetId": d, "role": r, "percentageOfTime": f"{R.choice([10, 20, 30, 50])}%", "canBeReplacedBy": [successor] if successor else ["None"],
         "knowledgeTransferStatus": "In progress" if successor else "Not started"} for d, r in mine]
    e["responsibilitiesAndRoles"]["criticalSystems"] = [
        {"systemId": s[0], "role": "System administrator", "percentageOfTime": "40%", "canBeReplacedBy": [successor] if successor else ["None"]}
        for s in SYSTEMS if s[4][2] == pid]
    e["responsibilitiesAndRoles"]["governance"] = []
    e["careerStatus"]["retirementEligibility"] = {"eligible": "Yes" if retire else "No", "eligibilityDate": "2027-06-30" if retire else None}
    e["careerStatus"]["currentStatus"] = "Planning retirement" if retire else "Active"
    e["careerStatus"]["separationRisk"].update(level="High" if retire else R.choice(["Medium", "Low"]), factors=["Retirement eligible"] if retire else [])
    e["successionPlanning"].update(successionPlanExists="Partial" if successor else "No", successorIdentified="Yes" if successor else "No", successorId=successor)
    e["contactInformation"] = {"email": f"{pid}@example.org", "alternateEmail": None, "telephone": None, "officeLocation": "Remote"}
    out["people"].append(e)

# ---- datasets
retiring = {p[0] for p in PEOPLE if p[4]}
has_successor = {p[0] for p in PEOPLE if p[5]}
out["datasets"] = []
for did, name, short, cl, subtype, agency, people, systems, funding, inputs, start, level in DATASETS:
    e = base("datasets", did, short, cl)
    e["subtype"] = subtype
    e["basicInformation"].update(name=name, shortName=short, alternativeNames=[], discipline="Atmospheric Science",
                                 description=f"Synthetic dataset for testing: {name}.", keywords=["climate", "precipitation", cl.lower()],
                                 essentialClimateVariable="Precipitation")
    agency_code = next(o[4][1] for o in ORGS if o[0] == agency)
    e["federalContext"].update(primaryAgency=agency_code, primaryAgencyDivision=orgname[agency], contributingAgencies=[],
                               agencyAccessionNumber={"noaa": None, "nasa": None, "doe": None, "other": f"SYN-{short}"}, interagencyAgreements=[])
    n = DATASETS.index(next(d for d in DATASETS if d[0] == did)) + 1
    doi = f"https://doi.org/10.5555/syn-precip-{n:03d}"
    e["persistentIdentifiers"] = {"doi": doi, "landingPage": f"https://example.org/{did}",
                                  "otherPIDs": {"ark": None, "handle": None, "earthdata_uuid": None}, "pidStatus": "Assigned", "pidProvider": "DataCite"}
    e["dataGovernance"].update(dataStewardId=people[-1][0], dataProducerId=people[0][0], responsibleOrganizationId=agency)
    e["accessAndLicensing"].update(accessLevel="Public", license="CC0", licenseURL="https://creativecommons.org/publicdomain/zero/1.0/",
                                   accessRestrictions="None", embargoUntil=None)
    e["accessAndLicensing"]["accessMethods"]["endpoints"] = [f"https://example.org/{did}/data"]
    e["technicalCharacteristics"].update(processingLevel=level)
    e["technicalCharacteristics"]["dataFormat"].update(primary="NetCDF", versions=["NetCDF-4"], conventions=["CF-1.8", "ACDD-1.3"])
    e["temporalCoverage"].update(startDate=f"{start}-01-01", endDate="ongoing", isActive="Yes", plannedEndDate="indefinite", dataGaps=[])
    e["spatialCoverage"]["type"] = "GeoShape"
    used = [i for i in INSTRUMENTS if did in i[4][2]]
    e["instrumentsAndPlatforms"]["instruments"] = [{"instrumentId": i[0], "instrumentName": i[1], "instrumentType": i[4][0], "platformId": i[4][1]} for i in used]
    plats = {i[4][1] for i in used}
    e["instrumentsAndPlatforms"]["platforms"] = [{"platformId": p[0], "platformName": p[1], "platformType": p[3][0], "operator": p[3][1], "status": p[3][2]}
                                                 for p in PLATFORMS if p[0] in plats]
    e["instrumentsAndPlatforms"]["observingNetwork"] = None
    e["scientificValue"].update(essentialClimateVariable="Precipitation")
    e["scientificValue"]["scientificCitations"]["keyPapers"] = []
    archive = "org-cdac" if cl in ("CLIM", "GAUGE") else agency
    e["preservationAndArchiving"]["primaryArchive"].update(organizationId=archive, archiveName=orgname[archive], archiveURL=f"https://example.org/{archive}")
    e["preservationAndArchiving"]["secondaryArchives"] = ([{"organizationId": "org-ccp", "archiveName": orgname["org-ccp"], "mirrorType": "Full mirror", "lastVerified": rdate("last")}]
                                                          if cl in ("CLIM", "SAT") else [])
    e["dependencies"] = {
        "inputDatasets": [{"datasetId": d, "relationship": r, "criticality": c} for d, r, c in inputs],
        "requiredPeople": [{"personId": p, "role": r, "criticalityLevel": c} for p, r, c in people],
        "requiredSystems": [{"systemId": s, "role": next(x[4][0] for x in SYSTEMS if x[0] == s).split()[0], "criticalityLevel": "Critical" if i == 0 else "Important"} for i, s in enumerate(systems)],
        "requiredFunding": [{"fundingId": f, "purpose": "Operations", "annualAmount": R.randint(3, 40) * 100000} for f in funding],
        "externalDependencies": ([{"type": "International partner", "description": "Partner-agency sensor data feed", "risk": "Medium"}] if cl == "SAT" else []),
    }
    e["citationAndProvenance"].update(datasetDOI=doi, recommendedCitation=f"{orgname[agency]} (synthetic). {name}. {doi}", keyPublications=[])
    e["citationAndProvenance"]["provenance"]["derivedFrom"] = [d for d, r, c in inputs if r == "Source"]
    e["internationalContext"]["internationalPartners"] = ([{"organizationId": "org-ipmo", "role": "Data provider", "agreement": "MOU"}] if cl == "SAT" else [])
    e["processingAndQuality"]["reprocessingHistory"] = [{"version": "2.0", "date": rdate("last"), "changes": "Synthetic reprocessing entry", "reasonForReprocessing": "Algorithm update"}]
    e["userCommunity"]["userSupport"]["email"] = f"help-{did}@example.org"
    e["recordHistory"].update(createdBy=people[-1][0], modifiedBy=people[-1][0])
    # --- R* checklist: derived from the synthetic facts above so the scores tell a consistent story
    comps = e["riskAssessment"]["rStarComponents"]
    downstream = sum(1 for d in DATASETS if any(x[0] == did for x in d[9]))
    critical = [p for p, r, c in people if c == "Critical"]
    answers = {
        "D_dataVulnerability": {"irreplaceableRecord": subtype == "Observation", "criticalDownstreamDependencies": downstream >= 2,
                                "soleAuthoritativeSource": cl in ("GAUGE", "RADAR") or did == "ds-global-monthly",
                                "longDurationContinuity": start <= 2004, "essentialClimateVariable": True},
        "P_peopleVulnerability": {"noSuccessionPlan": not any(p in has_successor for p in critical), "retirementEligible": any(p in retiring for p, _, _ in people),
                                  "undocumentedKnowledge": cl in ("GAUGE", "SAT") and R.random() < 0.7, "singlePointOfFailure": len(critical) <= 1},
        "RRS_repositoryResilience": {"geographicRedundancy": cl in ("CLIM", "SAT"), "backupVerification": cl != "GAUGE", "disasterRecoveryTesting": cl == "SAT" or R.random() < 0.3,
                                     "institutionalFundingStability": all(next(f[3][3] for f in FUNDING if f[0] == x) == "Stable" for x in funding),
                                     "formatMigrationProgram": cl in ("CLIM", "SAT")},
        "DIRS_dataIntegrityRisk": {"formatObsolescence": did in ("ds-gauge-hourly", "ds-site-dsd"), "noArchivalPlan": cl == "RADAR",
                                   "poorDocumentation": cl == "GAUGE" or R.random() < 0.25, "noPersistentIdentifier": False, "bitRotEvidence": did == "ds-gauge-daily"},
    }
    for cname, facts in answers.items():
        comp = comps[cname]
        holder = comp["tier2_rapidAssessment"] if "tier2_rapidAssessment" in comp else comp
        for fname, present in facts.items():
            holder["factors"][fname]["present"] = "Yes" if present else "No"
            holder["factors"][fname]["notes"] = f"Synthetic assessment note for {short}"
        if "tier1_formalRCS" in comp:
            comp["tier1_formalRCS"] = {k: None for k in comp["tier1_formalRCS"]}
            comp["tier1_formalRCS"]["used"] = "No"
        comp["justification"] = f"Synthetic justification for {short}"
    e["riskAssessment"]["rStarCompositeScore"].update(assessedBy=people[-1][0], confidenceLevel=R.choice(["High", "Medium", "Medium", "Low"]))
    e["riskAssessment"]["singlePointsOfFailure"] = [{"type": "Person", "description": f"{person_role[p]} holds undocumented processing knowledge", "mitigation": "Document procedures; name a successor"}
                                                    for p in critical if p not in has_successor][:2]
    S.compute_rstar(e, T["datasets"][0])
    score = e["riskAssessment"]["rStarCompositeScore"]["score"]
    e["riskAssessment"]["overallRiskLevel"] = risk_level(score)
    e["criticalityAssessment"]["preservationPriority"] = risk_level(score + 10)
    out["datasets"].append(e)

# ---- dependencies: one explicit record per curated relationship
out["dependencies"] = []
kind_of = {i: k for k, pool in POOL.items() for i, _ in pool}
TYPE_LABEL = {"datasets": "Dataset", "people": "Person", "organizations": "Organization", "systems": "System",
              "instruments": "Instrument", "platforms": "Platform", "fundingSources": "Funding"}


def dep(src, tgt, subtype, rel, crit, cl):
    n = len(out["dependencies"]) + 1
    e = base("dependencies", f"dep-{n:03d}", f"dep-{n:03d}", cl)
    e["subtype"] = subtype
    e["dependencyDetails"] = {"description": f"{src} {rel.lower()} {tgt} (synthetic)", "sourceId": src, "sourceType": TYPE_LABEL[kind_of[src]],
                              "targetId": tgt, "targetType": TYPE_LABEL[kind_of[tgt]], "relationshipType": rel}
    e["criticalityAssessment"]["criticality"] = {"Important": "High", "Supplementary": "Low", "Helpful": "Low"}.get(crit, crit)
    out["dependencies"].append(e)


for did, name, short, cl, subtype, agency, people, systems, funding, inputs, start, level in DATASETS:
    for d, r, c in inputs:
        if r == "Source":
            dep(did, d, "Data", "Requires", c, cl)            # did depends on d
        else:                                                 # d calibrates / validates did: did depends on d
            dep(d, did, "Data", {"Calibration": "Calibrates", "Validation": "Validates"}[r], c, cl)
    for p, r, c in people:
        if c == "Critical":
            dep(did, p, "People", "Requires", c, cl)
    dep(did, systems[0], "System", "Requires", "Critical", cl)
    dep(funding[0], did, "Funding", "Funds", "Critical", cl)
for sid, name, short, cl, (subtype, owner, maintainer, upstream) in SYSTEMS:
    for u in upstream:
        dep(sid, u, "Infrastructure", "Requires", "High", cl)
    dep(sid, maintainer, "People", "Requires", "Critical", cl)
out["documentation"], out["events"] = [], []

os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "data", "kg.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
S.make_workbook(T, out).save(os.path.join(ROOT, "data", "kg-workbook.xlsx"))
print({k: len(v) for k, v in out.items() if isinstance(v, list)})
print("R*:", [(d["basicInformation"]["shortName"], d["riskAssessment"]["rStarCompositeScore"]["score"], d["riskAssessment"]["overallRiskLevel"]) for d in out["datasets"]])
