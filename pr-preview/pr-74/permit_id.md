---
search:
  boost: 5.0
---

# Slot: Permit ID or Number (permit_id) 


_The unique identifier or number associated with this permit._



<div data-search-exclude markdown="1">



URI: [oae:permit_id](https://schema.oaedata.org/permit_id)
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
| self | oae:permit_id |
| native | oae:permit_id |




## LinkML Source

<details>
```yaml
name: permit_id
description: The unique identifier or number associated with this permit.
title: Permit ID or Number
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string
required: true

```
</details></div>