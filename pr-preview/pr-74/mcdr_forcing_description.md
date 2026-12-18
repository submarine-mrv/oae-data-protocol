---
search:
  boost: 5.0
---

# Slot: Description of mCDR Forcing (mcdr_forcing_description) 


_Description of the mCDR forcing applied in the simulation (e.g., the alkalinity perturbation). Required when simulation_type is "perturbation"._



<div data-search-exclude markdown="1">



URI: [oae:mcdr_forcing_description](https://schema.oaedata.org/mcdr_forcing_description)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ModelOutputDataset](ModelOutputDataset.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ModelOutputDataset](ModelOutputDataset.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:mcdr_forcing_description |
| native | oae:mcdr_forcing_description |




## LinkML Source

<details>
```yaml
name: mcdr_forcing_description
description: Description of the mCDR forcing applied in the simulation (e.g., the
  alkalinity perturbation). Required when simulation_type is "perturbation".
title: Description of mCDR Forcing
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelOutputDataset
domain_of:
- ModelOutputDataset
range: string

```
</details></div>