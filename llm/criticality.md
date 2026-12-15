# Criticality of every record

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

Traced through dependency records of high or critical criticality. See interpret.md for definitions.

| Record | id | Type | Datasets downstream | Direct dependents | Chance of failure | Basis | Risk-weighted | Downstream dataset ids |
|---|---|---|---|---|---|---|---|---|
| Gauge Ingest and Quality Control System | `sys-gaugeqc` | System | 11 | 6 | 0.70 | risk level high | 7.7 | ds-drought, ds-gauge-daily, ds-gauge-hourly, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-radar-gauge, ds-radar-qpe, ds-reanalysis, ds-sat-merged, ds-site-dsd |
| Gauge QC Lead (P-11) | `p-11` | Person | 11 | 4 | 0.40 | separation risk medium, successor identified | 4.4 | ds-drought, ds-gauge-daily, ds-gauge-hourly, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-radar-gauge, ds-radar-qpe, ds-reanalysis, ds-sat-merged, ds-site-dsd |
| Gauge Network Coordinator (P-10) | `p-10` | Person | 9 | 2 | 0.90 | separation risk high, no successor identified | 8.1 | ds-drought, ds-gauge-daily, ds-gauge-hourly, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-radar-gauge, ds-reanalysis, ds-sat-merged |
| Cooperative Observer Network Program | `fund-coop` | Funding source | 9 | 3 | 0.80 | funding at risk | 7.2 | ds-drought, ds-gauge-daily, ds-gauge-hourly, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-radar-gauge, ds-reanalysis, ds-sat-merged |
| Satellite Precipitation Processing System | `sys-satproc` | System | 8 | 4 | 0.90 | risk level critical | 7.2 | ds-drought, ds-geo-ir, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Hourly Station Precipitation Observations | `ds-gauge-hourly` | Dataset | 8 | 2 | 0.80 | R* score 79.5 | 6.4 | ds-drought, ds-gauge-daily, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-radar-gauge, ds-reanalysis, ds-sat-merged |
| Distribution Service Manager (P-08) | `p-08` | Person | 8 | 2 | 0.35 | separation risk low, no successor identified | 2.8 | ds-drought, ds-geo-ir, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Precipitation Mission Operations Appropriation | `fund-mission` | Funding source | 8 | 4 | 0.15 | funding stable | 1.2 | ds-drought, ds-geo-ir, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Processing System Engineer (P-07) | `p-07` | Person | 8 | 3 | 0.15 | separation risk low, successor identified | 1.2 | ds-drought, ds-geo-ir, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Satellite Data Distribution Service | `sys-satdist` | System | 8 | 5 | 0.15 | risk level low | 1.2 | ds-drought, ds-geo-ir, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Archive Manager (P-03) | `p-03` | Person | 7 | 2 | 0.70 | separation risk high, successor identified | 4.9 | ds-drought, ds-gauge-daily, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Mission Project Scientist (P-05) | `p-05` | Person | 7 | 2 | 0.70 | separation risk high, successor identified | 4.9 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2, ds-sat-radar-l1 |
| Deep Archive Tape Library | `sys-archive` | System | 7 | 3 | 0.40 | risk level medium | 2.8 | ds-drought, ds-gauge-daily, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Radiometer Calibration Specialist (P-09) | `p-09` | Person | 6 | 1 | 0.90 | separation risk high, no successor identified | 5.4 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2 |
| Daily Station Precipitation Record | `ds-gauge-daily` | Dataset | 6 | 1 | 0.79 | R* score 78.5 | 4.7 | ds-drought, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Gridded Analysis Scientist (P-12) | `p-12` | Person | 6 | 1 | 0.60 | separation risk medium, no successor identified | 3.6 | ds-drought, ds-gauge-monthly, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Spaceborne Radar Reflectivity Profiles, Level 1 | `ds-sat-radar-l1` | Dataset | 6 | 1 | 0.41 | R* score 41.5 | 2.5 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged, ds-sat-pmw-l2 |
| Gridded Monthly Gauge Analysis | `ds-gauge-monthly` | Dataset | 5 | 3 | 0.65 | R* score 65.0 | 3.2 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Merged Product Algorithm Lead (P-06) | `p-06` | Person | 5 | 1 | 0.60 | separation risk medium, no successor identified | 3.0 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Geostationary Infrared Brightness Temperatures | `ds-geo-ir` | Dataset | 5 | 3 | 0.55 | R* score 54.5 | 2.7 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| Passive Microwave Precipitation Retrievals, Level 2 | `ds-sat-pmw-l2` | Dataset | 5 | 1 | 0.39 | R* score 38.5 | 1.9 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis, ds-sat-merged |
| CDR Principal Investigator (P-01) | `p-01` | Person | 4 | 2 | 0.90 | separation risk high, no successor identified | 3.6 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Cloud Object Store | `sys-cloud` | System | 4 | 3 | 0.90 | risk level critical | 3.6 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Climate Data Portal | `sys-portal` | System | 4 | 4 | 0.90 | risk level critical | 3.6 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Climate Data Record Sustainment Program | `fund-cdr` | Funding source | 4 | 4 | 0.50 | funding uncertain | 2.0 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Climate Record Production Pipeline | `sys-cdr` | System | 4 | 3 | 0.40 | risk level medium | 1.6 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Multi-Satellite Merged Precipitation, Half-Hourly | `ds-sat-merged` | Dataset | 4 | 1 | 0.36 | R* score 36.5 | 1.5 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| CDR Production Lead (P-02) | `p-02` | Person | 4 | 3 | 0.35 | separation risk low, no successor identified | 1.4 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Cloud and Portal Engineer (P-04) | `p-04` | Person | 4 | 2 | 0.35 | separation risk low, no successor identified | 1.4 | ds-drought, ds-global-daily, ds-global-monthly, ds-reanalysis |
| Radar Mosaic and QPE System | `sys-mosaic` | System | 3 | 3 | 0.90 | risk level critical | 2.7 | ds-radar-gauge, ds-radar-qpe, ds-site-dsd |
| Global Monthly Precipitation Climate Data Record | `ds-global-monthly` | Dataset | 3 | 3 | 0.54 | R* score 54.0 | 1.6 | ds-drought, ds-global-daily, ds-reanalysis |
| Mosaic System Developer (P-14) | `p-14` | Person | 3 | 3 | 0.35 | separation risk low, no successor identified | 1.0 | ds-radar-gauge, ds-radar-qpe, ds-site-dsd |
| Radar Operations and Research Line | `fund-radar` | Funding source | 3 | 3 | 0.15 | funding stable | 0.4 | ds-radar-gauge, ds-radar-qpe, ds-site-dsd |
| Radar QPE Scientist (P-13) | `p-13` | Person | 2 | 2 | 0.40 | separation risk medium, successor identified | 0.8 | ds-radar-gauge, ds-radar-qpe |
| Supersite Instrument Mentor (P-15) | `p-15` | Person | 1 | 1 | 0.90 | separation risk high, no successor identified | 0.9 | ds-site-dsd |
| Radar Quantitative Precipitation Estimates | `ds-radar-qpe` | Dataset | 1 | 1 | 0.39 | R* score 39.0 | 0.4 | ds-radar-gauge |
| Drought Products Analyst (P-16) | `p-16` | Person | 1 | 1 | 0.35 | separation risk low, no successor identified | 0.3 | ds-drought |
| Reanalysis Evaluation Scientist (P-18) | `p-18` | Person | 1 | 1 | 0.35 | separation risk low, no successor identified | 0.3 | ds-reanalysis |
| Standardized Precipitation Drought Index | `ds-drought` | Dataset | 0 | 0 | 0.31 | R* score 31.0 | 0.0 |  |
| Global Daily Precipitation Climate Data Record | `ds-global-daily` | Dataset | 0 | 0 | 0.42 | R* score 42.5 | 0.0 |  |
| Radar-Gauge Merged Hourly Precipitation | `ds-radar-gauge` | Dataset | 0 | 0 | 0.28 | R* score 28.5 | 0.0 |  |
| Regional Reanalysis Precipitation Fields | `ds-reanalysis` | Dataset | 0 | 0 | 0.35 | R* score 35.0 | 0.0 |  |
| Supersite Drop Size Distribution Record | `ds-site-dsd` | Dataset | 0 | 0 | 0.59 | R* score 59.5 | 0.0 |  |
| International Mission Partnership Agreement | `fund-intl` | Funding source | 0 | 0 | 0.50 | funding uncertain | 0.0 |  |
| Algorithm Development Research Grant | `fund-univ` | Funding source | 0 | 0 | 0.80 | funding at risk | 0.0 |  |
| Dual-Frequency Precipitation Radar | `ins-dfr` | Instrument | 0 | 0 |  |  |  |  |
| Laser Disdrometer | `ins-dsd` | Instrument | 0 | 0 |  |  |  |  |
| Infrared Imager | `ins-iri` | Instrument | 0 | 0 |  |  |  |  |
| Microwave Imager | `ins-mwi` | Instrument | 0 | 0 |  |  |  |  |
| Microwave Sounder | `ins-mws` | Instrument | 0 | 0 |  |  |  |  |
| S-band Doppler Radar | `ins-sbr` | Instrument | 0 | 0 |  |  |  |  |
| Tipping-Bucket Rain Gauge | `ins-tbg` | Instrument | 0 | 0 |  |  |  |  |
| Weighing Precipitation Gauge | `ins-wgg` | Instrument | 0 | 0 |  |  |  |  |
| Atmospheric Measurement Facility | `org-armf` | Organization | 0 | 0 | 0.15 | risk level low | 0.0 |  |
| Commercial Cloud Provider | `org-ccp` | Organization | 0 | 0 | 0.70 | risk level high | 0.0 |  |
| Climate Data Archive Center | `org-cdac` | Organization | 0 | 0 | 0.40 | risk level medium | 0.0 |  |
| Hydrometeorological Research Laboratory | `org-hmrl` | Organization | 0 | 0 | 0.15 | risk level low | 0.0 |  |
| International Precipitation Mission Office | `org-ipmo` | Organization | 0 | 0 | 0.40 | risk level medium | 0.0 |  |
| National Water Resources Center | `org-nwrc` | Organization | 0 | 0 | 0.70 | risk level high | 0.0 |  |
| Satellite Applications and Observation Center | `org-saoc` | Organization | 0 | 0 | 0.70 | risk level high | 0.0 |  |
| University Space Research Institute | `org-usri` | Organization | 0 | 0 | 0.15 | risk level low | 0.0 |  |
| International Data Liaison (P-17) | `p-17` | Person | 0 | 0 | 0.35 | separation risk low, no successor identified | 0.0 |  |
| Core Precipitation Observatory | `pf-core` | Platform | 0 | 0 |  |  |  |  |
| Cooperative Gauge Network | `pf-gauge` | Platform | 0 | 0 |  |  |  |  |
| Geostationary Imager East | `pf-geo` | Platform | 0 | 0 |  |  |  |  |
| Polar Orbiter B | `pf-polar` | Platform | 0 | 0 |  |  |  |  |
| Weather Radar Network | `pf-radar` | Platform | 0 | 0 |  |  |  |  |
| Southern Plains Supersite | `pf-site` | Platform | 0 | 0 |  |  |  |  |
