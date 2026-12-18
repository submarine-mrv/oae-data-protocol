---
search:
  boost: 5.0
---

# Slot: Headspace gas flow rate (L/min) (headspace_gas_flow_rate) 


_Flow rate (in L/min) of the gas from the equilibrator to the CO2 analyzer._



<div data-search-exclude markdown="1">



URI: [oae:headspace_gas_flow_rate](https://schema.oaedata.org/headspace_gas_flow_rate)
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
| self | oae:headspace_gas_flow_rate |
| native | oae:headspace_gas_flow_rate |




## LinkML Source

<details>
```yaml
name: headspace_gas_flow_rate
description: Flow rate (in L/min) of the gas from the equilibrator to the CO2 analyzer.
title: Headspace gas flow rate (L/min)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: CO2Equilibrator
domain_of:
- CO2Equilibrator
range: float

```
</details></div>