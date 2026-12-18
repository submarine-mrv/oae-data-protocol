---
search:
  boost: 5.0
---

# Slot: term 

<div data-search-exclude markdown="1">



URI: [oae:term](https://schema.oaedata.org/term)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [VocabularyItemReference](VocabularyItemReference.md) |  |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [VocabularyItemReference](VocabularyItemReference.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [VocabularyItemReference](VocabularyItemReference.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:term |
| native | oae:term |




## LinkML Source

<details>
```yaml
name: term
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: VocabularyItemReference
domain_of:
- VocabularyItemReference
range: string
required: true

```
</details></div>