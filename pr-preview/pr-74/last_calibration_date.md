---
search:
  boost: 5.0
---

# Slot: Last calibration date (UTC) (last_calibration_date) 


_Date and time of most recent calibration in UTC._



<div data-search-exclude markdown="1">



URI: [oae:last_calibration_date](https://schema.oaedata.org/last_calibration_date)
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
| Range | [Datetime](Datetime.md) |
| Domain Of | [Calibration](Calibration.md) |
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
| self | oae:last_calibration_date |
| native | oae:last_calibration_date |




## LinkML Source

<details>
```yaml
name: last_calibration_date
description: Date and time of most recent calibration in UTC.
title: Last calibration date (UTC)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Calibration
domain_of:
- Calibration
range: datetime

```
</details></div>