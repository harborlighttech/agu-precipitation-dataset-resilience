# Funding sources (6)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Climate Data Record Sustainment Program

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

## Cooperative Observer Network Program

- id: `fund-coop`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Cooperative Observer Network Program.
- funding type: Contract
- stability: At risk
- political sensitivity: Medium
- end date: 2022-12-28

Criticality: 9 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.80 (from funding at risk); risk-weighted 7.2.

Links (8):
- Dataset DSPR (`ds-gauge-daily`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → required funding; this → datasets; this → funds [critical dependency]
- Organization NWRC (`org-nwrc`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person Gauge Network Coordinator (P-10) (`p-10`): this → people
- Person Gauge QC Lead (P-11) (`p-11`): this → people
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → people
- System GIQC (`sys-gaugeqc`): other → funding source; this → systems

## International Mission Partnership Agreement

- id: `fund-intl`
- type: Funding source (International agreement)
- description: Synthetic funding line: International Mission Partnership Agreement.
- funding type: Contract
- stability: Uncertain
- political sensitivity: High
- end date: 2026-07-21

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.50 (from funding uncertain); risk-weighted 0.0.

Links (10):
- Dataset MSMP (`ds-sat-merged`): other → required funding; this → datasets
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required funding; this → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): other → alternative funding sources; this → alternative funding sources
- Organization IPMO (`org-ipmo`): this → funding agency
- Organization SAOC (`org-saoc`): this → primary recipient; this → amount allocations
- Person Mission Project Scientist (P-05) (`p-05`): this → people
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → people
- Person Processing System Engineer (P-07) (`p-07`): this → people
- System SDDS (`sys-satdist`): this → systems
- System SPPS (`sys-satproc`): this → systems

## Precipitation Mission Operations Appropriation

- id: `fund-mission`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Precipitation Mission Operations Appropriation.
- funding type: Cooperative agreement
- stability: Stable
- political sensitivity: Low
- end date: 2026-01-02

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 4 direct dependent(s); chance of failure 0.15 (from funding stable); risk-weighted 1.2.

Links (12):
- Dataset GEO-IR (`ds-geo-ir`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required funding; this → datasets; this → funds [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → alternative funding sources; other → alternative funding sources
- Funding source Algorithm Development Research Grant (`fund-univ`): other → alternative funding sources
- Organization SAOC (`org-saoc`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person Mission Project Scientist (P-05) (`p-05`): this → people
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → people
- Person Processing System Engineer (P-07) (`p-07`): this → people
- System SDDS (`sys-satdist`): other → funding source; this → systems
- System SPPS (`sys-satproc`): other → funding source; this → systems

## Radar Operations and Research Line

- id: `fund-radar`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Radar Operations and Research Line.
- funding type: Appropriation
- stability: Stable
- political sensitivity: Medium
- end date: 2024-10-09

Criticality: 3 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), SDSD (`ds-site-dsd`)); 3 direct dependent(s); chance of failure 0.15 (from funding stable); risk-weighted 0.4.

Links (9):
- Dataset RGMH (`ds-radar-gauge`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset SDSD (`ds-site-dsd`): other → required funding; this → datasets; this → funds [critical dependency]
- Organization ARMF (`org-armf`): other → primary funding source
- Organization HMRL (`org-hmrl`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person Radar QPE Scientist (P-13) (`p-13`): this → people
- Person Mosaic System Developer (P-14) (`p-14`): this → people
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → people
- System RMQS (`sys-mosaic`): other → funding source; this → systems

## Algorithm Development Research Grant

- id: `fund-univ`
- type: Funding source (Grant)
- description: Synthetic funding line: Algorithm Development Research Grant.
- funding type: Appropriation
- stability: At risk
- political sensitivity: High
- end date: 2024-07-06

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.80 (from funding at risk); risk-weighted 0.0.

Links (11):
- Dataset RRPF (`ds-reanalysis`): other → required funding; this → datasets
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required funding; this → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → alternative funding sources
- Organization SAOC (`org-saoc`): this → funding agency
- Organization IPMO (`org-ipmo`): other → primary funding source
- Organization USRI (`org-usri`): other → primary funding source; this → primary recipient; this → amount allocations
- Person Mission Project Scientist (P-05) (`p-05`): this → people
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → people
- Person Processing System Engineer (P-07) (`p-07`): this → people
- System SDDS (`sys-satdist`): this → systems
- System SPPS (`sys-satproc`): this → systems
