---
search:
  boost: 5.0
---

# Slot: Dosing Depth (dosing_depth) 


_Depth in meters. If this is variable, please include the schedule of depth changes and depths, or as a vector in meters with the data._



<div data-search-exclude markdown="1">



URI: [oae:dosing_depth](https://schema.oaedata.org/dosing_depth)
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
| Range | [String](String.md) |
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
| self | oae:dosing_depth |
| native | oae:dosing_depth |




## LinkML Source

<details>
```yaml
name: dosing_depth
description: Depth in meters. If this is variable, please include the schedule of
  depth changes and depths, or as a vector in meters with the data.
title: Dosing Depth
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DosingDetails
domain_of:
- DosingDetails
range: string
required: true

```
</details></div>