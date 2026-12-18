---
search:
  boost: 5.0
---

# Slot: is_derived_value 


_Indicates that the field in question is a derived value as opposed to one measured directly._



<div data-search-exclude markdown="1">



URI: [oae:is_derived_value](https://schema.oaedata.org/is_derived_value)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DosingConcentration](DosingConcentration.md) | Details of tracer concentration information |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Boolean](Boolean.md) |
| Domain Of | [DosingConcentration](DosingConcentration.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:is_derived_value |
| native | oae:is_derived_value |




## LinkML Source

<details>
```yaml
name: is_derived_value
description: Indicates that the field in question is a derived value as opposed to
  one measured directly.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- DosingConcentration
range: boolean
required: true

```
</details></div>