# CMAP: CPC Merged Analysis of Precipitation

Dataset in the workshop graph. Id `cmap`. Short name: CMAP.

A global precipitation analysis on a 2.5° grid from January 1979, made by merging a rain-gauge analysis with several satellite estimates; an enhanced version also uses model (reanalysis) precipitation. It comes as monthly values (still extended), pentad (5-day) values to 2017, a real-time pentad from 2000 and monthly climatologies.

- Kind: Gridded merged gauge and satellite precipitation analysis
- Owner: NOAA CPC
- Curator: NOAA CPC (producer; serves the original files; Pingping Xie the only named contact); NOAA PSL (netCDF copy); NOAA Climate Prediction Center (CPC); NOAA NWS NCEP; Producer; makes and serves the original files
- Archive: NOAA PSL; NOAA CPC; NSF NCAR GDEX (copy)
- Provider: NOAA Climate Prediction Center (CPC), National Centers for Environmental Prediction (NCEP), which makes it and serves the original files; NOAA Physical Sciences Laboratory (PSL) serves a netCDF copy
- Version: Monthly v2611 (November 2026; the monthly series is reissued under a new version name each month)
- Period of record: January 1979 - Present
- Update status: Ongoing: CPC posts a new monthly version each month (v2611, to October 2026, posted 10 November 2026) and rewrites the real-time pentad every five days; the standard and enhanced pentads stopped in 2017.
- Precipitation basis: Merged: rain-gauge analyses + satellite estimates (infrared and microwave); the enhanced version adds model (reanalysis) precipitation
- Coverage: Global
- Spatial resolution: 2.5°; 2.5° × 2.5°
- Temporal resolution: Monthly; pentad (5-day) to 2017; real-time pentad from 2000
- Notes: Monthly and 5-day precipitation for the whole globe from NOAA's Climate Prediction Center, made by merging a rain-gauge analysis with five satellite estimates: geostationary infrared (GPI), outgoing longwave radiation (OPI), SSM/I scattering and emission microwave estimates from July 1987, and MSU microwave over the oceans before that. The mix of inputs changes over the record, and CPC warns of discontinuities before and after 2009. The "enhanced" version also fills gaps with model (reanalysis) precipitation; the "standard" version does not. Since NCEP retired its CDAS reanalysis in March 2026, no source says what model fills the enhanced field.

CPC still extends the monthly analysis and the real-time pentad (standard only, from 2000); the standard and enhanced pentads stopped in 2017. No archive of record holds CMAP. The DOI is for NSF NCAR GDEX's historical copy, which ends in June 2006 and whose files are not publicly accessible now; NOAA's own copies have no DOI.
- DOI: https://doi.org/10.5065/4QKP-PF57

## Scores

- R* (0–100, higher = more vulnerable): 45. Median 45, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 29. Median 29.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer BF98 | expert | 29 | Moderate Priority |  |  |  |  | 2026-12-14 |
| R* | R* Scoring Calculator | Scorer CBC4 | expert | 45 | Stabilize & Mirror | 50 | 25 | 20 | 15 | 2026-12-14 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): maintained and distributed by, high. CPC's own server holds the native files (ASCII monthly, binary pentads); not a formal archive.
- NOAA PSL (`noaa-psl`, archive): maintained and distributed by, high. PSL converts CPC's files to netCDF and serves them (THREDDS, OPeNDAP, downloads); the monthly files match CPC's, the real-time pentads lag about a month.
- NOAA NWS (`noaa-nws`, organization): main funder, high. No award or line names CMAP: it is paid for out of CPC's base budget.
- Person 2FE2 (`person-2fe2135c`, person): team member, high
- Person 6572 (`person-6572b69a`, person): lead, high
- Gauge blending (Reynolds 1988) (`cmap-gauge-blending`, processing step): processing method, high. Step 2 over land: the gauge analysis and the step-1 field are blended by the method of Reynolds (1988), the gauges giving the amplitude and the satellites the shape.
- Ocean bias removal (atoll gauges) (`cmap-ocean-adjustment`, processing step): processing method, high. Step 2 over the ocean: the step-1 bias is removed by comparison with the atoll gauges in the tropics (in full from 20°N to 20°S, tapering to none by 40°) and by assumption in the extratropics.
- GPCP V1 (`gpcp-v1`, dataset): validated against, medium. Xie and Arkin compared CMAP with the merged analysis of Huffman et al. (GPCP): close over land and the tropical and subtropical oceans, different over the extratropical oceans. GPCP is an independent product, not a…
- ERDDAP (upwell) (`psl-erddap-upwell`, organization): access service, low. Passes on PSL's THREDDS files: 9 CMAP datasets, for extraction and subsetting; not a separate copy.
- NOAA OAR (`noaa-oar`, organization): smaller funding route, low. OAR's laboratories line pays for PSL's netCDF copy and its documentation (an unnamed "PSL/NOAA Data Curator"); PSL has been proposed for closure, and no document names CMAP.

## What depends on it directly

- CMAP rescaled to GPCP V2.1 (`merra2-cmap-rescaling`, processing step): direct input, high
- GPCP V2.1 pentads (`gpcp-v21-pentad`, dataset): built from it, high
- MERRA-2 (`merra-2`, dataset): built from it, high
- NARR Daily (`narr-daily`, dataset): built from it, high
- Ocean taper (`narr-ocean-taper`, processing step): historical source, low

## Datasets downstream

8 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), GPCP V2.1 pentads (`gpcp-v21-pentad`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`), NARR Daily (`narr-daily`).
Leaving out paths through a processing step (the page's cascade view): 6.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
