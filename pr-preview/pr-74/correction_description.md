---
search:
  boost: 5.0
---

# Slot: Preservative correction description (correction_description) 


_Description of how the preservative effect was corrected for._



<div data-search-exclude markdown="1">



URI: [oae:correction_description](https://schema.oaedata.org/correction_description)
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
| self | oae:correction_description |
| native | oae:correction_description |




## LinkML Source

<details>
```yaml
name: correction_description
description: Description of how the preservative effect was corrected for.
title: Preservative correction description
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: SamplePreservation
domain_of:
- SamplePreservation
range: string

```
</details></div>