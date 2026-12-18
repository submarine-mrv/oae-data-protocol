---
search:
  boost: 5.0
---

# Slot: Model Component Type (model_component_type) 


_The type of model component (physics, BGC/ecosystem, or other)._



<div data-search-exclude markdown="1">



URI: [oae:model_component_type](https://schema.oaedata.org/model_component_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ModelComponentType](ModelComponentType.md) |
| Domain Of | [ModelComponent](ModelComponent.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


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
| self | oae:model_component_type |
| native | oae:model_component_type |




## LinkML Source

<details>
```yaml
name: model_component_type
description: The type of model component (physics, BGC/ecosystem, or other).
title: Model Component Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelComponent
domain_of:
- ModelComponent
range: ModelComponentType
required: true

```
</details></div>