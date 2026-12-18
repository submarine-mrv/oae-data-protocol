---
search:
  boost: 5.0
---

# Slot: Hardware Configuration (hardware_configuration) 


_Details about the computational hardware used for the simulation._



<div data-search-exclude markdown="1">



URI: [oae:hardware_configuration](https://schema.oaedata.org/hardware_configuration)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [HardwareConfiguration](HardwareConfiguration.md) |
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
| self | oae:hardware_configuration |
| native | oae:hardware_configuration |




## LinkML Source

<details>
```yaml
name: hardware_configuration
description: Details about the computational hardware used for the simulation.
title: Hardware Configuration
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelOutputDataset
domain_of:
- ModelOutputDataset
range: HardwareConfiguration
inlined: true

```
</details></div>