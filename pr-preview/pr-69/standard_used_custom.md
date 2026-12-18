

# Slot: Standard used (custom) (standard_used_custom)


_Name of the standard used, when it is not in the list._





URI: [oae:standard_used_custom](https://schema.oaedata.org/standard_used_custom)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DyeCalibration](DyeCalibration.md) | pH instrument calibration with an indicator dye standard. |  no  |
| [PHCalibration](PHCalibration.md) | pH instrument calibration. Use this class directly for TRIS or other standards, and DyeCalibration when standard_used is dye. |  no  |







## Properties

* Range: [String](String.md)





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
alias: standard_used_custom
owner: PHCalibration
domain_of:
- PHCalibration
range: string

```
</details>