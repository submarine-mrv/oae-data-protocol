---
search:
  boost: 5.0
---

# Slot: Researcher ID Type (identifier_type) 


_Type of Researcher ID (e.g., ORCID, ResearcherID)._



<div data-search-exclude markdown="1">



URI: [oae:identifier_type](https://schema.oaedata.org/identifier_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Person](Person.md) | Information about a researcher or investigator involved in the experiment. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ResearcherIDType](ResearcherIDType.md) |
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
| self | oae:identifier_type |
| native | oae:identifier_type |




## LinkML Source

<details>
```yaml
name: identifier_type
description: Type of Researcher ID (e.g., ORCID, ResearcherID).
title: Researcher ID Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Person
domain_of:
- Person
range: ResearcherIDType

```
</details></div>