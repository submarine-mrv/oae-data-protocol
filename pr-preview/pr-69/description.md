

# Slot: Description (description)


_A narrative description of the thing._





URI: [schema:description](http://schema.org/description)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |  yes  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  yes  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |
| [VocabularyItemReference](VocabularyItemReference.md) |  |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [ExternalProject](ExternalProject.md) | A research project that is not directly managed by the OAE project, but whose location is proximal to the OAE project and whose data may be relevant to understanding the context or impacts of OAE activities. |  no  |
| [PublicComment](PublicComment.md) | A public comment document associated with a consultation for this experiment. |  yes  |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |  yes  |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  yes  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:description |
| native | oae:description |




## LinkML Source

<details>
```yaml
name: description
description: A narrative description of the thing.
title: Description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:description
alias: description
domain_of:
- Project
- ExternalProject
- Experiment
- PublicComment
- VocabularyItemReference
- Dataset
- ModelComponent
range: string

```
</details>