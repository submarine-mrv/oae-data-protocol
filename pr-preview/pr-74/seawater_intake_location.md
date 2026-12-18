---
search:
  boost: 5.0
---

# Slot: Location of seawater intake (seawater_intake_location) 


_Whereabouts of the seawater intake._



<div data-search-exclude markdown="1">



URI: [oae:seawater_intake_location](https://schema.oaedata.org/seawater_intake_location)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ContinuousCO2Variable](ContinuousCO2Variable.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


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
| self | oae:seawater_intake_location |
| native | oae:seawater_intake_location |




## LinkML Source

<details>
```yaml
name: seawater_intake_location
description: Whereabouts of the seawater intake.
title: Location of seawater intake
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ContinuousCO2Variable
domain_of:
- ContinuousCO2Variable
range: string
required: true

```
</details></div>