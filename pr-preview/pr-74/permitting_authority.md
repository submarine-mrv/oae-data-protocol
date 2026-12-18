---
search:
  boost: 5.0
---

# Slot: Permitting Authority (permitting_authority) 


_The group that issued the permit._



<div data-search-exclude markdown="1">



URI: [oae:permitting_authority](https://schema.oaedata.org/permitting_authority)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Permit](Permit.md) | A permit associated with the project. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Permit](Permit.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Permit](Permit.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:permitting_authority |
| native | oae:permitting_authority |




## LinkML Source

<details>
```yaml
name: permitting_authority
description: The group that issued the permit.
title: Permitting Authority
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string
required: true

```
</details></div>