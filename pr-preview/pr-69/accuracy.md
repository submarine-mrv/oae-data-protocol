

# Slot: accuracy



URI: [oae:accuracy](https://schema.oaedata.org/accuracy)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ContinuousCO2GasDetector](ContinuousCO2GasDetector.md) | CO2 gas detector for continuous measurements, with measurement frequency. |  no  |
| [CRMInstrument](CRMInstrument.md) | Instrument calibrated with Certified Reference Materials, used for DIC and TA measurements. |  no  |
| [GenericSensor](GenericSensor.md) | Generic sensor base class used in continuous CO2 measurements. Subclasses (e.g., TemperatureSensor, PressureSensor) specialize accuracy and precision units via slot_usage. |  no  |
| [PHInstrument](PHInstrument.md) | pH measurement instrument with dye-based calibration. |  no  |
| [AnalyzingInstrument](AnalyzingInstrument.md) | Base class for scientific instruments used in analyzing samples for measurement. |  no  |
| [PressureSensor](PressureSensor.md) | Pressure sensor used in continuous CO2 measurements. Accuracy and precision are reported in hectopascals (hPa). |  yes  |
| [TemperatureSensor](TemperatureSensor.md) | Temperature sensor used in continuous CO2 measurements. Accuracy and precision are reported in degrees Celsius. |  yes  |
| [CO2GasDetector](CO2GasDetector.md) | CO2 gas detector with standard gas calibration. |  no  |







## Properties

* Range: NONE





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
alias: accuracy
domain_of:
- AnalyzingInstrument
- GenericSensor

```
</details>