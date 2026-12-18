---
search:
  boost: 5.0
---

# Slot: line 


_A line is a point-to-point path consisting of two or more points. A line is expressed as a series of two or more point objects separated by space._



<div data-search-exclude markdown="1">



URI: [schema:line](http://schema.org/line)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [GeoShape](GeoShape.md) | The geographic shape of a place. A GeoShape can be described using several properties whose values are based on latitude/longitude pairs. Either whitespace or commas can be used to separate latitude and longitude; whitespace should be used when writing a list of several such points. (imported from schema.org) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [GeoShape](GeoShape.md) |
| Slot URI | [schema:line](http://schema.org/line) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [GeoShape](GeoShape.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:line |
| native | oae:line |




## LinkML Source

<details>
```yaml
name: line
description: A line is a point-to-point path consisting of two or more points. A line
  is expressed as a series of two or more point objects separated by space.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:line
owner: GeoShape
domain_of:
- GeoShape
range: string

```
</details></div>