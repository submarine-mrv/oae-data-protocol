---
search:
  boost: 5.0
---

# Slot: Tracer Concentration (tracer_concentration) 


_Fixed concentration or provide link/source to tracer concentration separately in the dosing file. Please include whether concentration is directly measured or a derived value. If this is a variable included with your data, please note so here as 'tracer concentration provided as a variable' and use 'tracer_concentration' for your column header name._



<div data-search-exclude markdown="1">



URI: [oae:tracer_concentration](https://schema.oaedata.org/tracer_concentration)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [TracerDetails](TracerDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Tracer" |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [DosingConcentration](DosingConcentration.md) |
| Domain Of | [TracerDetails](TracerDetails.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [TracerDetails](TracerDetails.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:tracer_concentration |
| native | oae:tracer_concentration |




## LinkML Source

<details>
```yaml
name: tracer_concentration
description: Fixed concentration or provide link/source to tracer concentration separately
  in the dosing file. Please include whether concentration is directly measured or
  a derived value. If this is a variable included with your data, please note so here
  as 'tracer concentration provided as a variable' and use 'tracer_concentration'
  for your column header name.
title: Tracer Concentration
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: TracerDetails
domain_of:
- TracerDetails
range: DosingConcentration
required: true

```
</details></div>