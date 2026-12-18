

# Slot: Tracer Form (Custom) (tracer_form_custom)


_If "other" was selected for Tracer Form, please specify the custom tracer form here._





URI: [oae:tracer_form_custom](https://schema.oaedata.org/tracer_form_custom)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [TracerDetails](TracerDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Tracer" |  no  |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:tracer_form_custom |
| native | oae:tracer_form_custom |




## LinkML Source

<details>
```yaml
name: tracer_form_custom
description: If "other" was selected for Tracer Form, please specify the custom tracer
  form here.
title: Tracer Form (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: tracer_form_custom
owner: TracerDetails
domain_of:
- TracerDetails
range: string

```
</details>