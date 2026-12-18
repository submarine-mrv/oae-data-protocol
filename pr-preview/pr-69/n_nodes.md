

# Slot: N nodes (n_nodes)


_Number of nodes in the grid (for unstructured grids)._





URI: [oae:n_nodes](https://schema.oaedata.org/n_nodes)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |







## Properties

* Range: [Integer](Integer.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:n_nodes |
| native | oae:n_nodes |




## LinkML Source

<details>
```yaml
name: n_nodes
description: Number of nodes in the grid (for unstructured grids).
title: N nodes
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: n_nodes
owner: ModelGrid
domain_of:
- ModelGrid
range: integer

```
</details>