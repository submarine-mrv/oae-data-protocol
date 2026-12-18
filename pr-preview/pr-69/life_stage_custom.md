

# Slot: Life Stage (custom) (life_stage_custom)


_Custom life stage description when "other" is selected._





URI: [oae:life_stage_custom](https://schema.oaedata.org/life_stage_custom)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) | Fields applied to all measured physiological variable types (discrete and continuous). Captures biological subject identification and experimental design information for organism response field studies. |  no  |
| [DiscretePhysiologicalVariable](DiscretePhysiologicalVariable.md) | Physiological response variable from discrete field samples (e.g., organism growth rates, calcification rates, gene expression from bottle or tissue samples collected in the field). |  no  |
| [ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:life_stage_custom |
| native | oae:life_stage_custom |




## LinkML Source

<details>
```yaml
name: life_stage_custom
description: Custom life stage description when "other" is selected.
title: Life Stage (custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: life_stage_custom
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: string

```
</details>