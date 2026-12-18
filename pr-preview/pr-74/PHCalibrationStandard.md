---
search:
  boost: 2.0
---


# Enum: PHCalibrationStandard 




_Standard used to calibrate a pH measurement._



<div data-search-exclude markdown="1">

URI: [oae:PHCalibrationStandard](https://schema.oaedata.org/PHCalibrationStandard)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| dye | None | Indicator dye, e.g., m-cresol purple. | Title: Dye<br>|
| tris | None | TRIS buffer in synthetic seawater. | Title: TRIS<br>|
| other | None | A standard not listed here. Name it in the custom field. | Title: Other<br>|




## Slots

| Name | Description |
| ---  | --- |
| [standard_used](standard_used.md) | Type of standard used to calibrate the pH measurement. |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: PHCalibrationStandard
description: Standard used to calibrate a pH measurement.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  dye:
    text: dye
    description: Indicator dye, e.g., m-cresol purple.
    title: Dye
  tris:
    text: tris
    description: TRIS buffer in synthetic seawater.
    title: TRIS
  other:
    text: other
    description: A standard not listed here. Name it in the custom field.
    title: Other

```
</details>

</div>