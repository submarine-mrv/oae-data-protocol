

# Slot: Fair Use Data Request (fair_use_data_request)


_A statement from the data producer regarding how this dataset should be used._





URI: [oae:fair_use_data_request](https://schema.oaedata.org/fair_use_data_request)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:fair_use_data_request |
| native | oae:fair_use_data_request |




## LinkML Source

<details>
```yaml
name: fair_use_data_request
description: A statement from the data producer regarding how this dataset should
  be used.
title: Fair Use Data Request
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: fair_use_data_request
owner: Dataset
domain_of:
- Dataset
range: string

```
</details>