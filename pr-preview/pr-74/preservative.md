---
search:
  boost: 5.0
---

# Slot: Preservative used (preservative) 


_As described, e.g., Mercury Chloride._



<div data-search-exclude markdown="1">



URI: [oae:preservative](https://schema.oaedata.org/preservative)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SamplePreservation](SamplePreservation.md) | Sample preservation information for DIC and TA measurements. Reference: OAPMetadata XSD variables.xsd - sample_preservation |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [SamplePreservation](SamplePreservation.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [SamplePreservation](SamplePreservation.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:preservative |
| native | oae:preservative |




## LinkML Source

<details>
```yaml
name: preservative
description: As described, e.g., Mercury Chloride.
title: Preservative used
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: SamplePreservation
domain_of:
- SamplePreservation
range: string
required: true

```
</details></div>