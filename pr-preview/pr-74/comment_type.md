---
search:
  boost: 5.0
---

# Slot: Public Comment Type (comment_type) 


_The kind of consultation these comments came from._



<div data-search-exclude markdown="1">



URI: [oae:comment_type](https://schema.oaedata.org/comment_type)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PublicComment](PublicComment.md) | A public comment document associated with a consultation for this experiment. |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [PublicCommentType](PublicCommentType.md) |
| Domain Of | [PublicComment](PublicComment.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [PublicComment](PublicComment.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:comment_type |
| native | oae:comment_type |




## LinkML Source

<details>
```yaml
name: comment_type
description: The kind of consultation these comments came from.
title: Public Comment Type
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: PublicComment
domain_of:
- PublicComment
range: PublicCommentType
required: true

```
</details></div>