---
search:
  boost: 5.0
---

# Slot: Experiment ID (experiment_id) 


_The experiment to which the data belong. Any naming convention that produces a unique ID is usable. The recommended naming convention is:_

_Project ID + Experiment type + Optional numerical indicator to differentiate between various experiments of the same type for a project. A two digit consecutive number beginning with 01_

_Letters, numbers, hyphens (`-`) and underscores (`_`) only, starting with a letter or number, up to 64 characters._



<div data-search-exclude markdown="1">



URI: [oae:experiment_id](https://schema.oaedata.org/experiment_id)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |  yes  |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |  yes  |
| [InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  no  |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Experiment](Experiment.md), [Dataset](Dataset.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:experiment_id |
| native | oae:experiment_id |




## LinkML Source

<details>
```yaml
name: experiment_id
description: 'The experiment to which the data belong. Any naming convention that
  produces a unique ID is usable. The recommended naming convention is:

  Project ID + Experiment type + Optional numerical indicator to differentiate between
  various experiments of the same type for a project. A two digit consecutive number
  beginning with 01

  Letters, numbers, hyphens (`-`) and underscores (`_`) only, starting with a letter
  or number, up to 64 characters.'
title: Experiment ID
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- Experiment
- Dataset
range: string
pattern: ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$

```
</details></div>