> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Regional Reanalysis Precipitation Fields

- id: `ds-reanalysis`
- type: Dataset (Reanalysis)
- short name: RRPF
- description: Synthetic dataset for testing: Regional Reanalysis Precipitation Fields.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-013
- landing page: https://example.org/ds-reanalysis
- essential climate variable: Precipitation
- temporal coverage start: 1980-01-01
- temporal coverage end: ongoing
- processing level: Level 4
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Climate Data Archive Center
- preservation priority: Medium

**R\* vulnerability: 35.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-07-14, confidence High.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.35 (from R* score 35.0); risk-weighted 0.0.

Links (10):
- Dataset DSPR (`ds-gauge-daily`): this → is based on; other → validates as validation [low dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → is based on; other → validates as validation [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Funding source Algorithm Development Research Grant (`fund-univ`): this → requires funding; other → funds dataset; this → depends on [unstated dependency]
- Organization CCP (`org-ccp`): this → secondary archive
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person Cloud and Portal Engineer (P-04) (`p-04`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → depends on as data manager [helpful dependency]
- Person Reanalysis Evaluation Scientist (P-18) (`p-18`): this → creator; this → requires person; other → critical to dataset; this → depends on as pi [important dependency]
- System COS (`sys-cloud`): this → requires system; this → requires as storage [critical dependency]
- System CDP (`sys-portal`): this → requires system; this → depends on as distribution [important dependency]
