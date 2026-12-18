---
search:
  boost: 5.0
---

# Slot: Water flow rate (L/min) (water_flow_rate) 


_Flow rate (in L/min) of the flow through seawater._



<div data-search-exclude markdown="1">



URI: [oae:water_flow_rate](https://schema.oaedata.org/water_flow_rate)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CO2Equilibrator](CO2Equilibrator.md) | Equilibrator used for continuous CO2 measurement. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [CO2Equilibrator](CO2Equilibrator.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [CO2Equilibrator](CO2Equilibrator.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:water_flow_rate |
| native | oae:water_flow_rate |




## LinkML Source

<details>
```yaml
name: water_flow_rate
description: Flow rate (in L/min) of the flow through seawater.
title: Water flow rate (L/min)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: CO2Equilibrator
domain_of:
- CO2Equilibrator
range: float

```
</details></div>