

# Slot: Life Stage (life_stage)


_Life stage of the organism at time of measurement._





URI: [oae:life_stage](https://schema.oaedata.org/life_stage)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) | Fields applied to all measured physiological variable types (discrete and continuous). Captures biological subject identification and experimental design information for organism response field studies. |  no  |
| [DiscretePhysiologicalVariable](DiscretePhysiologicalVariable.md) | Physiological response variable from discrete field samples (e.g., organism growth rates, calcification rates, gene expression from bottle or tissue samples collected in the field). |  no  |
| [ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |  no  |







## Properties

* Range: [LifeStage](LifeStage.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:life_stage |
| native | oae:life_stage |




## LinkML Source

<details>
```yaml
name: life_stage
description: Life stage of the organism at time of measurement.
title: Life Stage
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: life_stage
owner: MeasuredPhysiologicalFields
domain_of:
- MeasuredPhysiologicalFields
range: LifeStage

```
</details>