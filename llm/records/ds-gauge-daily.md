> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Daily Station Precipitation Record

- id: `ds-gauge-daily`
- type: Dataset (Observation)
- short name: DSPR
- description: Synthetic dataset for testing: Daily Station Precipitation Record.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-006
- landing page: https://example.org/ds-gauge-daily
- essential climate variable: Precipitation
- temporal coverage start: 1895-01-01
- temporal coverage end: ongoing
- processing level: QC
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 78.5 of 100** (higher = more vulnerable); assessor's risk level: Critical; assessed 2025-08-11, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 100 | 0.4 | 40.0 | irreplaceable record, critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | retirement eligible, undocumented knowledge |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 35 | 0.1 | 3.5 | poor documentation, bit rot evidence |

Single points of failure recorded: Person: Gauge Network Coordinator holds undocumented processing knowledge.

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.79 (from R* score 78.5); risk-weighted 4.7.

Links (12):
- Dataset HSPO (`ds-gauge-hourly`): this → is based on; this → was derived from; this → requires as source [high dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → is based on; other → was derived from; other → requires as source [critical dependency]
- Dataset RRPF (`ds-reanalysis`): other → is based on; this → validates as validation [low dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Instrument TBG (`ins-tbg`): this → measurement technique; other → produces dataset
- Instrument WGG (`ins-wgg`): this → measurement technique; other → produces dataset
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization
- Person Gauge Network Coordinator (P-10) (`p-10`): this → creator; this → requires person; other → critical to dataset; this → requires as pi [critical dependency]
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → requires as qc lead [critical dependency]
- System DATL (`sys-archive`): this → requires system; this → depends on as archive [important dependency]
- System GIQC (`sys-gaugeqc`): this → requires system; this → requires as processing [critical dependency]
