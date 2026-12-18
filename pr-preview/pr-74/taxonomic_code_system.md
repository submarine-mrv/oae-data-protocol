---
search:
  boost: 5.0
---

# Slot: Taxonomic Code System (taxonomic_code_system) 


_Which taxonomic code system the identification code refers to._



<div data-search-exclude markdown="1">



URI: [oae:taxonomic_code_system](https://schema.oaedata.org/taxonomic_code_system)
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
| Range | [TaxonomicCodeSystem](TaxonomicCodeSystem.md) |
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
| self | oae:taxonomic_code_system |
| native | oae:taxonomic_code_system |




## LinkML Source

<details>
```yaml
name: taxonomic_code_system
description: Which taxonomic code system the identification code refers to.
title: Taxonomic Code System
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: TaxonomicCodeSystem

```
</details></div>