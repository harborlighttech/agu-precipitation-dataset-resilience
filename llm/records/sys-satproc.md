> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Satellite Precipitation Processing System

- id: `sys-satproc`
- type: System (Processing System)
- short name: SPPS
- description: Synthetic system: Satellite Precipitation Processing System.
- status: Deprecated
- deployment: Hybrid
- overall risk level: Critical
- single point of failure: No
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 4 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 7.2.

Links (9):
- Dataset MSMP (`ds-sat-merged`): other → required systems; other → requires [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required systems; other → requires [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required systems; other → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): other → systems
- Funding source Algorithm Development Research Grant (`fund-univ`): other → systems
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → funding source; other → systems
- Organization SAOC (`org-saoc`): this → owner organization; this → operator organization
- Person Processing System Engineer (P-07) (`p-07`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System SDDS (`sys-satdist`): this → downstream systems; other → upstream systems; other → requires [high dependency]
