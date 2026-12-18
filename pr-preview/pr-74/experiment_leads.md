---
search:
  boost: 5.0
---

# Slot: Experiment Lead(s) (experiment_leads) 


_Provide details for each experiment lead / principal investigator (PI) including: Name, institutional information (name, address), phone, email, ID type (e.g., ORCID, etc), researcher ID, and role._



<div data-search-exclude markdown="1">



URI: [oae:experiment_leads](https://schema.oaedata.org/experiment_leads)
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
| Range | [Person](Person.md) |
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
| self | oae:experiment_leads |
| native | oae:experiment_leads |




## LinkML Source

<details>
```yaml
name: experiment_leads
description: 'Provide details for each experiment lead / principal investigator (PI)
  including: Name, institutional information (name, address), phone, email, ID type
  (e.g., ORCID, etc), researcher ID, and role.'
title: Experiment Lead(s)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Experiment
domain_of:
- Experiment
range: Person
required: true
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>