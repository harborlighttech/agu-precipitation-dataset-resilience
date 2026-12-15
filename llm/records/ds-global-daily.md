> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Global Daily Precipitation Climate Data Record

- id: `ds-global-daily`
- type: Dataset (Product)
- short name: GDP-CDR
- description: Synthetic dataset for testing: Global Daily Precipitation Climate Data Record.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-012
- landing page: https://example.org/ds-global-daily
- essential climate variable: Precipitation
- temporal coverage start: 1996-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Climate Data Archive Center
- preservation priority: High

**R\* vulnerability: 42.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-10-24, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: CDR Principal Investigator holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.42 (from R* score 42.5); risk-weighted 0.0.

Links (10):
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → input datasets; other → calibrates [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person CDR Principal Investigator (P-01) (`p-01`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person CDR Production Lead (P-02) (`p-02`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System COS (`sys-cloud`): this → required systems
- System CDP (`sys-portal`): this → required systems
