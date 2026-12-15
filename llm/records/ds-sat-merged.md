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
- Dataset GMP-CDR (`ds-global-monthly`): other → is based on; other → was derived from; other → requires as source [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): this → is based on; other → calibrates as calibration [high dependency]
- Dataset GEO-IR (`ds-geo-ir`): this → is based on; this → was derived from; this → requires as source [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): this → is based on; this → was derived from; this → requires as source [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → requires funding; other → funds dataset; this → depends on [unstated dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archive
- Organization IPMO (`org-ipmo`): this → international partner
- Organization SAOC (`org-saoc`): this → responsible organization; this → primary archive
- Person Mission Project Scientist (P-05) (`p-05`): this → requires person; other → critical to dataset; this → depends on as co-i [important dependency]
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → creator; this → requires person; other → critical to dataset; this → requires as pi [critical dependency]
- Person International Data Liaison (P-17) (`p-17`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → depends on as data manager [helpful dependency]
- System SDDS (`sys-satdist`): this → requires system; this → depends on as distribution [important dependency]
- System SPPS (`sys-satproc`): this → requires system; this → requires as processing [critical dependency]
