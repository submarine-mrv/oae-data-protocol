---
search:
  boost: 5.0
---

# Slot: Physical Site Description (physical_site_description) 


_Provide information to help characterize the field site and provide context when interpreting the data. For example, descriptions of tidal patterns, climatological conditions, notable geological characteristics, the geographical and marine setting (coastal, intertidal, island region, sheltered environment), and characteristic meteorological events. If possible based on the file type of this submission, please include useful maps or figures here._

_Links to relevant datasets, cruise reports, etc may be provided here._



<div data-search-exclude markdown="1">



URI: [oae:physical_site_description](https://schema.oaedata.org/physical_site_description)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Project](Project.md) |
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
| self | oae:physical_site_description |
| native | oae:physical_site_description |




## LinkML Source

<details>
```yaml
name: physical_site_description
description: 'Provide information to help characterize the field site and provide
  context when interpreting the data. For example, descriptions of tidal patterns,
  climatological conditions, notable geological characteristics, the geographical
  and marine setting (coastal, intertidal, island region, sheltered environment),
  and characteristic meteorological events. If possible based on the file type of
  this submission, please include useful maps or figures here.

  Links to relevant datasets, cruise reports, etc may be provided here.'
title: Physical Site Description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Project
domain_of:
- Project
range: string

```
</details></div>