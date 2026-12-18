---
search:
  boost: 5.0
---

# Slot: Biological Subject (biological_subject) 


_Taxonomy (species, genus, or community) being studied (e.g., Crassostrea gigas, coral reef community)._



<div data-search-exclude markdown="1">



URI: [oae:biological_subject](https://schema.oaedata.org/biological_subject)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscretePhysiologicalVariable](DiscretePhysiologicalVariable.md) | Physiological response variable from discrete field samples (e.g., organism growth rates, calcification rates, gene expression from bottle or tissue samples collected in the field). |  no  |
| [ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |  no  |
| [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) | Fields applied to all measured physiological variable types (discrete and continuous). Captures biological subject identification and experimental design information for organism response field studies. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:biological_subject |
| native | oae:biological_subject |




## LinkML Source

<details>
```yaml
name: biological_subject
description: Taxonomy (species, genus, or community) being studied (e.g., Crassostrea
  gigas, coral reef community).
title: Biological Subject
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: string
required: true

```
</details></div>