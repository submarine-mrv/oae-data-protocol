---
search:
  boost: 5.0
---

# Slot: Project Lead(s) (project_leads) 


_Provide details for each project lead / principal investigator (PI) including: Name, institutional information (name, address), phone, email, ID type (e.g., ORCID, etc), researcher ID, and role._



<div data-search-exclude markdown="1">



URI: [oae:project_leads](https://schema.oaedata.org/project_leads)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Person](Person.md) |
| Domain Of | [Project](Project.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Project](Project.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:project_leads |
| native | oae:project_leads |




## LinkML Source

<details>
```yaml
name: project_leads
description: 'Provide details for each project lead / principal investigator (PI)
  including: Name, institutional information (name, address), phone, email, ID type
  (e.g., ORCID, etc), researcher ID, and role.'
title: Project Lead(s)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Project
domain_of:
- Project
range: Person
required: true
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>