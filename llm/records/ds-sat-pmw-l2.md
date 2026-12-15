> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Passive Microwave Precipitation Retrievals, Level 2

- id: `ds-sat-pmw-l2`
- type: Dataset (Product)
- short name: PMW-L2
- description: Synthetic dataset for testing: Passive Microwave Precipitation Retrievals, Level 2.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-002
- landing page: https://example.org/ds-sat-pmw-l2
- essential climate variable: Precipitation
- temporal coverage start: 1998-01-01
- temporal coverage end: ongoing
- processing level: Level 2
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Satellite Applications and Observation Center
- preservation priority: Medium

**R\* vulnerability: 38.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2026-05-02, confidence High.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Radiometer Calibration Specialist holds undocumented processing knowledge.

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.39 (from R* score 38.5); risk-weighted 1.9.

Links (13):
- Dataset MSMP (`ds-sat-merged`): other → is based on; other → was derived from; other → requires as source [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): this → is based on; other → calibrates as calibration [critical dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → requires funding; other → funds dataset; other → funds [critical dependency]
- Funding source Algorithm Development Research Grant (`fund-univ`): this → requires funding; other → funds dataset; this → depends on [unstated dependency]
- Instrument MWI (`ins-mwi`): this → measurement technique; other → produces dataset
- Instrument MWS (`ins-mws`): this → measurement technique; other → produces dataset
- Organization CCP (`org-ccp`): this → secondary archive
- Organization IPMO (`org-ipmo`): this → international partner
- Organization SAOC (`org-saoc`): this → responsible organization; this → primary archive
- Person Processing System Engineer (P-07) (`p-07`): this → data steward; this → requires person; this → record created by; this → record modified by; this → author; other → critical to dataset; this → depends on as data manager [important dependency]
- Person Radiometer Calibration Specialist (P-09) (`p-09`): this → creator; this → requires person; other → critical to dataset; this → requires as calibration specialist [critical dependency]
- System SDDS (`sys-satdist`): this → requires system; this → depends on as distribution [important dependency]
- System SPPS (`sys-satproc`): this → requires system; this → requires as processing [critical dependency]
