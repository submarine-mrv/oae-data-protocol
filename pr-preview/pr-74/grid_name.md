---
search:
  boost: 5.0
---

# Slot: Grid Name (grid_name) 


_Name of the grid (e.g., 'inner grid', 'L1', 'global')._



<div data-search-exclude markdown="1">



URI: [oae:grid_name](https://schema.oaedata.org/grid_name)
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
| self | oae:grid_name |
| native | oae:grid_name |




## LinkML Source

<details>
```yaml
name: grid_name
description: Name of the grid (e.g., 'inner grid', 'L1', 'global').
title: Grid Name
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details></div>