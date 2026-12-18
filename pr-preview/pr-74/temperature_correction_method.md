---
search:
  boost: 5.0
---

# Slot: temperature_correction_method 

<div data-search-exclude markdown="1">



URI: [oae:temperature_correction_method](https://schema.oaedata.org/temperature_correction_method)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscretePHVariable](DiscretePHVariable.md) | pH measured variable with dye-based spectrophotometric measurement. Reference: OAPMetadata XSD variables.xsd - pH_measured |  no  |
| [DiscreteCO2Variable](DiscreteCO2Variable.md) | CO2 discrete (bottle) measured variable (pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_discrete |  no  |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |
| [MeasuredCO2Fields](MeasuredCO2Fields.md) | Fields applied to all measured CO2 variable types (discrete and continuous) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | NONE |
| Domain Of | [DiscretePHVariable](DiscretePHVariable.md), [MeasuredCO2Fields](MeasuredCO2Fields.md) |










## Identifier and Mapping Information






## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:temperature_correction_method |
| native | oae:temperature_correction_method |




## LinkML Source

<details>
```yaml
name: temperature_correction_method
domain_of:
- DiscretePHVariable
- MeasuredCO2Fields

```
</details></div>