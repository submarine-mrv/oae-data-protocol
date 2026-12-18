---
search:
  boost: 5.0
---

# Slot: Model Configuration (model_configuration) 


_Links to model configuration files or documentation._



<div data-search-exclude markdown="1">



URI: [oae:model_configuration](https://schema.oaedata.org/model_configuration)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Model](Model.md) | A computational model experiment related to OAE. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [uri](uri.md) |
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
| self | oae:model_configuration |
| native | oae:model_configuration |




## LinkML Source

<details>
```yaml
name: model_configuration
description: Links to model configuration files or documentation.
title: Model Configuration
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Model
domain_of:
- Model
range: uri
multivalued: true

```
</details></div>