# Dependencies

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

103 records. Each line is rewritten so the dependent comes first.

| Record | Category | Dependent | depends on | Stated relationship | Criticality |
|---|---|---|---|---|---|
| `dep-001` | People | SRR-L1 (`ds-sat-radar-l1`) | Mission Project Scientist (P-05) (`p-05`) | Requires (PI) | critical |
| `dep-002` | System | SRR-L1 (`ds-sat-radar-l1`) | SPPS (`sys-satproc`) | Requires (Processing) | critical |
| `dep-003` | Funding | SRR-L1 (`ds-sat-radar-l1`) | Precipitation Mission Operations Appropriation (`fund-mission`) | Funds | critical |
| `dep-004` | Data | PMW-L2 (`ds-sat-pmw-l2`) | SRR-L1 (`ds-sat-radar-l1`) | Calibrates (Calibration) | critical |
| `dep-005` | People | PMW-L2 (`ds-sat-pmw-l2`) | Radiometer Calibration Specialist (P-09) (`p-09`) | Requires (Calibration Specialist) | critical |
| `dep-006` | System | PMW-L2 (`ds-sat-pmw-l2`) | SPPS (`sys-satproc`) | Requires (Processing) | critical |
| `dep-007` | Funding | PMW-L2 (`ds-sat-pmw-l2`) | Precipitation Mission Operations Appropriation (`fund-mission`) | Funds | critical |
| `dep-008` | System | GEO-IR (`ds-geo-ir`) | SDDS (`sys-satdist`) | Requires (Distribution) | critical |
| `dep-009` | Funding | GEO-IR (`ds-geo-ir`) | Precipitation Mission Operations Appropriation (`fund-mission`) | Funds | critical |
| `dep-010` | Data | MSMP (`ds-sat-merged`) | PMW-L2 (`ds-sat-pmw-l2`) | Requires (Source) | critical |
| `dep-011` | Data | MSMP (`ds-sat-merged`) | GEO-IR (`ds-geo-ir`) | Requires (Source) | critical |
| `dep-012` | Data | MSMP (`ds-sat-merged`) | GMGA (`ds-gauge-monthly`) | Calibrates (Calibration) | high |
| `dep-013` | People | MSMP (`ds-sat-merged`) | Merged Product Algorithm Lead (P-06) (`p-06`) | Requires (PI) | critical |
| `dep-014` | System | MSMP (`ds-sat-merged`) | SPPS (`sys-satproc`) | Requires (Processing) | critical |
| `dep-015` | Funding | MSMP (`ds-sat-merged`) | Precipitation Mission Operations Appropriation (`fund-mission`) | Funds | critical |
| `dep-016` | People | HSPO (`ds-gauge-hourly`) | Gauge Network Coordinator (P-10) (`p-10`) | Requires (PI) | critical |
| `dep-017` | People | HSPO (`ds-gauge-hourly`) | Gauge QC Lead (P-11) (`p-11`) | Requires (QC Lead) | critical |
| `dep-018` | System | HSPO (`ds-gauge-hourly`) | GIQC (`sys-gaugeqc`) | Requires (Processing) | critical |
| `dep-019` | Funding | HSPO (`ds-gauge-hourly`) | Cooperative Observer Network Program (`fund-coop`) | Funds | critical |
| `dep-020` | Data | DSPR (`ds-gauge-daily`) | HSPO (`ds-gauge-hourly`) | Requires (Source) | high |
| `dep-021` | People | DSPR (`ds-gauge-daily`) | Gauge Network Coordinator (P-10) (`p-10`) | Requires (PI) | critical |
| `dep-022` | People | DSPR (`ds-gauge-daily`) | Gauge QC Lead (P-11) (`p-11`) | Requires (QC Lead) | critical |
| `dep-023` | System | DSPR (`ds-gauge-daily`) | GIQC (`sys-gaugeqc`) | Requires (Processing) | critical |
| `dep-024` | Funding | DSPR (`ds-gauge-daily`) | Cooperative Observer Network Program (`fund-coop`) | Funds | critical |
| `dep-025` | Data | GMGA (`ds-gauge-monthly`) | DSPR (`ds-gauge-daily`) | Requires (Source) | critical |
| `dep-026` | People | GMGA (`ds-gauge-monthly`) | Gridded Analysis Scientist (P-12) (`p-12`) | Requires (PI) | critical |
| `dep-027` | System | GMGA (`ds-gauge-monthly`) | GIQC (`sys-gaugeqc`) | Requires (Processing) | critical |
| `dep-028` | Funding | GMGA (`ds-gauge-monthly`) | Cooperative Observer Network Program (`fund-coop`) | Funds | critical |
| `dep-029` | Data | RQPE (`ds-radar-qpe`) | SDSD (`ds-site-dsd`) | Validates (Validation) | low |
| `dep-030` | People | RQPE (`ds-radar-qpe`) | Radar QPE Scientist (P-13) (`p-13`) | Requires (PI) | critical |
| `dep-031` | System | RQPE (`ds-radar-qpe`) | RMQS (`sys-mosaic`) | Requires (Processing) | critical |
| `dep-032` | Funding | RQPE (`ds-radar-qpe`) | Radar Operations and Research Line (`fund-radar`) | Funds | critical |
| `dep-033` | Data | RGMH (`ds-radar-gauge`) | RQPE (`ds-radar-qpe`) | Requires (Source) | critical |
| `dep-034` | Data | RGMH (`ds-radar-gauge`) | HSPO (`ds-gauge-hourly`) | Calibrates (Calibration) | critical |
| `dep-035` | People | RGMH (`ds-radar-gauge`) | Radar QPE Scientist (P-13) (`p-13`) | Requires (PI) | critical |
| `dep-036` | People | RGMH (`ds-radar-gauge`) | Mosaic System Developer (P-14) (`p-14`) | Requires (Data Manager) | critical |
| `dep-037` | System | RGMH (`ds-radar-gauge`) | RMQS (`sys-mosaic`) | Requires (Processing) | critical |
| `dep-038` | Funding | RGMH (`ds-radar-gauge`) | Radar Operations and Research Line (`fund-radar`) | Funds | critical |
| `dep-039` | People | SDSD (`ds-site-dsd`) | Supersite Instrument Mentor (P-15) (`p-15`) | Requires (PI) | critical |
| `dep-040` | System | SDSD (`ds-site-dsd`) | RMQS (`sys-mosaic`) | Requires (Processing) | critical |
| `dep-041` | Funding | SDSD (`ds-site-dsd`) | Radar Operations and Research Line (`fund-radar`) | Funds | critical |
| `dep-042` | Data | GMP-CDR (`ds-global-monthly`) | MSMP (`ds-sat-merged`) | Requires (Source) | critical |
| `dep-043` | Data | GMP-CDR (`ds-global-monthly`) | GMGA (`ds-gauge-monthly`) | Requires (Source) | critical |
| `dep-044` | Data | GMP-CDR (`ds-global-monthly`) | GEO-IR (`ds-geo-ir`) | Requires (Source) | high |
| `dep-045` | People | GMP-CDR (`ds-global-monthly`) | CDR Principal Investigator (P-01) (`p-01`) | Requires (PI) | critical |
| `dep-046` | People | GMP-CDR (`ds-global-monthly`) | CDR Production Lead (P-02) (`p-02`) | Requires (Data Manager) | critical |
| `dep-047` | System | GMP-CDR (`ds-global-monthly`) | CRPP (`sys-cdr`) | Requires (Processing) | critical |
| `dep-048` | Funding | GMP-CDR (`ds-global-monthly`) | Climate Data Record Sustainment Program (`fund-cdr`) | Funds | critical |
| `dep-049` | Data | GDP-CDR (`ds-global-daily`) | GMP-CDR (`ds-global-monthly`) | Calibrates (Calibration) | critical |
| `dep-050` | Data | GDP-CDR (`ds-global-daily`) | GEO-IR (`ds-geo-ir`) | Requires (Source) | critical |
| `dep-051` | People | GDP-CDR (`ds-global-daily`) | CDR Principal Investigator (P-01) (`p-01`) | Requires (PI) | critical |
| `dep-052` | System | GDP-CDR (`ds-global-daily`) | CRPP (`sys-cdr`) | Requires (Processing) | critical |
| `dep-053` | Funding | GDP-CDR (`ds-global-daily`) | Climate Data Record Sustainment Program (`fund-cdr`) | Funds | critical |
| `dep-054` | Data | RRPF (`ds-reanalysis`) | GMP-CDR (`ds-global-monthly`) | Validates (Validation) | high |
| `dep-055` | Data | RRPF (`ds-reanalysis`) | DSPR (`ds-gauge-daily`) | Validates (Validation) | low |
| `dep-056` | System | RRPF (`ds-reanalysis`) | COS (`sys-cloud`) | Requires (Storage) | critical |
| `dep-057` | Funding | RRPF (`ds-reanalysis`) | Climate Data Record Sustainment Program (`fund-cdr`) | Funds | critical |
| `dep-058` | Data | SPDI (`ds-drought`) | GMP-CDR (`ds-global-monthly`) | Requires (Source) | critical |
| `dep-059` | Data | SPDI (`ds-drought`) | GMGA (`ds-gauge-monthly`) | Requires (Source) | high |
| `dep-060` | People | SPDI (`ds-drought`) | Drought Products Analyst (P-16) (`p-16`) | Requires (PI) | critical |
| `dep-061` | System | SPDI (`ds-drought`) | CRPP (`sys-cdr`) | Requires (Processing) | critical |
| `dep-062` | Funding | SPDI (`ds-drought`) | Climate Data Record Sustainment Program (`fund-cdr`) | Funds | critical |
| `dep-063` | People | SPPS (`sys-satproc`) | Processing System Engineer (P-07) (`p-07`) | Requires | critical |
| `dep-064` | Infrastructure | SDDS (`sys-satdist`) | SPPS (`sys-satproc`) | Requires | high |
| `dep-065` | People | SDDS (`sys-satdist`) | Distribution Service Manager (P-08) (`p-08`) | Requires | critical |
| `dep-066` | People | GIQC (`sys-gaugeqc`) | Gauge QC Lead (P-11) (`p-11`) | Requires | critical |
| `dep-067` | Infrastructure | RMQS (`sys-mosaic`) | GIQC (`sys-gaugeqc`) | Requires | high |
| `dep-068` | People | RMQS (`sys-mosaic`) | Mosaic System Developer (P-14) (`p-14`) | Requires | critical |
| `dep-069` | Infrastructure | CRPP (`sys-cdr`) | SDDS (`sys-satdist`) | Requires | high |
| `dep-070` | Infrastructure | CRPP (`sys-cdr`) | GIQC (`sys-gaugeqc`) | Requires | high |
| `dep-071` | People | CRPP (`sys-cdr`) | CDR Production Lead (P-02) (`p-02`) | Requires | critical |
| `dep-072` | People | DATL (`sys-archive`) | Archive Manager (P-03) (`p-03`) | Requires | critical |
| `dep-073` | Infrastructure | COS (`sys-cloud`) | DATL (`sys-archive`) | Requires | high |
| `dep-074` | People | COS (`sys-cloud`) | Cloud and Portal Engineer (P-04) (`p-04`) | Requires | critical |
| `dep-075` | Infrastructure | CDP (`sys-portal`) | COS (`sys-cloud`) | Requires | high |
| `dep-076` | People | CDP (`sys-portal`) | Cloud and Portal Engineer (P-04) (`p-04`) | Requires | critical |
| from the record itself |  | SRR-L1 (`ds-sat-radar-l1`) | Processing System Engineer (P-07) (`p-07`) | depends on (Data Manager) | important |
| from the record itself |  | SRR-L1 (`ds-sat-radar-l1`) | SDDS (`sys-satdist`) | depends on (Distribution) | important |
| from the record itself |  | SRR-L1 (`ds-sat-radar-l1`) | International Mission Partnership Agreement (`fund-intl`) | depends on | unstated |
| from the record itself |  | PMW-L2 (`ds-sat-pmw-l2`) | Processing System Engineer (P-07) (`p-07`) | depends on (Data Manager) | important |
| from the record itself |  | PMW-L2 (`ds-sat-pmw-l2`) | SDDS (`sys-satdist`) | depends on (Distribution) | important |
| from the record itself |  | PMW-L2 (`ds-sat-pmw-l2`) | Algorithm Development Research Grant (`fund-univ`) | depends on | unstated |
| from the record itself |  | GEO-IR (`ds-geo-ir`) | Distribution Service Manager (P-08) (`p-08`) | depends on (Data Manager) | important |
| from the record itself |  | MSMP (`ds-sat-merged`) | Mission Project Scientist (P-05) (`p-05`) | depends on (Co-I) | important |
| from the record itself |  | MSMP (`ds-sat-merged`) | International Data Liaison (P-17) (`p-17`) | depends on (Data Manager) | helpful |
| from the record itself |  | MSMP (`ds-sat-merged`) | SDDS (`sys-satdist`) | depends on (Distribution) | important |
| from the record itself |  | MSMP (`ds-sat-merged`) | International Mission Partnership Agreement (`fund-intl`) | depends on | unstated |
| from the record itself |  | DSPR (`ds-gauge-daily`) | DATL (`sys-archive`) | depends on (Archive) | important |
| from the record itself |  | GMGA (`ds-gauge-monthly`) | Gauge QC Lead (P-11) (`p-11`) | depends on (QC Lead) | important |
| from the record itself |  | GMGA (`ds-gauge-monthly`) | Climate Data Record Sustainment Program (`fund-cdr`) | depends on | unstated |
| from the record itself |  | RQPE (`ds-radar-qpe`) | Mosaic System Developer (P-14) (`p-14`) | depends on (Data Manager) | important |
| from the record itself |  | RGMH (`ds-radar-gauge`) | GIQC (`sys-gaugeqc`) | depends on (Processing) | important |
| from the record itself |  | GMP-CDR (`ds-global-monthly`) | Archive Manager (P-03) (`p-03`) | depends on (Archive Manager) | important |
| from the record itself |  | GMP-CDR (`ds-global-monthly`) | DATL (`sys-archive`) | depends on (Archive) | important |
| from the record itself |  | GMP-CDR (`ds-global-monthly`) | CDP (`sys-portal`) | depends on (Distribution) | important |
| from the record itself |  | GDP-CDR (`ds-global-daily`) | CDR Production Lead (P-02) (`p-02`) | depends on (Data Manager) | important |
| from the record itself |  | GDP-CDR (`ds-global-daily`) | COS (`sys-cloud`) | depends on (Storage) | important |
| from the record itself |  | GDP-CDR (`ds-global-daily`) | CDP (`sys-portal`) | depends on (Distribution) | important |
| from the record itself |  | RRPF (`ds-reanalysis`) | Reanalysis Evaluation Scientist (P-18) (`p-18`) | depends on (PI) | important |
| from the record itself |  | RRPF (`ds-reanalysis`) | Cloud and Portal Engineer (P-04) (`p-04`) | depends on (Data Manager) | helpful |
| from the record itself |  | RRPF (`ds-reanalysis`) | CDP (`sys-portal`) | depends on (Distribution) | important |
| from the record itself |  | RRPF (`ds-reanalysis`) | Algorithm Development Research Grant (`fund-univ`) | depends on | unstated |
| from the record itself |  | SPDI (`ds-drought`) | CDP (`sys-portal`) | depends on (Distribution) | important |
