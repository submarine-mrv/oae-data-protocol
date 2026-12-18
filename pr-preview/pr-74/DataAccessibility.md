---
search:
  boost: 2.0
---


# Enum: DataAccessibility 




_Level of access to a dataset._



<div data-search-exclude markdown="1">

URI: [oae:DataAccessibility](https://schema.oaedata.org/DataAccessibility)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| open_access | None | Data are freely available now, without restriction. | Title: Open Access<br>|
| conditional_access | None | Data are available upon request, subject to review. | Title: Conditional Access<br>|
| scheduled_access | None | Data will become openly available after a specified date. | Title: Scheduled Access<br>|




## Slots

| Name | Description |
| ---  | --- |
| [data_accessibility](data_accessibility.md) | Level of access to this dataset. Open Access data are freely available now, without restriction. Conditional Access data are available upon request, subject to review. Scheduled Access data will become openly available after a specified date; choose it for any data that are not openly available yet. |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: DataAccessibility
description: Level of access to a dataset.
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  open_access:
    text: open_access
    description: Data are freely available now, without restriction.
    title: Open Access
  conditional_access:
    text: conditional_access
    description: Data are available upon request, subject to review.
    title: Conditional Access
  scheduled_access:
    text: scheduled_access
    description: Data will become openly available after a specified date.
    title: Scheduled Access

```
</details>

</div>