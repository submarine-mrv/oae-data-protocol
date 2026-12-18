---
search:
  boost: 5.0
---

# Slot: Instrument type (Custom) (instrument_type_custom) 

<div data-search-exclude markdown="1">



URI: [oae:instrument_type_custom](https://schema.oaedata.org/instrument_type_custom)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnalyzingInstrument](AnalyzingInstrument.md) | Base class for scientific instruments used in analyzing samples for measurement. |  no  |
| [PHInstrument](PHInstrument.md) | pH measurement instrument with dye-based calibration. |  no  |
| [CRMInstrument](CRMInstrument.md) | Instrument calibrated with Certified Reference Materials, used for DIC and TA measurements. |  no  |
| [CO2GasDetector](CO2GasDetector.md) | CO2 gas detector with standard gas calibration. |  no  |
| [ContinuousCO2GasDetector](ContinuousCO2GasDetector.md) | CO2 gas detector for continuous measurements, with measurement frequency. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [AnalyzingInstrument](AnalyzingInstrument.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [AnalyzingInstrument](AnalyzingInstrument.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:instrument_type_custom |
| native | oae:instrument_type_custom |




## LinkML Source

<details>
```yaml
name: instrument_type_custom
title: Instrument type (Custom)
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: AnalyzingInstrument
domain_of:
- AnalyzingInstrument
range: string

```
</details></div>