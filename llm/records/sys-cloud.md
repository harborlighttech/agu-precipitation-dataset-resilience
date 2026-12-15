> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Cloud Object Store

- id: `sys-cloud`
- type: System (Storage System)
- short name: COS
- description: Synthetic system: Cloud Object Store.
- status: Development
- deployment: Cloud
- overall risk level: Critical
- single point of failure: No
- disaster recovery plan: No
- replacement identified: No

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 3 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 3.6.

Links (7):
- Dataset GDP-CDR (`ds-global-daily`): other → requires system; other → depends on as storage [important dependency]
- Dataset RRPF (`ds-reanalysis`): other → requires system; other → requires as storage [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funder
- Organization CCP (`org-ccp`): this → publisher; this → provider
- Person Cloud and Portal Engineer (P-04) (`p-04`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System DATL (`sys-archive`): other → downstream system; this → upstream system; this → requires [high dependency]
- System CDP (`sys-portal`): this → downstream system; other → upstream system; other → requires [high dependency]
