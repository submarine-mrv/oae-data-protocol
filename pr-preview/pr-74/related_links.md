---
search:
  boost: 5.0
---

# Slot: Related Links (related_links) 


_Links to websites or documents related to the external research project._



<div data-search-exclude markdown="1">



URI: [oae:related_links](https://schema.oaedata.org/related_links)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExternalProject](ExternalProject.md) | A research project that is not directly managed by the OAE project, but whose location is proximal to the OAE project and whose data may be relevant to understanding the context or impacts of OAE activities. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [uri](uri.md) |
| Domain Of | [ExternalProject](ExternalProject.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [ExternalProject](ExternalProject.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:related_links |
| native | oae:related_links |




## LinkML Source

<details>
```yaml
name: related_links
description: Links to websites or documents related to the external research project.
title: Related Links
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: ExternalProject
domain_of:
- ExternalProject
range: uri
multivalued: true

```
</details></div>