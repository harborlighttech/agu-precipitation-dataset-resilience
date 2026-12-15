> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Hourly Station Precipitation Observations

- id: `ds-gauge-hourly`
- type: Dataset (Observation)
- short name: HSPO
- description: Synthetic dataset for testing: Hourly Station Precipitation Observations.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-005
- landing page: https://example.org/ds-gauge-hourly
- essential climate variable: Precipitation
- temporal coverage start: 1948-01-01
- temporal coverage end: ongoing
- processing level: QC
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 79.5 of 100** (higher = more vulnerable); assessor's risk level: Critical; assessed 2026-07-25, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 100 | 0.4 | 40.0 | irreplaceable record, critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | retirement eligible, undocumented knowledge |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 45 | 0.1 | 4.5 | format obsolescence, poor documentation |

Single points of failure recorded: Person: Gauge Network Coordinator holds undocumented processing knowledge.

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 2 direct dependent(s); chance of failure 0.80 (from R* score 79.5); risk-weighted 6.4.

Links (9):
- Dataset DSPR (`ds-gauge-daily`): other → is based on; other → was derived from; other → requires as source [high dependency]
- Dataset RGMH (`ds-radar-gauge`): other → is based on; this → calibrates as calibration [critical dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Instrument TBG (`ins-tbg`): this → measurement technique; other → produces dataset
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization
- Person Gauge Network Coordinator (P-10) (`p-10`): this → creator; this → requires person; other → critical to dataset; this → requires as pi [critical dependency]
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → requires as qc lead [critical dependency]
- System GIQC (`sys-gaugeqc`): this → requires system; this → requires as processing [critical dependency]
