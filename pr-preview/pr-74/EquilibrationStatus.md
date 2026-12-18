---
search:
  boost: 2.0
---


# Enum: EquilibrationStatus 




_Equilibration status of the alkalinity feedstock_



<div data-search-exclude markdown="1">

URI: [oae:EquilibrationStatus](https://schema.oaedata.org/EquilibrationStatus)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| pre_equilibrated | None | Pre-equilibrated with atmosphere before dosing | Title: Pre-equilibrated<br>|
| unequilibrated | None | Not pre-equilibrated before dosing ||




## Slots

| Name | Description |
| ---  | --- |
| [equilibration](equilibration.md) | Whether the feedstock was pre-equilibrated or unequilibrated |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: EquilibrationStatus
description: Equilibration status of the alkalinity feedstock
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  pre_equilibrated:
    text: pre_equilibrated
    description: Pre-equilibrated with atmosphere before dosing
    title: Pre-equilibrated
  unequilibrated:
    text: unequilibrated
    description: Not pre-equilibrated before dosing

```
</details>

</div>