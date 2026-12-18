---
search:
  boost: 5.0
---

# Slot: Alkalinity Feedstock CO₂ Removal Potential (alkalinity_feedstock_co2_removal_potential) 


_Maximum CO₂ removal potential of a feedstock material. We recommend using an adjusted version of the Steinour equation (Gunning et al., 2010), which uses bulk elemental oxide composition to estimate the maximum CO₂ removal potential of a feedstock material. The calculation output is in the form of kg of CO₂ per tonne of feedstock and represents the quantitative hypothetical potential of the material to capture CO₂ as bicarbonate or carbonate. See Isometric's CO2 removal potential module for details._



<div data-search-exclude markdown="1">



URI: [oae:alkalinity_feedstock_co2_removal_potential](https://schema.oaedata.org/alkalinity_feedstock_co2_removal_potential)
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
| Range | [Float](Float.md) |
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
| self | oae:alkalinity_feedstock_co2_removal_potential |
| native | oae:alkalinity_feedstock_co2_removal_potential |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock_co2_removal_potential
description: Maximum CO₂ removal potential of a feedstock material. We recommend using
  an adjusted version of the Steinour equation (Gunning et al., 2010), which uses
  bulk elemental oxide composition to estimate the maximum CO₂ removal potential of
  a feedstock material. The calculation output is in the form of kg of CO₂ per tonne
  of feedstock and represents the quantitative hypothetical potential of the material
  to capture CO₂ as bicarbonate or carbonate. See Isometric's CO2 removal potential
  module for details.
title: Alkalinity Feedstock CO₂ Removal Potential
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: float
required: true

```
</details></div>