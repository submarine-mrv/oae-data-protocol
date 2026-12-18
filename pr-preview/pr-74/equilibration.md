---
search:
  boost: 5.0
---

# Slot: Equilibration (equilibration) 


_Whether the feedstock was pre-equilibrated or unequilibrated_



<div data-search-exclude markdown="1">



URI: [oae:equilibration](https://schema.oaedata.org/equilibration)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [InterventionDetails](InterventionDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Intervention" |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [EquilibrationStatus](EquilibrationStatus.md) |
| Domain Of | [InterventionDetails](InterventionDetails.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [InterventionDetails](InterventionDetails.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:equilibration |
| native | oae:equilibration |




## LinkML Source

<details>
```yaml
name: equilibration
description: Whether the feedstock was pre-equilibrated or unequilibrated
title: Equilibration
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: EquilibrationStatus
required: true

```
</details></div>