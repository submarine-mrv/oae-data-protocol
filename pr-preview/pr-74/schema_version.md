---
search:
  boost: 5.0
---

# Slot: schema_version 


_Version of the OAE Data Schema the file follows, such as 0.7.0, numbered separately from protocol_version. A file built from an unreleased commit reads 0.7.0+dev.3c014f73: the last release, then the commit._



<div data-search-exclude markdown="1">



URI: [oae:schema_version](https://schema.oaedata.org/schema_version)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Container](Container.md) |  |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Container](Container.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Container](Container.md) |


### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^\d+\.\d+\.\d+(\+dev\.[0-9a-f]{7,40})?$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:schema_version |
| native | oae:schema_version |




## LinkML Source

<details>
```yaml
name: schema_version
description: 'Version of the OAE Data Schema the file follows, such as 0.7.0, numbered
  separately from protocol_version. A file built from an unreleased commit reads 0.7.0+dev.3c014f73:
  the last release, then the commit.'
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Container
domain_of:
- Container
range: string
required: true
pattern: ^\d+\.\d+\.\d+(\+dev\.[0-9a-f]{7,40})?$

```
</details></div>