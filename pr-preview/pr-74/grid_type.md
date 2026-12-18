---
search:
  boost: 5.0
---

# Slot: Grid Type (grid_type) 


_Role of this grid in a nested or multi-grid configuration._



<div data-search-exclude markdown="1">



URI: [oae:grid_type](https://schema.oaedata.org/grid_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [GridType](GridType.md) |
| Domain Of | [ModelGrid](ModelGrid.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ModelGrid](ModelGrid.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:grid_type |
| native | oae:grid_type |




## LinkML Source

<details>
```yaml
name: grid_type
description: Role of this grid in a nested or multi-grid configuration.
title: Grid Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: GridType
required: true

```
</details></div>