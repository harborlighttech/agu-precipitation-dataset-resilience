> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Passive Microwave Precipitation Retrievals, Level 2

- id: `ds-sat-pmw-l2`
- type: Dataset (Product)
- short name: PMW-L2
- description: Synthetic dataset for testing: Passive Microwave Precipitation Retrievals, Level 2.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-002
- landing page: https://example.org/ds-sat-pmw-l2
- essential climate variable: Precipitation
- temporal coverage start: 1998-01-01
- temporal coverage end: ongoing
- processing level: Level 2
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Satellite Applications and Observation Center
- preservation priority: Medium

**R\* vulnerability: 38.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2026-05-02, confidence High.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Radiometer Calibration Specialist holds undocumented processing knowledge.

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.39 (from R* score 38.5); risk-weighted 1.9.

Links (15):
- Dataset MSMP (`ds-sat-merged`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): this → input datasets; other → calibrates [critical dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Funding source Algorithm Development Research Grant (`fund-univ`): this → required funding; other → datasets
- Instrument MWI (`ins-mwi`): this → instruments; other → produced datasets
- Instrument MWS (`ins-mws`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → operator; this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Processing System Engineer (P-07) (`p-07`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Person Radiometer Calibration Specialist (P-09) (`p-09`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Platform Core Precipitation Observatory (`pf-core`): this → instruments; this → platforms
- Platform Polar Orbiter B (`pf-polar`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]
