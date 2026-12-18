---
search:
  boost: 5.0
---

# Slot: Measurement interval (measurement_interval) 


_How often marine air CO2 is measured, e.g., 5 readings in a group every 5 hours._



<div data-search-exclude markdown="1">



URI: [oae:measurement_interval](https://schema.oaedata.org/measurement_interval)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MarineAirMeasurement](MarineAirMeasurement.md) | Information about CO2 measurements in marine air. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [MarineAirMeasurement](MarineAirMeasurement.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [MarineAirMeasurement](MarineAirMeasurement.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:measurement_interval |
| native | oae:measurement_interval |




## LinkML Source

<details>
```yaml
name: measurement_interval
description: How often marine air CO2 is measured, e.g., 5 readings in a group every
  5 hours.
title: Measurement interval
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MarineAirMeasurement
domain_of:
- MarineAirMeasurement
range: string

```
</details></div>