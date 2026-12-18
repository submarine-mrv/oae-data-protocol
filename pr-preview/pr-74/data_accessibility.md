---
search:
  boost: 5.0
---

# Slot: Data Accessibility (data_accessibility) 


_Level of access to this dataset. Open Access data are freely available now, without restriction. Conditional Access data are available upon request, subject to review. Scheduled Access data will become openly available after a specified date; choose it for any data that are not openly available yet._



<div data-search-exclude markdown="1">



URI: [oae:data_accessibility](https://schema.oaedata.org/data_accessibility)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [DataAccessibility](DataAccessibility.md) |
| Domain Of | [Dataset](Dataset.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Dataset](Dataset.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:data_accessibility |
| native | oae:data_accessibility |




## LinkML Source

<details>
```yaml
name: data_accessibility
description: Level of access to this dataset. Open Access data are freely available
  now, without restriction. Conditional Access data are available upon request, subject
  to review. Scheduled Access data will become openly available after a specified
  date; choose it for any data that are not openly available yet.
title: Data Accessibility
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Dataset
domain_of:
- Dataset
range: DataAccessibility
required: true

```
</details></div>