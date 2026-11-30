# Protocol v1 templates

The Excel metadata templates published with v1.0 of the OAE Data Management Protocol (August 25,
2025). Protocol v2 replaces them with the [OAE Data Schema](https://schema.oaedata.org) and the
[Metadata Builder](https://metadata.oaedata.org). The templates stay here for reference and for
reading earlier submissions. They are no longer updated.

## Files

| File | What it is |
|---|---|
| `Project metadata v1.0.0.xlsx`, `Experiment metadata v1.0.0.xlsx`, `Model metadata v1.0.0.xlsx`, `Dataset metadata v1.0.0.xlsx` | The four templates as published |
| `Dataset metadata v1.0.0_14Nov2025.xlsx` | A revised Dataset template from November 2025 |
| `<template> - Schema Changes.xlsx` | Each published template, unchanged, with a status color on every field and five columns on the right naming the matching schema field. The first tab counts the changes. |

The comparison is against the schema as of November 2026.

## Reading the comparison

| Color | Status | Meaning |
|---|---|---|
| Bright green | Same | The schema title matches the template's field name, and the answer takes the same form |
| Pale green | Renamed | Same information, same form, different name |
| Yellow | Changed | The answer takes a different form: a new pick-list, a split into parts, a move to another level, a condition, or a flipped required status |
| Red | Removed | The schema has no place for it |
| Blue | Added | In the schema but not in the template. Listed below the template's last row. |

"LinkML slot" is the field's name in the schema and in a metadata JSON file, for example
`dataset_variable_name`. "Schema title" is the label the Metadata Builder shows.

## What changed across the board

1. **Variables have types.** A v1 variable tab applied to every variable, with notes like "all vars
   except socioeconomic". The schema asks for a variable type first (pH, TA, DIC, CO2, sediment,
   physiological, HPLC, socioeconomic, or a general type), then discrete or continuous, then measured
   or calculated. Those answers decide which fields apply, so many Dataset rows read "only asked for
   discrete DIC".
2. **Pick-lists replaced free text**: feedstock, instrument type, researcher ID type, life stage and
   platform type, among others. Most lists have an "other" value with a free-text partner. Platform
   type uses the NERC L06 vocabulary.
3. **Lists replaced comma-separated boxes.** People, permits, funding, filenames, references and
   links are entered once per item, each with its own sub-fields.
4. **Some fields moved level.** Permits, public comments and vertical coverage moved from Project to
   Experiment. Dataset latitude and longitude bounds were dropped in favor of the Experiment's
   bounding box. Model hardware and output frequency moved from the Model template to the model
   output dataset.
5. **Required and optional are set field by field.** The templates said "all fields required if
   applicable". The schema marks each field, and can require one under a condition: Data Access Link
   is required when access is open.
6. **Numbers and dates are typed.** Depths, volumes, flow rates, temperatures and dates must be
   numbers or real dates. Depths below sea level are negative, so the template example `[0, 76]`
   becomes minimum -76, maximum 0.
7. **IDs are restricted.** Project ID and Experiment ID take letters, digits, hyphens and
   underscores, up to 64 characters.
8. **Files record their versions.** A metadata file states the protocol version and schema version it
   follows.

## Project

20 template rows plus 5 added: 8 same, 12 changed. Nothing removed.

- **Moved to Experiment:** permits, public comments and vertical coverage. Permits and public comments
  are lists, one entry per document.
- **mCDR pathway** is a single choice with no "other". The template said "select any".
- **Research project** is now Project Name, and required.
- **Funding** and **previous or ongoing co-located research** are structured lists instead of free
  text.
- **Temporal coverage** is a date range. An open end date replaces "NA".
- **Added:** Project Lead(s), required, one entry per person.

## Experiment

26 template rows plus 20 added: 14 same, 1 renamed, 11 changed. Nothing removed.

- **Experiment type** takes several values and gains "tracer study". Tracer studies bring three
  required fields: tracer form, details and concentration.
- **Feedstock** is a pick-list plus "other". **Feedstock processing** went from "select all that
  apply" to a single choice.
- **Effluent density** is split into value, unit, measured or derived, and fixed or in a data file.
- **Investigators** became Experiment Lead(s), one entry per person with name and email required.
- **Dosing data** has no experiment field. The dosing file is its own dataset with dataset type
  "dosing".
- **Added:** experiment name (required), permits and public comments (moved from Project), and the
  tracer fields.

## Model

45 template rows plus 24 added: 15 same, 4 renamed, 26 changed. Nothing removed.

- **Physics, BGC and "other components"** are one repeatable Model Components list. Each entry has a
  component type: physics, BGC/ecosystem, sea ice, atmosphere or other.
- **Grid details** repeat per grid for nested setups, with a new Grid Type (inner, outer, single).
  The template's "Grid type" (lat-lon, tripolar) is now Grid Geometry.
- **Input details** such as bathymetry, forcing and boundary conditions sit inside each grid as
  lists of named links.
- **Moved to the model output dataset:** output frequency, the hardware fields, and "Description of
  alkalinity addition", now "Description of mCDR Forcing". The forcing description is required only
  when Simulation Type (new) includes "perturbation".
- Start and end date are asked on both the model experiment and each output dataset.

## Dataset

417 template rows plus 16 added: 163 same, 46 renamed, 193 changed, 15 removed. Row counts include
fields repeated on every variable tab.

Most changed rows come from five causes:

- A field applies only to some variable types or only to discrete samples.
- Required and optional flipped. Accuracy is required everywhere. Precision and most calibration
  details are optional.
- Free text became a number, date, yes/no or pick-list.
- Observation type takes one value, where the template allowed several.
- "Researcher who measured" is a person entry, so email is required once it is filled in.

**Removed:**

- Submitter postal address: road, city, state, zip.
- Dataset start and end time. Dates stay.
- pH scale (total, seawater, NBS).
- Method to calculate pCO2 from xCO2, and fCO2 from pCO2. The closest field is "Method to calculate
  reported values from raw data".
- Six physiological experiment-design fields: targeted acidity or alkalinity levels, manipulation
  method, experiment location, collection location, treatment start and end.

**Also changed:**

- One platform per dataset.
- License is a link, not a CC0 or CC-BY choice.
- pH calibration starts with a Standard Used pick-list (dye, TRIS, other). The dye fields apply only
  to dye.
- Continuous pH sensors get no temperature or dye calibration fields.
- Calculated variables get a short form: one calculation-method field, no instrument or calibration.
- Socioeconomic variables drop missing-value indicators and observation type, and require a unit.

**Added:** data accessibility (open, conditional or scheduled), data access link, data access date
and submitter role. Per variable: variable type, CF standard name, and the column names of the
variable's QC-flag and raw-data columns.
