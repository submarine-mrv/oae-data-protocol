

# Slot: Input Details (input_details)


_Details about input data sources used to drive the model on this grid._





URI: [oae:input_details](https://schema.oaedata.org/input_details)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |  no  |







## Properties

* Range: [ModelInputDetails](ModelInputDetails.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:input_details |
| native | oae:input_details |




## LinkML Source

<details>
```yaml
name: input_details
description: Details about input data sources used to drive the model on this grid.
title: Input Details
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: input_details
owner: ModelGrid
domain_of:
- ModelGrid
range: ModelInputDetails
inlined: true

```
</details>