# GPCP Daily v3.3: Global Precipitation Climatology Project

Dataset in the workshop graph. Id `gpcp-daily`. Short name: GPCP Daily V3.3; GPCP Daily; GPCP V3.3 Daily; GPCPDAY.

The companion to the GPCP Monthly analysis: globally complete daily precipitation on a 0.5° grid from January 1998, with each day scaled so the month adds up to the GPCP Monthly. The files hold the daily precipitation rate and the probability that it falls as liquid. V3.3 is the current version. It replaces V3.2 (0.5°, June 2000 to September 2021) and the 1° One-Degree Daily V1.3 (October 1996 on), which NCEI labels superseded.

- Kind: Gridded merged satellite-gauge precipitation analysis
- Owner: NASA GSFC and the GPCP team
- Curator: Robert F. Adler (University of Maryland); NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Data archive and stewardship
- Archive: NOAA NCEI; NASA GES DISC
- Provider: University of Maryland (computes the NCEI copy); the NASA MEaSUREs GPCP team at NASA Goddard, the University of Maryland and the University of Arizona (develops V3); NOAA NCEI and NASA GES DISC (archives)
- Version: V3.3
- Period of record: January 1998 - Present
- Update status: Ongoing but irregular: paused in 2024 for an infrared recalibration, extended to December 2025 in 2026.
- Precipitation basis: Satellites; gauges only through the GPCP Monthly it is scaled to
- Coverage: Global
- Spatial resolution: 0.5°; 0.5° × 0.5°
- Temporal resolution: Daily
- Notes: Combines IMERG V07 Final between 55°N and 55°S (V07 Late for October–December 2025) with TOVS and AIRS sounder estimates nearer the poles, then scales each day to the GPCP V3.3 Monthly, which holds the GPCC gauges. Computed at the University of Maryland for NOAA NCEI; NASA GES DISC also archives it. Replaces V3.2 and the 1° V1.3 One-Degree Daily product.
- DOI: https://doi.org/10.25921/9b5m-ka77

## Scores

- R* (0–100, higher = more vulnerable): 33, 55.5, 90. Median 55.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer BF98 | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Scoring Calculator | Scorer 6E5D | expert | 33 | Monitor | 0 | 60 | 60 | 70 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 6E5D | expert | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | expert, heavy user | 90 | Mirror now | 75 | 100 | 0 | 100 | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer 7DB2 | expert | 55.5 | Stabilize and mirror | 0 | 85 | 0 | 100 | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. Since 2025 NCEI also publishes V3.3 as a NOAA Climate Data Record (DOI 10.25921/9b5m-ka77), computed by the University of Maryland and submitted to NCEI; NCEI's own access directory holds only the 1DD V1.3.
- IMERG Late V07 (`imerg-late-run`, dataset): built from it, high. GPCP Daily V3.3 used IMERG V07 Late in place of Final for October–December 2025.
- MERRA-2 (`merra-2`, dataset): built from it, high. GPCP V3.3's probability of liquid phase is a diagnostic "based strictly on the MERRA-2 global analysis" (surface temperature, humidity and pressure).
- NASA GES DISC (`nasa-ges-disc`, organization): maintained and distributed by, high. The home of V3.3 (GPCPDAY 3.3, DOI 10.5067/MEASURES/GPCP/DATA307) and V3.2; Earthdata Login required.
- NASA GSFC (`nasa-gsfc`, organization): produces it, high. George Huffman (Code 612) leads the V3.3 ATBDs; the release notes' authors are at NASA Goddard, SSAI, the University of Maryland and the University of Arizona. Which group runs routine production for GES DISC isn't…
- NASA MEaSUREs (U. Arizona) (`nasa-measures-gpcp`, organization): main funder, high. NASA's MEaSUREs program funds V3.x and the coming V4 (PI Ali Behrangi, University of Arizona).
- U. Arizona (`univ-arizona`, organization): produces it, high. Ali Behrangi's group: he has been PI of the MEaSUREs project since 2017, Yang Song and K. Kingsley Kumah are on the 2025–2026 author lists, and the group leads GPCP V4 (0.1°, "targeting mid 2027").
- UMD ESSIC (`umd-essic`, organization): produces it, high. Computes NCEI's V3.3 CDR copy (PI Robert Adler), as it does the 1DD V1.3.
- Person 1842 (`person-18425493`, person): team member, high
- Person 5310 (`person-531022db`, person): team member, high
- Person 6C50 (`person-6c50b300`, person): team member, high
- Person 8818 (`person-8818c2da`, person): team member, high
- Person 88A8 (`person-88a8c176`, person): team member, high
- Person 9B75 (`person-9b75d6c9`, person): team member, high
- Person E0D5 (`person-e0d56d67`, person): team member, high
- Person E6F3 (`person-e6f3b65b`, person): team member, high
- Diagnostic review (`gpcp-daily-diagnostics`, processing step): quality control, high. Diagnostic plots of selected months, compared with climatologies and V3.2, with attention to large-area time series where input records change; input or processing errors are corrected or documented. There is no…
- STC at NASA GSFC (`stc-gsfc`, organization): contractor, medium. Employs David Bolvin and Eric Nelkin, the two Goddard staff besides Huffman who run the V3 code, on their GSFC staff pages (they were with SSAI until Goddard's atmosphere support contract moved to STC, from 30…
- PERSIANN-CDR (`persiann-cdr-daily`, dataset): indirect input, low. UC Irvine's PERSIANN-CDR 3-hourly files are the Monthly's geostationary infrared estimate (60°N–S), calibrated to the GPROF microwave estimates; the GPCP team says V3.3 uses them before PERSIANN-CDR's own adjustment…
- CISESS (`cisess`, organization): cooperative institute, low. NOAA's CISESS cooperative agreement with UMD/ESSIC pays for routine CDR production for NCEI.

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
