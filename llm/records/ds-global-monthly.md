> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Global Monthly Precipitation Climate Data Record

- id: `ds-global-monthly`
- type: Dataset (Product)
- short name: GMP-CDR
- description: Synthetic dataset for testing: Global Monthly Precipitation Climate Data Record.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-011
- landing page: https://example.org/ds-global-monthly
- essential climate variable: Precipitation
- temporal coverage start: 1979-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Climate Data Archive Center
- preservation priority: High

**R\* vulnerability: 54.0 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2025-05-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 70 | 0.4 | 28.0 | critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 60 | 0.3 | 18.0 | no succession plan, retirement eligible |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Single points of failure recorded: Person: CDR Principal Investigator holds undocumented processing knowledge; Person: CDR Production Lead holds undocumented processing knowledge.

Criticality: 3 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), RRPF (`ds-reanalysis`)); 3 direct dependent(s); chance of failure 0.54 (from R* score 54.0); risk-weighted 1.6.

Links (15):
- Dataset SPDI (`ds-drought`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GDP-CDR (`ds-global-daily`): other → input datasets; this → calibrates [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [high dependency]
- Dataset MSMP (`ds-sat-merged`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset RRPF (`ds-reanalysis`): other → input datasets; this → validates [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person CDR Principal Investigator (P-01) (`p-01`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person CDR Production Lead (P-02) (`p-02`): this → required people; other → critical datasets; this → requires [critical dependency]
- Person Archive Manager (P-03) (`p-03`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System DATL (`sys-archive`): this → required systems
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System CDP (`sys-portal`): this → required systems
