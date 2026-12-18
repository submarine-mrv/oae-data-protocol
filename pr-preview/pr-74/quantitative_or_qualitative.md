---
search:
  boost: 5.0
---

# Slot: Quantitative or Qualitative (quantitative_or_qualitative) 


_Whether this variable captures quantitative (numerical) or qualitative (categorical/textual) data._



<div data-search-exclude markdown="1">



URI: [oae:quantitative_or_qualitative](https://schema.oaedata.org/quantitative_or_qualitative)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SocioeconomicVariable](SocioeconomicVariable.md) | Socioeconomic variable for social and economic data such as survey responses, ecosystem service valuations, or text analysis. A field variable: includes method_reference and measurement_researcher, but does NOT include QCFields, instrument details, or calibration. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [QuantitativeQualitative](QuantitativeQualitative.md) |
| Domain Of | [SocioeconomicVariable](SocioeconomicVariable.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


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
| self | oae:quantitative_or_qualitative |
| native | oae:quantitative_or_qualitative |




## LinkML Source

<details>
```yaml
name: quantitative_or_qualitative
description: Whether this variable captures quantitative (numerical) or qualitative
  (categorical/textual) data.
title: Quantitative or Qualitative
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: SocioeconomicVariable
domain_of:
- SocioeconomicVariable
range: QuantitativeQualitative
required: true

```
</details></div>