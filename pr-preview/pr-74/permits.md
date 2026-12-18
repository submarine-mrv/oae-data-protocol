---
search:
  boost: 5.0
---

# Slot: Permits (permits) 


_Associated permit number(s)._



<div data-search-exclude markdown="1">



URI: [oae:permits](https://schema.oaedata.org/permits)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Permit](Permit.md) |
| Domain Of | [InSituExperiment](InSituExperiment.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:permits |
| native | oae:permits |




## LinkML Source

<details>
```yaml
name: permits
description: Associated permit number(s).
title: Permits
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- InSituExperiment
range: Permit
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>