# MRMS MultiSensor QPE: Multi-Radar Multi-Sensor Quantitative Precipitation Estimate

Dataset in the workshop graph. Id `mrms-qpe`. Short name: MRMS QPE; MRMS MultiSensor QPE; MS QPE.

Hourly gridded precipitation estimates on a 0.01° (about 1 km) grid for the contiguous United States, Alaska, Hawaii, the Caribbean and Guam, from NOAA's Multi-Radar Multi-Sensor system. The MultiSensor algorithm prefers radar QPE corrected with gauges and fills in with Mountain Mapper (gauges with PRISM climatology) and HRRR/RAP model forecasts where radar coverage is poor. Accumulations of 1, 3, 6, 12, 24, 48 and 72 hours come in two passes, the second with more gauges. It started with MRMS v12.0 on 14 October 2020.

- Kind: Gridded merged radar and gauge precipitation analysis
- Curator: NOAA National Severe Storms Laboratory (develops MRMS, with the University of Oklahoma's CIWRO); NOAA NCEP Central Operations runs it operationally; NOAA National Severe Storms Laboratory (NSSL); NOAA Office of Oceanic and Atmospheric Research; Develops MRMS and its QPE, with the University of Oklahoma's CIWRO; NOAA NCEP runs it operationally
- Archive: NOAA NODD on AWS; NOAA NCEP (real-time); Microsoft Planetary Computer (copy)
- Provider: NOAA National Weather Service: NCEP Central Operations (NCO) runs MRMS operationally as an Integrated Dissemination Program (IDP) application; NOAA's National Severe Storms Laboratory (NSSL) and the University of Oklahoma's Cooperative Institute for Severe and High-Impact Weather Research and Operations (CIWRO) develop it
- Version: MRMS v12.3.2
- Period of record: 14 Oct 2020 - Present
- Update status: Ongoing: new files every hour in two passes; MRMS v12.3.2 (June 2026) is current and v12.4.0 is planned for December 2026.
- Precipitation basis: Merged: weather radar (NEXRAD WSR-88D and Canadian radars) + rain gauges; model forecasts and Mountain Mapper fill where radar coverage is poor
- Coverage: CONUS
- Spatial resolution: 0.01° (about 1 km); 0.01° × 0.01° (about 1 km)
- Temporal resolution: Hourly (1-hour accumulations every hour; also 3, 6, 12, 24, 48 and 72 hours)
- Notes: Gridded precipitation for the United States from NOAA's Multi-Radar Multi-Sensor system, which combines NEXRAD and Canadian weather radars with rain gauges every hour. Where radar coverage is poor (mountains, far from radars) it fills in with gauge-based Mountain Mapper estimates and HRRR/RAP model forecasts. Each hour comes in two passes: Pass 1 about 20 minutes after the hour, with fewer gauges, and Pass 2 about 60 minutes after, with more.

MultiSensor QPE started on 14 October 2020 with MRMS v12.0; MRMS itself has run at NCEP since 29 September 2014, with earlier gauge-corrected products. It is not the same as MRMS RadarOnly QPE, which uses radar alone. The dataset has no DOI and no NCEI archive: NCEP's own server keeps only about a day of files, and the full record is in NOAA's NODD bucket on AWS (its October 2020 to June 2022 files were loaded in March 2023). NODD's Google Cloud and Azure copies start on 21 July 2022.
- DOI: https://doi.org/10.26023/3DV0-MMTQ-XP01

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer F992 | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person 0350 (`person-03503c7a`, person): lead, high
- Person 2F78 (`person-2f786206`, person): lead, high
- Person D9DB (`person-d9dbfecf`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
