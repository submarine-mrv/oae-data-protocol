---
search:
  boost: 2.0
---


# Enum: SocialStudyType 




_Type of social study conducted._



<div data-search-exclude markdown="1">

URI: [oae:SocialStudyType](https://schema.oaedata.org/SocialStudyType)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| public_perception_survey | None | Public perception survey |
| ecosystem_service_valuation_survey | None | Ecosystem service valuation survey |
| text_analysis | None | Text analysis |
| other | None | Other study type |




## Slots

| Name | Description |
| ---  | --- |
| [social_study_type](social_study_type.md) | The type of social science study this variable comes from. |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: SocialStudyType
description: Type of social study conducted.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  public_perception_survey:
    text: public_perception_survey
    description: Public perception survey
  ecosystem_service_valuation_survey:
    text: ecosystem_service_valuation_survey
    description: Ecosystem service valuation survey
  text_analysis:
    text: text_analysis
    description: Text analysis
  other:
    text: other
    description: Other study type

```
</details>

</div>