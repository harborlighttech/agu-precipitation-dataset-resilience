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

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 4 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 3.6.

Links (8):
- Dataset SPDI (`ds-drought`): other → requires system; other → depends on as distribution [important dependency]
- Dataset GDP-CDR (`ds-global-daily`): other → requires system; other → depends on as distribution [important dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → requires system; other → depends on as distribution [important dependency]
- Dataset RRPF (`ds-reanalysis`): other → requires system; other → depends on as distribution [important dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funder
- Organization CDAC (`org-cdac`): this → publisher; this → provider
- Person Cloud and Portal Engineer (P-04) (`p-04`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System COS (`sys-cloud`): other → downstream system; this → upstream system; this → requires [high dependency]
