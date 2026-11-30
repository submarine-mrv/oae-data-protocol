

# Slot: Filenames (filenames)



URI: [oae:filenames](https://schema.oaedata.org/filenames)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  no  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  yes  |







## Properties

* Range: [String](String.md)

* Multivalued: True

* Required: True





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:filenames |
| native | oae:filenames |




## LinkML Source

<details>
```yaml
name: filenames
title: Filenames
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: filenames
domain_of:
- Dataset
range: string
required: true
multivalued: true
minimum_cardinality: 1

```
</details>