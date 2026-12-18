---
search:
  boost: 5.0
---

# Slot: Manufacturer (manufacturer) 


_Manufacturer name of the instrument._



<div data-search-exclude markdown="1">



URI: [oae:manufacturer](https://schema.oaedata.org/manufacturer)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnalyzingInstrument](AnalyzingInstrument.md) | Base class for scientific instruments used in analyzing samples for measurement. |  no  |
| [StandardGas](StandardGas.md) | Standard gas used for CO2 calibration. |  no  |
| [ContinuousStandardGas](ContinuousStandardGas.md) | Standard gas used for continuous CO2 calibration, with additional traceability and count information. |  no  |
| [PHInstrument](PHInstrument.md) | pH measurement instrument with dye-based calibration. |  no  |
| [CRMInstrument](CRMInstrument.md) | Instrument calibrated with Certified Reference Materials, used for DIC and TA measurements. |  no  |
| [CO2GasDetector](CO2GasDetector.md) | CO2 gas detector with standard gas calibration. |  yes  |
| [ContinuousCO2GasDetector](ContinuousCO2GasDetector.md) | CO2 gas detector for continuous measurements, with measurement frequency. |  no  |
| [GenericSensor](GenericSensor.md) | Generic sensor base class used in continuous CO2 measurements. Subclasses (e.g., TemperatureSensor, PressureSensor) specialize accuracy and precision units via slot_usage. |  no  |
| [TemperatureSensor](TemperatureSensor.md) | Temperature sensor used in continuous CO2 measurements. Accuracy and precision are reported in degrees Celsius. |  no  |
| [PressureSensor](PressureSensor.md) | Pressure sensor used in continuous CO2 measurements. Accuracy and precision are reported in hectopascals (hPa). |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [StandardGas](StandardGas.md), [AnalyzingInstrument](AnalyzingInstrument.md), [GenericSensor](GenericSensor.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:manufacturer |
| native | oae:manufacturer |




## LinkML Source

<details>
```yaml
name: manufacturer
description: Manufacturer name of the instrument.
title: Manufacturer
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
domain_of:
- StandardGas
- AnalyzingInstrument
- GenericSensor
range: string

```
</details></div>