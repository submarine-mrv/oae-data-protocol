# Controlled Vocabularies

The schema uses controlled vocabularies to standardize categorical values. Some come from established
community standards; the rest are defined by the protocol. Each vocabulary page lists its values, and
[Vocabulary Values](vocabulary-values.md) says what each value means. For
background on each one, see the
[Controlled Vocabularies](https://www.carbontosea.org/oae-data-protocol#controlled-vocabularies)
section of the protocol website.

## Community Standard Vocabularies

| Vocabulary | Source | Used for |
|-----------|--------|----------|
| [Sea Names](SeaNames.md) | NERC [C16](https://vocab.nerc.ac.uk/collection/C16/current/) | Project sea areas |
| [Platform Type](PlatformType.md) | NERC [L06](https://vocab.nerc.ac.uk/collection/L06/current/) | Dataset platforms |
| [Analyzing](AnalyzingInstrumentType.md) and [Sampling](SamplingInstrumentType.md) Instrument Type | NERC [L05](https://vocab.nerc.ac.uk/collection/L05/current/), [L22](https://vocab.nerc.ac.uk/collection/L22/current/), [B75](https://vocab.nerc.ac.uk/collection/B75/current/), plus protocol-defined values | Measured variables |
| [Mass Concentration Unit](MassConcentrationUnit.md) | [QUDT](https://qudt.org/vocab/unit/) | Dosing amounts |
| CF Standard Names | NERC [P07](https://vocab.nerc.ac.uk/collection/P07/current/) | Variable `standard_identifier` (recommended) |

Metadata stores a short key such as `research_vessel`, not the NERC URI. Each value's page gives
its title and links the NERC concept it stands for (`meaning`), or a broader NERC concept
(`broad_mappings`) when the protocol value is more specific than any NERC term. CF standard names
are an open vocabulary, so a variable records the name and its P07 URI directly.

## Protocol Vocabularies

| Area | Vocabularies |
|------|--------------|
| Projects | [mCDR Pathway](MCDRPathway.md) |
| Experiments | [Experiment Type](ExperimentType.md), [Public Comment Type](PublicCommentType.md) |
| Interventions and tracers | [Feedstock Type](FeedstockType.md), [Alkalinity Feedstock Processing](AlkalinityFeedstockProcessing.md), [Alkalinity Feedstock Form](AlkalinityFeedstockForm.md), [Equilibration Status](EquilibrationStatus.md), [Tracer Form](TracerForm.md), [Dosing Delivery Type](DosingDeliveryType.md), [Hydrologic Location](HydrologicLocation.md) |
| Model experiments | [Model Component Type](ModelComponentType.md), [Grid Type](GridType.md) |
| Datasets | [Dataset Type](DatasetType.md), [Data Product Type](DataProductType.md), [Data Accessibility](DataAccessibility.md), [Simulation Type](SimulationType.md) (model output) |
| Field variables | [Variable Type](VariableType.md), [Genesis](GenesisType.md), [Sampling](SamplingType.md), [Observation Type](ObservationType.md), [Appropriate Use Quality](AppropriateUseQuality.md), [Concentration Basis](ConcentrationBasis.md), [Titration Cell Type](TitrationCellType.md) |
| Physiological and socioeconomic variables | [Taxonomic Code System](TaxonomicCodeSystem.md), [Life Stage](LifeStage.md), [Quantitative or Qualitative](QuantitativeQualitative.md), [Social Study Type](SocialStudyType.md) |
| Model output variables | [Model Variable Type](ModelVariableType.md) |
| Instruments | [Calibration Location](CalibrationLocation.md), [pH Calibration Standard](PHCalibrationStandard.md) |
| People | [Researcher ID Type](ResearcherIDType.md) |
