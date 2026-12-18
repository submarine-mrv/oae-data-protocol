---
search:
  boost: 5.0
---

# Slot: Model Components (model_components) 


_Components of the model (e.g., physics, biogeochemistry)._



<div data-search-exclude markdown="1">



URI: [oae:model_components](https://schema.oaedata.org/model_components)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ModelComponent](ModelComponent.md) |
| Domain Of | [Model](Model.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Model](Model.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:model_components |
| native | oae:model_components |




## LinkML Source

<details>
```yaml
name: model_components
description: Components of the model (e.g., physics, biogeochemistry).
title: Model Components
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Model
domain_of:
- Model
range: ModelComponent
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>