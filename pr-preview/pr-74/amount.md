---
search:
  boost: 5.0
---

# Slot: amount 

<div data-search-exclude markdown="1">



URI: [oae:amount](https://schema.oaedata.org/amount)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DosingConcentration](DosingConcentration.md) | Details of tracer concentration information |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [DosingConcentration](DosingConcentration.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [DosingConcentration](DosingConcentration.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:amount |
| native | oae:amount |




## LinkML Source

<details>
```yaml
name: amount
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: DosingConcentration
domain_of:
- DosingConcentration
range: float

```
</details></div>