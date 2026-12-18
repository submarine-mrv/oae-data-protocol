

# Slot: Platform Information (platform_info)



URI: [oae:platform_info](https://schema.oaedata.org/platform_info)



<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |  no  |







## Properties

* Range: [Platform](Platform.md)

* Required: True





## Identifier and Mapping Information







### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:platform_info |
| native | oae:platform_info |




## LinkML Source

<details>
```yaml
name: platform_info
title: Platform Information
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
alias: platform_info
owner: FieldDataset
domain_of:
- FieldDataset
range: Platform
required: true

```
</details>