---
search:
  boost: 5.0
---

# Slot: Standard used (custom) (standard_used_custom) 


_Name of the standard used, when it is not in the list._



<div data-search-exclude markdown="1">



URI: [oae:standard_used_custom](https://schema.oaedata.org/standard_used_custom)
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
| self | oae:standard_used_custom |
| native | oae:standard_used_custom |




## LinkML Source

<details>
```yaml
name: standard_used_custom
description: Name of the standard used, when it is not in the list.
title: Standard used (custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: PHCalibration
domain_of:
- PHCalibration
range: string

```
</details></div>