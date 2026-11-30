

# Slot: Output Frequency (output_frequency)


_Frequency of model output (e.g., 'hourly mean', 'daily mean')._





URI: [oae:output_frequency](https://schema.oaedata.org/output_frequency)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:output_frequency |
| native | oae:output_frequency |




## LinkML Source

<details>
```yaml
name: output_frequency
description: Frequency of model output (e.g., 'hourly mean', 'daily mean').
title: Output Frequency
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: output_frequency
owner: ModelOutputDataset
domain_of:
- ModelOutputDataset
range: string

```
</details>