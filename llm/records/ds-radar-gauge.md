> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Radar-Gauge Merged Hourly Precipitation

- id: `ds-radar-gauge`
- type: Dataset (Product)
- short name: RGMH
- description: Synthetic dataset for testing: Radar-Gauge Merged Hourly Precipitation.
- primary agency: NOAA
- division: Hydrometeorological Research Laboratory
- DOI: https://doi.org/10.5555/syn-precip-009
- landing page: https://example.org/ds-radar-gauge
- essential climate variable: Precipitation
- temporal coverage start: 2002-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Hydrometeorological Research Laboratory
- preservation priority: Medium

**R\* vulnerability: 28.5 of 100** (higher = more vulnerable); assessor's risk level: Low; assessed 2023-07-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 45 | 0.4 | 18.0 | sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 0 | 0.3 | 0.0 | none |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | backup verification, disaster recovery testing, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 25 | 0.1 | 2.5 | no archival plan |

Single points of failure recorded: Person: Mosaic System Developer holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.28 (from R* score 28.5); risk-weighted 0.0.

Links (8):
- Dataset HSPO (`ds-gauge-hourly`): this → input datasets; other → calibrates [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization HMRL (`org-hmrl`): this → responsible organization; this → primary archive
- Person Radar QPE Scientist (P-13) (`p-13`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Mosaic System Developer (P-14) (`p-14`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): this → required systems
- System RMQS (`sys-mosaic`): this → required systems; this → requires [critical dependency]
