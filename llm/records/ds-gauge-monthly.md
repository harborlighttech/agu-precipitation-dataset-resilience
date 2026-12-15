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
- Dataset SPDI (`ds-drought`): other → input datasets; other → derived from; other → requires [high dependency]
- Dataset DSPR (`ds-gauge-daily`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → input datasets; this → calibrates [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets
- Funding source Cooperative Observer Network Program (`fund-coop`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): this → required systems; this → requires [critical dependency]
