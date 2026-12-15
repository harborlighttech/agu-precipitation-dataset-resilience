> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Radar Operations and Research Line

- id: `fund-radar`
- type: Funding source (Federal appropriation)
- description: Synthetic funding line: Radar Operations and Research Line.
- funding type: Appropriation
- stability: Stable
- political sensitivity: Medium
- end date: 2024-10-09

Criticality: 3 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), SDSD (`ds-site-dsd`)); 3 direct dependent(s); chance of failure 0.15 (from funding stable); risk-weighted 0.4.

Links (9):
- Dataset RGMH (`ds-radar-gauge`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → required funding; this → datasets; this → funds [critical dependency]
- Dataset SDSD (`ds-site-dsd`): other → required funding; this → datasets; this → funds [critical dependency]
- Organization ARMF (`org-armf`): other → primary funding source
- Organization HMRL (`org-hmrl`): other → primary funding source; this → funding agency; this → primary recipient; this → amount allocations
- Person Radar QPE Scientist (P-13) (`p-13`): this → people
- Person Mosaic System Developer (P-14) (`p-14`): this → people
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → people
- System RMQS (`sys-mosaic`): other → funding source; this → systems
