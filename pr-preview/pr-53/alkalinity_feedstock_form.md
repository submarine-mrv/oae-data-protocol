

# Slot: Alkalinity Feedstock Form (alkalinity_feedstock_form)


_The phase upon delivery to the ocean. See Controlled Vocabularies section for definitions._





URI: [oae:alkalinity_feedstock_form](https://schema.oaedata.org/alkalinity_feedstock_form)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InterventionDetails](InterventionDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Intervention" |  no  |
| [Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |







## Properties

* Range: [AlkalinityFeedstockForm](AlkalinityFeedstockForm.md)

* Required: True





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:alkalinity_feedstock_form |
| native | oae:alkalinity_feedstock_form |




## LinkML Source

<details>
```yaml
name: alkalinity_feedstock_form
description: The phase upon delivery to the ocean. See Controlled Vocabularies section
  for definitions.
title: Alkalinity Feedstock Form
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: alkalinity_feedstock_form
owner: InterventionDetails
domain_of:
- InterventionDetails
range: AlkalinityFeedstockForm
required: true

```
</details>