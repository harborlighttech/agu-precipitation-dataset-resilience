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

Criticality: 1 dataset(s) downstream (RRPF (`ds-reanalysis`)); 2 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 0.9.

Links (7):
- Dataset GDP-CDR (`ds-global-daily`): other → required systems
- Dataset RRPF (`ds-reanalysis`): other → required systems; other → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funding source
- Organization CCP (`org-ccp`): this → owner organization; this → operator organization
- Person Cloud and Portal Engineer (P-04) (`p-04`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System DATL (`sys-archive`): other → downstream systems; this → upstream systems; this → requires [high dependency]
- System CDP (`sys-portal`): this → downstream systems; other → upstream systems; other → requires [high dependency]
