---
search:
  boost: 5.0
---

# Slot: Equilibrator pressure sensor (equilibrator_pressure_sensor) 


_Pressure sensor for the equilibrator._



<div data-search-exclude markdown="1">



URI: [oae:equilibrator_pressure_sensor](https://schema.oaedata.org/equilibrator_pressure_sensor)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [PressureSensor](PressureSensor.md) |
| Domain Of | [ContinuousCO2Variable](ContinuousCO2Variable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ContinuousCO2Variable](ContinuousCO2Variable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:equilibrator_pressure_sensor |
| native | oae:equilibrator_pressure_sensor |




## LinkML Source

<details>
```yaml
name: equilibrator_pressure_sensor
description: Pressure sensor for the equilibrator.
title: Equilibrator pressure sensor
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ContinuousCO2Variable
domain_of:
- ContinuousCO2Variable
range: PressureSensor

```
</details></div>