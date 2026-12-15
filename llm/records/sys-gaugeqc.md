> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Gauge Ingest and Quality Control System

- id: `sys-gaugeqc`
- type: System (Processing System)
- short name: GIQC
- description: Synthetic system: Gauge Ingest and Quality Control System.
- status: Testing
- deployment: On-premises
- overall risk level: High
- single point of failure: Yes
- disaster recovery plan: No
- replacement identified: No

Criticality: 11 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), SDSD (`ds-site-dsd`)); 6 direct dependent(s); chance of failure 0.70 (from risk level high); risk-weighted 7.7.

Links (9):
- Dataset DSPR (`ds-gauge-daily`): other → requires system; other → requires as processing [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → requires system; other → requires as processing [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → requires system; other → requires as processing [critical dependency]
- Dataset RGMH (`ds-radar-gauge`): other → requires system; other → depends on as processing [important dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → funder; other → funds system
- Organization NWRC (`org-nwrc`): this → publisher; this → provider
- Person Gauge QC Lead (P-11) (`p-11`): other → critical to system; this → maintainer; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → downstream system; other → upstream system; other → requires [high dependency]
- System RMQS (`sys-mosaic`): this → downstream system; other → upstream system; other → requires [high dependency]
