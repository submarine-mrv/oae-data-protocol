---
search:
  boost: 5.0
---

# Slot: mCDR Experiment Type(s) (experiment_types) 


_The type(s) of mCDR experiment conducted. See Controlled Vocabularies section for definitions._



<div data-search-exclude markdown="1">



URI: [oae:experiment_types](https://schema.oaedata.org/experiment_types)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |  no  |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ExperimentType](ExperimentType.md) |
| Domain Of | [Experiment](Experiment.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Experiment](Experiment.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:experiment_types |
| native | oae:experiment_types |




## LinkML Source

<details>
```yaml
name: experiment_types
description: The type(s) of mCDR experiment conducted. See Controlled Vocabularies
  section for definitions.
title: mCDR Experiment Type(s)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Experiment
domain_of:
- Experiment
range: ExperimentType
required: true
multivalued: true

```
</details></div>