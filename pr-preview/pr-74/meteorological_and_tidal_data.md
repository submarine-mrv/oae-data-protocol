---
search:
  boost: 5.0
---

# Slot: Meteorological and Tidal Data (meteorological_and_tidal_data) 


_Include links to relevant open datasets if referenced in the experiment but not provided in the submission._



<div data-search-exclude markdown="1">



URI: [oae:meteorological_and_tidal_data](https://schema.oaedata.org/meteorological_and_tidal_data)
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
| Range | [NamedLink](NamedLink.md) |
| Domain Of | [InSituExperiment](InSituExperiment.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [InSituExperiment](InSituExperiment.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:meteorological_and_tidal_data |
| native | oae:meteorological_and_tidal_data |




## LinkML Source

<details>
```yaml
name: meteorological_and_tidal_data
description: Include links to relevant open datasets if referenced in the experiment
  but not provided in the submission.
title: Meteorological and Tidal Data
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InSituExperiment
domain_of:
- InSituExperiment
range: NamedLink
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>