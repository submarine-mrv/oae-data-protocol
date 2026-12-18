---
search:
  boost: 5.0
---

# Slot: pH of standards (ph_of_standards) 


_pH values of the calibration standards used._



<div data-search-exclude markdown="1">



URI: [oae:ph_of_standards](https://schema.oaedata.org/ph_of_standards)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PHCalibration](PHCalibration.md) | pH instrument calibration. Use this class directly for TRIS or other standards, and DyeCalibration when standard_used is dye. |  no  |
| [DyeCalibration](DyeCalibration.md) | pH instrument calibration with an indicator dye standard. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [PHCalibration](PHCalibration.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [PHCalibration](PHCalibration.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:ph_of_standards |
| native | oae:ph_of_standards |




## LinkML Source

<details>
```yaml
name: ph_of_standards
description: pH values of the calibration standards used.
title: pH of standards
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: PHCalibration
domain_of:
- PHCalibration
range: string

```
</details></div>