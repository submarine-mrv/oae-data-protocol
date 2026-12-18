---
search:
  boost: 5.0
---

# Slot: Tracer Form (Custom) (tracer_form_custom) 


_If "other" was selected for Tracer Form, please specify the custom tracer form here._



<div data-search-exclude markdown="1">



URI: [oae:tracer_form_custom](https://schema.oaedata.org/tracer_form_custom)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |  no  |
| [InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |  no  |
| [TracerDetails](TracerDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Tracer" |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [TracerDetails](TracerDetails.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [TracerDetails](TracerDetails.md) |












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
owner: TracerDetails
domain_of:
- TracerDetails
range: string

```
</details></div>