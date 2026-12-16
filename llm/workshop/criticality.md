# Workshop graph: what is downstream of each record

Every record that at least one dataset depends on, directly or through a chain of high dependencies. "Without processing-step paths" is what the page's cascade view shows.

| Record | Id | Type | Datasets downstream | Without processing-step paths | Direct dependents | Downstream dataset ids |
|---|---|---|---|---|---|---|
| Weighing precipitation gauges | `weighing-gauge` | Instrument | 37 | 29 | 5 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, cmorph-cdr, cpc-special-collections, cpc-unified, daymet-annual, daymet-daily, daymet-monthly, dsi-3200, dsi-3206, dsi-3207, frogs, ghcn-daily, ghcn-monthly, ghcnd-coop-paper-forms, ghcnd-gsn-subset, ghcnh, gpcp-daily, gpcp-monthly-v33, gridmet, gsom, hadghcnd, imerg-late-run, imerg-v07-final, isd, lcd, merra-2, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| NOAA NWS | `noaa-nws` | Organization | 36 | 35 | 7 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, cmap, cmorph-cdr, cpc-unified, daymet-annual, daymet-daily, daymet-monthly, frogs, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, gridmet, gsom, hadghcnd, imerg-late-run, imerg-v07-final, isd, lcd, merra-2, narr-daily, nclimgrid-area-averages, nclimgrid-daily, prec, precl, prism, prism-norm91d, ushcn |
| Manual rain gauges | `manual-rain-gauge` | Instrument | 31 | 23 | 3 | aorc, chc-station-archive, chirps-v3-daily, cmorph-cdr, cocorahs, cpc-special-collections, cpc-unified, daymet-annual, daymet-daily, daymet-monthly, dsi-3200, dsi-3206, dsi-3207, frogs, ghcn-daily, ghcn-monthly, ghcnd-coop-paper-forms, ghcnd-gsn-subset, gpcp-daily, gpcp-monthly-v33, gridmet, gsom, hadghcnd, imerg-late-run, imerg-v07-final, merra-2, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| COOP | `coop` | Observing network | 30 | 22 | 7 | aorc, chc-station-archive, chirps-v3-daily, cmorph-cdr, cpc-special-collections, cpc-unified, daymet-annual, daymet-daily, daymet-monthly, dsi-3200, dsi-3206, dsi-3207, frogs, ghcn-daily, ghcn-monthly, ghcnd-coop-paper-forms, ghcnd-gsn-subset, gpcp-daily, gpcp-monthly-v33, gridmet, gsom, hadghcnd, imerg-late-run, imerg-v07-final, merra-2, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| NOAA NCEI | `noaa-ncei` | Archive | 29 | 29 | 7 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, cmorph-cdr, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gpcp-daily, gpcp-monthly-v33, gridmet, gsom, hadghcnd, imerg-late-run, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, persiann-cdr-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Mexico's SMN stations | `mexico-smn-stations` | Observing network | 26 | 18 | 2 | aorc, chc-station-archive, chirps-v3-daily, cmorph-cdr, cpc-special-collections, cpc-unified, daymet-annual, daymet-daily, daymet-monthly, frogs, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gpcp-daily, gpcp-monthly-v33, gridmet, gsom, hadghcnd, imerg-late-run, imerg-v07-final, merra-2, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| AWPAG firmware filtering | `asos-awpag-firmware` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DCP and ACU processing and QC | `asos-acu` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DoD | `dod` | Organization | 23 | 23 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| FAA | `faa` | Organization | 23 | 23 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Freezing rain detection (ABF) | `asos-freezing-rain-detection` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Freezing rain sensor | `asos-freezing-rain-sensor` | Instrument | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| NWS monitoring and review | `asos-nws-monitoring` | Processing step | 23 | 23 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 0AC5 | `person-0ac5d373` | Person | 23 | 23 | 2 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 70A2 | `person-70a20c2d` | Person | 23 | 23 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person C847 | `person-c847369e` | Person | 23 | 23 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Precipitation type and intensity | `asos-precip-identification` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Precipitation validation | `asos-precip-validation` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Present weather sensor (LEDWI) | `asos-ledwi` | Instrument | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Reports and summaries | `asos-reporting` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Tipping-bucket high-rate correction | `asos-htb-correction` | Processing step | 23 | 0 | 1 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Tipping-bucket rain gauges | `tipping-bucket-gauge` | Instrument | 23 | 23 | 3 | aorc, asos, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| ASOS | `asos` | Dataset | 22 | 22 | 10 | aorc, asos-1min, asos-5min, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, ghcnh, gridmet, gsom, hadghcnd, isd, lcd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| NOAA OAR | `noaa-oar` | Organization | 19 | 19 | 2 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, narr-daily, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| CoCoRaHS observing procedures | `cocorahs-observing-procedures` | Processing step | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Colorado Climate Center | `colorado-climate-center` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| CR3000 datalogger | `campbell-cr3000` | Instrument | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Daily manual review | `cocorahs-daily-review` | Processing step | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Daily totals (24-hour LST day) | `uscrn-daily-aggregation` | Processing step | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Data-entry checks | `cocorahs-entry-checks` | Processing step | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Donors (CSU giving drives) | `cocorahs-donors` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| GOES Data Collection System | `goes-dcs` | Observing system | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Hail pad | `hail-pad` | Instrument | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Ingest quality checks | `uscrn-ingest-qc` | Processing step | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| NOAA ARL ATDD | `noaa-arl-atdd` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| NOAA NESDIS | `noaa-nesdis` | Organization | 18 | 18 | 3 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| NOAA Office of Education | `noaa-office-of-education` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| NSF | `nsf` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Official Algorithm for Precipitation (OAP) | `uscrn-oap` | Processing step | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Paying data users | `cocorahs-data-users` | Organization | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 061B | `person-061be03a` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person 1225 | `person-1225ec59` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person 40AD | `person-40ad331c` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 4DD2 | `person-4dd2e3ac` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person 6F2B | `person-6f2bee94` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 6FFF | `person-6fff2459` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person 7E0D | `person-7e0dc3cc` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 9FF4 | `person-9ff40882` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person AC3D | `person-ac3d3c22` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person BCFC | `person-bcfcfb74` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person C250 | `person-c2505b75` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person CE2D | `person-ce2da3af` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person D44E | `person-d44edab1` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Person E44D | `person-e44d539c` | Person | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| QC tickets and observer follow-up | `cocorahs-qc-tickets` | Processing step | 18 | 18 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Snowboard and ruler | `snowboard-ruler` | Instrument | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, cocorahs, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Vaisala DRD11A wetness sensor | `vaisala-drd11a` | Instrument | 18 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, uscrn-daily, ushcn |
| Australian Bureau of Meteorology station data | `bom-stations` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Automated quality assurance (Durre et al. 2010) | `ghcnd-automated-qa` | Processing step | 17 | 17 | 2 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| CoCoRaHS | `cocorahs` | Dataset | 17 | 17 | 5 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Combining by source precedence | `ghcnd-source-hierarchy` | Processing step | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| COOP paper forms | `ghcnd-coop-paper-forms` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Datzilla | `datzilla` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DSI-3200 Cooperative Summary of the Day | `dsi-3200` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DSI-3206 CDMP Cooperative Summary of the Day | `dsi-3206` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DSI-3207 WxCoder3 Cooperative Summary of the Day | `dsi-3207` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| DSI-3210 | `dsi-3210` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| ECA&D | `eca-d` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Environment and Climate Change Canada station data | `eccc-stations` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| GCOS Surface Network (GSN) | `gsn` | Observing network | 17 | 1 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| GHCNd Operations Team | `ghcnd-operations-team` | Organization | 17 | 17 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| HPRCC | `hprcc` | Organization | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| International collection | `ghcnd-international-collection` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Location screening | `ghcnd-location-screening` | Processing step | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| NWS CF6 summaries | `nws-cf6` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Other national met services | `national-met-services` | Organization | 17 | 1 | 2 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 4151 | `person-41512a63` | Person | 17 | 17 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Person 8411 | `person-8411e03f` | Person | 17 | 17 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| RAWS | `raws` | Observing network | 17 | 17 | 3 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Record integrity checks | `ghcnd-record-integrity-checks` | Processing step | 17 | 17 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| SNOTEL | `snotel` | Observing network | 17 | 17 | 3 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Snow gauges and snow-water-equivalent instruments | `snow-swe-instruments` | Instrument | 17 | 17 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Station classification and matching | `ghcnd-station-matching` | Processing step | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| U.S. Fort data | `us-fort-data` | Dataset | 17 | 0 | 1 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| USCRN | `uscrn-daily` | Dataset | 17 | 17 | 3 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-daily, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| Geostationary IR satellites | `geostationary-ir-satellites` | Observing system | 16 | 5 | 5 | chirps-v3-daily, cmap, cmorph-cdr, cpc-merged-ir, gpcp-daily, gpcp-monthly-v23, gpcp-monthly-v33, gpcp-v21-pentad, gpi, gridsat-b1, imerg-late-run, imerg-v07-final, isccp-b1, merra-2, narr-daily, persiann-cdr-daily |
| GHCN-Daily | `ghcn-daily` | Dataset | 16 | 16 | 13 | aorc, chc-station-archive, chirps-v3-daily, daymet-annual, daymet-daily, daymet-monthly, ghcn-monthly, ghcnd-gsn-subset, gridmet, gsom, hadghcnd, nclimgrid-area-averages, nclimgrid-daily, prism, prism-norm91d, ushcn |
| SYNOP reports (WMO GTS) | `synop-gts` | Observing system | 15 | 6 | 3 | cams, chc-station-archive, chirps-v3-daily, cmorph-cdr, cpc-gts-database, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, gsod, imerg-late-run, imerg-v07-final, merra-2, prec, precl |
| NOAA CPC | `noaa-cpc` | Archive | 14 | 12 | 6 | chirps-v3-daily, cmap, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily, prec, precl |
| DMSP SSM/I and SSMIS | `ssmi-ssmis` | Observing system | 13 | 4 | 4 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v23, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily, persiann-cdr-daily, ssmi-emission-estimates, ssmi-scattering-estimates |
| NEXRAD radars | `nexrad` | Observing system | 13 | 2 | 3 | aorc, chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, gridmet, imerg-late-run, imerg-v07-final, merra-2, mrms, narr-daily, prism, prism-norm91d, stage-iv |
| Rain gauges | `rain-gauges` | Instrument | 13 | 4 | 4 | chc-station-archive, chirps-v3-daily, cmap, cpc-conus-gauge-narr, cpc-mexico-gauge-analysis, gpcc, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Person 2FE2 | `person-2fe2135c` | Person | 12 | 10 | 3 | chirps-v3-daily, cmap, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| AVHRR OLR | `avhrr-olr` | Observing system | 11 | 1 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily, opi, prec |
| Person 0200 | `person-0200f8ed` | Person | 11 | 9 | 3 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, prec, precl |
| GPM Core Observatory | `gpm-core-observatory` | Observing system | 10 | 5 | 2 | chirps-v3-daily, corra, dpr-kapr-l1b, dpr-kupr-l1b, gpcp-daily, gpm-2adpr, gpm-2aka, gpm-2aku, gpm-dpr-level3, imerg-late-run |
| GPM DPR (KuPR and KaPR) | `gpm-dpr` | Instrument | 10 | 4 | 2 | chirps-v3-daily, corra, dpr-kapr-l1b, dpr-kupr-l1b, gpcp-daily, gpm-2adpr, gpm-2aka, gpm-2aku, gpm-dpr-level3, imerg-late-run |
| MSU | `msu` | Observing system | 10 | 1 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, msu-spencer, narr-daily |
| OPI | `opi` | Dataset | 10 | 0 | 2 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily, prec |
| Automated gauge QC | `cpc-gauge-qc` | Processing step | 9 | 0 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Averaging to 0.5° boxes | `cpc-box-averaging` | Processing step | 9 | 7 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| CPC gauge collections | `cpc-special-collections` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| CPC GTS gauge database | `cpc-gts-database` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Daily climatology (PRISM) | `cpc-prism-climatology` | Processing step | 9 | 0 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Gauge blending (Reynolds 1988) | `cmap-gauge-blending` | Processing step | 9 | 7 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| GPCC | `gpcc` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| GPI | `gpi` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Maximum likelihood merging | `cmap-max-likelihood` | Processing step | 9 | 0 | 2 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| MSU estimates (Spencer) | `msu-spencer` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| NASA GES DISC | `nasa-ges-disc` | Organization | 9 | 9 | 4 | chirps-v3-daily, corra, gpcp-daily, gpcp-monthly-v33, gpm-2adpr, gpm-dpr-level3, imerg-late-run, imerg-v07-final, merra-2 |
| NCEP/NCAR R1 | `ncep-ncar-r1` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| NOAA PSL | `noaa-psl` | Archive | 9 | 7 | 2 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Ocean bias removal (atoll gauges) | `cmap-ocean-adjustment` | Processing step | 9 | 7 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Optimal interpolation (OI) | `cpc-oi` | Processing step | 9 | 0 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Pacific atoll gauges | `atoll-gauges` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Person 1993 | `person-1993b3e5` | Person | 9 | 7 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Person 5326 | `person-53263620` | Person | 9 | 7 | 1 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Person 6572 | `person-6572b69a` | Person | 9 | 7 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Person 6904 | `person-69041129` | Person | 9 | 7 | 2 | chirps-v3-daily, cmorph-cdr, cpc-unified, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| SSM/I emission estimates | `ssmi-emission-estimates` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| SSM/I scattering estimates | `ssmi-scattering-estimates` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Xie et al. (1996) | `xie-1996` | Dataset | 9 | 0 | 1 | chirps-v3-daily, cmap, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| CMAP | `cmap` | Dataset | 8 | 6 | 4 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, gpcp-v21-pentad, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| CPC Unified | `cpc-unified` | Dataset | 8 | 6 | 5 | chirps-v3-daily, cmorph-cdr, frogs, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Aircraft reports | `aircraft-observations` | Observing system | 7 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| GPM microwave constellation | `passive-microwave-constellation` | Observing system | 7 | 6 | 5 | chirps-v3-daily, cmorph-cdr, gpcp-daily, imerg-late-run, imerg-v07-final, nasa-gprof-l2, nesdis-mspps |
| KaPR Level 1B | `dpr-kapr-l1b` | Dataset | 7 | 1 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-2aka, gpm-dpr-level3, imerg-late-run |
| KuPR Level 1B | `dpr-kupr-l1b` | Dataset | 7 | 1 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-2aku, gpm-dpr-level3, imerg-late-run |
| Radiosondes | `radiosondes` | Observing system | 7 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Surface observations | `surface-observations` | Observing system | 7 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| TOVS-1B radiances | `tovs-radiances` | Observing system | 7 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Wind profilers | `wind-profilers` | Observing system | 7 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2, narr-daily |
| Atmospheric motion vectors | `atmospheric-motion-vectors` | Observing system | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Catchment land model | `catchment-lsm` | Processing step | 6 | 4 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Classification (CSF) | `dpr-csf` | Processing step | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| CMAP rescaled to GPCP V2.1 | `merra2-cmap-rescaling` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| CRTM | `crtm` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Drop-size distribution (DSD) | `dpr-dsd` | Processing step | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| GEOS-5.12.4 model | `geos-5-12-4` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| GPCP V2.1 pentads | `gpcp-v21-pentad` | Dataset | 6 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| GPM 2A-Ka | `gpm-2aka` | Dataset | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| GPM 2A-Ku | `gpm-2aku` | Dataset | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| GPS radio occultation | `gps-radio-occultation` | Observing system | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| GSI 3D-Var analysis | `merra2-gsi-3dvar` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| ICOADS | `icoads` | Dataset | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Incremental analysis update | `merra2-iau` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| JAXA | `jaxa` | Organization | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| JAXA G-Portal | `jaxa-gportal` | Archive | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| NASA Earth Science | `nasa-earth-science` | Organization | 6 | 6 | 2 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| NASA GMAO | `nasa-gmao` | Organization | 6 | 4 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| NASA MAP program | `nasa-map-program` | Organization | 6 | 4 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| NASA PPS | `nasa-pps` | Organization | 6 | 6 | 2 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| NOAA CDR Program | `noaa-cdr-program` | Organization | 6 | 6 | 2 | chirps-v3-daily, cmorph-cdr, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| Observation QC and bias correction | `merra2-obs-qc` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Ocean surface winds | `ocean-surface-winds` | Observing system | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Ozone retrievals (SBUV, MLS, OMI) | `satellite-ozone-retrievals` | Observing system | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Person 36F2 | `person-36f236b2` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person 4113 | `person-411344d1` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person 75A4 | `person-75a475ec` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person 8DA1 | `person-8da16eee` | Person | 6 | 4 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Person A1B2 | `person-a1b2e441` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person DA06 | `person-da0636be` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person DACA | `person-dacabb41` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person E766 | `person-e7662f79` | Person | 6 | 4 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Person EB2A | `person-eb2ab1e6` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Person EE09 | `person-ee0949fe` | Person | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Precipitation correction | `merra2-precip-correction` | Processing step | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Preparation (PRE) | `dpr-pre` | Processing step | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Satellite radiances (ATOVS, AIRS, IASI…) | `satellite-radiances-merra2` | Observing system | 6 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final, merra-2 |
| Solver (SLV) | `dpr-slv` | Processing step | 6 | 3 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Surface reference technique (SRT) | `dpr-srt` | Processing step | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Vertical profile (VER) | `dpr-ver` | Processing step | 6 | 0 | 1 | chirps-v3-daily, corra, gpcp-daily, gpm-2adpr, gpm-dpr-level3, imerg-late-run |
| Daily accumulation | `persiann-cdr-daily-sum` | Processing step | 5 | 5 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| GPCP bias adjustment | `persiann-cdr-gpcp-adjustment` | Processing step | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| GPCP V2.3 Monthly | `gpcp-monthly-v23` | Dataset | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| GPM 2A-DPR | `gpm-2adpr` | Dataset | 5 | 2 | 2 | chirps-v3-daily, corra, gpcp-daily, gpm-dpr-level3, imerg-late-run |
| GridSat-B1 | `gridsat-b1` | Dataset | 5 | 0 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| Infrared preparation | `persiann-cdr-ir-prep` | Processing step | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| Input checks | `persiann-cdr-qc` | Processing step | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| LTER sites | `uslter` | Observing network | 5 | 1 | 1 | aorc, gridmet, prism, prism-norm91d, prism-normals |
| MERRA-2 | `merra-2` | Dataset | 5 | 3 | 3 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, imerg-v07-final |
| Noise threshold | `persiann-cdr-threshold` | Processing step | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| NRCS snow courses | `nrcs-snow-courses` | Observing network | 5 | 1 | 1 | aorc, gridmet, prism, prism-norm91d, prism-normals |
| PERSIANN neural network | `persiann-ann` | Processing step | 5 | 0 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| Person 81A7 | `person-81a74a6f` | Person | 5 | 5 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| Stage IV | `stage-iv` | Dataset | 5 | 0 | 2 | aorc, gridmet, narr-daily, prism, prism-norm91d |
| TRMM (TMI and PR) | `trmm` | Observing system | 5 | 1 | 2 | chirps-v3-daily, cmorph-cdr, corra, gpcp-daily, imerg-late-run |
| UC Irvine CHRS | `uci-chrs` | Organization | 5 | 5 | 1 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run, persiann-cdr-daily |
| AgriMet | `agrimet` | Observing network | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| AgWeatherNet | `agweathernet` | Observing network | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| CAI (PRISM regression) | `prism-cai` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| CDEC | `cdec` | Observing network | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| CPC merged IR | `cpc-merged-ir` | Dataset | 4 | 0 | 4 | chirps-v3-daily, cmorph-cdr, gpcp-daily, imerg-late-run |
| Daily–monthly consistency | `prism-daily-monthly` | Processing step | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Manual QC review | `prism-manual-qc` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| MesoWest / Synoptic | `mesowest` | Dataset | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| MRMS | `mrms` | Dataset | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| NWS HYD feed (HADS, ALERT) | `nws-hyd-feed` | Dataset | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| PERSIANN-CDR | `persiann-cdr-daily` | Dataset | 4 | 4 | 2 | chirps-v3-daily, gpcp-daily, gpcp-monthly-v33, imerg-late-run |
| Person 41BA | `person-41ba36cb` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person 586B | `person-586bc46e` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person 889B | `person-889b99ee` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person 88A8 | `person-88a8c176` | Person | 4 | 4 | 3 | chirps-v3-daily, gpcp-daily, imerg-late-run, tmpa |
| Person 8F33 | `person-8f33b000` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person B379 | `person-b379a149` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person B95D | `person-b95d49e2` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| Person BA58 | `person-ba58b618` | Person | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| PRISM Group (OSU) | `prism-group` | Archive | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| PRISM normals | `prism-normals` | Dataset | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| PRISM-day re-apportioning | `prism-reapportioning` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| Radar and spatial QC | `prism-radar-spatial-qc` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| Radar-aided interpolation and besting | `prism-rai-besting` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| Station screening and checks | `prism-station-screening` | Processing step | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| USDA RMA | `usda-rma` | Organization | 4 | 4 | 1 | aorc, gridmet, prism, prism-norm91d |
| WRCC | `wrcc` | Observing network | 4 | 0 | 1 | aorc, gridmet, prism, prism-norm91d |
| Calibration to the Final | `imerg-climatological-calibration` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Canadian Centre for Climate Services station data | `cccs-stations` | Dataset | 3 | 0 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| CLIMAT reports | `climat-reports` | Observing system | 3 | 3 | 1 | cams, prec, precl |
| CORRA | `corra` | Dataset | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Daily product | `imerg-late-daily` | Processing step | 3 | 3 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Daymet observation-time shift | `daymet-obs-time-shift` | Processing step | 3 | 0 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Daymet spatial interpolation and extrapolation | `daymet-interpolation` | Processing step | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Daymet station screening and quality control | `daymet-station-screening` | Processing step | 3 | 0 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Daymet station-distance and search-radius selection | `daymet-station-selection` | Processing step | 3 | 0 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| DOE BER | `doe-ber` | Organization | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| ERA5 | `era5` | Dataset | 3 | 0 | 3 | chirps-v3-daily, terraclimate, terraclimate-scenarios |
| GPCP V3.2 Monthly | `gpcp-monthly-v32` | Dataset | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| GPROF | `gprof` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| IMERG V07 Final | `imerg-v07-final` | Dataset | 3 | 0 | 4 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Input screening | `imerg-input-qc` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Level 1C intercalibration | `imerg-l1c-xcal` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Liquid-phase probability | `imerg-plp` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Microwave calibration to CORRA | `imerg-pmw-intercalibration` | Processing step | 3 | 0 | 2 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Morphing and Kalman filter | `imerg-kalman-filter` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| NASA ESDIS | `nasa-esdis` | Organization | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| NASA GSFC | `nasa-gsfc` | Organization | 3 | 3 | 2 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| ORNL DAAC | `ornl-daac` | Archive | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| ORNL ESD | `ornl-esd` | Organization | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| PDIR-Now IR estimates | `imerg-pdir` | Processing step | 3 | 0 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Person 097A | `person-097a2e42` | Person | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Person 140B | `person-140b972e` | Person | 3 | 3 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Person 27C9 | `person-27c994de` | Person | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Person 6A85 | `person-6a85c8d5` | Person | 3 | 3 | 1 | daymet-annual, daymet-daily, daymet-monthly |
| Person 8818 | `person-8818c2da` | Person | 3 | 3 | 2 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Person 9B75 | `person-9b75d6c9` | Person | 3 | 3 | 2 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Person A53F | `person-a53fded2` | Person | 3 | 3 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| Person EAB7 | `person-eab7b3d1` | Person | 3 | 3 | 1 | chirps-v3-daily, gpcp-daily, imerg-late-run |
| PRISM | `prism` | Dataset | 3 | 3 | 3 | aorc, gridmet, prism-norm91d |
| AIRS V6 precipitation | `airs-precip` | Dataset | 2 | 1 | 2 | gpcp-daily, gpcp-monthly-v33 |
| ANUSPLIN | `anusplin` | Processing step | 2 | 0 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| Averaging to grid boxes | `precl-box-averaging` | Processing step | 2 | 2 | 1 | prec, precl |
| CAMS | `cams` | Dataset | 2 | 2 | 3 | prec, precl |
| CHELSA v2.1 normals | `chelsa-v21` | Dataset | 2 | 0 | 1 | terraclimate, terraclimate-scenarios |
| Climatologically aided interpolation | `tc-cai` | Processing step | 2 | 2 | 1 | terraclimate, terraclimate-scenarios |
| Climatology (Shepard) | `precl-climatology` | Processing step | 2 | 0 | 1 | prec, precl |
| Climatology Lab (UC Merced) | `climatology-lab` | Archive | 2 | 2 | 1 | terraclimate, terraclimate-scenarios |
| Daymet V4 R1 | `daymet-daily` | Dataset | 2 | 2 | 2 | daymet-annual, daymet-monthly |
| GHCN v2 (monthly) | `ghcn-v2` | Dataset | 2 | 2 | 2 | prec, precl |
| GHCN-Monthly (GHCNm) | `ghcn-monthly` | Dataset | 2 | 1 | 1 | chc-station-archive, chirps-v3-daily |
| Global Summary of the Day (GSOD) | `gsod` | Dataset | 2 | 1 | 1 | chc-station-archive, chirps-v3-daily |
| GTS (CPC CADB) | `cpc-cadb` | Dataset | 2 | 1 | 1 | chc-station-archive, chirps-v3-daily |
| IMERG Late V07 | `imerg-late-run` | Dataset | 2 | 2 | 3 | chirps-v3-daily, gpcp-daily |
| MCDW | `mcdw` | Dataset | 2 | 1 | 1 | chc-station-archive, chirps-v3-daily |
| Monthly nClimGrid consistency | `nclimgrid-monthly-alignment` | Processing step | 2 | 2 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| Network and observing-time filter | `nclimgrid-network-time-filter` | Processing step | 2 | 0 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| Optimal interpolation (Gandin) | `precl-oi` | Processing step | 2 | 0 | 1 | prec, precl |
| Person 1CD5 | `person-1cd5e7a8` | Person | 2 | 2 | 2 | gpm-gv, gv-mrms |
| Person 5562 | `person-5562d26e` | Person | 2 | 2 | 1 | terraclimate, terraclimate-scenarios |
| Person 56EF | `person-56ef3e02` | Person | 2 | 2 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| Person 5D68 | `person-5d6890bb` | Person | 2 | 2 | 1 | terraclimate, terraclimate-scenarios |
| Precipitation postprocessing | `nclimgrid-precip-postprocessing` | Processing step | 2 | 0 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| Ratio anomalies | `tc-ratio-anomalies` | Processing step | 2 | 0 | 1 | terraclimate, terraclimate-scenarios |
| SSOD version 2 | `ssod-v2` | Dataset | 2 | 1 | 1 | chc-station-archive, chirps-v3-daily |
| Station matching and QC | `precl-station-merge-qc` | Processing step | 2 | 0 | 1 | prec, precl |
| Thin-plate smoothing splines (TPSS) | `tpss` | Processing step | 2 | 0 | 1 | nclimgrid-area-averages, nclimgrid-daily |
| TOVS precipitation | `tovs-precip` | Dataset | 2 | 1 | 2 | gpcp-daily, gpcp-monthly-v33 |
| U. Idaho NKN | `uidaho-nkn` | Archive | 2 | 2 | 1 | terraclimate, terraclimate-scenarios |
| 30-minute, hourly and daily products | `cmorph-cdr-products` | Processing step | 1 | 1 | 1 | cmorph-cdr |
| B1-to-CPC adjustment | `chirp3-b1-adjustment` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Calibration to TMI | `cmorph-pmw-calibration` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| CHC station archive | `chc-station-archive` | Dataset | 1 | 0 | 1 | chirps-v3-daily |
| CHIRP3 | `chirp3` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| CHPclim v2 | `chpclim-v2` | Dataset | 1 | 0 | 1 | chirps-v3-daily |
| Cloud motion vectors | `cmorph-motion-vectors` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| CMORPH | `cmorph` | Dataset | 1 | 0 | 1 | narr-daily |
| COADS | `coads` | Dataset | 1 | 0 | 1 | narr-daily |
| Cold cloud duration | `chirps-ccd` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Combining (FUSE) | `gpcp-daily-fuse` | Processing step | 1 | 0 | 1 | gpcp-daily |
| CPC CONUS gauge analysis (1/8°) | `cpc-conus-gauge-narr` | Dataset | 1 | 0 | 1 | narr-daily |
| Daily disaggregation | `chirps-daily-split` | Processing step | 1 | 1 | 1 | chirps-v3-daily |
| Daily IMERG at 0.5° | `gpcp-daily-imerg-avg` | Processing step | 1 | 0 | 1 | gpcp-daily |
| Daily sums (PSL) | `psl-daily-sum` | Processing step | 1 | 1 | 1 | narr-daily |
| Diagnostic review | `gpcp-daily-diagnostics` | Processing step | 1 | 1 | 1 | gpcp-daily |
| EDAS | `edas` | Processing step | 1 | 0 | 1 | narr-daily |
| EOF modes from OPI | `prec-eof-modes` | Processing step | 1 | 0 | 1 | prec |
| EOF reconstruction (PREC/O) | `prec-eof-reconstruction` | Processing step | 1 | 1 | 1 | prec |
| ERA5 gap filling | `chirp3-era5-fill` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Eta model | `eta-model` | Processing step | 1 | 0 | 1 | narr-daily |
| FEWS NET | `fews-net` | Organization | 1 | 1 | 1 | chirps-v3-daily |
| GPCP pentad | `gpcp-pentad` | Dataset | 1 | 0 | 1 | cmorph-cdr |
| GPCP V3.3 Monthly | `gpcp-monthly-v33` | Dataset | 1 | 0 | 2 | gpcp-daily |
| Hourly split | `narr-hourly-split` | Processing step | 1 | 0 | 1 | narr-daily |
| Land PDF matching to gauges | `cmorph-land-bias-correction` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| Latent-heating assimilation | `narr-latent-heating` | Processing step | 1 | 0 | 1 | narr-daily |
| Legates–Willmott | `legates-willmott` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Liquid-phase probability | `gpcp-daily-plp` | Processing step | 1 | 0 | 1 | gpcp-daily |
| Merging and downscaling the factors | `cmorph-factor-merge` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| Mexico gauge analysis (1°) | `cpc-mexico-gauge-analysis` | Dataset | 1 | 0 | 1 | narr-daily |
| Microwave composite (MWCOMB) | `cmorph-mwcomb` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| Morphing (raw CMORPH) | `cmorph-morphing` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| NASA GPROF Level 2 | `nasa-gprof-l2` | Dataset | 1 | 0 | 1 | cmorph-cdr |
| NASA MEaSUREs (U. Arizona) | `nasa-measures-gpcp` | Organization | 1 | 1 | 1 | gpcp-daily |
| NCEP EMC | `ncep-emc` | Organization | 1 | 1 | 1 | narr-daily |
| NCEP–DOE R2 | `ncep-doe-r2` | Dataset | 1 | 0 | 2 | narr-daily |
| nClimGrid-Daily | `nclimgrid-daily` | Dataset | 1 | 1 | 1 | nclimgrid-area-averages |
| NESDIS MSPPS | `nesdis-mspps` | Dataset | 1 | 0 | 1 | cmorph-cdr |
| NOAA OGP | `noaa-ogp` | Organization | 1 | 1 | 1 | narr-daily |
| Noah LSM | `noah-lsm` | Processing step | 1 | 0 | 1 | narr-daily |
| Observation QC | `narr-obs-qc` | Processing step | 1 | 0 | 1 | narr-daily |
| Ocean adjustment to GPCP | `cmorph-ocean-bias-correction` | Processing step | 1 | 0 | 1 | cmorph-cdr |
| Ocean taper | `narr-ocean-taper` | Processing step | 1 | 0 | 1 | narr-daily |
| Pentad–month rescaling | `chirps-pentad-monthly` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Person 0350 | `person-03503c7a` | Person | 1 | 1 | 1 | mrms-qpe |
| Person 0812 | `person-081297e2` | Person | 1 | 1 | 1 | narr-daily |
| Person 13F9 | `person-13f92989` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 1842 | `person-18425493` | Person | 1 | 1 | 1 | gpcp-daily |
| Person 20BF | `person-20bf257f` | Person | 1 | 1 | 1 | gv-mrms |
| Person 261B | `person-261bd5c7` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 2B04 | `person-2b047382` | Person | 1 | 1 | 1 | 20cr |
| Person 2DD0 | `person-2dd0c839` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 2EAF | `person-2eafb832` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 2F78 | `person-2f786206` | Person | 1 | 1 | 1 | mrms-qpe |
| Person 41E6 | `person-41e6a93c` | Person | 1 | 1 | 1 | aorc |
| Person 530B | `person-530b7c66` | Person | 1 | 1 | 1 | persiann-v3 |
| Person 5310 | `person-531022db` | Person | 1 | 1 | 1 | gpcp-daily |
| Person 5441 | `person-5441db45` | Person | 1 | 1 | 1 | aorc |
| Person 6C50 | `person-6c50b300` | Person | 1 | 1 | 1 | gpcp-daily |
| Person 7C66 | `person-7c66da7a` | Person | 1 | 1 | 1 | gridsat |
| Person 800A | `person-800a2046` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 8D45 | `person-8d45943d` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person 9B91 | `person-9b9164be` | Person | 1 | 1 | 1 | stage4-qpe |
| Person A094 | `person-a094469b` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person A1B3 | `person-a1b3f764` | Person | 1 | 1 | 1 | pmp |
| Person B058 | `person-b0583ccd` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person C3C6 | `person-c3c6972c` | Person | 1 | 1 | 1 | gsmap-v8 |
| Person D112 | `person-d112986b` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person D8DA | `person-d8da4f84` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person D9DB | `person-d9dbfecf` | Person | 1 | 1 | 1 | mrms-qpe |
| Person DB7F | `person-db7f5a96` | Person | 1 | 1 | 1 | ghcn-m |
| Person E048 | `person-e048b23e` | Person | 1 | 1 | 1 | chirps-v3-daily |
| Person E0D5 | `person-e0d56d67` | Person | 1 | 1 | 1 | gpcp-daily |
| Person E6F3 | `person-e6f3b65b` | Person | 1 | 1 | 1 | gpcp-daily |
| PREC/L | `precl` | Dataset | 1 | 1 | 1 | prec |
| Scaling to the monthly | `gpcp-daily-monthly-scaling` | Processing step | 1 | 0 | 1 | gpcp-daily |
| Snow and ice screening | `cmorph-snow-qc` | Processing step | 1 | 0 | 2 | cmorph-cdr |
| Station blending | `chirps-station-blending` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| Station QC | `chirps-station-qc` | Processing step | 1 | 0 | 1 | chirps-v3-daily |
| TerraClimate | `terraclimate` | Dataset | 1 | 1 | 1 | terraclimate-scenarios |
| TOVS/AIRS calibrated to IMERG | `gpcp-daily-sounder-calibration` | Processing step | 1 | 0 | 1 | gpcp-daily |
| U. Arizona | `univ-arizona` | Organization | 1 | 1 | 1 | gpcp-daily |
| UCSB CHC | `ucsb-chc` | Archive | 1 | 1 | 1 | chirps-v3-daily |
| UMD ESSIC | `umd-essic` | Organization | 1 | 1 | 1 | gpcp-daily |
| USGS EROS | `usgs-eros` | Organization | 1 | 1 | 1 | chirps-v3-daily |
