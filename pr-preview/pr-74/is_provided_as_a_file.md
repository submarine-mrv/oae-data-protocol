---
search:
  boost: 5.0
---

# Slot: is_provided_as_a_file 


_Indicates that the field in question is provided as a file. The value used here is intended to be a summary range or general area of coverage._



<div data-search-exclude markdown="1">



URI: [oae:is_provided_as_a_file](https://schema.oaedata.org/is_provided_as_a_file)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DosingConcentration](DosingConcentration.md) | Details of tracer concentration information |  yes  |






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
| self | oae:is_provided_as_a_file |
| native | oae:is_provided_as_a_file |




## LinkML Source

<details>
```yaml
name: is_provided_as_a_file
description: Indicates that the field in question is provided as a file. The value
  used here is intended to be a summary range or general area of coverage.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- DosingConcentration
range: boolean
required: true

```
</details></div>