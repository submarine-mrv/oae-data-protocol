

# Slot: Alkalinity Feedstock Processing (Custom) (alkalinity_feedstock_processing_custom)


_Custom description of alkalinity feedstock processing method when 'other' is selected in alkalinity_feedstock_processing._





URI: [oae:alkalinity_feedstock_processing_custom](https://schema.oaedata.org/alkalinity_feedstock_processing_custom)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [InterventionDetails](InterventionDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Intervention" |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:alkalinity_feedstock_processing_custom |
| native | oae:alkalinity_feedstock_processing_custom |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock_processing_custom
description: Custom description of alkalinity feedstock processing method when 'other'
  is selected in alkalinity_feedstock_processing.
title: Alkalinity Feedstock Processing (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: alkalinity_feedstock_processing_custom
owner: InterventionDetails
domain_of:
- InterventionDetails
range: string

```
</details>