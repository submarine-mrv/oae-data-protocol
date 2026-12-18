---
search:
  boost: 5.0
---

# Slot: Simulation Type (simulation_type) 


_The type(s) of model simulation (e.g., counterfactual, perturbation, or both)._



<div data-search-exclude markdown="1">



URI: [oae:simulation_type](https://schema.oaedata.org/simulation_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [SimulationType](SimulationType.md) |
| Domain Of | [ModelOutputDataset](ModelOutputDataset.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
| Multivalued | Yes |
| Minimum Cardinality | 1 |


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
| self | oae:simulation_type |
| native | oae:simulation_type |




## LinkML Source

<details>
```yaml
name: simulation_type
description: The type(s) of model simulation (e.g., counterfactual, perturbation,
  or both).
title: Simulation Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelOutputDataset
domain_of:
- ModelOutputDataset
range: SimulationType
required: true
multivalued: true
minimum_cardinality: 1

```
</details></div>