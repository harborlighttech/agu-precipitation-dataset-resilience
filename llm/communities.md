# Communities (Louvain method, resolution 1)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.


## All links

4 communities, modularity 0.64, 23 of 250 links cross between communities. Computed here with networkx; the web page uses a different implementation and can differ slightly.

### Community 1 (25 records)

Datasets (with R*): GEO-IR (`ds-geo-ir`) 54.5, SRR-L1 (`ds-sat-radar-l1`) 41.5, PMW-L2 (`ds-sat-pmw-l2`) 38.5, MSMP (`ds-sat-merged`) 36.5

Other members: person Mission Project Scientist (P-05) (`p-05`), person Merged Product Algorithm Lead (P-06) (`p-06`), person Processing System Engineer (P-07) (`p-07`), person Distribution Service Manager (P-08) (`p-08`), person Radiometer Calibration Specialist (P-09) (`p-09`), person International Data Liaison (P-17) (`p-17`), organization IPMO (`org-ipmo`), organization SAOC (`org-saoc`), organization USRI (`org-usri`), system SDDS (`sys-satdist`), system SPPS (`sys-satproc`), instrument DFR (`ins-dfr`), instrument IRI (`ins-iri`), instrument MWI (`ins-mwi`), instrument MWS (`ins-mws`), platform Core Precipitation Observatory (`pf-core`), platform Geostationary Imager East (`pf-geo`), platform Polar Orbiter B (`pf-polar`), funding source International Mission Partnership Agreement (`fund-intl`), funding source Precipitation Mission Operations Appropriation (`fund-mission`), funding source Algorithm Development Research Grant (`fund-univ`)

### Community 2 (17 records)

Datasets (with R*): GMP-CDR (`ds-global-monthly`) 54.0, GDP-CDR (`ds-global-daily`) 42.5, RRPF (`ds-reanalysis`) 35.0, SPDI (`ds-drought`) 31.0

Other members: person CDR Principal Investigator (P-01) (`p-01`), person CDR Production Lead (P-02) (`p-02`), person Archive Manager (P-03) (`p-03`), person Cloud and Portal Engineer (P-04) (`p-04`), person Drought Products Analyst (P-16) (`p-16`), person Reanalysis Evaluation Scientist (P-18) (`p-18`), organization CCP (`org-ccp`), organization CDAC (`org-cdac`), system DATL (`sys-archive`), system CRPP (`sys-cdr`), system COS (`sys-cloud`), system CDP (`sys-portal`), funding source Climate Data Record Sustainment Program (`fund-cdr`)

### Community 3 (14 records)

Datasets (with R*): SDSD (`ds-site-dsd`) 59.5, RQPE (`ds-radar-qpe`) 39.0, RGMH (`ds-radar-gauge`) 28.5

Other members: person Radar QPE Scientist (P-13) (`p-13`), person Mosaic System Developer (P-14) (`p-14`), person Supersite Instrument Mentor (P-15) (`p-15`), organization ARMF (`org-armf`), organization HMRL (`org-hmrl`), system RMQS (`sys-mosaic`), instrument DSD (`ins-dsd`), instrument SBR (`ins-sbr`), platform Weather Radar Network (`pf-radar`), platform Southern Plains Supersite (`pf-site`), funding source Radar Operations and Research Line (`fund-radar`)

### Community 4 (12 records)

Datasets (with R*): HSPO (`ds-gauge-hourly`) 79.5, DSPR (`ds-gauge-daily`) 78.5, GMGA (`ds-gauge-monthly`) 65.0

Other members: person Gauge Network Coordinator (P-10) (`p-10`), person Gauge QC Lead (P-11) (`p-11`), person Gridded Analysis Scientist (P-12) (`p-12`), organization NWRC (`org-nwrc`), system GIQC (`sys-gaugeqc`), instrument TBG (`ins-tbg`), instrument WGG (`ins-wgg`), platform Cooperative Gauge Network (`pf-gauge`), funding source Cooperative Observer Network Program (`fund-coop`)

Links that cross between communities: DSPR (`ds-gauge-daily`) – RRPF (`ds-reanalysis`); DSPR (`ds-gauge-daily`) – DATL (`sys-archive`); HSPO (`ds-gauge-hourly`) – RGMH (`ds-radar-gauge`); HSPO (`ds-gauge-hourly`) – CDAC (`org-cdac`); GMGA (`ds-gauge-monthly`) – SPDI (`ds-drought`); GMGA (`ds-gauge-monthly`) – GMP-CDR (`ds-global-monthly`); GMGA (`ds-gauge-monthly`) – Climate Data Record Sustainment Program (`fund-cdr`); GMGA (`ds-gauge-monthly`) – CDAC (`org-cdac`); GEO-IR (`ds-geo-ir`) – GDP-CDR (`ds-global-daily`); GEO-IR (`ds-geo-ir`) – GMP-CDR (`ds-global-monthly`); MSMP (`ds-sat-merged`) – GMGA (`ds-gauge-monthly`); MSMP (`ds-sat-merged`) – GMP-CDR (`ds-global-monthly`); SRR-L1 (`ds-sat-radar-l1`) – CCP (`org-ccp`); Algorithm Development Research Grant (`fund-univ`) – RRPF (`ds-reanalysis`); CCP (`org-ccp`) – GEO-IR (`ds-geo-ir`); CCP (`org-ccp`) – MSMP (`ds-sat-merged`); CCP (`org-ccp`) – PMW-L2 (`ds-sat-pmw-l2`); CDAC (`org-cdac`) – DSPR (`ds-gauge-daily`); Reanalysis Evaluation Scientist (P-18) (`p-18`) – USRI (`org-usri`); GIQC (`sys-gaugeqc`) – RGMH (`ds-radar-gauge`); GIQC (`sys-gaugeqc`) – CRPP (`sys-cdr`); GIQC (`sys-gaugeqc`) – RMQS (`sys-mosaic`); SDDS (`sys-satdist`) – CRPP (`sys-cdr`)

## Dependency records only, weighted by criticality

4 communities, modularity 0.60, 15 of 103 links cross between communities. Computed here with networkx; the web page uses a different implementation and can differ slightly.

### Community 1 (16 records)

Datasets (with R*): GMP-CDR (`ds-global-monthly`) 54.0, GDP-CDR (`ds-global-daily`) 42.5, RRPF (`ds-reanalysis`) 35.0, SPDI (`ds-drought`) 31.0

Other members: person CDR Principal Investigator (P-01) (`p-01`), person CDR Production Lead (P-02) (`p-02`), person Archive Manager (P-03) (`p-03`), person Cloud and Portal Engineer (P-04) (`p-04`), person Drought Products Analyst (P-16) (`p-16`), person Reanalysis Evaluation Scientist (P-18) (`p-18`), system DATL (`sys-archive`), system CRPP (`sys-cdr`), system COS (`sys-cloud`), system CDP (`sys-portal`), funding source Climate Data Record Sustainment Program (`fund-cdr`), funding source Algorithm Development Research Grant (`fund-univ`)

### Community 2 (14 records)

Datasets (with R*): GEO-IR (`ds-geo-ir`) 54.5, SRR-L1 (`ds-sat-radar-l1`) 41.5, PMW-L2 (`ds-sat-pmw-l2`) 38.5, MSMP (`ds-sat-merged`) 36.5

Other members: person Mission Project Scientist (P-05) (`p-05`), person Merged Product Algorithm Lead (P-06) (`p-06`), person Processing System Engineer (P-07) (`p-07`), person Distribution Service Manager (P-08) (`p-08`), person Radiometer Calibration Specialist (P-09) (`p-09`), person International Data Liaison (P-17) (`p-17`), system SDDS (`sys-satdist`), system SPPS (`sys-satproc`), funding source International Mission Partnership Agreement (`fund-intl`), funding source Precipitation Mission Operations Appropriation (`fund-mission`)

### Community 3 (8 records)

Datasets (with R*): HSPO (`ds-gauge-hourly`) 79.5, DSPR (`ds-gauge-daily`) 78.5, GMGA (`ds-gauge-monthly`) 65.0

Other members: person Gauge Network Coordinator (P-10) (`p-10`), person Gauge QC Lead (P-11) (`p-11`), person Gridded Analysis Scientist (P-12) (`p-12`), system GIQC (`sys-gaugeqc`), funding source Cooperative Observer Network Program (`fund-coop`)

### Community 4 (8 records)

Datasets (with R*): SDSD (`ds-site-dsd`) 59.5, RQPE (`ds-radar-qpe`) 39.0, RGMH (`ds-radar-gauge`) 28.5

Other members: person Radar QPE Scientist (P-13) (`p-13`), person Mosaic System Developer (P-14) (`p-14`), person Supersite Instrument Mentor (P-15) (`p-15`), system RMQS (`sys-mosaic`), funding source Radar Operations and Research Line (`fund-radar`)

Records with no dependency record (22): `org-armf`, `org-ccp`, `org-cdac`, `org-hmrl`, `org-ipmo`, `org-nwrc`, `org-saoc`, `org-usri`, `ins-dfr`, `ins-dsd`, `ins-iri`, `ins-mwi`, `ins-mws`, `ins-sbr`, `ins-tbg`, `ins-wgg`, `pf-core`, `pf-gauge`, `pf-geo`, `pf-polar`, `pf-radar`, `pf-site`

Links that cross between communities: DSPR (`ds-gauge-daily`) – RRPF (`ds-reanalysis`); DSPR (`ds-gauge-daily`) – DATL (`sys-archive`); HSPO (`ds-gauge-hourly`) – RGMH (`ds-radar-gauge`); GMGA (`ds-gauge-monthly`) – SPDI (`ds-drought`); GMGA (`ds-gauge-monthly`) – GMP-CDR (`ds-global-monthly`); GMGA (`ds-gauge-monthly`) – Climate Data Record Sustainment Program (`fund-cdr`); GEO-IR (`ds-geo-ir`) – GDP-CDR (`ds-global-daily`); GEO-IR (`ds-geo-ir`) – GMP-CDR (`ds-global-monthly`); MSMP (`ds-sat-merged`) – GMGA (`ds-gauge-monthly`); MSMP (`ds-sat-merged`) – GMP-CDR (`ds-global-monthly`); PMW-L2 (`ds-sat-pmw-l2`) – Algorithm Development Research Grant (`fund-univ`); GIQC (`sys-gaugeqc`) – RGMH (`ds-radar-gauge`); GIQC (`sys-gaugeqc`) – CRPP (`sys-cdr`); GIQC (`sys-gaugeqc`) – RMQS (`sys-mosaic`); SDDS (`sys-satdist`) – CRPP (`sys-cdr`)

