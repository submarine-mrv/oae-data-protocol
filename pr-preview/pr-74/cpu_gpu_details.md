---
search:
  boost: 5.0
---

# Slot: CPU/GPU Details (cpu_gpu_details) 


_Details about CPU/GPU hardware or link to specifications._



<div data-search-exclude markdown="1">



URI: [oae:cpu_gpu_details](https://schema.oaedata.org/cpu_gpu_details)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [HardwareConfiguration](HardwareConfiguration.md) | Details about the computational hardware used to run a model simulation. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [HardwareConfiguration](HardwareConfiguration.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [HardwareConfiguration](HardwareConfiguration.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:cpu_gpu_details |
| native | oae:cpu_gpu_details |




## LinkML Source

<details>
```yaml
name: cpu_gpu_details
description: Details about CPU/GPU hardware or link to specifications.
title: CPU/GPU Details
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HardwareConfiguration
domain_of:
- HardwareConfiguration
range: string

```
</details></div>