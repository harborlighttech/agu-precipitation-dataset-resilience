# Organizations (8)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Atmospheric Measurement Facility

- id: `org-armf`
- type: Organization (Federal Agency)
- short name: ARMF
- description: Synthetic organization: Atmospheric Measurement Facility.
- parent agency: DOE
- federal agency: Yes
- funding stability: At risk
- organizational risk level: Low

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 0.0.

Links (6):
- Dataset SDSD (`ds-site-dsd`): other → responsible organization; other → operator; other → primary archive
- Funding source Radar Operations and Research Line (`fund-radar`): this → primary funding source
- Instrument DSD (`ins-dsd`): other → calibration facility
- Organization HMRL (`org-hmrl`): other → domestic partners; other → mous; this → domestic partners; this → mous
- Person Supersite Instrument Mentor (P-15) (`p-15`): other → primary employer
- Platform Southern Plains Supersite (`pf-site`): other → owner; other → operator

## Commercial Cloud Provider

- id: `org-ccp`
- type: Organization (Private)
- short name: CCP
- description: Synthetic organization: Commercial Cloud Provider.
- federal agency: No
- funding stability: Stable
- organizational risk level: High

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.70 (from risk level high); risk-weighted 0.0.

Links (11):
- Dataset SPDI (`ds-drought`): other → secondary archives
- Dataset GEO-IR (`ds-geo-ir`): other → secondary archives
- Dataset GDP-CDR (`ds-global-daily`): other → secondary archives
- Dataset GMP-CDR (`ds-global-monthly`): other → secondary archives
- Dataset RRPF (`ds-reanalysis`): other → secondary archives
- Dataset MSMP (`ds-sat-merged`): other → secondary archives
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → secondary archives
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → secondary archives
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → primary funding source
- Organization CDAC (`org-cdac`): other → domestic partners; other → mous; this → domestic partners; this → mous
- System COS (`sys-cloud`): other → owner organization; other → operator organization

## Climate Data Archive Center

- id: `org-cdac`
- type: Organization (Federal Agency)
- short name: CDAC
- description: Synthetic organization: Climate Data Archive Center.
- parent agency: NOAA
- federal agency: Yes
- funding stability: At risk
- organizational risk level: Medium

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.40 (from risk level medium); risk-weighted 0.0.

Links (17):
- Dataset SPDI (`ds-drought`): other → responsible organization; other → primary archive
- Dataset DSPR (`ds-gauge-daily`): other → primary archive
- Dataset HSPO (`ds-gauge-hourly`): other → primary archive
- Dataset GMGA (`ds-gauge-monthly`): other → primary archive
- Dataset GDP-CDR (`ds-global-daily`): other → responsible organization; other → primary archive
- Dataset GMP-CDR (`ds-global-monthly`): other → responsible organization; other → primary archive
- Dataset RRPF (`ds-reanalysis`): other → responsible organization; other → primary archive
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → primary funding source; other → funding agency; other → primary recipient; other → amount allocations
- Organization CCP (`org-ccp`): this → domestic partners; this → mous; other → domestic partners; other → mous
- Person CDR Principal Investigator (P-01) (`p-01`): other → primary employer
- Person CDR Production Lead (P-02) (`p-02`): other → primary employer
- Person Archive Manager (P-03) (`p-03`): other → primary employer
- Person Cloud and Portal Engineer (P-04) (`p-04`): other → primary employer
- Person Drought Products Analyst (P-16) (`p-16`): other → primary employer
- System DATL (`sys-archive`): other → owner organization; other → operator organization
- System CRPP (`sys-cdr`): other → owner organization; other → operator organization
- System CDP (`sys-portal`): other → owner organization; other → operator organization

## Hydrometeorological Research Laboratory

- id: `org-hmrl`
- type: Organization (Federal Agency)
- short name: HMRL
- description: Synthetic organization: Hydrometeorological Research Laboratory.
- parent agency: NOAA
- federal agency: Yes
- funding stability: Uncertain
- organizational risk level: Low

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 0.0.

Links (9):
- Dataset RGMH (`ds-radar-gauge`): other → responsible organization; other → primary archive
- Dataset RQPE (`ds-radar-qpe`): other → responsible organization; other → operator; other → primary archive
- Funding source Radar Operations and Research Line (`fund-radar`): this → primary funding source; other → funding agency; other → primary recipient; other → amount allocations
- Instrument SBR (`ins-sbr`): other → calibration facility
- Organization ARMF (`org-armf`): this → domestic partners; this → mous; other → domestic partners; other → mous
- Person Radar QPE Scientist (P-13) (`p-13`): other → primary employer
- Person Mosaic System Developer (P-14) (`p-14`): other → primary employer
- Platform Weather Radar Network (`pf-radar`): other → owner; other → operator
- System RMQS (`sys-mosaic`): other → owner organization; other → operator organization

## International Precipitation Mission Office

- id: `org-ipmo`
- type: Organization (International)
- short name: IPMO
- description: Synthetic organization: International Precipitation Mission Office.
- federal agency: No
- funding stability: At risk
- organizational risk level: Medium

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.40 (from risk level medium); risk-weighted 0.0.

Links (10):
- Dataset GEO-IR (`ds-geo-ir`): other → international partners
- Dataset MSMP (`ds-sat-merged`): other → international partners
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → operator; other → international partners
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → international partners
- Funding source International Mission Partnership Agreement (`fund-intl`): other → funding agency
- Funding source Algorithm Development Research Grant (`fund-univ`): this → primary funding source
- Organization SAOC (`org-saoc`): other → domestic partners; other → international partners; this → domestic partners; this → mous
- Organization USRI (`org-usri`): other → domestic partners; other → international partners; this → domestic partners
- Person International Data Liaison (P-17) (`p-17`): other → primary employer
- Platform Polar Orbiter B (`pf-polar`): other → owner; other → operator

## National Water Resources Center

- id: `org-nwrc`
- type: Organization (Federal Agency)
- short name: NWRC
- description: Synthetic organization: National Water Resources Center.
- parent agency: USGS
- federal agency: Yes
- funding stability: At risk
- organizational risk level: High

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.70 (from risk level high); risk-weighted 0.0.

Links (11):
- Dataset DSPR (`ds-gauge-daily`): other → responsible organization; other → operator
- Dataset HSPO (`ds-gauge-hourly`): other → responsible organization; other → operator
- Dataset GMGA (`ds-gauge-monthly`): other → responsible organization
- Funding source Cooperative Observer Network Program (`fund-coop`): this → primary funding source; other → funding agency; other → primary recipient; other → amount allocations
- Instrument TBG (`ins-tbg`): other → calibration facility
- Instrument WGG (`ins-wgg`): other → calibration facility
- Person Gauge Network Coordinator (P-10) (`p-10`): other → primary employer
- Person Gauge QC Lead (P-11) (`p-11`): other → primary employer
- Person Gridded Analysis Scientist (P-12) (`p-12`): other → primary employer
- Platform Cooperative Gauge Network (`pf-gauge`): other → owner; other → operator
- System GIQC (`sys-gaugeqc`): other → owner organization; other → operator organization

## Satellite Applications and Observation Center

- id: `org-saoc`
- type: Organization (Federal Agency)
- short name: SAOC
- description: Synthetic organization: Satellite Applications and Observation Center.
- parent agency: NASA
- federal agency: Yes
- funding stability: Stable
- organizational risk level: High

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.70 (from risk level high); risk-weighted 0.0.

Links (17):
- Dataset GEO-IR (`ds-geo-ir`): other → responsible organization; other → operator; other → primary archive
- Dataset MSMP (`ds-sat-merged`): other → responsible organization; other → primary archive
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → responsible organization; other → operator; other → primary archive
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → responsible organization; other → operator; other → primary archive
- Funding source International Mission Partnership Agreement (`fund-intl`): other → primary recipient; other → amount allocations
- Funding source Algorithm Development Research Grant (`fund-univ`): other → funding agency
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → primary funding source; other → funding agency; other → primary recipient; other → amount allocations
- Organization IPMO (`org-ipmo`): this → domestic partners; this → international partners; other → domestic partners; other → mous
- Organization USRI (`org-usri`): this → domestic partners; this → mous; other → domestic partners; other → mous
- Person Mission Project Scientist (P-05) (`p-05`): other → primary employer
- Person Merged Product Algorithm Lead (P-06) (`p-06`): other → primary employer
- Person Processing System Engineer (P-07) (`p-07`): other → primary employer
- Person Distribution Service Manager (P-08) (`p-08`): other → primary employer
- Platform Core Precipitation Observatory (`pf-core`): other → owner; other → operator
- Platform Geostationary Imager East (`pf-geo`): other → owner; other → operator
- System SDDS (`sys-satdist`): other → owner organization; other → operator organization
- System SPPS (`sys-satproc`): other → owner organization; other → operator organization

## University Space Research Institute

- id: `org-usri`
- type: Organization (University)
- short name: USRI
- description: Synthetic organization: University Space Research Institute.
- federal agency: No
- funding stability: At risk
- organizational risk level: Low

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.15 (from risk level low); risk-weighted 0.0.

Links (9):
- Funding source Algorithm Development Research Grant (`fund-univ`): this → primary funding source; other → primary recipient; other → amount allocations
- Instrument DFR (`ins-dfr`): other → calibration facility
- Instrument IRI (`ins-iri`): other → calibration facility
- Instrument MWI (`ins-mwi`): other → calibration facility
- Instrument MWS (`ins-mws`): other → calibration facility
- Organization SAOC (`org-saoc`): other → domestic partners; other → mous; this → domestic partners; this → mous
- Organization IPMO (`org-ipmo`): this → domestic partners; this → international partners; other → domestic partners
- Person Radiometer Calibration Specialist (P-09) (`p-09`): other → primary employer
- Person Reanalysis Evaluation Scientist (P-18) (`p-18`): other → primary employer
