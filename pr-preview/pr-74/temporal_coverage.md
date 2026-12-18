---
search:
  boost: 5.0
---

# Slot: Temporal Coverage (temporal_coverage) 


_Start date and end date (if known) of the project in ISO-8601 interval format (YYYY-MM-DD/YYY-MM-DD). If the end date is not known, use open-ended format YYYY-MM-DD/.._



<div data-search-exclude markdown="1">



URI: [schema:temporalCoverage](http://schema.org/temporalCoverage)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  yes  |
| [ExternalProject](ExternalProject.md) | A research project that is not directly managed by the OAE project, but whose location is proximal to the OAE project and whose data may be relevant to understanding the context or impacts of OAE activities. |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Project](Project.md), [ExternalProject](ExternalProject.md), [FieldDataset](FieldDataset.md) |
| Slot URI | [schema:temporalCoverage](http://schema.org/temporalCoverage) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^\d{4}-\d{2}-\d{2}/(\d{4}-\d{2}-\d{2}|\.\.)$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:temporalCoverage |
| native | oae:temporal_coverage |




## LinkML Source

<details>
```yaml
name: temporal_coverage
description: Start date and end date (if known) of the project in ISO-8601 interval
  format (YYYY-MM-DD/YYY-MM-DD). If the end date is not known, use open-ended format
  YYYY-MM-DD/..
title: Temporal Coverage
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:temporalCoverage
domain_of:
- Project
- ExternalProject
- FieldDataset
range: string
required: true
pattern: ^\d{4}-\d{2}-\d{2}/(\d{4}-\d{2}-\d{2}|\.\.)$

```
</details></div>