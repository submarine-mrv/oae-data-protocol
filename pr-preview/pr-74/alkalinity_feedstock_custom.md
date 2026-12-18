---
search:
  boost: 5.0
---

# Slot: Alkalinity Feedstock (Custom) (alkalinity_feedstock_custom) 


_Custom description of alkalinity feedstock when using a feedstock type not listed in the controlled vocabulary._



<div data-search-exclude markdown="1">



URI: [oae:alkalinity_feedstock_custom](https://schema.oaedata.org/alkalinity_feedstock_custom)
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
| Range | [String](String.md) |
| Domain Of | [InterventionDetails](InterventionDetails.md) |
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
| self | oae:alkalinity_feedstock_custom |
| native | oae:alkalinity_feedstock_custom |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock_custom
description: Custom description of alkalinity feedstock when using a feedstock type
  not listed in the controlled vocabulary.
title: Alkalinity Feedstock (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: string

```
</details></div>