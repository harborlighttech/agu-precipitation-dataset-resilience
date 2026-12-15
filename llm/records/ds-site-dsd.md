> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Supersite Drop Size Distribution Record

- id: `ds-site-dsd`
- type: Dataset (Observation)
- short name: SDSD
- description: Synthetic dataset for testing: Supersite Drop Size Distribution Record.
- primary agency: DOE
- division: Atmospheric Measurement Facility
- DOI: https://doi.org/10.5555/syn-precip-010
- landing page: https://example.org/ds-site-dsd
- essential climate variable: Precipitation
- temporal coverage start: 2006-01-01
- temporal coverage end: ongoing
- processing level: Calibrated
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Atmospheric Measurement Facility
- preservation priority: High

**R\* vulnerability: 59.5 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2024-03-10, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 60 | 0.4 | 24.0 | irreplaceable record, sole authoritative source, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | backup verification, disaster recovery testing, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 50 | 0.1 | 5.0 | format obsolescence, no archival plan |

Single points of failure recorded: Person: Supersite Instrument Mentor holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.59 (from R* score 59.5); risk-weighted 0.0.

Links (6):
- Dataset RQPE (`ds-radar-qpe`): other → is based on; this → validates as validation [low dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Instrument DSD (`ins-dsd`): this → measurement technique; other → produces dataset
- Organization ARMF (`org-armf`): this → responsible organization; this → primary archive
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → data steward; this → creator; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → requires as pi [critical dependency]
- System RMQS (`sys-mosaic`): this → requires system; this → requires as processing [critical dependency]
