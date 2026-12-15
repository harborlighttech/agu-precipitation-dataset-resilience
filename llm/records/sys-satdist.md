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

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 5 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 1.2.

Links (11):
- Dataset GEO-IR (`ds-geo-ir`): other → requires system; other → requires as distribution [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → requires system; other → depends on as distribution [important dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → requires system; other → depends on as distribution [important dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → requires system; other → depends on as distribution [important dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): other → funds system
- Funding source Algorithm Development Research Grant (`fund-univ`): other → funds system
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → funder; other → funds system
- Organization SAOC (`org-saoc`): this → publisher; this → provider
- Person Distribution Service Manager (P-08) (`p-08`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → downstream system; other → upstream system; other → requires [high dependency]
- System SPPS (`sys-satproc`): other → downstream system; this → upstream system; this → requires [high dependency]
