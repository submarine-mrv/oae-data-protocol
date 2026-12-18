---
search:
  boost: 5.0
---

# Slot: Operating System (operating_system) 


_Operating system used (e.g., 'Linux')._



<div data-search-exclude markdown="1">



URI: [oae:operating_system](https://schema.oaedata.org/operating_system)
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
| self | oae:operating_system |
| native | oae:operating_system |




## LinkML Source

<details>
```yaml
name: operating_system
description: Operating system used (e.g., 'Linux').
title: Operating System
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HardwareConfiguration
domain_of:
- HardwareConfiguration
range: string

```
</details></div>