# Datasets (14)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Standardized Precipitation Drought Index

- id: `ds-drought`
- type: Dataset (Derived)
- short name: SPDI
- description: Synthetic dataset for testing: Standardized Precipitation Drought Index.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-014
- landing page: https://example.org/ds-drought
- essential climate variable: Precipitation
- temporal coverage start: 1950-01-01
- temporal coverage end: ongoing
- processing level: Derived
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Climate Data Archive Center
- preservation priority: Medium

**R\* vulnerability: 31.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2025-06-19, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Drought Products Analyst holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.31 (from R* score 31.0); risk-weighted 0.0.

Links (8):
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; this → derived from; this → requires [high dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person Drought Products Analyst (P-16) (`p-16`): this → data steward; this → data producer; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System CDP (`sys-portal`): this → required systems

## Daily Station Precipitation Record

- id: `ds-gauge-daily`
- type: Dataset (Observation)
- short name: DSPR
- description: Synthetic dataset for testing: Daily Station Precipitation Record.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-006
- landing page: https://example.org/ds-gauge-daily
- essential climate variable: Precipitation
- temporal coverage start: 1895-01-01
- temporal coverage end: ongoing
- processing level: QC
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 78.5 of 100** (higher = more vulnerable); assessor's risk level: Critical; assessed 2025-08-11, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 100 | 0.4 | 40.0 | irreplaceable record, critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | retirement eligible, undocumented knowledge |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 35 | 0.1 | 3.5 | poor documentation, bit rot evidence |

Single points of failure recorded: Person: Gauge Network Coordinator holds undocumented processing knowledge.

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.79 (from R* score 78.5); risk-weighted 4.7.

Links (13):
- Dataset HSPO (`ds-gauge-hourly`): this → input datasets; this → derived from; this → requires [high dependency]
- Dataset GMGA (`ds-gauge-monthly`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset RRPF (`ds-reanalysis`): other → input datasets; this → validates [low dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument TBG (`ins-tbg`): this → instruments; other → produced datasets
- Instrument WGG (`ins-wgg`): this → instruments; other → produced datasets
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization; this → operator
- Person Gauge Network Coordinator (P-10) (`p-10`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- Platform Cooperative Gauge Network (`pf-gauge`): this → instruments; this → platforms
- System DATL (`sys-archive`): this → required systems
- System GIQC (`sys-gaugeqc`): this → required systems; this → requires [critical dependency]

## Hourly Station Precipitation Observations

- id: `ds-gauge-hourly`
- type: Dataset (Observation)
- short name: HSPO
- description: Synthetic dataset for testing: Hourly Station Precipitation Observations.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-005
- landing page: https://example.org/ds-gauge-hourly
- essential climate variable: Precipitation
- temporal coverage start: 1948-01-01
- temporal coverage end: ongoing
- processing level: QC
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 79.5 of 100** (higher = more vulnerable); assessor's risk level: Critical; assessed 2026-07-25, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 100 | 0.4 | 40.0 | irreplaceable record, critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | retirement eligible, undocumented knowledge |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 45 | 0.1 | 4.5 | format obsolescence, poor documentation |

Single points of failure recorded: Person: Gauge Network Coordinator holds undocumented processing knowledge.

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), DSPR (`ds-gauge-daily`), GMGA (`ds-gauge-monthly`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RGMH (`ds-radar-gauge`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 2 direct dependent(s); chance of failure 0.80 (from R* score 79.5); risk-weighted 6.4.

Links (10):
- Dataset DSPR (`ds-gauge-daily`): other → input datasets; other → derived from; other → requires [high dependency]
- Dataset RGMH (`ds-radar-gauge`): other → input datasets; this → calibrates [critical dependency]
- Funding source Cooperative Observer Network Program (`fund-coop`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument TBG (`ins-tbg`): this → instruments; other → produced datasets
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization; this → operator
- Person Gauge Network Coordinator (P-10) (`p-10`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- Platform Cooperative Gauge Network (`pf-gauge`): this → instruments; this → platforms
- System GIQC (`sys-gaugeqc`): this → required systems; this → requires [critical dependency]

## Gridded Monthly Gauge Analysis

- id: `ds-gauge-monthly`
- type: Dataset (Derived)
- short name: GMGA
- description: Synthetic dataset for testing: Gridded Monthly Gauge Analysis.
- primary agency: USGS
- division: National Water Resources Center
- DOI: https://doi.org/10.5555/syn-precip-007
- landing page: https://example.org/ds-gauge-monthly
- essential climate variable: Precipitation
- temporal coverage start: 1901-01-01
- temporal coverage end: ongoing
- processing level: Gridded
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Climate Data Archive Center
- preservation priority: Critical

**R\* vulnerability: 65.0 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2023-10-07, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 70 | 0.4 | 28.0 | critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 0 | 0.2 | 20.0 | none |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Gridded Analysis Scientist holds undocumented processing knowledge.

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.65 (from R* score 65.0); risk-weighted 3.2.

Links (11):
- Dataset SPDI (`ds-drought`): other → input datasets; other → derived from; other → requires [high dependency]
- Dataset DSPR (`ds-gauge-daily`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → input datasets; this → calibrates [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets
- Funding source Cooperative Observer Network Program (`fund-coop`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CDAC (`org-cdac`): this → primary archive
- Organization NWRC (`org-nwrc`): this → responsible organization
- Person Gauge QC Lead (P-11) (`p-11`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Person Gridded Analysis Scientist (P-12) (`p-12`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): this → required systems; this → requires [critical dependency]

## Geostationary Infrared Brightness Temperatures

- id: `ds-geo-ir`
- type: Dataset (Observation)
- short name: GEO-IR
- description: Synthetic dataset for testing: Geostationary Infrared Brightness Temperatures.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-003
- landing page: https://example.org/ds-geo-ir
- essential climate variable: Precipitation
- temporal coverage start: 1983-01-01
- temporal coverage end: ongoing
- processing level: Level 1B
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Not preserved
- primary archive: Satellite Applications and Observation Center
- preservation priority: High

**R\* vulnerability: 54.5 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2025-03-07, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 80 | 0.4 | 32.0 | irreplaceable record, critical downstream dependencies, long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, undocumented knowledge, single point of failure |
| Repository resilience (RRS), higher is better | 100 | 0.2 | 0.0 | geographic redundancy, backup verification, disaster recovery testing, institutional funding stability, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 3 direct dependent(s); chance of failure 0.55 (from R* score 54.5); risk-weighted 2.7.

Links (11):
- Dataset GDP-CDR (`ds-global-daily`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [high dependency]
- Dataset MSMP (`ds-sat-merged`): other → input datasets; other → derived from; other → requires [critical dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument IRI (`ins-iri`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Distribution Service Manager (P-08) (`p-08`): this → data steward; this → data producer; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Platform Geostationary Imager East (`pf-geo`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems; this → requires [critical dependency]

## Global Daily Precipitation Climate Data Record

- id: `ds-global-daily`
- type: Dataset (Product)
- short name: GDP-CDR
- description: Synthetic dataset for testing: Global Daily Precipitation Climate Data Record.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-012
- landing page: https://example.org/ds-global-daily
- essential climate variable: Precipitation
- temporal coverage start: 1996-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Climate Data Archive Center
- preservation priority: High

**R\* vulnerability: 42.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-10-24, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: CDR Principal Investigator holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.42 (from R* score 42.5); risk-weighted 0.0.

Links (10):
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → input datasets; other → calibrates [critical dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person CDR Principal Investigator (P-01) (`p-01`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person CDR Production Lead (P-02) (`p-02`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System COS (`sys-cloud`): this → required systems
- System CDP (`sys-portal`): this → required systems

## Global Monthly Precipitation Climate Data Record

- id: `ds-global-monthly`
- type: Dataset (Product)
- short name: GMP-CDR
- description: Synthetic dataset for testing: Global Monthly Precipitation Climate Data Record.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-011
- landing page: https://example.org/ds-global-monthly
- essential climate variable: Precipitation
- temporal coverage start: 1979-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Climate Data Archive Center
- preservation priority: High

**R\* vulnerability: 54.0 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2025-05-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 70 | 0.4 | 28.0 | critical downstream dependencies, sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 60 | 0.3 | 18.0 | no succession plan, retirement eligible |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Single points of failure recorded: Person: CDR Principal Investigator holds undocumented processing knowledge; Person: CDR Production Lead holds undocumented processing knowledge.

Criticality: 3 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), RRPF (`ds-reanalysis`)); 3 direct dependent(s); chance of failure 0.54 (from R* score 54.0); risk-weighted 1.6.

Links (15):
- Dataset SPDI (`ds-drought`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GDP-CDR (`ds-global-daily`): other → input datasets; this → calibrates [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [high dependency]
- Dataset MSMP (`ds-sat-merged`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset RRPF (`ds-reanalysis`): other → input datasets; this → validates [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person CDR Principal Investigator (P-01) (`p-01`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person CDR Production Lead (P-02) (`p-02`): this → required people; other → critical datasets; this → requires [critical dependency]
- Person Archive Manager (P-03) (`p-03`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System DATL (`sys-archive`): this → required systems
- System CRPP (`sys-cdr`): this → required systems; this → requires [critical dependency]
- System CDP (`sys-portal`): this → required systems

## Radar-Gauge Merged Hourly Precipitation

- id: `ds-radar-gauge`
- type: Dataset (Product)
- short name: RGMH
- description: Synthetic dataset for testing: Radar-Gauge Merged Hourly Precipitation.
- primary agency: NOAA
- division: Hydrometeorological Research Laboratory
- DOI: https://doi.org/10.5555/syn-precip-009
- landing page: https://example.org/ds-radar-gauge
- essential climate variable: Precipitation
- temporal coverage start: 2002-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Hydrometeorological Research Laboratory
- preservation priority: Medium

**R\* vulnerability: 28.5 of 100** (higher = more vulnerable); assessor's risk level: Low; assessed 2023-07-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 45 | 0.4 | 18.0 | sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 0 | 0.3 | 0.0 | none |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | backup verification, disaster recovery testing, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 25 | 0.1 | 2.5 | no archival plan |

Single points of failure recorded: Person: Mosaic System Developer holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.28 (from R* score 28.5); risk-weighted 0.0.

Links (8):
- Dataset HSPO (`ds-gauge-hourly`): this → input datasets; other → calibrates [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization HMRL (`org-hmrl`): this → responsible organization; this → primary archive
- Person Radar QPE Scientist (P-13) (`p-13`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Mosaic System Developer (P-14) (`p-14`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): this → required systems
- System RMQS (`sys-mosaic`): this → required systems; this → requires [critical dependency]

## Radar Quantitative Precipitation Estimates

- id: `ds-radar-qpe`
- type: Dataset (Product)
- short name: RQPE
- description: Synthetic dataset for testing: Radar Quantitative Precipitation Estimates.
- primary agency: NOAA
- division: Hydrometeorological Research Laboratory
- DOI: https://doi.org/10.5555/syn-precip-008
- landing page: https://example.org/ds-radar-qpe
- essential climate variable: Precipitation
- temporal coverage start: 2001-01-01
- temporal coverage end: ongoing
- processing level: Level 2
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: At-risk
- primary archive: Hydrometeorological Research Laboratory
- preservation priority: Medium

**R\* vulnerability: 39.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2023-04-09, confidence Low.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 45 | 0.4 | 18.0 | sole authoritative source, long duration continuity, essential climate variable |
| People (P), higher is worse | 15 | 0.3 | 4.5 | single point of failure |
| Repository resilience (RRS), higher is better | 40 | 0.2 | 12.0 | backup verification, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 45 | 0.1 | 4.5 | no archival plan, poor documentation |

Criticality: 1 dataset(s) downstream (RGMH (`ds-radar-gauge`)); 1 direct dependent(s); chance of failure 0.39 (from R* score 39.0); risk-weighted 0.4.

Links (9):
- Dataset RGMH (`ds-radar-gauge`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset SDSD (`ds-site-dsd`): this → input datasets; other → validates [low dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument SBR (`ins-sbr`): this → instruments; other → produced datasets
- Organization HMRL (`org-hmrl`): this → responsible organization; this → operator; this → primary archive
- Person Radar QPE Scientist (P-13) (`p-13`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Mosaic System Developer (P-14) (`p-14`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Platform Weather Radar Network (`pf-radar`): this → instruments; this → platforms
- System RMQS (`sys-mosaic`): this → required systems; this → requires [critical dependency]

## Regional Reanalysis Precipitation Fields

- id: `ds-reanalysis`
- type: Dataset (Reanalysis)
- short name: RRPF
- description: Synthetic dataset for testing: Regional Reanalysis Precipitation Fields.
- primary agency: NOAA
- division: Climate Data Archive Center
- DOI: https://doi.org/10.5555/syn-precip-013
- landing page: https://example.org/ds-reanalysis
- essential climate variable: Precipitation
- temporal coverage start: 1980-01-01
- temporal coverage end: ongoing
- processing level: Level 4
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Climate Data Archive Center
- preservation priority: Medium

**R\* vulnerability: 35.0 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-07-14, confidence High.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 50 | 0.3 | 15.0 | no succession plan, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | geographic redundancy, backup verification, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.35 (from R* score 35.0); risk-weighted 0.0.

Links (10):
- Dataset DSPR (`ds-gauge-daily`): this → input datasets; other → validates [low dependency]
- Dataset GMP-CDR (`ds-global-monthly`): this → input datasets; other → validates [high dependency]
- Funding source Climate Data Record Sustainment Program (`fund-cdr`): this → required funding; other → datasets; other → funds [critical dependency]
- Funding source Algorithm Development Research Grant (`fund-univ`): this → required funding; other → datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization CDAC (`org-cdac`): this → responsible organization; this → primary archive
- Person Cloud and Portal Engineer (P-04) (`p-04`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Person Reanalysis Evaluation Scientist (P-18) (`p-18`): this → data producer; this → required people; other → critical datasets
- System COS (`sys-cloud`): this → required systems; this → requires [critical dependency]
- System CDP (`sys-portal`): this → required systems

## Multi-Satellite Merged Precipitation, Half-Hourly

- id: `ds-sat-merged`
- type: Dataset (Product)
- short name: MSMP
- description: Synthetic dataset for testing: Multi-Satellite Merged Precipitation, Half-Hourly.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-004
- landing page: https://example.org/ds-sat-merged
- essential climate variable: Precipitation
- temporal coverage start: 2000-01-01
- temporal coverage end: ongoing
- processing level: Level 3
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Preserved
- primary archive: Satellite Applications and Observation Center
- preservation priority: Medium

**R\* vulnerability: 36.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2023-11-05, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 0 | 0.1 | 0.0 | none |

Single points of failure recorded: Person: Merged Product Algorithm Lead holds undocumented processing knowledge.

Criticality: 4 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`)); 1 direct dependent(s); chance of failure 0.36 (from R* score 36.5); risk-weighted 1.5.

Links (14):
- Dataset GMP-CDR (`ds-global-monthly`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset GMGA (`ds-gauge-monthly`): this → input datasets; other → calibrates [high dependency]
- Dataset GEO-IR (`ds-geo-ir`): this → input datasets; this → derived from; this → requires [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): this → input datasets; this → derived from; this → requires [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → required funding; other → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → primary archive
- Person Mission Project Scientist (P-05) (`p-05`): this → required people; other → critical datasets
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person International Data Liaison (P-17) (`p-17`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]

## Passive Microwave Precipitation Retrievals, Level 2

- id: `ds-sat-pmw-l2`
- type: Dataset (Product)
- short name: PMW-L2
- description: Synthetic dataset for testing: Passive Microwave Precipitation Retrievals, Level 2.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-002
- landing page: https://example.org/ds-sat-pmw-l2
- essential climate variable: Precipitation
- temporal coverage start: 1998-01-01
- temporal coverage end: ongoing
- processing level: Level 2
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Satellite Applications and Observation Center
- preservation priority: Medium

**R\* vulnerability: 38.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2026-05-02, confidence High.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 25 | 0.4 | 10.0 | long duration continuity, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Single points of failure recorded: Person: Radiometer Calibration Specialist holds undocumented processing knowledge.

Criticality: 5 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`)); 1 direct dependent(s); chance of failure 0.39 (from R* score 38.5); risk-weighted 1.9.

Links (15):
- Dataset MSMP (`ds-sat-merged`): other → input datasets; other → derived from; other → requires [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): this → input datasets; other → calibrates [critical dependency]
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Funding source Algorithm Development Research Grant (`fund-univ`): this → required funding; other → datasets
- Instrument MWI (`ins-mwi`): this → instruments; other → produced datasets
- Instrument MWS (`ins-mws`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → operator; this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Processing System Engineer (P-07) (`p-07`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Person Radiometer Calibration Specialist (P-09) (`p-09`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Platform Core Precipitation Observatory (`pf-core`): this → instruments; this → platforms
- Platform Polar Orbiter B (`pf-polar`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]

## Spaceborne Radar Reflectivity Profiles, Level 1

- id: `ds-sat-radar-l1`
- type: Dataset (Observation)
- short name: SRR-L1
- description: Synthetic dataset for testing: Spaceborne Radar Reflectivity Profiles, Level 1.
- primary agency: NASA
- division: Satellite Applications and Observation Center
- DOI: https://doi.org/10.5555/syn-precip-001
- landing page: https://example.org/ds-sat-radar-l1
- essential climate variable: Precipitation
- temporal coverage start: 2014-01-01
- temporal coverage end: ongoing
- processing level: Level 1B
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Satellite Applications and Observation Center
- preservation priority: High

**R\* vulnerability: 41.5 of 100** (higher = more vulnerable); assessor's risk level: Medium; assessed 2024-08-22, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 40 | 0.4 | 16.0 | irreplaceable record, essential climate variable |
| People (P), higher is worse | 65 | 0.3 | 19.5 | retirement eligible, undocumented knowledge, single point of failure |
| Repository resilience (RRS), higher is better | 80 | 0.2 | 4.0 | geographic redundancy, backup verification, disaster recovery testing, format migration program |
| Data integrity risk (DIRS), higher is worse | 20 | 0.1 | 2.0 | poor documentation |

Criticality: 6 dataset(s) downstream (SPDI (`ds-drought`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`)); 1 direct dependent(s); chance of failure 0.41 (from R* score 41.5); risk-weighted 2.5.

Links (12):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → input datasets; this → calibrates [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → required funding; other → datasets
- Funding source Precipitation Mission Operations Appropriation (`fund-mission`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument DFR (`ins-dfr`): this → instruments; other → produced datasets
- Organization CCP (`org-ccp`): this → secondary archives
- Organization IPMO (`org-ipmo`): this → international partners
- Organization SAOC (`org-saoc`): this → responsible organization; this → operator; this → primary archive
- Person Mission Project Scientist (P-05) (`p-05`): this → data producer; this → required people; other → critical datasets; this → requires [critical dependency]
- Person Processing System Engineer (P-07) (`p-07`): this → data steward; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets
- Platform Core Precipitation Observatory (`pf-core`): this → instruments; this → platforms
- System SDDS (`sys-satdist`): this → required systems
- System SPPS (`sys-satproc`): this → required systems; this → requires [critical dependency]

## Supersite Drop Size Distribution Record

- id: `ds-site-dsd`
- type: Dataset (Observation)
- short name: SDSD
- description: Synthetic dataset for testing: Supersite Drop Size Distribution Record.
- primary agency: DOE
- division: Atmospheric Measurement Facility
- DOI: https://doi.org/10.5555/syn-precip-010
- landing page: https://example.org/ds-site-dsd
- essential climate variable: Precipitation
- temporal coverage start: 2006-01-01
- temporal coverage end: ongoing
- processing level: Calibrated
- format: NetCDF
- access level: Public
- license: CC0
- preservation status: Active
- primary archive: Atmospheric Measurement Facility
- preservation priority: High

**R\* vulnerability: 59.5 of 100** (higher = more vulnerable); assessor's risk level: High; assessed 2024-03-10, confidence Medium.

| Component | Score | Weight | Contribution to R* | Checklist factors present |
|---|---|---|---|---|
| Data (D), higher is worse | 60 | 0.4 | 24.0 | irreplaceable record, sole authoritative source, essential climate variable |
| People (P), higher is worse | 75 | 0.3 | 22.5 | no succession plan, retirement eligible, single point of failure |
| Repository resilience (RRS), higher is better | 60 | 0.2 | 8.0 | backup verification, disaster recovery testing, institutional funding stability |
| Data integrity risk (DIRS), higher is worse | 50 | 0.1 | 5.0 | format obsolescence, no archival plan |

Single points of failure recorded: Person: Supersite Instrument Mentor holds undocumented processing knowledge.

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure 0.59 (from R* score 59.5); risk-weighted 0.0.

Links (7):
- Dataset RQPE (`ds-radar-qpe`): other → input datasets; this → validates [low dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → required funding; other → datasets; other → funds [critical dependency]
- Instrument DSD (`ins-dsd`): this → instruments; other → produced datasets
- Organization ARMF (`org-armf`): this → responsible organization; this → operator; this → primary archive
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → data steward; this → data producer; this → assessed by; this → required people; this → created by; this → modified by; other → critical datasets; this → requires [critical dependency]
- Platform Southern Plains Supersite (`pf-site`): this → instruments; this → platforms
- System RMQS (`sys-mosaic`): this → required systems; this → requires [critical dependency]
