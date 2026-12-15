# People (18)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## CDR Principal Investigator (P-01)

- id: `p-01`
- type: Person
- job title: CDR Principal Investigator
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: Low

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 2 direct dependent(s); chance of failure 0.90 (from separation risk high, no successor identified); risk-weighted 3.6.

Links (4):
- Dataset GDP-CDR (`ds-global-daily`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): other → people
- Organization CDAC (`org-cdac`): this → primary employer

## CDR Production Lead (P-02)

- id: `p-02`
- type: Person
- job title: CDR Production Lead
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: Medium

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 2 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 1.4.

Links (5):
- Dataset GDP-CDR (`ds-global-daily`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Dataset GMP-CDR (`ds-global-monthly`): other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): other → people
- Organization CDAC (`org-cdac`): this → primary employer
- System CRPP (`sys-cdr`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Archive Manager (P-03)

- id: `p-03`
- type: Person
- job title: Archive Manager
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: Partial
- successor identified: Yes
- successor: p-04
- institutional knowledge level: Medium
- criticality if lost: Critical

Criticality: 1 dataset(s) downstream (RRPF (`ds-reanalysis`)); 1 direct dependent(s); chance of failure 0.70 (from separation risk high, successor identified); risk-weighted 0.7.

Links (5):
- Dataset GMP-CDR (`ds-global-monthly`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): other → people
- Organization CDAC (`org-cdac`): this → primary employer
- Person Cloud and Portal Engineer (P-04) (`p-04`): this → can be replaced by; this → successor
- System DATL (`sys-archive`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Cloud and Portal Engineer (P-04)

- id: `p-04`
- type: Person
- job title: Cloud and Portal Engineer
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: High
- criticality if lost: Critical

Criticality: 1 dataset(s) downstream (RRPF (`ds-reanalysis`)); 2 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 0.3.

Links (5):
- Dataset RRPF (`ds-reanalysis`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Organization CDAC (`org-cdac`): this → primary employer
- Person Archive Manager (P-03) (`p-03`): other → can be replaced by; other → successor
- System COS (`sys-cloud`): this → critical systems; other → maintainer person; other → requires [critical dependency]
- System CDP (`sys-portal`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Mission Project Scientist (P-05)

- id: `p-05`
- type: Person
- job title: Mission Project Scientist
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: Partial
- successor identified: Yes
- successor: p-06
- institutional knowledge level: Medium
- criticality if lost: Medium

Criticality: 7 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 1 direct dependent(s); chance of failure 0.70 (from separation risk high, successor identified); risk-weighted 4.9.

Links (8):
- Dataset MSMP (`ds-sat-merged`): other → required people; this → critical datasets
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): other → people
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): other → people
- Funding source Algorithm Development Research Grant (`fund-univ`): other → people
- Instrument MWI (`ins-mwi`): other → responsible
- Organization SAOC (`org-saoc`): this → primary employer
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → can be replaced by; this → successor

## Merged Product Algorithm Lead (P-06)

- id: `p-06`
- type: Person
- job title: Merged Product Algorithm Lead
- career status: Active
- retirement eligible: No
- separation risk: Medium
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Critical
- criticality if lost: Medium

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.60 (from separation risk medium, no successor identified); risk-weighted 3.0.

Links (6):
- Dataset MSMP (`ds-sat-merged`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): other → people
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): other → people
- Funding source Algorithm Development Research Grant (`fund-univ`): other → people
- Organization SAOC (`org-saoc`): this → primary employer
- Person Mission Project Scientist (P-05) (`p-05`): other → can be replaced by; other → successor

## Processing System Engineer (P-07)

- id: `p-07`
- type: Person
- job title: Processing System Engineer
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: Partial
- successor identified: Yes
- successor: p-08
- institutional knowledge level: High
- criticality if lost: High

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 1 direct dependent(s); chance of failure 0.15 (from separation risk low, successor identified); risk-weighted 1.2.

Links (8):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Funding source International Mission Partnership Agreement (`fund-intl`): other → people
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): other → people
- Funding source Algorithm Development Research Grant (`fund-univ`): other → people
- Organization SAOC (`org-saoc`): this → primary employer
- Person Distribution Service Manager (P-08) (`p-08`): this → can be replaced by; this → successor
- System SPPS (`sys-satproc`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Distribution Service Manager (P-08)

- id: `p-08`
- type: Person
- job title: Distribution Service Manager
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Low
- criticality if lost: High

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 2.1.

Links (5):
- Dataset GEO-IR (`ds-geo-ir`): other → data steward; other → data producer; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Instrument IRI (`ins-iri`): other → responsible
- Organization SAOC (`org-saoc`): this → primary employer
- Person Processing System Engineer (P-07) (`p-07`): other → can be replaced by; other → successor
- System SDDS (`sys-satdist`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Radiometer Calibration Specialist (P-09)

- id: `p-09`
- type: Person
- job title: Radiometer Calibration Specialist
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Low
- criticality if lost: Low

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`)); 1 direct dependent(s); chance of failure 0.90 (from separation risk high, no successor identified); risk-weighted 5.4.

Links (3):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Instrument DFR (`ins-dfr`): other → responsible
- Organization USRI (`org-usri`): this → primary employer

## Gauge Network Coordinator (P-10)

- id: `p-10`
- type: Person
- job title: Gauge Network Coordinator
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: Medium

Criticality: 9 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 2 direct dependent(s); chance of failure 0.90 (from separation risk high, no successor identified); risk-weighted 8.1.

Links (6):
- Dataset DSPR (`ds-gauge-daily`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): other → people
- Instrument TBG (`ins-tbg`): other → responsible
- Instrument WGG (`ins-wgg`): other → responsible
- Organization NWRC (`org-nwrc`): this → primary employer

## Gauge QC Lead (P-11)

- id: `p-11`
- type: Person
- job title: Gauge QC Lead
- career status: Active
- retirement eligible: No
- separation risk: Medium
- succession plan exists: Partial
- successor identified: Yes
- successor: p-12
- institutional knowledge level: Critical
- criticality if lost: High

Criticality: 11 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), HSPO (`ds-gauge-hourly`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), SDSD (`ds-site-dsd`)); 3 direct dependent(s); chance of failure 0.40 (from separation risk medium, successor identified); risk-weighted 4.4.

Links (7):
- Dataset DSPR (`ds-gauge-daily`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets; other → requires [critical dependency]
- Dataset HSPO (`ds-gauge-hourly`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets; other → requires [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Funding source Cooperative Observer Network Program (`fund-coop`): other → people
- Organization NWRC (`org-nwrc`): this → primary employer
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → can be replaced by; this → successor
- System GIQC (`sys-gaugeqc`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Gridded Analysis Scientist (P-12)

- id: `p-12`
- type: Person
- job title: Gridded Analysis Scientist
- career status: Active
- retirement eligible: No
- separation risk: Medium
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: High

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.60 (from separation risk medium, no successor identified); risk-weighted 3.6.

Links (4):
- Dataset GMGA (`ds-gauge-monthly`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): other → people
- Organization NWRC (`org-nwrc`): this → primary employer
- Person Gauge QC Lead (P-11) (`p-11`): other → can be replaced by; other → successor

## Radar QPE Scientist (P-13)

- id: `p-13`
- type: Person
- job title: Radar QPE Scientist
- career status: Active
- retirement eligible: No
- separation risk: Medium
- succession plan exists: Partial
- successor identified: Yes
- successor: p-14
- institutional knowledge level: Low
- criticality if lost: Medium

Criticality: 2 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`)); 2 direct dependent(s); chance of failure 0.40 (from separation risk medium, successor identified); risk-weighted 0.8.

Links (6):
- Dataset RGMH (`ds-radar-gauge`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → data producer; other → required people; this → critical datasets; other → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): other → people
- Instrument DSD (`ins-dsd`): other → responsible
- Organization HMRL (`org-hmrl`): this → primary employer
- Person Mosaic System Developer (P-14) (`p-14`): this → can be replaced by; this → successor

## Mosaic System Developer (P-14)

- id: `p-14`
- type: Person
- job title: Mosaic System Developer
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: High
- criticality if lost: Medium

Criticality: 3 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), SDSD (`ds-site-dsd`)); 2 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 1.0.

Links (6):
- Dataset RGMH (`ds-radar-gauge`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets; other → requires [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Funding source Radar Operations and Research Line (`fund-radar`): other → people
- Organization HMRL (`org-hmrl`): this → primary employer
- Person Radar QPE Scientist (P-13) (`p-13`): other → can be replaced by; other → successor
- System RMQS (`sys-mosaic`): this → critical systems; other → maintainer person; other → requires [critical dependency]

## Supersite Instrument Mentor (P-15)

- id: `p-15`
- type: Person
- job title: Supersite Instrument Mentor
- career status: Planning retirement
- retirement eligible: Yes
- retirement eligibility date: 2027-06-30
- separation risk: High
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: Medium

Criticality: 1 dataset(s) downstream (SDSD (`ds-site-dsd`)); 1 direct dependent(s); chance of failure 0.90 (from separation risk high, no successor identified); risk-weighted 0.9.

Links (4):
- Dataset SDSD (`ds-site-dsd`): other → data steward; other → data producer; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets; other → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): other → people
- Instrument SBR (`ins-sbr`): other → responsible
- Organization ARMF (`org-armf`): this → primary employer

## Drought Products Analyst (P-16)

- id: `p-16`
- type: Person
- job title: Drought Products Analyst
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: Medium
- criticality if lost: Critical

Criticality: 1 dataset(s) downstream (SPDI (`ds-drought`)); 1 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 0.3.

Links (2):
- Dataset SPDI (`ds-drought`): other → data steward; other → data producer; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets; other → requires [critical dependency]
- Organization CDAC (`org-cdac`): this → primary employer

## International Data Liaison (P-17)

- id: `p-17`
- type: Person
- job title: International Data Liaison
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: High
- criticality if lost: High

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 0.0.

Links (3):
- Dataset MSMP (`ds-sat-merged`): other → data steward; other → assessed by; other → required people; other → created by; other → modified by; this → critical datasets
- Instrument MWS (`ins-mws`): other → responsible
- Organization IPMO (`org-ipmo`): this → primary employer

## Reanalysis Evaluation Scientist (P-18)

- id: `p-18`
- type: Person
- job title: Reanalysis Evaluation Scientist
- career status: Active
- retirement eligible: No
- separation risk: Low
- succession plan exists: No
- successor identified: No
- institutional knowledge level: High
- criticality if lost: Low

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.35 (from separation risk low, no successor identified); risk-weighted 0.0.

Links (2):
- Dataset RRPF (`ds-reanalysis`): other → data producer; other → required people; this → critical datasets
- Organization USRI (`org-usri`): this → primary employer
