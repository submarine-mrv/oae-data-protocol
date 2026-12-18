---
search:
  boost: 2.0
---


# Enum: HydrologicLocation 




_Hydrologic location types for dosing_



<div data-search-exclude markdown="1">

URI: [oae:HydrologicLocation](https://schema.oaedata.org/HydrologicLocation)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| coastal_surface | None | Surface waters in coastal areas | Title: Coastal Surface<br>|
| offshore_surface | None | Surface waters in offshore areas | Title: Offshore Surface<br>|
| river | None | River systems ||
| wetland | None | Wetland areas ||
| seafloor | None | Seafloor or benthic zone ||




## Slots

| Name | Description |
| ---  | --- |
| [dosing_dispersal_hydrologic_location](dosing_dispersal_hydrologic_location.md) | Descriptive dosing location |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: HydrologicLocation
description: Hydrologic location types for dosing
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  coastal_surface:
    text: coastal_surface
    description: Surface waters in coastal areas
    title: Coastal Surface
  offshore_surface:
    text: offshore_surface
    description: Surface waters in offshore areas
    title: Offshore Surface
  river:
    text: river
    description: River systems
  wetland:
    text: wetland
    description: Wetland areas
  seafloor:
    text: seafloor
    description: Seafloor or benthic zone

```
</details>

</div>