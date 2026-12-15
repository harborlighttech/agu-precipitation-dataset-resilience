> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Radar Quantitative Precipitation Estimates

- id: `ds-radar-qpe`
- type: Dataset (Product)
- short name: RQPE
- description: Synthetic dataset for testing: Radar Quantitative Precipitation Estimates.
- primary agency: NOAA
- division: Hydrometeorological Research Laboratory
- DOI: https://doi.org/10.5555/syn-precip-008
- landing page: https://example.org/ds-radar-qpe
- essential climate variable: Precipitation
- temporal coverage start: 2001-01-01
- temporal coverage end: ongoing
- processing level: Level 2
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Hydrometeorological Research Laboratory
- preservation priority: Medium

**R\* vulnerability: 39.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2023-04-09, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 45 | 0.4 | 18.0 | sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 15 | 0.3 | 4.5 | single point of failure |
| Repository resilience (RRS), higher is better | 40 | 0.2 | 12.0 | backup verification, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 45 | 0.1 | 4.5 | no archival plan, poor documentation |

Criticality: 1 dataset(s) downstream (RGMH (`ds-radar-gauge`)); 1 direct dependent(s); chance of failure 0.39 (from R* score 39.0); risk-weighted 0.4.

Links (8):
- Dataset RGMH (`ds-radar-gauge`): other → is based on; other → was derived from; other → requires as source [critical dependency]
- Dataset SDSD (`ds-site-dsd`): this → is based on; other → validates as validation [low dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Instrument SBR (`ins-sbr`): this → measurement technique; other → produces dataset
- Organization HMRL (`org-hmrl`): this → responsible organization; this → primary archive
- Person Radar QPE Scientist (P-13) (`p-13`): this → creator; this → requires person; other → critical to dataset; this → requires as pi [critical dependency]
- Person Mosaic System Developer (P-14) (`p-14`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → depends on as data manager [important dependency]
- System RMQS (`sys-mosaic`): this → requires system; this → requires as processing [critical dependency]
