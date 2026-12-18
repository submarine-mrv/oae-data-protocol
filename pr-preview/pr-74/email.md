---
search:
  boost: 5.0
---

# Slot: Email (email) 


_Contact email address._



<div data-search-exclude markdown="1">



URI: [oae:email](https://schema.oaedata.org/email)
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
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Person](Person.md) |


### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:email |
| native | oae:email |




## LinkML Source

<details>
```yaml
name: email
description: Contact email address.
title: Email
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Person
domain_of:
- Person
range: string
required: true
pattern: ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$

```
</details></div>