---
search:
  boost: 5.0
---

# Slot: Software version for the calculation (calculation_software_version) 


_Version of the software used to calculate reported values from raw values._



<div data-search-exclude markdown="1">



URI: [oae:calculation_software_version](https://schema.oaedata.org/calculation_software_version)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousMeasuredVariable](ContinuousMeasuredVariable.md) | A variable measured in-situ by a continuous autonomous sensor (e.g., temperature, salinity, conductivity, pressure from a deployed sonde or underway system). Use this class for generic measured variables that do not fall under a specific category (pH, TA, DIC, CO2, sediment). For those, use the type-specific subclass instead (e.g., ContinuousPHVariable). Set variable_type to "other", genesis to "measured", and sampling to "continuous". |  no  |
| [ContinuousPHVariable](ContinuousPHVariable.md) | pH measured variable from continuous autonomous sensor |  no  |
| [ContinuousTAVariable](ContinuousTAVariable.md) | Total Alkalinity (TA) measured variable from continuous autonomous sensor |  no  |
| [ContinuousDICVariable](ContinuousDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from continuous autonomous sensor. |  no  |
| [ContinuousSedimentVariable](ContinuousSedimentVariable.md) | Measured sediment variable collected from continuous autonomous sensor |  no  |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |
| [ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ContinuousMeasuredVariable](ContinuousMeasuredVariable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ContinuousMeasuredVariable](ContinuousMeasuredVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:calculation_software_version |
| native | oae:calculation_software_version |




## LinkML Source

<details>
```yaml
name: calculation_software_version
description: Version of the software used to calculate reported values from raw values.
title: Software version for the calculation
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ContinuousMeasuredVariable
domain_of:
- ContinuousMeasuredVariable
range: string

```
</details></div>