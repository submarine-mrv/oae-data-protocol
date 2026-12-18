---
search:
  boost: 5.0
---

# Slot: Temperature at which pH was reported (ph_reported_temperature) 


_The input could be a constant temperature value, or something like, in-situ temperature, temperature of analysis, etc._



<div data-search-exclude markdown="1">



URI: [oae:ph_reported_temperature](https://schema.oaedata.org/ph_reported_temperature)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscretePHVariable](DiscretePHVariable.md) | pH measured variable with dye-based spectrophotometric measurement. Reference: OAPMetadata XSD variables.xsd - pH_measured |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [DiscretePHVariable](DiscretePHVariable.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DiscretePHVariable](DiscretePHVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:ph_reported_temperature |
| native | oae:ph_reported_temperature |




## LinkML Source

<details>
```yaml
name: ph_reported_temperature
description: The input could be a constant temperature value, or something like, in-situ
  temperature, temperature of analysis, etc.
title: Temperature at which pH was reported
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DiscretePHVariable
domain_of:
- DiscretePHVariable
range: string
required: true

```
</details></div>