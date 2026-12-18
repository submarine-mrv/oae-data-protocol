---
search:
  boost: 5.0
---

# Slot: Curve fitting method (curve_fitting_method) 


_Curve fitting method used to determine the alkalinity._



<div data-search-exclude markdown="1">



URI: [oae:curve_fitting_method](https://schema.oaedata.org/curve_fitting_method)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteTAVariable](DiscreteTAVariable.md) | Total Alkalinity (TA) measured variable from discrete bottle samples |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [DiscreteTAVariable](DiscreteTAVariable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DiscreteTAVariable](DiscreteTAVariable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:curve_fitting_method |
| native | oae:curve_fitting_method |




## LinkML Source

<details>
```yaml
name: curve_fitting_method
description: Curve fitting method used to determine the alkalinity.
title: Curve fitting method
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DiscreteTAVariable
domain_of:
- DiscreteTAVariable
range: string

```
</details></div>