---
search:
  boost: 5.0
---

# Slot: Per-volume vs per-mass based units (concentration_basis) 


_Whether measurements are expressed per unit volume or per unit mass (for DIC, TA, etc.)_



<div data-search-exclude markdown="1">



URI: [oae:concentration_basis](https://schema.oaedata.org/concentration_basis)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [MeasuredTAFields](MeasuredTAFields.md) | Fields applied to all measured TA variable types (discrete and continuous) |  no  |
| [MeasuredDICFields](MeasuredDICFields.md) | Fields applied to all measured DIC variable types (discrete and continuous) |  no  |
| [ContinuousTAVariable](ContinuousTAVariable.md) | Total Alkalinity (TA) measured variable from continuous autonomous sensor |  no  |
| [DiscreteTAVariable](DiscreteTAVariable.md) | Total Alkalinity (TA) measured variable from discrete bottle samples |  no  |
| [ContinuousDICVariable](ContinuousDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from continuous autonomous sensor. |  no  |
| [DiscreteDICVariable](DiscreteDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from discrete bottle samples. Uses CRM-calibrated instrument and includes sample preservation information. Reference: OAPMetadata XSD variables.xsd - DIC_measured |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ConcentrationBasis](ConcentrationBasis.md) |
| Domain Of | [MeasuredTAFields](MeasuredTAFields.md), [MeasuredDICFields](MeasuredDICFields.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:concentration_basis |
| native | oae:concentration_basis |




## LinkML Source

<details>
```yaml
name: concentration_basis
description: Whether measurements are expressed per unit volume or per unit mass (for
  DIC, TA, etc.)
title: Per-volume vs per-mass based units
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- MeasuredTAFields
- MeasuredDICFields
range: ConcentrationBasis
required: true

```
</details></div>