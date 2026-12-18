---
search:
  boost: 5.0
---

# Slot: Maximum Height (in meters) (max_height_in_m) 


_Maximum height of observation (in meters) for above ground aerial coverage._



<div data-search-exclude markdown="1">



URI: [oae:max_height_in_m](https://schema.oaedata.org/max_height_in_m)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [VerticalExtent](VerticalExtent.md) | The vertical extent of a place or structure in meters. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [VerticalExtent](VerticalExtent.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [VerticalExtent](VerticalExtent.md) |


### Value Constraints

| Property | Value |
| --- | --- |
| Minimum Value | 0 |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:max_height_in_m |
| native | oae:max_height_in_m |




## LinkML Source

<details>
```yaml
name: max_height_in_m
description: Maximum height of observation (in meters) for above ground aerial coverage.
title: Maximum Height (in meters)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: VerticalExtent
domain_of:
- VerticalExtent
range: float
minimum_value: 0

```
</details></div>