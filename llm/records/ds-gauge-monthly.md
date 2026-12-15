> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Gridded Monthly Gauge Analysis

- id: `ds-gauge-monthly`
- type: Dataset (Derived)
- short name: GMGA
- description: Synthetic dataset for testing: Gridded Monthly Gauge Analysis.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-007
- landing page: https://example.org/ds-gauge-monthly
- essential climate variable: Precipitation
- temporal coverage start: 1901-01-01
- temporal coverage end: ongoing
- processing level: Gridded
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 65.0 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2023-10-07, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 70 | 0.4 | 28.0 | critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Gridded Analysis Scientist holds undocumented processing knowledge.

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.65 (from R* score 65.0); risk-weighted 3.2.

Links (11):
- Dataset SPDI (`ds-drought`): other → is based on; other → was derived from; other → requires as source [high dependency]
- Dataset DSPR (`ds-gauge-daily`): this → is based on; this → was derived from; this → requires as source [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → is based on; other → was derived from; other → requires as source [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → is based on; this → calibrates as calibration [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → requires funding; other → funds dataset; this → depends on [unstated dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → depends on as qc lead [important dependency]
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → creator; this → requires person; other → critical to dataset; this → requires as pi [critical dependency]
- System GIQC (`sys-gaugeqc`): this → requires system; this → requires as processing [critical dependency]
