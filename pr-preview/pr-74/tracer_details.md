---
search:
  boost: 5.0
---

# Slot: Tracer Details (tracer_details) 


_state the kind of tracer used (e.g. rhodamine, or a specific gas)_



<div data-search-exclude markdown="1">



URI: [oae:tracer_details](https://schema.oaedata.org/tracer_details)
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
| Range | [String](String.md) |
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
| self | oae:tracer_details |
| native | oae:tracer_details |




## LinkML Source

<details>
```yaml
name: tracer_details
description: state the kind of tracer used (e.g. rhodamine, or a specific gas)
title: Tracer Details
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: TracerDetails
domain_of:
- TracerDetails
range: string
required: true

```
</details></div>