> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Multi-Satellite Merged Precipitation, Half-Hourly

- id: `ds-sat-merged`
- type: Dataset (Product)
- short name: MSMP
- description: Synthetic dataset for testing: Multi-Satellite Merged Precipitation, Half-Hourly.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-004
- landing page: https://example.org/ds-sat-merged
- essential climate variable: Precipitation
- temporal coverage start: 2000-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Satellite Applications and Observation Center
- preservation priority: Medium

**R\* vulnerability: 36.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2023-11-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Single points of failure recorded: Person: Merged Product Algorithm Lead holds undocumented processing knowledge.

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 1 direct dependent(s); chance of failure 0.36 (from R* score 36.5); risk-weighted 1.5.

Links (14):
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; other → calibrates [high dependency]
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → required funding; other → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → primary archive
- Person Mission Project Scientist (P-05) (`p-05`): this → required people; other → critical datasets
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person International Data Liaison (P-17) (`p-17`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]
