---
search:
  boost: 5.0
---

# Slot: References (references) 


_Links or DOIs to any reference(s) relevant to the model components/development, specific model configuration, model validation etc._



<div data-search-exclude markdown="1">



URI: [oae:references](https://schema.oaedata.org/references)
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
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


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
| self | oae:references |
| native | oae:references |




## LinkML Source

<details>
```yaml
name: references
description: Links or DOIs to any reference(s) relevant to the model components/development,
  specific model configuration, model validation etc.
title: References
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelComponent
domain_of:
- ModelComponent
range: uri
multivalued: true

```
</details></div>