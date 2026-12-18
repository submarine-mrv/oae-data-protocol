---
search:
  boost: 5.0
---

# Slot: River/Sediment Flux Details (river_sediment_flux_details) 


_River and/or sediment flux data source(s)._



<div data-search-exclude markdown="1">



URI: [oae:river_sediment_flux_details](https://schema.oaedata.org/river_sediment_flux_details)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelInputDetails](ModelInputDetails.md) | Details about input data sources used to drive the model. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedLink](NamedLink.md) |
| Domain Of | [ModelInputDetails](ModelInputDetails.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ModelInputDetails](ModelInputDetails.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:river_sediment_flux_details |
| native | oae:river_sediment_flux_details |




## LinkML Source

<details>
```yaml
name: river_sediment_flux_details
description: River and/or sediment flux data source(s).
title: River/Sediment Flux Details
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelInputDetails
domain_of:
- ModelInputDetails
range: NamedLink
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>