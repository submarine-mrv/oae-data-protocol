---
search:
  boost: 5.0
---

# Slot: Permit Time Period (time_period) 


_The time period during which the permit will be applicable, or expected duration of the permit._



<div data-search-exclude markdown="1">



URI: [oae:time_period](https://schema.oaedata.org/time_period)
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
| self | oae:time_period |
| native | oae:time_period |




## LinkML Source

<details>
```yaml
name: time_period
description: The time period during which the permit will be applicable, or expected
  duration of the permit.
title: Permit Time Period
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Permit
domain_of:
- Permit
range: string

```
</details></div>