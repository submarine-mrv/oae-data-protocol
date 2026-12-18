---
search:
  boost: 5.0
---

# Slot: Location (location) 


_Location of the sensor._



<div data-search-exclude markdown="1">



URI: [oae:location](https://schema.oaedata.org/location)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [GenericSensor](GenericSensor.md) | Generic sensor base class used in continuous CO2 measurements. Subclasses (e.g., TemperatureSensor, PressureSensor) specialize accuracy and precision units via slot_usage. |  no  |
| [TemperatureSensor](TemperatureSensor.md) | Temperature sensor used in continuous CO2 measurements. Accuracy and precision are reported in degrees Celsius. |  no  |
| [PressureSensor](PressureSensor.md) | Pressure sensor used in continuous CO2 measurements. Accuracy and precision are reported in hectopascals (hPa). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [GenericSensor](GenericSensor.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [GenericSensor](GenericSensor.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:location |
| native | oae:location |




## LinkML Source

<details>
```yaml
name: location
description: Location of the sensor.
title: Location
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: GenericSensor
domain_of:
- GenericSensor
range: string

```
</details></div>