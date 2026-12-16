# PREC/L: NOAA Precipitation Reconstruction over Land

Dataset in the workshop graph. Id `precl`. Short name: PREC/L.

A monthly analysis of global land precipitation based on rain-gauge observations, made by NOAA's Climate Prediction Center and also used as the land part of PREC.

- Kind: Gridded gauge analysis
- Owner: NOAA CPC
- Curator: NOAA CPC (producer); NOAA PSL (distributor); NOAA Climate Prediction Center (CPC); NOAA NWS NCEP; Producer; makes and serves the original files
- Archive: NOAA PSL; NOAA CPC
- Provider: NOAA Climate Prediction Center (CPC)
- Version: V1.0
- Period of record: January 1948 - Present
- Update status: Ongoing, monthly: CPC's 2026 files held January-November 2026 (rewritten 4 December 2026), and PSL had data through November 2026, in early December 2026.
- Precipitation basis: Gauge-based (optimal interpolation of station data)
- Coverage: Global land
- Spatial resolution: 0.5°, 1.0° and 2.5°; 0.5° × 0.5°, 1.0° × 1.0° and 2.5° × 2.5°
- Temporal resolution: Monthly
- Notes: Monthly land precipitation made by NOAA's Climate Prediction Center (CPC): rain-gauge reports interpolated (optimal interpolation) on a 0.5° grid, then averaged to 1.0° and 2.5°. The gauges came from GHCN version 2 and CPC's CAMS until 2009, CAMS alone since (more than 17,000 stations in the original analysis). It is the land part of PREC. No dataset DOI.

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): maintained and distributed by, high. CPC's server holds the full record, 1948 to the present, as yearly binary files at 0.5°, 1.0° and 2.5°.
- CAMS (`cams`, dataset): direct input, high. CPC's own monthly station reports: PREC/L's other station set and its only one since 2009, and the source of the island and land gauges the ocean part needs each month.
- GHCN v2 (monthly) (`ghcn-v2`, dataset): direct input, high. NOAA NCDC's monthly station data, one of PREC/L's two station sets until 2009.
- NOAA NWS (`noaa-nws`, organization): main funder, high. NWS's "Analyze, Forecast and Support" line ($589.5 million enacted in FY2023 and FY2024) supports seven NCEP centers, CPC among them; no budget names the dataset. CPC has been relabelled the Weather Prediction…
- Person 0200 (`person-0200f8ed`, person): team member, high
- Averaging to grid boxes (`precl-box-averaging`, processing step): processing method, high. The analysis is defined at 0.5° grid points, averaged to 0.5° boxes from the four corners, then to 1.0° and 2.5° boxes; each 0.5° box also holds the number of gauges.
- CRU (New et al. 2000) (`cru-new-2000`, dataset): validated against, medium. One of the four published gauge analyses PREC/L was compared with: close agreement in the mean annual cycle (both add interpolated anomalies to a climatology).
- Dai et al. (1997) (`dai-1997`, dataset): validated against, medium. Compared with PREC/L: close agreement in the mean annual cycle.
- GPCC (`gpcc`, dataset): validated against, medium. Compared with PREC/L: PREC/L gives larger amounts, since GPCC interpolates totals directly.
- Xie et al. (1996) (`xie-1996`, dataset): validated against, medium. CPC's earlier gauge analysis (from GHCN version 1 and CAMS), compared with PREC/L: PREC/L gives larger amounts.
- ERDDAP (upwell) (`psl-erddap-upwell`, organization): access service, low. Passes on PSL's OPeNDAP files: 12 PREC/L datasets, to 2026-10-01; two 0.5° titles wrongly say "1948-2012". The IRI Data Library's copy (last updated 2015) went behind a sign-in before IRI's expected shutdown in…
- NOAA OAR (`noaa-oar`, organization): smaller funding route, low. OAR's "Climate Laboratories & Cooperative Institutes" line pays for PSL, which serves the netCDF copy; the FY2025 request cut it by $10.2 million (grants to cooperative institutes), and later requests proposed…

## What depends on it directly

- PREC (`prec`, dataset): direct input, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: PREC (`prec`).
Leaving out paths through a processing step (the page's cascade view): 1.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
