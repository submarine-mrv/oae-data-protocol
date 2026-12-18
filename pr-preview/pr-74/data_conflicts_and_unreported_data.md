---
search:
  boost: 5.0
---

# Slot: Data Conflicts and Unreported Data (data_conflicts_and_unreported_data) 


_If data exist that are or have been used by the project but are not provided due to conflicts (e.g., geopolitical or other), data availability (e.g., a dataset is no longer available), it may be noted here._



<div data-search-exclude markdown="1">



URI: [oae:data_conflicts_and_unreported_data](https://schema.oaedata.org/data_conflicts_and_unreported_data)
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
| Range | [String](String.md) |
| Domain Of | [InSituExperiment](InSituExperiment.md) |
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
| self | oae:data_conflicts_and_unreported_data |
| native | oae:data_conflicts_and_unreported_data |




## LinkML Source

<details>
```yaml
name: data_conflicts_and_unreported_data
description: If data exist that are or have been used by the project but are not provided
  due to conflicts (e.g., geopolitical or other), data availability (e.g., a dataset
  is no longer available), it may be noted here.
title: Data Conflicts and Unreported Data
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InSituExperiment
domain_of:
- InSituExperiment
range: string

```
</details></div>