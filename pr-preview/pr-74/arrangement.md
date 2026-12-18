---
search:
  boost: 5.0
---

# Slot: Arrangement (arrangement) 


_The grid arrangement of orthogonal physical quantities (e.g., Arakawa A, Arakawa B, Arakawa C)._



<div data-search-exclude markdown="1">



URI: [oae:arrangement](https://schema.oaedata.org/arrangement)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ModelGrid](ModelGrid.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ModelGrid](ModelGrid.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:arrangement |
| native | oae:arrangement |




## LinkML Source

<details>
```yaml
name: arrangement
description: The grid arrangement of orthogonal physical quantities (e.g., Arakawa
  A, Arakawa B, Arakawa C).
title: Arrangement
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details></div>