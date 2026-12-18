---
search:
  boost: 5.0
---

# Slot: Alkalinity Feedstock (alkalinity_feedstock) 


_Examples may include: olivine, potassium hydroxide, magnesium hydroxide, lime, portlandite, calcium carbonate, anorthite, dolomite, periclase, brucite, magnesite, forsterite, sodium hydroxide, natrite, nahcolite, akermanite, akermanite, alunoakermanite, etc._

_See Controlled Vocabularies section for selected examples (this list is not exhaustive, you may need to include your unique feedstock)._



<div data-search-exclude markdown="1">



URI: [oae:alkalinity_feedstock](https://schema.oaedata.org/alkalinity_feedstock)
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
| Range | [FeedstockType](FeedstockType.md) |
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
| self | oae:alkalinity_feedstock |
| native | oae:alkalinity_feedstock |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock
description: 'Examples may include: olivine, potassium hydroxide, magnesium hydroxide,
  lime, portlandite, calcium carbonate, anorthite, dolomite, periclase, brucite, magnesite,
  forsterite, sodium hydroxide, natrite, nahcolite, akermanite, akermanite, alunoakermanite,
  etc.

  See Controlled Vocabularies section for selected examples (this list is not exhaustive,
  you may need to include your unique feedstock).'
title: Alkalinity Feedstock
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: FeedstockType
required: true

```
</details></div>