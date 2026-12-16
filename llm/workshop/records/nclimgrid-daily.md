# nClimGrid-Daily: NOAA Daily Gridded Temperature and Precipitation

Dataset in the workshop graph. Id `nclimgrid-daily`. Short name: nClimGrid-Daily.

Daily gridded precipitation and temperature, and regional averages, for the contiguous United States. Based on GHCN-Daily station observations.

- Kind: Gridded analysis interpolated from station observations
- Owner: NOAA NCEI
- Curator: NOAA NCEI; NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Maintains and archives the dataset
- Archive: NOAA NCEI
- Provider: NOAA National Centers for Environmental Information (NCEI)
- Version: v1.0.0
- Period of record: January 1951 - Present
- Update status: Ongoing; updated daily.
- Precipitation basis: Gauge-based (interpolated from GHCN-Daily stations)
- Coverage: CONUS
- Spatial resolution: 1/24° (about 5 km); 1/24° (about 0.0417°), nominally 5 km
- Temporal resolution: Daily
- Notes: Daily precipitation and temperature grids and regional averages for the contiguous U.S., interpolated from GHCN-Daily station observations with thin-plate smoothing splines (ANUSPLIN). Preliminary data are usually available 2-3 days after the observation date. Archived by NOAA NCEI, with cloud copies.
- DOI: https://doi.org/10.25921/c4gt-r169

## Scores

- R* (0–100, higher = more vulnerable): 47. Median 47, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 13. Median 13.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 6637 | expert | 47 | Stabilize & Mirror | 30 | 35 | 0 | 45 | 2026-12-14 |
| UReDI | UReDI Calculator | Scorer 6637 | expert | 13 | Low Priority |  |  |  |  | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  | 100 | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. Produces and archives nClimGrid-Daily and distributes it as NetCDF and CSV files.
- ASOS (`asos`, dataset): contributing network, high. The NWS's automated airport stations, 1992 to the present, midnight observations: precipitation and temperature.
- GHCN-Daily (`ghcn-daily`, dataset): direct input, high. The only source of its station values: daily `PRCP`, `TMAX` and `TMIN` reports for the contiguous U.S., used only if they passed all of GHCN-Daily's logical, serial and spatial quality checks.
- NOAA NESDIS (`noaa-nesdis`, organization): main funder, high. Pays for it from the NCEI line of NESDIS's budget ($69.0 million enacted for FY2026). The dataset has no budget line of its own, and NOAA publishes no figure for its share.
- Person 56EF (`person-56ef3e02`, person): team member, high
- Monthly nClimGrid consistency (`nclimgrid-monthly-alignment`, processing step): processing method, high. Each month's daily totals at each grid point are scaled to match the monthly nClimGrid, about the 4th of the next month; until then the files are "prelim".
- Daymet V4 R1 (`daymet-daily`, dataset): validated against, medium. Daymet version 4's 1-km fields were compared with the same station observations, in the methods paper's validation.
- PRISM (`prism`, dataset): validated against, medium. PRISM's 4-km daily fields were compared with the same station observations on days of major weather, in the methods paper's validation.
- nClimGrid-Monthly (`nclimgrid-monthly`, dataset): consistency reference, medium. The monthly "sister dataset", from 1895, also made with thin-plate splines; the daily grids are scaled to its monthly totals. A target for consistency, not a source of daily values.
- PHA (`pha`, processing step): indirect method, medium. The monthly nClimGrid's temperatures are adjusted for inhomogeneities (Menne and Williams 2009), and the daily temperatures take those adjustments on when they are aligned with it. Not a precipitation method: monthly…
- CISESS (`cisess`, organization): cooperative institute, low. Carl Schreck's work on it is paid through the CISESS cooperative agreement (NA19NES4320002, renewed as NA24NESX432C0001 to 2029). CISESS tasks supported its move into operations (2019–21) and built a prototype for…
- NCEI THREDDS (`ncei-thredds`, organization): access service, low. NCEI's own THREDDS catalog serves the files. It returned HTTP 503 on 3 December 2026, during NCEI's move to the cloud; the HTTPS folders and the cloud copies were current.
- NOAA NIDIS (`noaa-nidis`, organization): smaller funding route, low. "Partially supported" the work, as the methods paper's acknowledgments say; no award or amount was found.

## What depends on it directly

- nClimGrid-Daily area averages (`nclimgrid-area-averages`, dataset): built from it, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: nClimGrid-Daily area averages (`nclimgrid-area-averages`).
Leaving out paths through a processing step (the page's cascade view): 1.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
