---
search:
  boost: 2.0
---


# Enum: ModelComponentType 




_Type of model component_



<div data-search-exclude markdown="1">

URI: [oae:ModelComponentType](https://schema.oaedata.org/ModelComponentType)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| physics | None | Physical model component (e.g., ocean circulation) | Title: Physics<br>|
| bgc_ecosystem | None | Biogeochemical or ecosystem model component | Title: BGC / Ecosystem<br>|
| sea_ice | None | Sea Ice model component | Title: Sea Ice<br>|
| atmosphere | None | Atmosphere model component | Title: Atmosphere<br>|
| other | None | Other model component (e.g., sea ice, sediment, atmosphere) ||




## Slots

| Name | Description |
| ---  | --- |
| [model_component_type](model_component_type.md) | The type of model component (physics, BGC/ecosystem, or other). |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: ModelComponentType
description: Type of model component
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  physics:
    text: physics
    description: Physical model component (e.g., ocean circulation)
    title: Physics
  bgc_ecosystem:
    text: bgc_ecosystem
    description: Biogeochemical or ecosystem model component
    title: BGC / Ecosystem
  sea_ice:
    text: sea_ice
    description: Sea Ice model component
    title: Sea Ice
  atmosphere:
    text: atmosphere
    description: Atmosphere model component
    title: Atmosphere
  other:
    text: other
    description: Other model component (e.g., sea ice, sediment, atmosphere)

```
</details>

</div>