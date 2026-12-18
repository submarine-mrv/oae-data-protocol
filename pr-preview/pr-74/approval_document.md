---
search:
  boost: 5.0
---

# Slot: Permit Document (approval_document) 


_Filename(s), links and/or DOIs to access files of permitting documents, separated by commas_



<div data-search-exclude markdown="1">



URI: [oae:approval_document](https://schema.oaedata.org/approval_document)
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
| self | oae:approval_document |
| native | oae:approval_document |




## LinkML Source

<details>
```yaml
name: approval_document
description: Filename(s), links and/or DOIs to access files of permitting documents,
  separated by commas
title: Permit Document
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string
required: true

```
</details></div>