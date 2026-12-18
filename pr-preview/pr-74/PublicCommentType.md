---
search:
  boost: 2.0
---


# Enum: PublicCommentType 



<div data-search-exclude markdown="1">

URI: [oae:PublicCommentType](https://schema.oaedata.org/PublicCommentType)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| permitting | None |  | Title: Permitting<br>|
| non_mandated_consultation | None |  | Title: Non-mandated consultation<br>|
| informal_public_input | None |  | Title: Informal public input<br>|
| other | None |  | Title: Other<br>|




## Slots

| Name | Description |
| ---  | --- |
| [comment_type](comment_type.md) | The kind of consultation these comments came from. |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: PublicCommentType
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  permitting:
    text: permitting
    title: Permitting
  non_mandated_consultation:
    text: non_mandated_consultation
    title: Non-mandated consultation
  informal_public_input:
    text: informal_public_input
    title: Informal public input
  other:
    text: other
    title: Other

```
</details>

</div>