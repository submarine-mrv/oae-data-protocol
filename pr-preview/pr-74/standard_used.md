---
search:
  boost: 5.0
---

# Slot: Standard used (standard_used) 


_Type of standard used to calibrate the pH measurement._



<div data-search-exclude markdown="1">



URI: [oae:standard_used](https://schema.oaedata.org/standard_used)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PHCalibration](PHCalibration.md) | pH instrument calibration. Use this class directly for TRIS or other standards, and DyeCalibration when standard_used is dye. |  no  |
| [DyeCalibration](DyeCalibration.md) | pH instrument calibration with an indicator dye standard. |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [PHCalibrationStandard](PHCalibrationStandard.md) |
| Domain Of | [PHCalibration](PHCalibration.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:standard_used |
| native | oae:standard_used |




## LinkML Source

<details>
```yaml
name: standard_used
description: Type of standard used to calibrate the pH measurement.
title: Standard used
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- PHCalibration
range: PHCalibrationStandard
required: true

```
</details></div>