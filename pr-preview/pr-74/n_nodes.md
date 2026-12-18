---
search:
  boost: 5.0
---

# Slot: N nodes (n_nodes) 


_Number of nodes in the grid (for unstructured grids)._



<div data-search-exclude markdown="1">



URI: [oae:n_nodes](https://schema.oaedata.org/n_nodes)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Integer](Integer.md) |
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
owner: ModelGrid
domain_of:
- ModelGrid
range: integer

```
</details></div>