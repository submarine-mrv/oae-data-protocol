

# Slot: Vertical Resolution Range (vertical_resolution_range)


_Description of vertical resolution (e.g., 'Max. 4 m near surface, stretching to 500 m at depth')._





URI: [oae:vertical_resolution_range](https://schema.oaedata.org/vertical_resolution_range)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |







## Properties

* Range: [String](String.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:vertical_resolution_range |
| native | oae:vertical_resolution_range |




## LinkML Source

<details>
```yaml
name: vertical_resolution_range
description: Description of vertical resolution (e.g., 'Max. 4 m near surface, stretching
  to 500 m at depth').
title: Vertical Resolution Range
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: vertical_resolution_range
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details>