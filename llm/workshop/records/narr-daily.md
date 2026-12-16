# NARR Daily: North American Regional Reanalysis

Dataset in the workshop graph. Id `narr-daily`. Short name: NARR Daily; NARR.

A regional reanalysis that combines a numerical weather model with past observations to make a consistent gridded record of weather and climate across North America.

- Kind: Atmospheric regional reanalysis
- Owner: NOAA PSL
- Curator: NOAA PSL (makes and serves the daily files); NARR produced by NCEP, continued by CPC; NOAA Physical Sciences Laboratory (PSL); NOAA OAR PSL; Makes and serves the daily files; contact is the psl.data@noaa.gov mailbox
- Archive: NOAA PSL; NSF NCAR GDEX; NOAA NCEI (to October 2, 2014)
- Provider: NOAA National Centers for Environmental Prediction (NCEP): EMC built NARR and made the 1979-2002 run; CPC runs its continuation (R-CDAS). NOAA PSL makes and serves the daily files
- Period of record: January 1979 - Present
- Update status: Ongoing; PSL lists monthly updates, but its daily files ended on 30 September 2026 when checked in early December 2026 (NCEP's 3-hourly record ran to late November).
- Precipitation basis: Reanalysis (assimilates gauge analyses; CMAP, then CMORPH, over oceans)
- Coverage: North America
- Spatial resolution: About 32 km; About 32 km (about 0.3° at the lowest latitude)
- Temporal resolution: Daily (3-hourly and monthly also available)
- Notes: Regional reanalysis built by NOAA's National Centers for Environmental Prediction (NCEP); since 2003 CPC has continued it as the Regional Climate Data Assimilation System (R-CDAS). NOAA PSL makes the daily files by summing the eight 3-hourly values, and is the only host of them. Precipitation is model output nudged toward gauge analyses over the contiguous U.S. and Mexico (and Canada before 2003) and toward CMAP (before 2003) or CMORPH (from 2003) over the oceans. No dataset DOI.

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  | 75 |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  | 75 |  |  |  | 2026-12-15 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): produces it, high. Prepares the precipitation analyses and runs R-CDAS, NARR's near-real-time continuation since 2003, on NCEP's WCOSS2.
- NOAA PSL (`noaa-psl`, archive): maintained and distributed by, high. The only host of the daily files (1979 on, about two months behind), on its download server and THREDDS. NCEP's original 3-hourly files are at NCAR's GDEX (d608000, the only complete long-term copy), NCEI (to 2014)…
- CMAP (`cmap`, dataset): built from it, high. NARR took its precipitation over the oceans and land south of Mexico from CMAP's pentads in its 1979–2002 run.
- NCEP EMC (`ncep-emc`, organization): produces it, high. Built NARR (the Eta model and EDAS) with its partners and made the 1979–2002 retrospective run.
- NOAA NWS (`noaa-nws`, organization): main funder, high. NWS's "Analyze, Forecast and Support" line supports the NCEP centers, CPC among them, which runs R-CDAS; its "Central Processing" line pays for the WCOSS2 computers it runs on. Neither names NARR.
- NOAA OAR (`noaa-oar`, organization): main funder, high. OAR's "Climate Laboratories & Cooperative Institutes" line pays for PSL, which makes and serves the daily files ($102.3 million enacted in FY2024); no line names NARR. The FY2026 and FY2027 budget requests proposed…
- NOAA OGP (`noaa-ogp`, organization): main funder, high. Funded NARR's development through GAPP/GCIP; who pays now wasn't found.
- Person 0812 (`person-081297e2`, person): lead, high
- Daily sums (PSL) (`psl-daily-sum`, processing step): processing method, high. PSL converts NCEP's 3-hourly GRIB files to netCDF and sums each day's eight accumulations, 00Z to 21Z (checked against the 3-hourly files for one day in 2025; the files' own labels disagree on sum or average).
- PRISM (`prism`, dataset): indirect input, low. A fixed PRISM precipitation climatology (the "mountain mapper") shapes CPC's CONUS gauge analysis for terrain.
- NOAA ARO (`noaa-aro`, organization): smaller funding route, low. Supports PSL's distribution of NARR.

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
