

# Slot: Standard type and production (standard_type_and_production)


_Details on the standard (e.g., type of dye used) and how or where it was produced._





URI: [oae:standard_type_and_production](https://schema.oaedata.org/standard_type_and_production)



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
| self | oae:standard_type_and_production |
| native | oae:standard_type_and_production |




## LinkML Source

<details>
```yaml
name: standard_type_and_production
description: Details on the standard (e.g., type of dye used) and how or where it
  was produced.
title: Standard type and production
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: standard_type_and_production
owner: PHCalibration
domain_of:
- PHCalibration
range: string

```
</details>