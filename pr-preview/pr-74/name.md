---
search:
  boost: 5.0
---

# Slot: Name (name) 


_A human-readable name for the thing._



<div data-search-exclude markdown="1">



URI: [schema:name](http://schema.org/name)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Organization](Organization.md) |  |  yes  |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  yes  |
| [MonetaryGrant](MonetaryGrant.md) |  |  yes  |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |  yes  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  yes  |
| [Platform](Platform.md) |  |  yes  |
| [NamedLink](NamedLink.md) | A link to a resource with a name and URL. |  no  |
| [ExternalProject](ExternalProject.md) | A research project that is not directly managed by the OAE project, but whose location is proximal to the OAE project and whose data may be relevant to understanding the context or impacts of OAE activities. |  no  |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [Person](Person.md) | Information about a researcher or investigator involved in the experiment. |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Organization](Organization.md), [Project](Project.md), [NamedLink](NamedLink.md), [ExternalProject](ExternalProject.md), [MonetaryGrant](MonetaryGrant.md), [Experiment](Experiment.md), [Person](Person.md), [Dataset](Dataset.md), [Platform](Platform.md), [ModelComponent](ModelComponent.md) |
| Slot URI | [schema:name](http://schema.org/name) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:name |
| native | oae:name |




## LinkML Source

<details>
```yaml
name: name
description: A human-readable name for the thing.
title: Name
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:name
domain_of:
- Organization
- Project
- NamedLink
- ExternalProject
- MonetaryGrant
- Experiment
- Person
- Dataset
- Platform
- ModelComponent
range: string

```
</details></div>