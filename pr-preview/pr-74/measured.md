---
search:
  boost: 5.0
---

# Slot: CO2 in marine air measured (measured) 


_Whether CO2 in marine air was measured._



<div data-search-exclude markdown="1">



URI: [oae:measured](https://schema.oaedata.org/measured)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MarineAirMeasurement](MarineAirMeasurement.md) | Information about CO2 measurements in marine air. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Boolean](Boolean.md) |
| Domain Of | [MarineAirMeasurement](MarineAirMeasurement.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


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
| self | oae:measured |
| native | oae:measured |




## LinkML Source

<details>
```yaml
name: measured
description: Whether CO2 in marine air was measured.
title: CO2 in marine air measured
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MarineAirMeasurement
domain_of:
- MarineAirMeasurement
range: boolean
required: true

```
</details></div>