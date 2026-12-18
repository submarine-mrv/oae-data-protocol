---
search:
  boost: 5.0
---

# Slot: HPLC Lab (hplc_lab) 


_The name of the lab where the HPLC analysis was run (e.g., 'NASA_GSFC'_



<div data-search-exclude markdown="1">



URI: [oae:hplc_lab](https://schema.oaedata.org/hplc_lab)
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
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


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
| self | oae:hplc_lab |
| native | oae:hplc_lab |




## LinkML Source

<details>
```yaml
name: hplc_lab
description: The name of the lab where the HPLC analysis was run (e.g., 'NASA_GSFC'
title: HPLC Lab
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HPLCVariable
domain_of:
- HPLCVariable
range: string
required: true

```
</details></div>