

# Slot: Grid Type (grid_type)


_Role of this grid in a nested or multi-grid configuration._





URI: [oae:grid_type](https://schema.oaedata.org/grid_type)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |







## Properties

* Range: [GridType](GridType.md)

* Required: True





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:grid_type |
| native | oae:grid_type |




## LinkML Source

<details>
```yaml
name: grid_type
description: Role of this grid in a nested or multi-grid configuration.
title: Grid Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: grid_type
owner: ModelGrid
domain_of:
- ModelGrid
range: GridType
required: true

```
</details>