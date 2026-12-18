---
search:
  boost: 5.0
---

# Slot: datasets 

<div data-search-exclude markdown="1">



URI: [oae:datasets](https://schema.oaedata.org/datasets)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Container](Container.md) |  |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Any](Any.md)&nbsp;or&nbsp;<br />[Dataset](Dataset.md)&nbsp;or&nbsp;<br />[FieldDataset](FieldDataset.md)&nbsp;or&nbsp;<br />[ModelOutputDataset](ModelOutputDataset.md) |
| Domain Of | [Container](Container.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [Container](Container.md) |


<details>
<summary>Expressions & Logic</summary>
#### Any Of

Value must satisfy at least one of:
- AnonymousSlotExpression({'range': 'Dataset'})
- AnonymousSlotExpression({'range': 'FieldDataset'})
- AnonymousSlotExpression({'range': 'ModelOutputDataset'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:datasets |
| native | oae:datasets |




## LinkML Source

<details>
```yaml
name: datasets
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Container
domain_of:
- Container
range: Any
multivalued: true
any_of:
- range: Dataset
- range: FieldDataset
- range: ModelOutputDataset

```
</details></div>