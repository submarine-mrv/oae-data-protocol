---
search:
  boost: 5.0
---

# Slot: Co-located Operations (colocated_operations) 


_A description is required if any nearby operations exist that may influence the waters over the time period covered by this data. This might be a nearby mCDR project, a facility that discharges water with different characteristics than the inflow (e.g., a desalination plant), frequent boating operations, etc._



<div data-search-exclude markdown="1">



URI: [oae:colocated_operations](https://schema.oaedata.org/colocated_operations)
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
| self | oae:colocated_operations |
| native | oae:colocated_operations |




## LinkML Source

<details>
```yaml
name: colocated_operations
description: A description is required if any nearby operations exist that may influence
  the waters over the time period covered by this data. This might be a nearby mCDR
  project, a facility that discharges water with different characteristics than the
  inflow (e.g., a desalination plant), frequent boating operations, etc.
title: Co-located Operations
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Project
domain_of:
- Project
range: string

```
</details></div>