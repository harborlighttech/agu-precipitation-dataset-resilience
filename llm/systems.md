# Systems (8)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Deep Archive Tape Library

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

## Climate Record Production Pipeline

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
- Dataset SPDI (`ds-drought`): other → required systems; other → requires [critical dependency]
- Dataset GDP-CDR (`ds-global-daily`): other → required systems; other → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → required systems; other → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → funding source; other → systems
- Organization CDAC (`org-cdac`): this → owner organization; this → operator organization
- Person CDR Production Lead (P-02) (`p-02`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): other → downstream systems; this → upstream systems; this → requires [high dependency]
- System SDDS (`sys-satdist`): other → downstream systems; this → upstream systems; this → requires [high dependency]

## Cloud Object Store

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

## Gauge Ingest and Quality Control System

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

Criticality: 11 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), SDSD (`ds-site-dsd`)); 5 direct dependent(s); chance of failure 0.70 (from risk level high); risk-weighted 7.7.

Links (9):
- Dataset DSPR (`ds-gauge-daily`): other → required systems; other → requires [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → required systems; other → requires [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → required systems; other → requires [critical dependency]
- Dataset RGMH (`ds-radar-gauge`): other → required systems
- Funding source Cooperative Observer Network Program (`fund-coop`): this → funding source; other → systems
- Organization NWRC (`org-nwrc`): this → owner organization; this → operator organization
- Person Gauge QC Lead (P-11) (`p-11`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → downstream systems; other → upstream systems; other → requires [high dependency]
- System RMQS (`sys-mosaic`): this → downstream systems; other → upstream systems; other → requires [high dependency]

## Radar Mosaic and QPE System

- id: `sys-mosaic`
- type: System (Processing System)
- short name: RMQS
- description: Synthetic system: Radar Mosaic and QPE System.
- status: Operational
- deployment: Cloud
- overall risk level: Critical
- single point of failure: Yes
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 3 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), SDSD (`ds-site-dsd`)); 3 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 2.7.

Links (7):
- Dataset RGMH (`ds-radar-gauge`): other → required systems; other → requires [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → required systems; other → requires [critical dependency]
- Dataset SDSD (`ds-site-dsd`): other → required systems; other → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → funding source; other → systems
- Organization HMRL (`org-hmrl`): this → owner organization; this → operator organization
- Person Mosaic System Developer (P-14) (`p-14`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): other → downstream systems; this → upstream systems; this → requires [high dependency]

## Climate Data Portal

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

## Satellite Data Distribution Service

- id: `sys-satdist`
- type: System (Distribution System)
- short name: SDDS
- description: Synthetic system: Satellite Data Distribution Service.
- status: Deprecated
- deployment: Cloud
- overall risk level: Low
- single point of failure: No
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 2 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 0.9.

Links (11):
- Dataset GEO-IR (`ds-geo-ir`): other → required systems; other → requires [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → required systems
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required systems
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required systems
- Funding source International Mission Partnership Agreement (`fund-intl`): other → systems
- Funding source Algorithm Development Research Grant (`fund-univ`): other → systems
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → funding source; other → systems
- Organization SAOC (`org-saoc`): this → owner organization; this → operator organization
- Person Distribution Service Manager (P-08) (`p-08`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → downstream systems; other → upstream systems; other → requires [high dependency]
- System SPPS (`sys-satproc`): other → downstream systems; this → upstream systems; this → requires [high dependency]

## Satellite Precipitation Processing System

- id: `sys-satproc`
- type: System (Processing System)
- short name: SPPS
- description: Synthetic system: Satellite Precipitation Processing System.
- status: Deprecated
- deployment: Hybrid
- overall risk level: Critical
- single point of failure: No
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 4 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 7.2.

Links (9):
- Dataset MSMP (`ds-sat-merged`): other → required systems; other → requires [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required systems; other → requires [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required systems; other → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): other → systems
- Funding source Algorithm Development Research Grant (`fund-univ`): other → systems
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → funding source; other → systems
- Organization SAOC (`org-saoc`): this → owner organization; this → operator organization
- Person Processing System Engineer (P-07) (`p-07`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System SDDS (`sys-satdist`): this → downstream systems; other → upstream systems; other → requires [high dependency]
