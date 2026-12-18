---
search:
  boost: 5.0
---

# Slot: accuracy 

<div data-search-exclude markdown="1">



URI: [oae:accuracy](https://schema.oaedata.org/accuracy)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnalyzingInstrument](AnalyzingInstrument.md) | Base class for scientific instruments used in analyzing samples for measurement. |  no  |
| [PHInstrument](PHInstrument.md) | pH measurement instrument with dye-based calibration. |  no  |
| [CRMInstrument](CRMInstrument.md) | Instrument calibrated with Certified Reference Materials, used for DIC and TA measurements. |  no  |
| [CO2GasDetector](CO2GasDetector.md) | CO2 gas detector with standard gas calibration. |  no  |
| [ContinuousCO2GasDetector](ContinuousCO2GasDetector.md) | CO2 gas detector for continuous measurements, with measurement frequency. |  no  |
| [GenericSensor](GenericSensor.md) | Generic sensor base class used in continuous CO2 measurements. Subclasses (e.g., TemperatureSensor, PressureSensor) specialize accuracy and precision units via slot_usage. |  no  |
| [TemperatureSensor](TemperatureSensor.md) | Temperature sensor used in continuous CO2 measurements. Accuracy and precision are reported in degrees Celsius. |  yes  |
| [PressureSensor](PressureSensor.md) | Pressure sensor used in continuous CO2 measurements. Accuracy and precision are reported in hectopascals (hPa). |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | NONE |
| Domain Of | [AnalyzingInstrument](AnalyzingInstrument.md), [GenericSensor](GenericSensor.md) |










## Identifier and Mapping Information






## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:accuracy |
| native | oae:accuracy |




## LinkML Source

<details>
```yaml
name: accuracy
domain_of:
- AnalyzingInstrument
- GenericSensor

```
</details></div>