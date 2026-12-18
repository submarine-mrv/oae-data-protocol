---
search:
  boost: 5.0
---

# Slot: Dosing Description (dosing_description) 


_Please be descriptive. Information about the dosing mechanism must be included (outflow from pipe, diffuser, doser, manual placement)_

_E.g., outflow from existing facility pipe directly to ocean, manual riverine introduction, coastal distribution at three separate 30 meter long sections, pier-based diffuser to intercoastal bay, distributed from stationary barge 10 miles offshore._



<div data-search-exclude markdown="1">



URI: [oae:dosing_description](https://schema.oaedata.org/dosing_description)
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
| self | oae:dosing_description |
| native | oae:dosing_description |




## LinkML Source

<details>
```yaml
name: dosing_description
description: 'Please be descriptive. Information about the dosing mechanism must be
  included (outflow from pipe, diffuser, doser, manual placement)

  E.g., outflow from existing facility pipe directly to ocean, manual riverine introduction,
  coastal distribution at three separate 30 meter long sections, pier-based diffuser
  to intercoastal bay, distributed from stationary barge 10 miles offshore.'
title: Dosing Description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DosingDetails
domain_of:
- DosingDetails
range: string
required: true

```
</details></div>