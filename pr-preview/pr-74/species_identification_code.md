---
search:
  boost: 5.0
---

# Slot: Species Identification Code (species_identification_code) 


_Species reference code from a taxonomic database (e.g., WoRMS AphiaID 140656, ITIS TSN 79861)._



<div data-search-exclude markdown="1">



URI: [oae:species_identification_code](https://schema.oaedata.org/species_identification_code)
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
| self | oae:species_identification_code |
| native | oae:species_identification_code |




## LinkML Source

<details>
```yaml
name: species_identification_code
description: Species reference code from a taxonomic database (e.g., WoRMS AphiaID
  140656, ITIS TSN 79861).
title: Species Identification Code
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: string

```
</details></div>