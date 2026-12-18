---
search:
  boost: 5.0
---

# Slot: Variables (variables) 


_The variables in this dataset, each with its own metadata._



<div data-search-exclude markdown="1">



URI: [schema:variableMeasured](http://schema.org/variableMeasured)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  yes  |
| [ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Variable](Variable.md) |
| Domain Of | [FieldDataset](FieldDataset.md), [ModelOutputDataset](ModelOutputDataset.md) |
| Slot URI | [schema:variableMeasured](http://schema.org/variableMeasured) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | schema:variableMeasured |
| native | oae:variables |




## LinkML Source

<details>
```yaml
name: variables
description: The variables in this dataset, each with its own metadata.
title: Variables
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
slot_uri: schema:variableMeasured
domain_of:
- FieldDataset
- ModelOutputDataset
range: Variable
multivalued: true

```
</details></div>