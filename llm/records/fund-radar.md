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
- Dataset RGMH (`ds-radar-gauge`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Dataset SDSD (`ds-site-dsd`): other → requires funding; this → funds dataset; this → funds [critical dependency]
- Organization ARMF (`org-armf`): other → funder
- Organization HMRL (`org-hmrl`): other → funder; this → funding agency; this → primary recipient; this → allocation recipient
- Person Radar QPE Scientist (P-13) (`p-13`): this → funds person
- Person Mosaic System Developer (P-14) (`p-14`): this → funds person
- Person Supersite Instrument Mentor (P-15) (`p-15`): this → funds person
- System RMQS (`sys-mosaic`): other → funder; this → funds system
