> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Climate Data Portal

- id: `sys-portal`
- type: System (Distribution System)
- short name: CDP
- description: Synthetic system: Climate Data Portal.
- status: Development
- deployment: Hybrid
- overall risk level: Critical
- single point of failure: Yes
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 0.0.

Links (8):
- Dataset SPDI (`ds-drought`): other → required systems
- Dataset GDP-CDR (`ds-global-daily`): other → required systems
- Dataset GMP-CDR (`ds-global-monthly`): other → required systems
- Dataset RRPF (`ds-reanalysis`): other → required systems
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funding source
- Organization CDAC (`org-cdac`): this → owner organization; this → operator organization
- Person Cloud and Portal Engineer (P-04) (`p-04`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System COS (`sys-cloud`): other → downstream systems; this → upstream systems; this → requires [high dependency]
