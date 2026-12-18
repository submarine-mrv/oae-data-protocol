---
search:
  boost: 10.0
---

# Class: SpatialCoverage 


_A bounding box defined by latitude and longitude coordinates._



<div data-search-exclude markdown="1">



URI: [oae:SpatialCoverage](https://schema.oaedata.org/SpatialCoverage)





```mermaid
 classDiagram
    class SpatialCoverage
    click SpatialCoverage href "../SpatialCoverage/"
      Place <|-- SpatialCoverage
        click Place href "../Place/"
      
      SpatialCoverage : geo
        
          
    
        
        
        SpatialCoverage --> "1" GeoShape : geo
        click GeoShape href "../GeoShape/"
    

        
      
```





## Inheritance
* [Place](Place.md)
    * **SpatialCoverage**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [geo](geo.md) | 1 <br/> [GeoShape](GeoShape.md)&nbsp;or&nbsp;<br />[GeoCoordinates](GeoCoordinates.md) | Entities that have a somewhat fixed, physical extension. (imported from schema.org) | [Place](Place.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Project](Project.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [ExternalProject](ExternalProject.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [Experiment](Experiment.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [InSituExperiment](InSituExperiment.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [Intervention](Intervention.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [Tracer](Tracer.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [InterventionWithTracer](InterventionWithTracer.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [Model](Model.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |
| [ModelGrid](ModelGrid.md) | [spatial_coverage](spatial_coverage.md) | range | [SpatialCoverage](SpatialCoverage.md) |










## Comments

* Always a bounding box: `geo` is a GeoShape with `box` set. A single point (GeoCoordinates) is not accepted here, so that every spatial coverage can be edited in the Metadata Builder. This is narrower than science-on-schema.org, which also allows a point. Use DosingLocation for a point.



## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:SpatialCoverage |
| native | oae:SpatialCoverage |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SpatialCoverage
description: A bounding box defined by latitude and longitude coordinates.
comments:
- 'Always a bounding box: `geo` is a GeoShape with `box` set. A single point (GeoCoordinates)
  is not accepted here, so that every spatial coverage can be edited in the Metadata
  Builder. This is narrower than science-on-schema.org, which also allows a point.
  Use DosingLocation for a point.'
from_schema: https://schema.oaedata.org/OAEDataSchema
is_a: Place
slot_usage:
  geo:
    name: geo
    range: GeoShape
    required: true

```
</details>

### Induced

<details>
```yaml
name: SpatialCoverage
description: A bounding box defined by latitude and longitude coordinates.
comments:
- 'Always a bounding box: `geo` is a GeoShape with `box` set. A single point (GeoCoordinates)
  is not accepted here, so that every spatial coverage can be edited in the Metadata
  Builder. This is narrower than science-on-schema.org, which also allows a point.
  Use DosingLocation for a point.'
from_schema: https://schema.oaedata.org/OAEDataSchema
is_a: Place
slot_usage:
  geo:
    name: geo
    range: GeoShape
    required: true
attributes:
  geo:
    name: geo
    description: Entities that have a somewhat fixed, physical extension. (imported
      from schema.org)
    from_schema: https://schema.oaedata.org/OAEDataSchema
    rank: 1000
    owner: SpatialCoverage
    domain_of:
    - Place
    range: GeoShape
    required: true
    any_of:
    - range: GeoShape
    - range: GeoCoordinates

```
</details></div>