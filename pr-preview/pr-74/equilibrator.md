---
search:
  boost: 5.0
---

# Slot: Equilibrator (equilibrator) 


_Equilibrator used for CO2 measurement._



<div data-search-exclude markdown="1">



URI: [oae:equilibrator](https://schema.oaedata.org/equilibrator)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [CO2Equilibrator](CO2Equilibrator.md) |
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
| self | oae:equilibrator |
| native | oae:equilibrator |




## LinkML Source

<details>
```yaml
name: equilibrator
description: Equilibrator used for CO2 measurement.
title: Equilibrator
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ContinuousCO2Variable
domain_of:
- ContinuousCO2Variable
range: CO2Equilibrator

```
</details></div>