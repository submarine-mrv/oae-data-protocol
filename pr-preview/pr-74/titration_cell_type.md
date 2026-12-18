---
search:
  boost: 5.0
---

# Slot: Cell type (titration_cell_type) 


_Whether the titration cell is open or closed._



<div data-search-exclude markdown="1">



URI: [oae:titration_cell_type](https://schema.oaedata.org/titration_cell_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteTAVariable](DiscreteTAVariable.md) | Total Alkalinity (TA) measured variable from discrete bottle samples |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [TitrationCellType](TitrationCellType.md) |
| Domain Of | [DiscreteTAVariable](DiscreteTAVariable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DiscreteTAVariable](DiscreteTAVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:titration_cell_type |
| native | oae:titration_cell_type |




## LinkML Source

<details>
```yaml
name: titration_cell_type
description: Whether the titration cell is open or closed.
title: Cell type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DiscreteTAVariable
domain_of:
- DiscreteTAVariable
range: TitrationCellType

```
</details></div>