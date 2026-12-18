---
search:
  boost: 5.0
---

# Slot: Atmospheric Forcing (atmospheric_forcing) 


_Atmospheric forcing data source(s)._



<div data-search-exclude markdown="1">



URI: [oae:atmospheric_forcing](https://schema.oaedata.org/atmospheric_forcing)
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
| self | oae:atmospheric_forcing |
| native | oae:atmospheric_forcing |




## LinkML Source

<details>
```yaml
name: atmospheric_forcing
description: Atmospheric forcing data source(s).
title: Atmospheric Forcing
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