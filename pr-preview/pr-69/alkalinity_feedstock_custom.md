

# Slot: Alkalinity Feedstock (Custom) (alkalinity_feedstock_custom)


_Custom description of alkalinity feedstock when using a feedstock type not listed in the controlled vocabulary._





URI: [oae:alkalinity_feedstock_custom](https://schema.oaedata.org/alkalinity_feedstock_custom)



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
alias: alkalinity_feedstock_custom
owner: InterventionDetails
domain_of:
- InterventionDetails
range: string

```
</details>