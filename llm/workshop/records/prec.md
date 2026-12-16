# PREC: NOAA Precipitation Reconstruction

Dataset in the workshop graph. Id `prec`. Short name: PREC.

A global monthly precipitation analysis that combines land rain-gauge observations with reconstructed ocean precipitation. CPC's README calls it "The CPC Monthly PRECipitation REConstruction data set (PREC)".

- Kind: Gridded gauge analysis (land) and statistical reconstruction (ocean)
- Owner: NOAA CPC
- Curator: NOAA CPC (producer); NOAA PSL (distributor); NOAA Climate Prediction Center (CPC); NOAA NWS NCEP; Producer; makes and serves the original files
- Archive: NOAA PSL; NOAA CPC
- Provider: NOAA Climate Prediction Center (CPC)
- Version: V1.0
- Period of record: January 1948 - Present
- Update status: Ongoing, monthly: both CPC and PSL had data through November 2026 in early December 2026.
- Precipitation basis: Merged: land gauges, with an ocean reconstruction from gauges and satellite estimates
- Coverage: Global
- Spatial resolution: 2.5°; 2.5° × 2.5°
- Temporal resolution: Monthly
- Notes: Monthly precipitation anomalies for land and ocean, made by NOAA's Climate Prediction Center (CPC). Land values are interpolated from rain gauges: GHCN version 2 and CPC's CAMS until 2009, CAMS alone since. Ocean values (PREC/O) are reconstructed from island and land gauges, using patterns fixed from 1979-1998 satellite estimates. Published as anomalies only, at 2.5°. PREC/L, the land part, is listed separately. No dataset DOI.

## Scores

- R* (0–100, higher = more vulnerable): 32. Median 32, tier Monitor.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer BF98 | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Scoring Calculator | Scorer CBC4 | expert | 32 | Monitor | 0 | 25 | 0 | 45 | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): maintained and distributed by, high. CPC's server holds the full record as yearly binary files of monthly anomalies at 2.5°.
- PREC/L (`precl`, dataset): direct input, high. The land part: CPC's monthly gauge analysis over global land (its own steps are on PREC/L's page).
- NOAA NWS (`noaa-nws`, organization): main funder, high. NWS's "Analyze, Forecast and Support" line ($589.5 million enacted in FY2023 and FY2024) supports seven NCEP centers, CPC among them; no budget names the dataset. CPC has been relabelled the Weather Prediction…
- Person 0200 (`person-0200f8ed`, person): team member, high
- EOF reconstruction (PREC/O) (`prec-eof-reconstruction`, processing step): processing method, high. PREC/O: historical gauge observations over islands and land (stations with 10 or more years in 1979–1998 that correlate with the local OPI above 50%) are projected onto the modes to reconstruct ocean precipitation,…
- ERDDAP (upwell) (`psl-erddap-upwell`, organization): access service, low. Passes on PSL's OPeNDAP files: the PREC anomaly, to 2026-10-01.
- NOAA OAR (`noaa-oar`, organization): smaller funding route, low. OAR's "Climate Laboratories & Cooperative Institutes" line pays for PSL, which serves the netCDF copy; the FY2025 request cut it by $10.2 million (grants to cooperative institutes), and later requests proposed…

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
