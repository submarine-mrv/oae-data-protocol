---
search:
  boost: 5.0
---

# Slot: Tracer Form (tracer_form) 


_The form of tracer upon delivery to the ocean (e.g. gas or dye-release)_



<div data-search-exclude markdown="1">



URI: [oae:tracer_form](https://schema.oaedata.org/tracer_form)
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
| Range | [TracerForm](TracerForm.md) |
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
| self | oae:tracer_form |
| native | oae:tracer_form |




## LinkML Source

<details>
```yaml
name: tracer_form
description: The form of tracer upon delivery to the ocean (e.g. gas or dye-release)
title: Tracer Form
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: TracerDetails
domain_of:
- TracerDetails
range: TracerForm
required: true

```
</details></div>