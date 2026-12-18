---
search:
  boost: 5.0
---

# Slot: Calibration technique description (technique_description) 


_Details of the calibration technique used._



<div data-search-exclude markdown="1">



URI: [oae:technique_description](https://schema.oaedata.org/technique_description)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Calibration](Calibration.md) | Base calibration information for instruments. |  no  |
| [CRMCalibration](CRMCalibration.md) | Calibration using Certified Reference Materials, used for DIC and TA instruments. |  no  |
| [PHCalibration](PHCalibration.md) | pH instrument calibration. Use this class directly for TRIS or other standards, and DyeCalibration when standard_used is dye. |  no  |
| [DyeCalibration](DyeCalibration.md) | pH instrument calibration with an indicator dye standard. |  no  |
| [CO2Calibration](CO2Calibration.md) | Base CO2 gas detector calibration with standard gas information. |  no  |
| [DiscreteCO2Calibration](DiscreteCO2Calibration.md) | CO2 calibration for discrete measurements, with calibration temperature. |  no  |
| [ContinuousCO2Calibration](ContinuousCO2Calibration.md) | CO2 calibration for continuous measurements, with extended standard gas details. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Calibration](Calibration.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Calibration](Calibration.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:technique_description |
| native | oae:technique_description |




## LinkML Source

<details>
```yaml
name: technique_description
description: Details of the calibration technique used.
title: Calibration technique description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Calibration
domain_of:
- Calibration
range: string
required: true

```
</details></div>