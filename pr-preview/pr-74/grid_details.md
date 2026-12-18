---
search:
  boost: 5.0
---

# Slot: Grid Details (grid_details) 


_Details about the model grid(s). Use multiple entries for nested grid configurations._



<div data-search-exclude markdown="1">



URI: [oae:grid_details](https://schema.oaedata.org/grid_details)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ModelGrid](ModelGrid.md) |
| Domain Of | [Model](Model.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Model](Model.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:grid_details |
| native | oae:grid_details |




## LinkML Source

<details>
```yaml
name: grid_details
description: Details about the model grid(s). Use multiple entries for nested grid
  configurations.
title: Grid Details
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Model
domain_of:
- Model
range: ModelGrid
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>