> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Cooperative Observer Network Program

- id: `fund-coop`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Cooperative Observer Network Program.
- funding type: Contract
- stability: At risk
- political sensitivity: Medium
- end date: 2022-12-28

Criticality: 9 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.80 (from funding at risk); risk-weighted 7.2.

Links (8):
- Dataset DSPR (`ds-gauge-daily`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Organization NWRC (`org-nwrc`): other → funder; this → funding agency; this → primary recipient; this → allocation recipient
- Person Gauge Network Coordinator (P-10) (`p-10`): this → funds person
- Person Gauge QC Lead (P-11) (`p-11`): this → funds person
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → funds person
- System GIQC (`sys-gaugeqc`): other → funder; this → funds system
