---
search:
  boost: 5.0
---

# Slot: Vertical Resolution Range (vertical_resolution_range) 


_Description of vertical resolution (e.g., 'Max. 4 m near surface, stretching to 500 m at depth')._



<div data-search-exclude markdown="1">



URI: [oae:vertical_resolution_range](https://schema.oaedata.org/vertical_resolution_range)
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
| self | oae:vertical_resolution_range |
| native | oae:vertical_resolution_range |




## LinkML Source

<details>
```yaml
name: vertical_resolution_range
description: Description of vertical resolution (e.g., 'Max. 4 m near surface, stretching
  to 500 m at depth').
title: Vertical Resolution Range
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details></div>