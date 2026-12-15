> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Satellite Data Distribution Service

- id: `sys-satdist`
- type: System (Distribution System)
- short name: SDDS
- description: Synthetic system: Satellite Data Distribution Service.
- status: Deprecated
- deployment: Cloud
- overall risk level: Low
- single point of failure: No
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 2 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 0.9.

Links (11):
- Dataset GEO-IR (`ds-geo-ir`): other → required systems; other → requires [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → required systems
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required systems
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required systems
- Funding source International Mission Partnership Agreement (`fund-intl`): other → systems
- Funding source Algorithm Development Research Grant (`fund-univ`): other → systems
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → funding source; other → systems
- Organization SAOC (`org-saoc`): this → owner organization; this → operator organization
- Person Distribution Service Manager (P-08) (`p-08`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → downstream systems; other → upstream systems; other → requires [high dependency]
- System SPPS (`sys-satproc`): other → downstream systems; this → upstream systems; this → requires [high dependency]
