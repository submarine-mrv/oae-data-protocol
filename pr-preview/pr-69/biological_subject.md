

# Slot: Biological Subject (biological_subject)


_Taxonomy (species, genus, or community) being studied (e.g., Crassostrea gigas, coral reef community)._





URI: [oae:biological_subject](https://schema.oaedata.org/biological_subject)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) | Fields applied to all measured physiological variable types (discrete and continuous). Captures biological subject identification and experimental design information for organism response field studies. |  no  |
| [DiscretePhysiologicalVariable](DiscretePhysiologicalVariable.md) | Physiological response variable from discrete field samples (e.g., organism growth rates, calcification rates, gene expression from bottle or tissue samples collected in the field). |  no  |
| [ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |  no  |







## Properties

* Range: [String](String.md)

* Required: True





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
alias: biological_subject
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: string
required: true

```
</details>