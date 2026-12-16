# GridSat-B1 v02r01: Gridded Satellite IR Brightness Temperatures from ISCCP B1

Dataset in the workshop graph. Id `gridsat`. Short name: GridSat-B1; GridSat; Geostationary IR Channel Brightness Temperature - GridSat-B1.

Geostationary weather-satellite observations from the ISCCP B1 archive, merged onto one equal-angle 0.07° grid (about 8 km) from 70°S to 70°N every 3 hours from 1 January 1980. At each grid point the satellite with the most direct (nadir-most) view is used. The files hold infrared window (about 11 µm), infrared water vapor (about 6.7 µm) and visible (about 0.6 µm) channels. Only the infrared window channel is inter-calibrated (against HIRS, and against VIIRS VGAC since 1 October 2024) and meets CDR standards; the visible data are for display only. Each 3-hourly file is a snapshot nearest the nominal time, not an average.

- Kind: Gridded satellite brightness temperatures (a Fundamental Climate Data Record); not a precipitation product
- Curator: Kenneth R. Knapp (principal investigator; NCEI lists him with Knapp WeatherSat Services LLC); NOAA NCEI archives the CDR; NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Archive and CDR stewardship (ChatGPT: "NOAA NCEI / NOAA Climate Data Record Program")
- Archive: NOAA NCEI; NOAA NODD on AWS (copy); Google Earth Engine (copy to September 2024)
- Provider: NOAA National Centers for Environmental Information (NCEI); principal investigator Ken Knapp
- Version: v02r01 (Version 2; "v2.1" in the 2026 user guide)
- Period of record: 1 Jan 1980 - Present
- Update status: Ongoing; in 2026 each month is added early the next month (November 2026 was posted on 4 December 2026). Updates paused from April 2024 to April 2025 while the calibration moved from HIRS to VGAC.
- Precipitation basis: Satellite imagery (geostationary IR window, water vapor and visible channels as brightness temperatures); not a precipitation estimate
- Coverage: Quasi-global
- Spatial resolution: 0.07° (about 8 km at the equator); 0.07° × 0.07° (about 8 km at the equator)
- Temporal resolution: 3-hourly (instantaneous images at 00, 03, ..., 21 UTC, not averages)
- Notes: Global images from geostationary weather satellites (GOES, Meteosat, GMS/MTSAT/Himawari and others), taken from the ISCCP B1 archive and put on one 0.07° grid every 3 hours from 1980. Each file holds infrared window (about 11 µm), water vapor (about 6.7 µm) and visible (about 0.6 µm) brightness temperatures; only the infrared window channel is calibrated across satellites to climate-record quality.

This is not a precipitation estimate: it is satellite imagery that precipitation products use as an input (PERSIANN-CDR is made from it). The current version is v02r01 (called v2.1 in the 2026 user guide), DOI 10.7289/V59P2ZKR. Since 1 October 2024 VIIRS (VGAC) data replace HIRS as the calibration reference.
- DOI: https://doi.org/10.7289/V59P2ZKR

## Scores

- R* (0–100, higher = more vulnerable): 41.5. Median 41.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 19. Median 19.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer BA23 | expert | 41.5 | Stabilize and mirror | 0 | 100 | 60 | 35 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer BA23 | expert | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person 7C66 (`person-7c66da7a`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
