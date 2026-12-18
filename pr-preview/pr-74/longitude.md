---
search:
  boost: 5.0
---

# Slot: Longitude (longitude) 


_Longitude in decimal degrees of a location. For example -122.08585 (WGS 84)._



<div data-search-exclude markdown="1">



URI: [schema:longitude](http://schema.org/longitude)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [GeoCoordinates](GeoCoordinates.md) | A geographic coordinate in decimal degrees. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [GeoCoordinates](GeoCoordinates.md) |
| Slot URI | [schema:longitude](http://schema.org/longitude) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [GeoCoordinates](GeoCoordinates.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:longitude |
| native | oae:longitude |




## LinkML Source

<details>
```yaml
name: longitude
description: Longitude in decimal degrees of a location. For example -122.08585 (WGS
  84).
title: Longitude
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:longitude
owner: GeoCoordinates
domain_of:
- GeoCoordinates
range: float
required: true

```
</details></div>