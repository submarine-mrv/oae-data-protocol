---
search:
  boost: 5.0
---

# Slot: Role (role) 


_Role of the investigator in the experiment (e.g., chief scientist, data submitter)._



<div data-search-exclude markdown="1">



URI: [oae:role](https://schema.oaedata.org/role)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Person](Person.md) | Information about a researcher or investigator involved in the experiment. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Person](Person.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Person](Person.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:role |
| native | oae:role |




## LinkML Source

<details>
```yaml
name: role
description: Role of the investigator in the experiment (e.g., chief scientist, data
  submitter).
title: Role
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Person
domain_of:
- Person
range: string

```
</details></div>