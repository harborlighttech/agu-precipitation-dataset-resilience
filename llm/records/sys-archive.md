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

Criticality: 7 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.40 (from risk level medium); risk-weighted 2.8.

Links (6):
- Dataset DSPR (`ds-gauge-daily`): other → requires system; other → depends on as archive [important dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → requires system; other → depends on as archive [important dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funder; other → funds system
- Organization CDAC (`org-cdac`): this → publisher; this → provider
- Person Archive Manager (P-03) (`p-03`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System COS (`sys-cloud`): this → downstream system; other → upstream system; other → requires [high dependency]
