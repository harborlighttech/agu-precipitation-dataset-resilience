> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Deep Archive Tape Library

- id: `sys-archive`
- type: System (Archive)
- short name: DATL
- description: Synthetic system: Deep Archive Tape Library.
- status: Operational
- deployment: On-premises
- overall risk level: Medium
- single point of failure: Yes
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 1 dataset(s) downstream (RRPF (`ds-reanalysis`)); 1 direct dependent(s); chance of failure 0.40 (from risk level medium); risk-weighted 0.4.

Links (6):
- Dataset DSPR (`ds-gauge-daily`): other → required systems
- Dataset GMP-CDR (`ds-global-monthly`): other → required systems
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funding source; other → systems
- Organization CDAC (`org-cdac`): this → owner organization; this → operator organization
- Person Archive Manager (P-03) (`p-03`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System COS (`sys-cloud`): this → downstream systems; other → upstream systems; other → requires [high dependency]
