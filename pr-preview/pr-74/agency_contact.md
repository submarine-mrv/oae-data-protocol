---
search:
  boost: 5.0
---

# Slot: Agency Contact (agency_contact) 


_The point of contact at the permitting agency._



<div data-search-exclude markdown="1">



URI: [oae:agency_contact](https://schema.oaedata.org/agency_contact)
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
| self | oae:agency_contact |
| native | oae:agency_contact |




## LinkML Source

<details>
```yaml
name: agency_contact
description: The point of contact at the permitting agency.
title: Agency Contact
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string

```
</details></div>