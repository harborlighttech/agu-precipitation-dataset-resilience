# Instruments (8)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

## Dual-Frequency Precipitation Radar

- id: `ins-dfr`
- type: Instrument (Satellite sensor)
- short name: DFR
- instrument type: Radar
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → instruments; this → produced datasets
- Organization USRI (`org-usri`): this → calibration facility
- Person Radiometer Calibration Specialist (P-09) (`p-09`): this → responsible
- Platform Core Precipitation Observatory (`pf-core`): this → deployment; other → instruments

## Laser Disdrometer

- id: `ins-dsd`
- type: Instrument (Ground sensor)
- short name: DSD
- instrument type: In-situ sensor
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset SDSD (`ds-site-dsd`): other → instruments; this → produced datasets
- Organization ARMF (`org-armf`): this → calibration facility
- Person Radar QPE Scientist (P-13) (`p-13`): this → responsible
- Platform Southern Plains Supersite (`pf-site`): this → deployment; other → instruments

## Infrared Imager

- id: `ins-iri`
- type: Instrument (Satellite sensor)
- short name: IRI
- instrument type: Radiometer
- status: Testing

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset GEO-IR (`ds-geo-ir`): other → instruments; this → produced datasets
- Organization USRI (`org-usri`): this → calibration facility
- Person Distribution Service Manager (P-08) (`p-08`): this → responsible
- Platform Geostationary Imager East (`pf-geo`): this → deployment; other → instruments

## Microwave Imager

- id: `ins-mwi`
- type: Instrument (Satellite sensor)
- short name: MWI
- instrument type: Radiometer
- status: Testing

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → instruments; this → produced datasets
- Organization USRI (`org-usri`): this → calibration facility
- Person Mission Project Scientist (P-05) (`p-05`): this → responsible
- Platform Core Precipitation Observatory (`pf-core`): this → deployment; other → instruments

## Microwave Sounder

- id: `ins-mws`
- type: Instrument (Satellite sensor)
- short name: MWS
- instrument type: Radiometer
- status: Operational

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → instruments; this → produced datasets
- Organization USRI (`org-usri`): this → calibration facility
- Person International Data Liaison (P-17) (`p-17`): this → responsible
- Platform Polar Orbiter B (`pf-polar`): this → deployment; other → instruments

## S-band Doppler Radar

- id: `ins-sbr`
- type: Instrument (Ground sensor)
- short name: SBR
- instrument type: Radar
- status: Testing

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset RQPE (`ds-radar-qpe`): other → instruments; this → produced datasets
- Organization HMRL (`org-hmrl`): this → calibration facility
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → responsible
- Platform Weather Radar Network (`pf-radar`): this → deployment; other → instruments

## Tipping-Bucket Rain Gauge

- id: `ins-tbg`
- type: Instrument (Ground sensor)
- short name: TBG
- instrument type: In-situ sensor
- status: Failed

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (5):
- Dataset DSPR (`ds-gauge-daily`): other → instruments; this → produced datasets
- Dataset HSPO (`ds-gauge-hourly`): other → instruments; this → produced datasets
- Organization NWRC (`org-nwrc`): this → calibration facility
- Person Gauge Network Coordinator (P-10) (`p-10`): this → responsible
- Platform Cooperative Gauge Network (`pf-gauge`): this → deployment; other → instruments

## Weighing Precipitation Gauge

- id: `ins-wgg`
- type: Instrument (Ground sensor)
- short name: WGG
- instrument type: In-situ sensor
- status: Testing

Criticality: 0 dataset(s) downstream; 0 direct dependent(s); chance of failure not estimated (no field to base it on).

Links (4):
- Dataset DSPR (`ds-gauge-daily`): other → instruments; this → produced datasets
- Organization NWRC (`org-nwrc`): this → calibration facility
- Person Gauge Network Coordinator (P-10) (`p-10`): this → responsible
- Platform Cooperative Gauge Network (`pf-gauge`): this → deployment; other → instruments
