---
search:
  boost: 5.0
---

# Slot: Author List (for citation) (author_list_for_citation) 


_Author list in the format of Lastname1, Firstname1 Middlename1; Lastname2, Firstname2 Middlename2; ..._



<div data-search-exclude markdown="1">



URI: [oae:author_list_for_citation](https://schema.oaedata.org/author_list_for_citation)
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
| Range | [String](String.md) |
| Domain Of | [Dataset](Dataset.md) |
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
| self | oae:author_list_for_citation |
| native | oae:author_list_for_citation |




## LinkML Source

<details>
```yaml
name: author_list_for_citation
description: Author list in the format of Lastname1, Firstname1 Middlename1; Lastname2,
  Firstname2 Middlename2; ...
title: Author List (for citation)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Dataset
domain_of:
- Dataset
range: string

```
</details></div>