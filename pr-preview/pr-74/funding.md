---
search:
  boost: 5.0
---

# Slot: Funding Info (funding) 


_Include the name of the funder, funder country, project title, project ID, and the project start and end dates. If there is no funding source (e.g., in the case of commercial projects), leave this field empty._



<div data-search-exclude markdown="1">



URI: [schema:funding](http://schema.org/funding)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [MonetaryGrant](MonetaryGrant.md) |
| Domain Of | [Project](Project.md) |
| Slot URI | [schema:funding](http://schema.org/funding) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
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
| self | schema:funding |
| native | oae:funding |




## LinkML Source

<details>
```yaml
name: funding
description: Include the name of the funder, funder country, project title, project
  ID, and the project start and end dates. If there is no funding source (e.g., in
  the case of commercial projects), leave this field empty.
title: Funding Info
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:funding
owner: Project
domain_of:
- Project
range: MonetaryGrant
multivalued: true

```
</details></div>