---
search:
  boost: 5.0
---

# Slot: Vertical Coverage (vertical_coverage) 


_Minimum and maximum depths of observation in meters._



<div data-search-exclude markdown="1">



URI: [oae:vertical_coverage](https://schema.oaedata.org/vertical_coverage)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  yes  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [VerticalExtent](VerticalExtent.md) |
| Domain Of | [InSituExperiment](InSituExperiment.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:vertical_coverage |
| native | oae:vertical_coverage |




## LinkML Source

<details>
```yaml
name: vertical_coverage
description: Minimum and maximum depths of observation in meters.
title: Vertical Coverage
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- InSituExperiment
range: VerticalExtent

```
</details></div>