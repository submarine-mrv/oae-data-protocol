---
search:
  boost: 5.0
---

# Slot: Horizontal Resolution Range (horizontal_resolution_range) 


_Description of horizontal resolution (e.g., '3.3 km', '1/12 degree')._



<div data-search-exclude markdown="1">



URI: [oae:horizontal_resolution_range](https://schema.oaedata.org/horizontal_resolution_range)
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
| self | oae:horizontal_resolution_range |
| native | oae:horizontal_resolution_range |




## LinkML Source

<details>
```yaml
name: horizontal_resolution_range
description: Description of horizontal resolution (e.g., '3.3 km', '1/12 degree').
title: Horizontal Resolution Range
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details></div>