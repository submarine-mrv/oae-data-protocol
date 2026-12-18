---
search:
  boost: 5.0
---

# Slot: Social Study Type (Custom) (social_study_type_custom) 


_Custom study type description when "other" is selected._



<div data-search-exclude markdown="1">



URI: [oae:social_study_type_custom](https://schema.oaedata.org/social_study_type_custom)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SocioeconomicVariable](SocioeconomicVariable.md) | Socioeconomic variable for social and economic data such as survey responses, ecosystem service valuations, or text analysis. A field variable: includes method_reference and measurement_researcher, but does NOT include QCFields, instrument details, or calibration. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [SocioeconomicVariable](SocioeconomicVariable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [SocioeconomicVariable](SocioeconomicVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:social_study_type_custom |
| native | oae:social_study_type_custom |




## LinkML Source

<details>
```yaml
name: social_study_type_custom
description: Custom study type description when "other" is selected.
title: Social Study Type (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: SocioeconomicVariable
domain_of:
- SocioeconomicVariable
range: string

```
</details></div>