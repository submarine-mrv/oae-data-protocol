

# Slot: Headspace volume (mL) (headspace_volume)


_Volume (in mL) of headspace (water displaced in the flask plus volume of the tubing)._





URI: [oae:headspace_volume](https://schema.oaedata.org/headspace_volume)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DiscreteCO2Variable](DiscreteCO2Variable.md) | CO2 discrete (bottle) measured variable (pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_discrete |  no  |







## Properties

* Range: [Float](Float.md)





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:headspace_volume |
| native | oae:headspace_volume |




## LinkML Source

<details>
```yaml
name: headspace_volume
description: Volume (in mL) of headspace (water displaced in the flask plus volume
  of the tubing).
title: Headspace volume (mL)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: headspace_volume
owner: DiscreteCO2Variable
domain_of:
- DiscreteCO2Variable
range: float

```
</details>