---
search:
  boost: 5.0
---

# Slot: Water vapor correction method (water_vapor_correction_method) 


_How the water vapor pressure inside the equilibrator was determined._



<div data-search-exclude markdown="1">



URI: [oae:water_vapor_correction_method](https://schema.oaedata.org/water_vapor_correction_method)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteCO2Variable](DiscreteCO2Variable.md) | CO2 discrete (bottle) measured variable (pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_discrete |  no  |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |
| [MeasuredCO2Fields](MeasuredCO2Fields.md) | Fields applied to all measured CO2 variable types (discrete and continuous) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [MeasuredCO2Fields](MeasuredCO2Fields.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [MeasuredCO2Fields](MeasuredCO2Fields.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:water_vapor_correction_method |
| native | oae:water_vapor_correction_method |




## LinkML Source

<details>
```yaml
name: water_vapor_correction_method
description: How the water vapor pressure inside the equilibrator was determined.
title: Water vapor correction method
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MeasuredCO2Fields
domain_of:
- MeasuredCO2Fields
range: string

```
</details></div>