> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Spaceborne Radar Reflectivity Profiles, Level 1

- id: `ds-sat-radar-l1`
- type: Dataset (Observation)
- short name: SRR-L1
- description: Synthetic dataset for testing: Spaceborne Radar Reflectivity Profiles, Level 1.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-001
- landing page: https://example.org/ds-sat-radar-l1
- essential climate variable: Precipitation
- temporal coverage start: 2014-01-01
- temporal coverage end: ongoing
- processing level: Level 1B
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Satellite Applications and Observation Center
- preservation priority: High

**R\* vulnerability: 41.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-08-22, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 40 | 0.4 | 16.0 | irreplaceable record, essential climate variable |
| People (P), higher is worse | 65 | 0.3 | 19.5 | retirement eligible, undocumented knowledge, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`)); 1 direct dependent(s); chance of failure 0.41 (from R* score 41.5); risk-weighted 2.5.

Links (12):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → input datasets; this → calibrates [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → required funding; other → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument DFR (`ins-dfr`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Mission Project Scientist (P-05) (`p-05`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Processing System Engineer (P-07) (`p-07`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Platform Core Precipitation Observatory (`pf-core`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]
