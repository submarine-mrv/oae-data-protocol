---
search:
  boost: 5.0
---

# Slot: mCDR Experiment Type (Custom) (experiment_type_custom) 


_A short label or description of the experiment type, for experiments whose `experiment_types` include "other"._



<div data-search-exclude markdown="1">



URI: [oae:experiment_type_custom](https://schema.oaedata.org/experiment_type_custom)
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
| Range | [String](String.md) |
| Domain Of | [Experiment](Experiment.md) |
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
| self | oae:experiment_type_custom |
| native | oae:experiment_type_custom |




## LinkML Source

<details>
```yaml
name: experiment_type_custom
description: A short label or description of the experiment type, for experiments
  whose `experiment_types` include "other".
title: mCDR Experiment Type (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Experiment
domain_of:
- Experiment
range: string

```
</details></div>