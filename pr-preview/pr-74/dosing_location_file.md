---
search:
  boost: 5.0
---

# Slot: dosing_location_file 


_Exact filename, URL and/or DOI to access the location file. Format should be one of GeoJSON or Shapefile._



<div data-search-exclude markdown="1">



URI: [oae:dosing_location_file](https://schema.oaedata.org/dosing_location_file)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DosingLocation](DosingLocation.md) | A specific location of dosing for an OAE intervention and/or tracer study. Can be a point, line, or bounding box |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [DosingLocation](DosingLocation.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DosingLocation](DosingLocation.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:dosing_location_file |
| native | oae:dosing_location_file |




## LinkML Source

<details>
```yaml
name: dosing_location_file
description: Exact filename, URL and/or DOI to access the location file. Format should
  be one of GeoJSON or Shapefile.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DosingLocation
domain_of:
- DosingLocation
range: string

```
</details></div>