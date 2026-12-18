---
search:
  boost: 5.0
---

# Slot: Magnitude of blank correction (blank_correction) 


_Whether the reported variables were corrected for blank, and if so, how they were corrected._



<div data-search-exclude markdown="1">



URI: [oae:blank_correction](https://schema.oaedata.org/blank_correction)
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
| Range | [String](String.md) |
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
| self | oae:blank_correction |
| native | oae:blank_correction |




## LinkML Source

<details>
```yaml
name: blank_correction
description: Whether the reported variables were corrected for blank, and if so, how
  they were corrected.
title: Magnitude of blank correction
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- DiscreteTAVariable
- DiscreteDICVariable
range: string
required: true

```
</details></div>