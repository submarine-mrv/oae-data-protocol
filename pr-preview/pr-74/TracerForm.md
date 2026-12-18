---
search:
  boost: 2.0
---


# Enum: TracerForm 




_Forms of tracer used in tracer studies_



<div data-search-exclude markdown="1">

URI: [oae:TracerForm](https://schema.oaedata.org/TracerForm)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| gas | None | Gas tracer |
| dye | None | Dye tracer (eg- rhodamine) |
| other | None | Other tracer form not covered by standard categories |




## Slots

| Name | Description |
| ---  | --- |
| [tracer_form](tracer_form.md) | The form of tracer upon delivery to the ocean (e.g. gas or dye-release) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://schema.oaedata.org/OAEDataSchema






## LinkML Source

<details>
```yaml
name: TracerForm
description: Forms of tracer used in tracer studies
from_schema: https://schema.oaedata.org/OAEDataSchema
rank: 1000
permissible_values:
  gas:
    text: gas
    description: Gas tracer
  dye:
    text: dye
    description: Dye tracer (eg- rhodamine)
  other:
    text: other
    description: Other tracer form not covered by standard categories

```
</details>

</div>