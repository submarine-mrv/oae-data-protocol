

# Slot: Horizontal Resolution Range (horizontal_resolution_range)


_Description of horizontal resolution (e.g., '3.3 km', '1/12 degree')._





URI: [oae:horizontal_resolution_range](https://schema.oaedata.org/horizontal_resolution_range)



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
| self | oae:horizontal_resolution_range |
| native | oae:horizontal_resolution_range |




## LinkML Source

<details>
```yaml
name: horizontal_resolution_range
description: Description of horizontal resolution (e.g., '3.3 km', '1/12 degree').
title: Horizontal Resolution Range
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: horizontal_resolution_range
owner: ModelGrid
domain_of:
- ModelGrid
range: string

```
</details>