> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Standardized Precipitation Drought Index

- id: `ds-drought`
- type: Dataset (Derived)
- short name: SPDI
- description: Synthetic dataset for testing: Standardized Precipitation Drought Index.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-014
- landing page: https://example.org/ds-drought
- essential climate variable: Precipitation
- temporal coverage start: 1950-01-01
- temporal coverage end: ongoing
- processing level: Derived
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Climate Data Archive Center
- preservation priority: Medium

**R\* vulnerability: 31.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2025-06-19, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Drought Products Analyst holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.31 (from R* score 31.0); risk-weighted 0.0.

Links (8):
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; this → derived from; this → requires [high dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person Drought Products Analyst (P-16) (`p-16`): this → data steward; this → data producer; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System CDP (`sys-portal`): this → required systems
