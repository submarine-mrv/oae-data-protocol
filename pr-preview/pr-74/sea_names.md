---
search:
  boost: 5.0
---

# Slot: Sea Names (sea_names) 


_Names of the seas where the data collection takes place, See Controlled Vocabularies section for definitions._



<div data-search-exclude markdown="1">



URI: [oae:sea_names](https://schema.oaedata.org/sea_names)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [SeaNames](SeaNames.md) |
| Domain Of | [Project](Project.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Recommended | Yes |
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
| self | oae:sea_names |
| native | oae:sea_names |




## LinkML Source

<details>
```yaml
name: sea_names
description: Names of the seas where the data collection takes place, See Controlled
  Vocabularies section for definitions.
title: Sea Names
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Project
domain_of:
- Project
range: SeaNames
recommended: true
multivalued: true

```
</details></div>