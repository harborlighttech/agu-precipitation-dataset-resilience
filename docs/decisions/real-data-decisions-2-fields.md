# Real workshop data, part 2: field and class decisions

Recorded 2026-12-15 from Adam's answers. Continues `real-data-decisions.md`. "Own" means a new property in the project vocabulary (`urn:org:agu:precip-dataset-risk:vocab:`). Adam accepted the derived-criticality table at the end on 2026-12-15 and the graph was built; see `real-data-build-notes.md`.

## New classes

| Class | Parent | For |
|---|---|---|
| ProcessingStep | schema:Intangible | "algorithm" entities |
| ObservingSystem | schema:Thing | observing systems |
| ObservingNetwork | schema:Thing | station networks |
| ReferenceSource | schema:CreativeWork | things a dataset is checked against |
| DatasetVersion | schema:Dataset | one version of a dataset |
| RelatedProduct | schema:CreativeWork | a sibling product and how it differs |
| MetadataFollowUp | schema:CreativeWork | a later answer that amended the metadata |
| LinkClaim | schema:Claim | one dataset's own statement of a link |
| FrameworkCondition | project FrameworkVariable | an R* checklist condition or a UReDI component |
| EvidenceItem | schema:CreativeWork | one piece of web-research evidence |
| GapItem | project EvidenceItem | something looked for and not found, or never searched |
| ResearchRun | schema:SearchAction | one web-research run |

The three instrument-group files (NOAA rain gauges, NASA satellites, NOAA satellites) are typed with the existing Instrument class. A "team" entity is an Organization. Archives are Organizations.

## Dataset card
Own: precipitationBasis; dataSourceGroup, coverageGroup; cdrStatus (wording, beside the existing isClimateDataRecord); updateStatus; periodOfRecord; curatorStatement; archiveStatement; hasWebResearch.
Existing properties reused without asking: spatialResolution, temporalResolution, additionalNotes, DOI as @id and identifier, schema:url for about_url.

## Identification
Own: fullName; project, productName; doiNote, doiSource, citationSource.
schema.org: data_provider as schema:provider text; publisher, publication_date, citation; other DOIs as identifier nodes with pidProvider for the issuer; abbreviations as shortName; dataset_type as datasetKind; processing_level as processingLevel.

## Time
Own: temporalCoverageNote (start_note, end_note, note); earliestObservation, recordLength; otherTemporalResolution, inputTemporalResolution, accumulationPeriod; latestDataCheck.
Already covered: start and end (schema:temporalCoverage), frequency, update frequency, latency.

## Space
Own: landOceanCoverage; gridType, gridDimensions, gridSpacingDegrees, gridSpacingKm; stationCount, countriesCovered; swathWidth, spatialCoverageNote.
Already covered: coverage name, extent box, resolution, vertical.

## Data format
Own: fileExtension, formatDescription on each format; formatNote.
schema.org: variable and units as schema:variableMeasured with a PropertyValue (name, unitText), the Science-on-Schema.org pattern; file_size as schema:contentSize; format as schema:encodingFormat.

## Status and history
Own: datasetStatus, datasetStatusLabel, statusEvidence; DatasetVersion records (with versionStatus); RelatedProduct records (with productDifference).
schema.org: references as schema:citation with a CreativeWork (name, url, identifier).

## Provenance of the metadata
Own: metadataSource, metadataSourceSection, metadataConvertedDate (records that the description came from an AI answer); MetadataFollowUp records; reviewNote; peopleNote.

## Access
Own: accessRole; endpointType (separate from accessProtocol); endpointPurpose and the cloud details as properties (cloudBucket, cloudRegion and the rest); accessNote.
schema.org: name and URL on a schema:DataDownload under schema:distribution.

## Archives
Own: archiveRole, archiveDescription (metadata view); repositoryRole (parent, child, producer site); producerStatement, producerIsRepository; hasArchivePage on the archive.
Each view is a link to the archive organization wrapped in a schema:Role. Archive alternative names and URLs use schema:alternateName and schema:url.

## Instruments section
Own: an Instrument record per category with instrumentType and instrumentRole; instrumentSummary, instrumentNote; Platform and Instrument records for the listed platforms, linked with mountedOnPlatform; inputProductStatement, processingChainStatement, gaugeAdjustment, legacyInput, instrumentExample.

## People and network entities
Own, all kept: teamRole (the person's title text); personStatusNote; processingOrder, processingStage; ownerStatement (the "organization" text on any entity).
Note: title and status text often identify the person, which Adam accepted along with keeping free text as written.

## Links
Own: linkStrength; relationGroup, graphBranch; linkLayer; a LinkClaim record for each dataset's own wording of a link.
Kept in existing terms: relation type as relationshipType, note as description, sources as citations.

## R* scoring
Own: assessmentSource (scoring page, calculator, web-research suggestion); scorerExperience, experienceSelfRating; triageTier (thresholds on the framework); prefilledScore, scoreSetBy, naSetToZero.
FrameworkCondition nodes hold each condition's id, title, description, guidance, what counts and points.
Web-research suggestion, own: scoreBasis; evidenceStatus; evidenceForCount, evidenceAgainstCount, evidenceContextCount; isNotAssessed for "NA".

## UReDI
Reuses VulnerabilityFramework, FrameworkVariable (three dimensions) and FrameworkCondition (15 components with rubric levels).
Own: priorityScore, priorityTier; urediTriplet and one property per intermediate value (RDc, RD, RD*, I_raw, I*, raw product); isComplete, componentsScored; prefilledScore, prefillSource, changedFromPrefill.
The export's UReDI pre-fill becomes a web-research review; own: suggestionEvidence, prefillSource, pointsToWeigh; reasoning as schema:ratingExplanation.

## Evidence file (separate JSON-LD)
EvidenceItem with stance, confidence, countsTowardScore, text, links, repository, research run; GapItem with gapStatus; ResearchRun with date, part, topic, question, sub-questions, claim count; each run's sources as citations; each dataset's gaps note kept whole. Data-flow prose: the summary and checked date sit on the dataset in the main graph; the long sections and source list go in the evidence file.

## Smaller choices made while planning
- Where a scorer saved the same form for the same dataset on two days, the latest save is used, as the scoring site does.
- People named only in a dataset's metadata (leads, contributors), not in the network, also become pseudonymized person nodes with keyed IDs.

## Synthetic data
Regenerated on the real R* framework. Adam approved updating the R* columns of the `datasets` tab in the Google Sheet (other columns and tabs untouched).

## Criticality by relation type (accepted 2026-12-15)
- High: direct input, processing method, quality control, observing system, instrument, contributing network, producer, maintained by, main funder, team member, and "built from it" (the derived dataset depends on this one).
- Medium: indirect, secondary and supporting input, historical source, used in quality control, validated against, evaluation method, indirect method, consistency reference, access service, smaller funding route, contractor, cooperative institute, oversees the team.
- A dashed link drops one level (high to medium, medium to low). No link is rated critical. Each is marked as derived from the relation type, not assessed.
