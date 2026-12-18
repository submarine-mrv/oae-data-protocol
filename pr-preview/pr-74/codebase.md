---
search:
  boost: 5.0
---

# Slot: Codebase (codebase) 


_Link to model code repository._



<div data-search-exclude markdown="1">



URI: [oae:codebase](https://schema.oaedata.org/codebase)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [uri](uri.md) |
| Domain Of | [ModelComponent](ModelComponent.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ModelComponent](ModelComponent.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:codebase |
| native | oae:codebase |




## LinkML Source

<details>
```yaml
name: codebase
description: Link to model code repository.
title: Codebase
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelComponent
domain_of:
- ModelComponent
range: uri

```
</details></div>