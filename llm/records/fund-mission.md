> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Precipitation Mission Operations Appropriation

- id: `fund-mission`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Precipitation Mission Operations Appropriation.
- funding type: Cooperative agreement
- stability: Stable
- political sensitivity: Low
- end date: 2026-01-02

Criticality: 8 dataset(s) downstream (SPDI (`ds-drought`), GEO-IR (`ds-geo-ir`), GDP-CDR (`ds-global-daily`), GMP-CDR (`ds-global-monthly`), RRPF (`ds-reanalysis`), MSMP (`ds-sat-merged`), PMW-L2 (`ds-sat-pmw-l2`), SRR-L1 (`ds-sat-radar-l1`)); 4 direct dependent(s); chance of failure 0.15 (from funding stable); risk-weighted 1.2.

Links (12):
- Dataset GEO-IR (`ds-geo-ir`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset MSMP (`ds-sat-merged`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset PMW-L2 (`ds-sat-pmw-l2`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset SRR-L1 (`ds-sat-radar-l1`): other → required funding; this → datasets; this → funds [critical dependency]
- Funding source International Mission Partnership Agreement (`fund-intl`): this → alternative funding sources; other → alternative funding sources
- Funding source Algorithm Development Research Grant (`fund-univ`): other → alternative funding sources
- Organization SAOC (`org-saoc`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person Mission Project Scientist (P-05) (`p-05`): this → people
- Person Merged Product Algorithm Lead (P-06) (`p-06`): this → people
- Person Processing System Engineer (P-07) (`p-07`): this → people
- System SDDS (`sys-satdist`): other → funding source; this → systems
- System SPPS (`sys-satproc`): other → funding source; this → systems
