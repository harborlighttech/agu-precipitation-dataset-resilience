# Overview: US Federal Climate Data Knowledge Graph Template

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

Schema 4.0.0, data last updated 2026-12-15.

Records: 14 datasets, 18 people, 8 organizations, 8 systems, 8 instruments, 6 platforms, 6 funding sources; 76 dependency records; 258 links in total.

## Datasets by R* vulnerability (0–100, higher = more vulnerable)

| Dataset | id | R* | Risk level | D | P | RRS | DIRS | Datasets downstream |
|---|---|---|---|---|---|---|---|---|
| Hourly Station Precipitation Observations | `ds-gauge-hourly` | 79.5 | Critical | 100 | 50 | 0 | 45 | 8 |
| Daily Station Precipitation Record | `ds-gauge-daily` | 78.5 | Critical | 100 | 50 | 0 | 35 | 6 |
| Gridded Monthly Gauge Analysis | `ds-gauge-monthly` | 65.0 | High | 70 | 50 | 0 | 20 | 5 |
| Supersite Drop Size Distribution Record | `ds-site-dsd` | 59.5 | High | 60 | 75 | 60 | 50 | 0 |
| Geostationary Infrared Brightness Temperatures | `ds-geo-ir` | 54.5 | High | 80 | 75 | 100 | 0 | 5 |
| Global Monthly Precipitation Climate Data Record | `ds-global-monthly` | 54.0 | High | 70 | 60 | 60 | 0 | 3 |
| Global Daily Precipitation Climate Data Record | `ds-global-daily` | 42.5 | Medium | 25 | 75 | 60 | 20 | 0 |
| Spaceborne Radar Reflectivity Profiles, Level 1 | `ds-sat-radar-l1` | 41.5 | Medium | 40 | 65 | 80 | 20 | 6 |
| Radar Quantitative Precipitation Estimates | `ds-radar-qpe` | 39.0 | Medium | 45 | 15 | 40 | 45 | 1 |
| Passive Microwave Precipitation Retrievals, Level 2 | `ds-sat-pmw-l2` | 38.5 | Medium | 25 | 75 | 80 | 20 | 5 |
| Multi-Satellite Merged Precipitation, Half-Hourly | `ds-sat-merged` | 36.5 | Medium | 25 | 75 | 80 | 0 | 4 |
| Regional Reanalysis Precipitation Fields | `ds-reanalysis` | 35.0 | Medium | 25 | 50 | 60 | 20 | 0 |
| Standardized Precipitation Drought Index | `ds-drought` | 31.0 | Medium | 25 | 50 | 80 | 20 | 0 |
| Radar-Gauge Merged Hourly Precipitation | `ds-radar-gauge` | 28.5 | Low | 45 | 0 | 60 | 25 | 0 |

## Most critical records (by datasets downstream)

| Record | id | Type | Datasets downstream | Chance of failure | Risk-weighted |
|---|---|---|---|---|---|
| Gauge Ingest and Quality Control System | `sys-gaugeqc` | System | 11 | 0.70 | 7.7 |
| Gauge QC Lead (P-11) | `p-11` | Person | 11 | 0.40 | 4.4 |
| Gauge Network Coordinator (P-10) | `p-10` | Person | 9 | 0.90 | 8.1 |
| Cooperative Observer Network Program | `fund-coop` | Funding source | 9 | 0.80 | 7.2 |
| Satellite Precipitation Processing System | `sys-satproc` | System | 8 | 0.90 | 7.2 |
| Hourly Station Precipitation Observations | `ds-gauge-hourly` | Dataset | 8 | 0.80 | 6.4 |
| Precipitation Mission Operations Appropriation | `fund-mission` | Funding source | 8 | 0.15 | 1.2 |
| Processing System Engineer (P-07) | `p-07` | Person | 8 | 0.15 | 1.2 |
| Mission Project Scientist (P-05) | `p-05` | Person | 7 | 0.70 | 4.9 |
| Radiometer Calibration Specialist (P-09) | `p-09` | Person | 6 | 0.90 | 5.4 |
| Daily Station Precipitation Record | `ds-gauge-daily` | Dataset | 6 | 0.79 | 4.7 |
| Gridded Analysis Scientist (P-12) | `p-12` | Person | 6 | 0.60 | 3.6 |
| Spaceborne Radar Reflectivity Profiles, Level 1 | `ds-sat-radar-l1` | Dataset | 6 | 0.41 | 2.5 |
| Distribution Service Manager (P-08) | `p-08` | Person | 6 | 0.35 | 2.1 |
| Satellite Data Distribution Service | `sys-satdist` | System | 6 | 0.15 | 0.9 |
