

# Slot: Grid Name (grid_name)


_Name of the grid (e.g., 'inner grid', 'L1', 'global')._





URI: [oae:grid_name](https://schema.oaedata.org/grid_name)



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
| self | oae:grid_name |
| native | oae:grid_name |




## LinkML Source

<details>
```yaml
name: grid_name
description: Name of the grid (e.g., 'inner grid', 'L1', 'global').
title: Grid Name
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: grid_name
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details>