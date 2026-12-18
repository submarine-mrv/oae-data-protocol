---
search:
  boost: 5.0
---

# Slot: experiments 

<div data-search-exclude markdown="1">



URI: [oae:experiments](https://schema.oaedata.org/experiments)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Container](Container.md) |  |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Any](Any.md)&nbsp;or&nbsp;<br />[Experiment](Experiment.md)&nbsp;or&nbsp;<br />[InSituExperiment](InSituExperiment.md)&nbsp;or&nbsp;<br />[Model](Model.md)&nbsp;or&nbsp;<br />[Intervention](Intervention.md)&nbsp;or&nbsp;<br />[Tracer](Tracer.md)&nbsp;or&nbsp;<br />[InterventionWithTracer](InterventionWithTracer.md) |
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
- AnonymousSlotExpression({'range': 'Experiment'})
- AnonymousSlotExpression({'range': 'InSituExperiment'})
- AnonymousSlotExpression({'range': 'Model'})
- AnonymousSlotExpression({'range': 'Intervention'})
- AnonymousSlotExpression({'range': 'Tracer'})
- AnonymousSlotExpression({'range': 'InterventionWithTracer'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | oae:experiments |
| native | oae:experiments |




## LinkML Source

<details>
```yaml
name: experiments
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
owner: Container
domain_of:
- Container
range: Any
multivalued: true
any_of:
- range: Experiment
- range: InSituExperiment
- range: Model
- range: Intervention
- range: Tracer
- range: InterventionWithTracer

```
</details></div>