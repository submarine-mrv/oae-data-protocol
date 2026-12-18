---
search:
  boost: 5.0
---

# Slot: Sample preservation (sample_preservation) 


_How the samples were preserved for analysis._



<div data-search-exclude markdown="1">



URI: [oae:sample_preservation](https://schema.oaedata.org/sample_preservation)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteTAVariable](DiscreteTAVariable.md) | Total Alkalinity (TA) measured variable from discrete bottle samples |  no  |
| [DiscreteDICVariable](DiscreteDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from discrete bottle samples. Uses CRM-calibrated instrument and includes sample preservation information. Reference: OAPMetadata XSD variables.xsd - DIC_measured |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [SamplePreservation](SamplePreservation.md) |
| Domain Of | [DiscreteTAVariable](DiscreteTAVariable.md), [DiscreteDICVariable](DiscreteDICVariable.md) |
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
| self | oae:sample_preservation |
| native | oae:sample_preservation |




## LinkML Source

<details>
```yaml
name: sample_preservation
description: How the samples were preserved for analysis.
title: Sample preservation
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- DiscreteTAVariable
- DiscreteDICVariable
range: SamplePreservation
required: true

```
</details></div>