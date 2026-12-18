---
search:
  boost: 5.0
---

# Slot: Maximum Depth (in meters) (max_depth_in_m) 


_Maximum depth of observation in meters. Use negative numbers for depths below sea level._



<div data-search-exclude markdown="1">



URI: [oae:max_depth_in_m](https://schema.oaedata.org/max_depth_in_m)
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
| Maximum Value | 0 |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:max_depth_in_m |
| native | oae:max_depth_in_m |




## LinkML Source

<details>
```yaml
name: max_depth_in_m
description: Maximum depth of observation in meters. Use negative numbers for depths
  below sea level.
title: Maximum Depth (in meters)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: VerticalExtent
domain_of:
- VerticalExtent
range: float
maximum_value: 0

```
</details></div>