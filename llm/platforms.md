# Platforms (6)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Core Precipitation Observatory

- id: `pf-core`
- type: Platform (Satellite)
- platform type: Satellite
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (5):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → instruments; other → platforms
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → instruments; other → platforms
- Instrument DFR (`ins-dfr`): other → deployment; this → instruments
- Instrument MWI (`ins-mwi`): other → deployment; this → instruments
- Organization SAOC (`org-saoc`): this → owner; this → operator

## Cooperative Gauge Network

- id: `pf-gauge`
- type: Platform (Ground station)
- platform type: Ground station
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (5):
- Dataset DSPR (`ds-gauge-daily`): other → instruments; other → platforms
- Dataset HSPO (`ds-gauge-hourly`): other → instruments; other → platforms
- Instrument TBG (`ins-tbg`): other → deployment; this → instruments
- Instrument WGG (`ins-wgg`): other → deployment; this → instruments
- Organization NWRC (`org-nwrc`): this → owner; this → operator

## Geostationary Imager East

- id: `pf-geo`
- type: Platform (Satellite)
- platform type: Satellite
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (3):
- Dataset GEO-IR (`ds-geo-ir`): other → instruments; other → platforms
- Instrument IRI (`ins-iri`): other → deployment; this → instruments
- Organization SAOC (`org-saoc`): this → owner; this → operator

## Polar Orbiter B

- id: `pf-polar`
- type: Platform (Satellite)
- platform type: Satellite
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (3):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → instruments; other → platforms
- Instrument MWS (`ins-mws`): other → deployment; this → instruments
- Organization IPMO (`org-ipmo`): this → owner; this → operator

## Weather Radar Network

- id: `pf-radar`
- type: Platform (Ground station)
- platform type: Ground station
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (3):
- Dataset RQPE (`ds-radar-qpe`): other → instruments; other → platforms
- Instrument SBR (`ins-sbr`): other → deployment; this → instruments
- Organization HMRL (`org-hmrl`): this → owner; this → operator

## Southern Plains Supersite

- id: `pf-site`
- type: Platform (Tower)
- platform type: Tower
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (3):
- Dataset SDSD (`ds-site-dsd`): other → instruments; other → platforms
- Instrument DSD (`ins-dsd`): other → deployment; this → instruments
- Organization ARMF (`org-armf`): this → owner; this → operator
