---
search:
  boost: 5.0
---

# Slot: Data Submitter (data_submitter) 


_Information about the individual submitting the dataset(s), including contact information_



<div data-search-exclude markdown="1">



URI: [oae:data_submitter](https://schema.oaedata.org/data_submitter)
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
| Range | [Person](Person.md) |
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
| self | oae:data_submitter |
| native | oae:data_submitter |




## LinkML Source

<details>
```yaml
name: data_submitter
description: Information about the individual submitting the dataset(s), including
  contact information
title: Data Submitter
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Dataset
domain_of:
- Dataset
range: Person
required: true

```
</details></div>