---
search:
  boost: 5.0
---

# Slot: Version (version) 


_Release version of the model component._



<div data-search-exclude markdown="1">



URI: [oae:version](https://schema.oaedata.org/version)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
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
| self | oae:version |
| native | oae:version |




## LinkML Source

<details>
```yaml
name: version
description: Release version of the model component.
title: Version
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ModelComponent
domain_of:
- ModelComponent
range: string

```
</details></div>