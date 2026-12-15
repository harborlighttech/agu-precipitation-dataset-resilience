> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

# Radar Mosaic and QPE System

- id: `sys-mosaic`
- type: System (Processing System)
- short name: RMQS
- description: Synthetic system: Radar Mosaic and QPE System.
- status: Operational
- deployment: Cloud
- overall risk level: Critical
- single point of failure: Yes
- disaster recovery plan: Yes
- replacement identified: No

Criticality: 3 dataset(s) downstream (RGMH (`ds-radar-gauge`), RQPE (`ds-radar-qpe`), SDSD (`ds-site-dsd`)); 3 direct dependent(s); chance of failure 0.90 (from risk level critical); risk-weighted 2.7.

Links (7):
- Dataset RGMH (`ds-radar-gauge`): other → required systems; other → requires [critical dependency]
- Dataset RQPE (`ds-radar-qpe`): other → required systems; other → requires [critical dependency]
- Dataset SDSD (`ds-site-dsd`): other → required systems; other → requires [critical dependency]
- Funding source Radar Operations and Research Line (`fund-radar`): this → funding source; other → systems
- Organization HMRL (`org-hmrl`): this → owner organization; this → operator organization
- Person Mosaic System Developer (P-14) (`p-14`): other → critical systems; this → maintainer person; this → requires [critical dependency]
- System GIQC (`sys-gaugeqc`): other → downstream systems; this → upstream systems; this → requires [high dependency]
