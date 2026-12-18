---
search:
  boost: 5.0
---

# Slot: Dosing Dispersal Hydrologic Location (dosing_dispersal_hydrologic_location) 


_Descriptive dosing location_



<div data-search-exclude markdown="1">



URI: [oae:dosing_dispersal_hydrologic_location](https://schema.oaedata.org/dosing_dispersal_hydrologic_location)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [DosingDetails](DosingDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with active dosing (e.g. type "Tracer", "Intervention", or "InterventionWithDosing") |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [HydrologicLocation](HydrologicLocation.md) |
| Domain Of | [DosingDetails](DosingDetails.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DosingDetails](DosingDetails.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:dosing_dispersal_hydrologic_location |
| native | oae:dosing_dispersal_hydrologic_location |




## LinkML Source

<details>
```yaml
name: dosing_dispersal_hydrologic_location
description: Descriptive dosing location
title: Dosing Dispersal Hydrologic Location
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DosingDetails
domain_of:
- DosingDetails
range: HydrologicLocation
required: true

```
</details></div>