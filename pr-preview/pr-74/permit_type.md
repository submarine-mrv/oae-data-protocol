---
search:
  boost: 5.0
---

# Slot: Permit Type (permit_type) 


_The category of permit (E.g., experimental permit, commercial permit)_



<div data-search-exclude markdown="1">



URI: [oae:permit_type](https://schema.oaedata.org/permit_type)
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
| self | oae:permit_type |
| native | oae:permit_type |




## LinkML Source

<details>
```yaml
name: permit_type
description: The category of permit (E.g., experimental permit, commercial permit)
title: Permit Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string

```
</details></div>