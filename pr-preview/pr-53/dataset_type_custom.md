

# Slot: Dataset Type (Custom) (dataset_type_custom)


_Custom "data type" when an appropriate value is not found in the controlled vocabulary list for mCDR Data Type and the corresponding `data_type` field is set to "other"._





URI: [oae:dataset_type_custom](https://schema.oaedata.org/dataset_type_custom)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  no  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:dataset_type_custom |
| native | oae:dataset_type_custom |




## LinkML Source

<details>
```yaml
name: dataset_type_custom
description: Custom "data type" when an appropriate value is not found in the controlled
  vocabulary list for mCDR Data Type and the corresponding `data_type` field is set
  to "other".
title: Dataset Type (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: dataset_type_custom
owner: Dataset
domain_of:
- Dataset
range: string

```
</details>