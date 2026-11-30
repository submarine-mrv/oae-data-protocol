

# Slot: mCDR Experiment Type(s) (experiment_types)


_The type(s) of mCDR experiment conducted. See Controlled Vocabularies section for definitions._





URI: [oae:experiment_types](https://schema.oaedata.org/experiment_types)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |







## Properties

* Range: [ExperimentType](ExperimentType.md)

* Multivalued: True

* Required: True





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
alias: experiment_types
owner: Experiment
domain_of:
- Experiment
range: ExperimentType
required: true
multivalued: true

```
</details>