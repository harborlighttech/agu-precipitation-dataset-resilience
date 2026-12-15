> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Climate Data Record Sustainment Program

- id: `fund-cdr`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Climate Data Record Sustainment Program.
- funding type: Contract
- stability: Uncertain
- political sensitivity: Low
- end date: 2025-06-18

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 4 direct dependent(s); chance of failure 0.50 (from funding uncertain); risk-weighted 2.0.

Links (14):
- Dataset SPDI (`ds-drought`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → required funding; this → datasets
- Dataset GDP-CDR (`ds-global-daily`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset RRPF (`ds-reanalysis`): other → required funding; this → datasets; this → funds [critical dependency]
- Organization CCP (`org-ccp`): other → primary funding source
- Organization CDAC (`org-cdac`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person CDR Principal Investigator (P-01) (`p-01`): this → people
- Person CDR Production Lead (P-02) (`p-02`): this → people
- Person Archive Manager (P-03) (`p-03`): this → people
- System DATL (`sys-archive`): other → funding source; this → systems
- System CRPP (`sys-cdr`): other → funding source; this → systems
- System COS (`sys-cloud`): other → funding source
- System CDP (`sys-portal`): other → funding source
