

# Slot: Equilibrator temperature sensor (equilibrator_temperature_sensor)


_Temperature sensor for the equilibrator._





URI: [oae:equilibrator_temperature_sensor](https://schema.oaedata.org/equilibrator_temperature_sensor)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |







## Properties

* Range: [TemperatureSensor](TemperatureSensor.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:equilibrator_temperature_sensor |
| native | oae:equilibrator_temperature_sensor |




## LinkML Source

<details>
```yaml
name: equilibrator_temperature_sensor
description: Temperature sensor for the equilibrator.
title: Equilibrator temperature sensor
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: equilibrator_temperature_sensor
owner: ContinuousCO2Variable
domain_of:
- ContinuousCO2Variable
range: TemperatureSensor

```
</details>