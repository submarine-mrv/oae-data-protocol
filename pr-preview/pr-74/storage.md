---
search:
  boost: 5.0
---

# Slot: Storage (storage) 


_Storage available (e.g., '44 PB')._



<div data-search-exclude markdown="1">



URI: [oae:storage](https://schema.oaedata.org/storage)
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
| self | oae:storage |
| native | oae:storage |




## LinkML Source

<details>
```yaml
name: storage
description: Storage available (e.g., '44 PB').
title: Storage
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: HardwareConfiguration
domain_of:
- HardwareConfiguration
range: string

```
</details></div>