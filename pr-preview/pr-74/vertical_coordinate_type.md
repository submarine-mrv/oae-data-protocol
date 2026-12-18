---
search:
  boost: 5.0
---

# Slot: Vertical coordinate type (vertical_coordinate_type) 


_The vertical grid coordinate type (e.g. z-coordinate, z*-coordinate, terrain-following coordinate, isopycnal coordinate)_



<div data-search-exclude markdown="1">



URI: [oae:vertical_coordinate_type](https://schema.oaedata.org/vertical_coordinate_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ModelGrid](ModelGrid.md) |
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
| self | oae:vertical_coordinate_type |
| native | oae:vertical_coordinate_type |




## LinkML Source

<details>
```yaml
name: vertical_coordinate_type
description: The vertical grid coordinate type (e.g. z-coordinate, z*-coordinate,
  terrain-following coordinate, isopycnal coordinate)
title: Vertical coordinate type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details></div>