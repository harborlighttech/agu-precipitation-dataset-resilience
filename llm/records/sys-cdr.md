> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Climate Record Production Pipeline

- id: `sys-cdr`
- type: System (Processing System)
- short name: CRPP
- description: Synthetic system: Climate Record Production Pipeline.
- status: Decommissioned
- deployment: Hybrid
- overall risk level: Medium
- single point of failure: Yes
- disaster recovery plan: No
- replacement identified: No

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 3 direct dependent(s); chance of failure 0.40 (from risk level medium); risk-weighted 1.6.

Links (8):
- Dataset SPDI (`ds-drought`): other → requires system; other → requires as processing [critical dependency]
- Dataset GDP-CDR (`ds-global-daily`): other → requires system; other → requires as processing [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → requires system; other → requires as processing [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funder; other → funds system
- Organization CDAC (`org-cdac`): this → publisher; this → provider
- Person CDR Production Lead (P-02) (`p-02`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): other → downstream system; this → upstream system; this → requires [high dependency]
- System SDDS (`sys-satdist`): other → downstream system; this → upstream system; this → requires [high dependency]
