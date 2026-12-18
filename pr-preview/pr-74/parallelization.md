---
search:
  boost: 5.0
---

# Slot: Parallelization (parallelization) 


_Parallelization details (e.g., '3 nodes, 108 ntasks per node')._



<div data-search-exclude markdown="1">



URI: [oae:parallelization](https://schema.oaedata.org/parallelization)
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
| self | oae:parallelization |
| native | oae:parallelization |




## LinkML Source

<details>
```yaml
name: parallelization
description: Parallelization details (e.g., '3 nodes, 108 ntasks per node').
title: Parallelization
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HardwareConfiguration
domain_of:
- HardwareConfiguration
range: string

```
</details></div>