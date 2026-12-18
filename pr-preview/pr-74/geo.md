---
search:
  boost: 5.0
---

# Slot: geo 


_Entities that have a somewhat fixed, physical extension. (imported from schema.org)_



<div data-search-exclude markdown="1">



URI: [oae:geo](https://schema.oaedata.org/geo)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Place](Place.md) | A geospatial area of interest, defined by a bounding box, polygon/line, or a point designated as a pair of geo-coordinates. |  no  |
| [SpatialCoverage](SpatialCoverage.md) | A bounding box defined by latitude and longitude coordinates. |  yes  |
| [DosingLocation](DosingLocation.md) | A specific location of dosing for an OAE intervention and/or tracer study. Can be a point, line, or bounding box |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Any](Any.md)&nbsp;or&nbsp;<br />[GeoShape](GeoShape.md)&nbsp;or&nbsp;<br />[GeoCoordinates](GeoCoordinates.md) |
| Domain Of | [Place](Place.md) |
<details>
<summary>Expressions & Logic</summary>
#### Any Of

Value must satisfy at least one of:
- AnonymousSlotExpression({'range': 'GeoShape'})
- AnonymousSlotExpression({'range': 'GeoCoordinates'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:geo |
| native | oae:geo |




## LinkML Source

<details>
```yaml
name: geo
description: Entities that have a somewhat fixed, physical extension. (imported from
  schema.org)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- Place
range: Any
any_of:
- range: GeoShape
- range: GeoCoordinates

```
</details></div>