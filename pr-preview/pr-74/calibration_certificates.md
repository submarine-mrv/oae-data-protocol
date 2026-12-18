---
search:
  boost: 5.0
---

# Slot: Calibration certificate information (calibration_certificates) 


_Information about calibration certificates. Ideally, the certificate should be made available in a PDF file with filename listed here._



<div data-search-exclude markdown="1">



URI: [oae:calibration_certificates](https://schema.oaedata.org/calibration_certificates)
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
| self | oae:calibration_certificates |
| native | oae:calibration_certificates |




## LinkML Source

<details>
```yaml
name: calibration_certificates
description: Information about calibration certificates. Ideally, the certificate
  should be made available in a PDF file with filename listed here.
title: Calibration certificate information
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Calibration
domain_of:
- Calibration
range: string

```
</details></div>