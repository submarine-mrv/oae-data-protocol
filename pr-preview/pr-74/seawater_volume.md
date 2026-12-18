---
search:
  boost: 5.0
---

# Slot: Seawater volume (mL) (seawater_volume) 


_Volume (in mL) of seawater in the flask._



<div data-search-exclude markdown="1">



URI: [oae:seawater_volume](https://schema.oaedata.org/seawater_volume)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteCO2Variable](DiscreteCO2Variable.md) | CO2 discrete (bottle) measured variable (pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_discrete |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [DiscreteCO2Variable](DiscreteCO2Variable.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DiscreteCO2Variable](DiscreteCO2Variable.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:seawater_volume |
| native | oae:seawater_volume |




## LinkML Source

<details>
```yaml
name: seawater_volume
description: Volume (in mL) of seawater in the flask.
title: Seawater volume (mL)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DiscreteCO2Variable
domain_of:
- DiscreteCO2Variable
range: float

```
</details></div>