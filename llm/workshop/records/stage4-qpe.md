# Stage IV QPE: NCEP Stage IV Quantitative Precipitation Estimate

Dataset in the workshop graph. Id `stage4-qpe`. Short name: Stage IV; ST4; NCEP Stage IV.

A national mosaic of the hourly and 6-hourly precipitation analyses made by the National Weather Service's River Forecast Centers from NEXRAD radar and rain gauges, with manual quality control. NCEP's EMC has made it since late 2001 and it is archived from 1 January 2002, on the roughly 4 km HRAP grid over the contiguous United States, with Alaska and Puerto Rico since 2017.

- Kind: Gridded merged radar and gauge precipitation analysis
- Curator: NOAA NCEP Environmental Modeling Center (mosaics the River Forecast Centers' analyses; Ying Lin, contact); NSF NCAR (archive); NOAA NCEP Environmental Modeling Center (EMC); NOAA National Weather Service; Makes the national mosaic from the River Forecast Centers' analyses
- Archive: NSF NCAR GDEX; NSF NCAR EOL; NOAA NCEP (real-time); NOAA NWPS; USGS (copy)
- Provider: NOAA National Weather Service: the NCEP Environmental Modeling Center (EMC) mosaics the River Forecast Centers' analyses; archived by NSF NCAR (EOL and GDEX)
- Version: pcpanl v4.1.4 (NCEP's production code)
- Period of record: 1 Jan 2002 - Present
- Update status: Ongoing: new hourly analyses every hour (NCEP's NOMADS had 11 December 2026); NSF NCAR GDEX's archive is current to October 2026.
- Precipitation basis: Merged: NEXRAD weather radar + rain gauges, analysed and quality-controlled by the NWS River Forecast Centers
- Coverage: CONUS
- Spatial resolution: About 4 km (HRAP grid: 4.7625 km at 60°N)
- Temporal resolution: Hourly, 6-hourly and 24-hourly (12Z–12Z); Alaska 6-hourly and 24-hourly only
- Notes: Hourly precipitation for the contiguous United States from NOAA's National Centers for Environmental Prediction (NCEP): a national mosaic of the analyses made by the 12 CONUS River Forecast Centers (RFCs), which combine NEXRAD radar estimates with rain gauges and check them by hand. The RFCs now use different methods (MPE at most, Mountain Mapper in the West, P1 at ABRFC), so the analyses can jump at RFC borders, and some RFCs' hourly analyses get no manual check. Alaska (6-hourly and 24-hourly, qualitative) and Puerto Rico were added in spring 2017. The files changed from GRIB1 to GRIB2 on 20 July 2020.

The DOI 10.5065/D6PG1QDD is NSF NCAR EOL's Stage IV record (dataset 21.093); NSF NCAR GDEX's collection (d507005, DOI 10.5065/D69Z93M3) holds Stage IV with Stage II and the pre-2002 national analysis, and is where EOL sends users.
- DOI: https://doi.org/10.5065/D6PG1QDD

## Scores

- R* (0–100, higher = more vulnerable): 68. Median 68, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 29. Median 29.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  | 75 |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | heavy user | 68 | Stabilize & Mirror | 75 | 50 | 15 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4B10 | heavy user | 29 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- Person 9B91 (`person-9b9164be`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
