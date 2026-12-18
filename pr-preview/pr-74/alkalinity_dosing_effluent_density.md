---
search:
  boost: 5.0
---

# Slot: Alkalinity Dosing Effluent Density (alkalinity_dosing_effluent_density) 


_Fixed density or provide link/source to effluent density data if applicable. Please include whether density is directly measured or a derived value. If this is a variable included with your data, please note so here as 'alkalinity dosing effluent density is provided as a variable' and use 'dosing_effluent_density' for your column header name._



<div data-search-exclude markdown="1">



URI: [oae:alkalinity_dosing_effluent_density](https://schema.oaedata.org/alkalinity_dosing_effluent_density)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [InterventionDetails](InterventionDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Intervention" |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [DosingConcentration](DosingConcentration.md) |
| Domain Of | [InterventionDetails](InterventionDetails.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [InterventionDetails](InterventionDetails.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:alkalinity_dosing_effluent_density |
| native | oae:alkalinity_dosing_effluent_density |




## LinkML Source

<details>
```yaml
name: alkalinity_dosing_effluent_density
description: Fixed density or provide link/source to effluent density data if applicable.
  Please include whether density is directly measured or a derived value. If this
  is a variable included with your data, please note so here as 'alkalinity dosing
  effluent density is provided as a variable' and use 'dosing_effluent_density' for
  your column header name.
title: Alkalinity Dosing Effluent Density
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: DosingConcentration
required: true

```
</details></div>