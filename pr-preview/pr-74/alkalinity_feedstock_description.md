---
search:
  boost: 5.0
---

# Slot: Alkalinity Feedstock Description (alkalinity_feedstock_description) 


_Information such as feedstock source, characteristics, impurities, dilution prior to dosing, and concentration. For feedstock other than NaOH: trace metal composition and particulate grain size. Any variable information must be provided in the dosing data file, in this case include the data file and column header names here provided as variables. See [Intervention Data](https://www.carbontosea.org/oae-data-protocol/1-0-0/#intervention-data) for details._



<div data-search-exclude markdown="1">



URI: [oae:alkalinity_feedstock_description](https://schema.oaedata.org/alkalinity_feedstock_description)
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
| self | oae:alkalinity_feedstock_description |
| native | oae:alkalinity_feedstock_description |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock_description
description: 'Information such as feedstock source, characteristics, impurities, dilution
  prior to dosing, and concentration. For feedstock other than NaOH: trace metal composition
  and particulate grain size. Any variable information must be provided in the dosing
  data file, in this case include the data file and column header names here provided
  as variables. See [Intervention Data](https://www.carbontosea.org/oae-data-protocol/1-0-0/#intervention-data)
  for details.'
title: Alkalinity Feedstock Description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: InterventionDetails
domain_of:
- InterventionDetails
range: string
required: true

```
</details></div>