

# Slot: Grid Geometry (grid_geometry)


_Descriptive structure of the grid (e.g., latitude-longitude, unstructured triangular, tripolar)._





URI: [oae:grid_geometry](https://schema.oaedata.org/grid_geometry)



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
| self | oae:grid_geometry |
| native | oae:grid_geometry |




## LinkML Source

<details>
```yaml
name: grid_geometry
description: Descriptive structure of the grid (e.g., latitude-longitude, unstructured
  triangular, tripolar).
title: Grid Geometry
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: grid_geometry
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details>