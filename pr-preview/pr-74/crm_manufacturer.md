---
search:
  boost: 5.0
---

# Slot: CRM manufacturer (crm_manufacturer) 


_Manufacturer of the Certified Reference Material (e.g., Scripps, JAMSTEC)._



<div data-search-exclude markdown="1">



URI: [oae:crm_manufacturer](https://schema.oaedata.org/crm_manufacturer)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CRMCalibration](CRMCalibration.md) | Calibration using Certified Reference Materials, used for DIC and TA instruments. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [CRMCalibration](CRMCalibration.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [CRMCalibration](CRMCalibration.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:crm_manufacturer |
| native | oae:crm_manufacturer |




## LinkML Source

<details>
```yaml
name: crm_manufacturer
description: Manufacturer of the Certified Reference Material (e.g., Scripps, JAMSTEC).
title: CRM manufacturer
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: CRMCalibration
domain_of:
- CRMCalibration
range: string
required: true

```
</details></div>