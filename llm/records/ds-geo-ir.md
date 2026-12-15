> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Geostationary Infrared Brightness Temperatures

- id: `ds-geo-ir`
- type: Dataset (Observation)
- short name: GEO-IR
- description: Synthetic dataset for testing: Geostationary Infrared Brightness Temperatures.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-003
- landing page: https://example.org/ds-geo-ir
- essential climate variable: Precipitation
- temporal coverage start: 1983-01-01
- temporal coverage end: ongoing
- processing level: Level 1B
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Satellite Applications and Observation Center
- preservation priority: High

**R\* vulnerability: 54.5 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2025-03-07, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 80 | 0.4 | 32.0 | irreplaceable record, critical downstream dependencies, long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, undocumented knowledge, single point of failure |
| Repository resilience (RRS), higher is better | 100 | 0.2 | 0.0 | geographic redundancy, backup verification, disaster recovery testing, institutional funding stability, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.55 (from R* score 54.5); risk-weighted 2.7.

Links (11):
- Dataset GDP-CDR (`ds-global-daily`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [high dependency]
- Dataset MSMP (`ds-sat-merged`): other → input datasets; other → derived from; other → requires [critical dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument IRI (`ins-iri`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Distribution Service Manager (P-08) (`p-08`): this → data steward; this → data producer; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Platform Geostationary Imager East (`pf-geo`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems; this → requires [critical dependency]
