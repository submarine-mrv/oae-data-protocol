---
search:
  boost: 2.0
---


# Enum: AppropriateUseQuality 



<div data-search-exclude markdown="1">

URI: [oae:AppropriateUseQuality](https://schema.oaedata.org/AppropriateUseQuality)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| weather_quality | None |  |
| climate_quality | None |  |
| other | None |  |




## Slots

| Name | Description |
| ---  | --- |
| [appropriate_use_quality](appropriate_use_quality.md) | Climate quality is defined as measurements of quality sufficient to assess long term trends with a defined level of confidence. Weather quality is defined as measurements of quality sufficient to identify relative spatial patterns and short term variation.<br>For more details, refer to Newton J.A., Feely R. A., Jewett E. B., Williamson P. & Mathis J., 2015. Global Ocean Acidification Observing Network: Requirements and Governance Plan. Second Edition, GOA-ON, http://www.goa-on.org/docs/GOA-ON_plan_print.pdf. |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: AppropriateUseQuality
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  weather_quality:
    text: weather_quality
  climate_quality:
    text: climate_quality
  other:
    text: other

```
</details>

</div>