---
search:
  boost: 5.0
---

# Slot: HPLC Lab Technician (hplc_lab_technician) 


_Name and contact information for HPLC technician._



<div data-search-exclude markdown="1">



URI: [oae:hplc_lab_technician](https://schema.oaedata.org/hplc_lab_technician)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [HPLCVariable](HPLCVariable.md) | HPLC (High-Performance Liquid Chromatography) measured variable for pigment analysis. Always measured, not calculated. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [HPLCVariable](HPLCVariable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [HPLCVariable](HPLCVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:hplc_lab_technician |
| native | oae:hplc_lab_technician |




## LinkML Source

<details>
```yaml
name: hplc_lab_technician
description: Name and contact information for HPLC technician.
title: HPLC Lab Technician
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HPLCVariable
domain_of:
- HPLCVariable
range: string

```
</details></div>