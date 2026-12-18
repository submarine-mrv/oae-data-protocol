# OAE Data Protocol - Technical Documentation



URI: https://schema.oaedata.org/OAEDataSchema

Name: OAEDataSchema



## Classes

| Class | Description |
| --- | --- |
| [AnalyzingInstrument](AnalyzingInstrument.md) | Base class for scientific instruments used in analyzing samples for measurement. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CO2GasDetector](CO2GasDetector.md) | CO2 gas detector with standard gas calibration. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousCO2GasDetector](ContinuousCO2GasDetector.md) | CO2 gas detector for continuous measurements, with measurement frequency. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CRMInstrument](CRMInstrument.md) | Instrument calibrated with Certified Reference Materials, used for DIC and TA measurements. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PHInstrument](PHInstrument.md) | pH measurement instrument with dye-based calibration. |
| [Any](Any.md) | None |
| [Calibration](Calibration.md) | Base calibration information for instruments. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CO2Calibration](CO2Calibration.md) | Base CO2 gas detector calibration with standard gas information. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousCO2Calibration](ContinuousCO2Calibration.md) | CO2 calibration for continuous measurements, with extended standard gas details. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteCO2Calibration](DiscreteCO2Calibration.md) | CO2 calibration for discrete measurements, with calibration temperature. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CRMCalibration](CRMCalibration.md) | Calibration using Certified Reference Materials, used for DIC and TA instruments. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PHCalibration](PHCalibration.md) | pH instrument calibration. Use this class directly for TRIS or other standards, and DyeCalibration when standard_used is dye. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DyeCalibration](DyeCalibration.md) | pH instrument calibration with an indicator dye standard. |
| [CO2Equilibrator](CO2Equilibrator.md) | Equilibrator used for continuous CO2 measurement. |
| [Container](Container.md) | None |
| [Dataset](Dataset.md) | Abstract base class for all dataset types. Contains fields common to both field/observational and model simulation datasets. Generally following guidelines & best practices as outlined in [science-on-schema.org](https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FieldDataset](FieldDataset.md) | A field or observational dataset related to an OAE experiment. Contains fields specific to in-situ data collection such as platform information, calibration files, QC flags, and measured variables. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ModelOutputDataset](ModelOutputDataset.md) | A model simulation output dataset. Contains fields specific to computational model output including simulation configuration, output variables, and hardware information. |
| [DosingConcentration](DosingConcentration.md) | Details of tracer concentration information |
| [DosingDetails](DosingDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with active dosing (e.g. type "Tracer", "Intervention", or "InterventionWithDosing") |
| [Experiment](Experiment.md) | Abstract base class for all experiment types. Contains fields common to both in-situ and model experiments. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InSituExperiment](InSituExperiment.md) | Experiment metadata for in-situ studies (interventions, tracer studies, etc.). Contains fields specific to field-based experiments that don't apply to model experiments. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Intervention](Intervention.md) | Additional metadata that applies to experiments where an intervention, such as an alkalinity addition, was conducted. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InterventionWithTracer](InterventionWithTracer.md) | Additional metadata that applies to hybrid experiments where an intervention was conducted simultaneously alongside a tracer study, using the same instrumentation. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Tracer](Tracer.md) | Additional metadata that applies to experiments where a tracer study was conducted |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Model](Model.md) | A computational model experiment related to OAE. |
| [ExternalProject](ExternalProject.md) | A research project that is not directly managed by the OAE project, but whose location is proximal to the OAE project and whose data may be relevant to understanding the context or impacts of OAE activities. |
| [GenericSensor](GenericSensor.md) | Generic sensor base class used in continuous CO2 measurements. Subclasses (e.g., TemperatureSensor, PressureSensor) specialize accuracy and precision units via slot_usage. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PressureSensor](PressureSensor.md) | Pressure sensor used in continuous CO2 measurements. Accuracy and precision are reported in hectopascals (hPa). |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TemperatureSensor](TemperatureSensor.md) | Temperature sensor used in continuous CO2 measurements. Accuracy and precision are reported in degrees Celsius. |
| [GeoCoordinates](GeoCoordinates.md) | A geographic coordinate in decimal degrees. |
| [GeoShape](GeoShape.md) | The geographic shape of a place. A GeoShape can be described using several properties whose values are based on latitude/longitude pairs. Either whitespace or commas can be used to separate latitude and longitude; whitespace should be used when writing a list of several such points. (imported from schema.org) |
| [HardwareConfiguration](HardwareConfiguration.md) | Details about the computational hardware used to run a model simulation. |
| [InterventionDetails](InterventionDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Intervention" |
| [MarineAirMeasurement](MarineAirMeasurement.md) | Information about CO2 measurements in marine air. |
| [MeasuredCO2Fields](MeasuredCO2Fields.md) | Fields applied to all measured CO2 variable types (discrete and continuous) |
| [MeasuredDICFields](MeasuredDICFields.md) | Fields applied to all measured DIC variable types (discrete and continuous) |
| [MeasuredPHFields](MeasuredPHFields.md) | Fields applied to all measured pH variable types (discrete and continuous) |
| [MeasuredPhysiologicalFields](MeasuredPhysiologicalFields.md) | Fields applied to all measured physiological variable types (discrete and continuous). Captures biological subject identification and experimental design information for organism response field studies. |
| [MeasuredSedimentFields](MeasuredSedimentFields.md) | Fields applied to all measured sediment variable types (discrete and continuous) |
| [MeasuredTAFields](MeasuredTAFields.md) | Fields applied to all measured TA variable types (discrete and continuous) |
| [ModelComponent](ModelComponent.md) | A component of a model (e.g., physics, biogeochemistry/ecosystem). |
| [ModelGrid](ModelGrid.md) | Details about a model grid. Use multiple ModelGrid entries to describe nested or multi-grid configurations. |
| [ModelInputDetails](ModelInputDetails.md) | Details about input data sources used to drive the model. |
| [MonetaryGrant](MonetaryGrant.md) | None |
| [NamedLink](NamedLink.md) | A link to a resource with a name and URL. |
| [Organization](Organization.md) | None |
| [Permit](Permit.md) | A permit associated with the project. |
| [Person](Person.md) | Information about a researcher or investigator involved in the experiment. |
| [Place](Place.md) | A geospatial area of interest, defined by a bounding box, polygon/line, or a point designated as a pair of geo-coordinates. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DosingLocation](DosingLocation.md) | A specific location of dosing for an OAE intervention and/or tracer study. Can be a point, line, or bounding box |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SpatialCoverage](SpatialCoverage.md) | A bounding box defined by latitude and longitude coordinates. |
| [Platform](Platform.md) | None |
| [Project](Project.md) | A project conducting OAE field trials or modeling. |
| [PropertyValue](PropertyValue.md) | None |
| [PublicComment](PublicComment.md) | A public comment document associated with a consultation for this experiment. |
| [QCFields](QCFields.md) | Quality control fields applicable to measured and calculated variables. Not applied to socioeconomic variables. |
| [SamplePreservation](SamplePreservation.md) | Sample preservation information for DIC and TA measurements. Reference: OAPMetadata XSD variables.xsd - sample_preservation |
| [StandardGas](StandardGas.md) | Standard gas used for CO2 calibration. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousStandardGas](ContinuousStandardGas.md) | Standard gas used for continuous CO2 calibration, with additional traceability and count information. |
| [TracerDetails](TracerDetails.md) | An abstract class (used as a mixin, not implemented directly) for detailing the required fields that are specific to an Experiment with type "Tracer" |
| [Variable](Variable.md) | Abstract root for all variable types (including non-measured) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FieldVariable](FieldVariable.md) | Abstract root for every variable that can appear in a FieldDataset — measured, calculated or contextual. Exists so FieldDataset.variables can range over exactly these classes: ranging over Variable would also admit ModelOutputVariable, which belongs only to a ModelOutputDataset. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[InSituVariable](InSituVariable.md) | Base class for project-acquired variables (measured or calculated in-situ). Reference: OAPMetadata XSD variables.xsd - insitu_variable |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CalculatedVariable](CalculatedVariable.md) | A variable that is calculated or derived from other measured variables rather than directly measured by an instrument (e.g., carbonate system parameters computed via CO2SYS). Set genesis to "calculated". The variable_type should reflect the quantity being calculated (e.g., "pH", "ta", "dic", "co2", or "other"). |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MeasuredVariable](MeasuredVariable.md) | Variable that is directly measured in-situ using instruments. Reference: OAPMetadata XSD variables.xsd - basic_measured_observation_base |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousMeasuredVariable](ContinuousMeasuredVariable.md) | A variable measured in-situ by a continuous autonomous sensor (e.g., temperature, salinity, conductivity, pressure from a deployed sonde or underway system). Use this class for generic measured variables that do not fall under a specific category (pH, TA, DIC, CO2, sediment). For those, use the type-specific subclass instead (e.g., ContinuousPHVariable). Set variable_type to "other", genesis to "measured", and sampling to "continuous". |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousCO2Variable](ContinuousCO2Variable.md) | CO2 continuous (sensor) measured variable (xCO2/pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_continuous |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousDICVariable](ContinuousDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from continuous autonomous sensor. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousPHVariable](ContinuousPHVariable.md) | pH measured variable from continuous autonomous sensor |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousPhysiologicalVariable](ContinuousPhysiologicalVariable.md) | Physiological response variable from continuous autonomous field sensors (e.g., respiration rates from deployed oxygen consumption monitors, heart rate from bio-loggers). |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousSedimentVariable](ContinuousSedimentVariable.md) | Measured sediment variable collected from continuous autonomous sensor |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ContinuousTAVariable](ContinuousTAVariable.md) | Total Alkalinity (TA) measured variable from continuous autonomous sensor |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteMeasuredVariable](DiscreteMeasuredVariable.md) | A variable measured in-situ from discrete water samples (e.g., bottle samples analyzed in a lab or shipboard). Use this class for generic measured variables that do not fall under a specific category (pH, TA, DIC, CO2, sediment, HPLC). For those, use the type-specific subclass instead (e.g., DiscretePHVariable). Set variable_type to "other", genesis to "measured", and sampling to "discrete". |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteCO2Variable](DiscreteCO2Variable.md) | CO2 discrete (bottle) measured variable (pCO2/fCO2). Reference: OAPMetadata XSD variables.xsd - co2_discrete |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteDICVariable](DiscreteDICVariable.md) | Dissolved Inorganic Carbon (DIC) measured variable from discrete bottle samples. Uses CRM-calibrated instrument and includes sample preservation information. Reference: OAPMetadata XSD variables.xsd - DIC_measured |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscretePHVariable](DiscretePHVariable.md) | pH measured variable with dye-based spectrophotometric measurement. Reference: OAPMetadata XSD variables.xsd - pH_measured |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscretePhysiologicalVariable](DiscretePhysiologicalVariable.md) | Physiological response variable from discrete field samples (e.g., organism growth rates, calcification rates, gene expression from bottle or tissue samples collected in the field). |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteSedimentVariable](DiscreteSedimentVariable.md) | Measured sediment variable collected from discrete bottle samples |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DiscreteTAVariable](DiscreteTAVariable.md) | Total Alkalinity (TA) measured variable from discrete bottle samples |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[HPLCVariable](HPLCVariable.md) | HPLC (High-Performance Liquid Chromatography) measured variable for pigment analysis. Always measured, not calculated. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SocioeconomicVariable](SocioeconomicVariable.md) | Socioeconomic variable for social and economic data such as survey responses, ecosystem service valuations, or text analysis. A field variable: includes method_reference and measurement_researcher, but does NOT include QCFields, instrument details, or calibration. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[NonMeasuredVariable](NonMeasuredVariable.md) | A contextual or ancillary variable that is NOT directly measured or calculated by the project. Use for identifiers (Cruise_ID, Exp_ID), timestamps (Year_UTC, Time_UTC), coordinates (Latitude, Longitude), and any other data included in the dataset for context. Do NOT create a NonMeasuredVariable for quality control flag columns — instead, set dataset_variable_name_qc_flag on the parent measured or calculated variable that the flag relates to. variable_type must be "non_measured". |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ModelOutputVariable](ModelOutputVariable.md) | A variable output by a model simulation (e.g., air-sea CO2 flux, dissolved inorganic carbon, total alkalinity, pH, temperature, salinity from an OAE model run). Model outputs are produced by the simulation itself, so they carry none of the sampling, instrument, calibration or in-situ QC metadata that field-collected variables do — how the output was produced is described by the simulation configuration on the parent ModelOutputDataset. |
| [VerticalExtent](VerticalExtent.md) | The vertical extent of a place or structure in meters. |
| [VocabularyItemReference](VocabularyItemReference.md) | None |



## Slots

| Slot | Description |
| --- | --- |
| [accuracy](accuracy.md) | Accuracy of the instrument measurements. |
| [additional_details](additional_details.md) | Open text area to include additional information. These may include information for sediment processes data, biological data, or any other required information if not included in the main metadata or data files. See [General Guidelines for Your Data](https://www.carbontosea.org/oae-data-protocol/1-0-0/#general-guidelines-for-your-data) for relevant sections of your data. Additional informational files, such as digitized laboratory notebooks, blogs, etc., may be linked here. |
| [affiliation](affiliation.md) | Institutional affiliation of the investigator. |
| [agency_contact](agency_contact.md) | The point of contact at the permitting agency. |
| [alkalinity_dosing_effluent_density](alkalinity_dosing_effluent_density.md) | Fixed density or provide link/source to effluent density data if applicable. Please include whether density is directly measured or a derived value. If this is a variable included with your data, please note so here as 'alkalinity dosing effluent density is provided as a variable' and use 'dosing_effluent_density' for your column header name. |
| [alkalinity_feedstock](alkalinity_feedstock.md) | Examples may include: olivine, potassium hydroxide, magnesium hydroxide, lime, portlandite, calcium carbonate, anorthite, dolomite, periclase, brucite, magnesite, forsterite, sodium hydroxide, natrite, nahcolite, akermanite, akermanite, alunoakermanite, etc. See Controlled Vocabularies section for selected examples (this list is not exhaustive, you may need to include your unique feedstock). |
| [alkalinity_feedstock_co2_removal_potential](alkalinity_feedstock_co2_removal_potential.md) | Maximum CO₂ removal potential of a feedstock material. We recommend using an adjusted version of the Steinour equation (Gunning et al., 2010), which uses bulk elemental oxide composition to estimate the maximum CO₂ removal potential of a feedstock material. The calculation output is in the form of kg of CO₂ per tonne of feedstock and represents the quantitative hypothetical potential of the material to capture CO₂ as bicarbonate or carbonate. See Isometric's CO2 removal potential module for details. |
| [alkalinity_feedstock_custom](alkalinity_feedstock_custom.md) | Custom description of alkalinity feedstock when using a feedstock type not listed in the controlled vocabulary. |
| [alkalinity_feedstock_description](alkalinity_feedstock_description.md) | Information such as feedstock source, characteristics, impurities, dilution prior to dosing, and concentration. For feedstock other than NaOH: trace metal composition and particulate grain size. Any variable information must be provided in the dosing data file, in this case include the data file and column header names here provided as variables. See [Intervention Data](https://www.carbontosea.org/oae-data-protocol/1-0-0/#intervention-data) for details. |
| [alkalinity_feedstock_form](alkalinity_feedstock_form.md) | The phase upon delivery to the ocean. See Controlled Vocabularies section for definitions. |
| [alkalinity_feedstock_processing](alkalinity_feedstock_processing.md) | Method(s) used to process the alkalinity feedstock. See Controlled Vocabularies section for definitions. |
| [alkalinity_feedstock_processing_custom](alkalinity_feedstock_processing_custom.md) | Custom description of alkalinity feedstock processing method when 'other' is selected in alkalinity_feedstock_processing. |
| [amount](amount.md) |  |
| [analyzing_instrument](analyzing_instrument.md) | Instrument used to analyze the water samples or measure the water body continuously. Instrument includes calibration information. |
| [analyzing_method](analyzing_method.md) | Additional information describing how the sample was analyzed. DOIs provided as applicable. |
| [appropriate_use_quality](appropriate_use_quality.md) | Climate quality is defined as measurements of quality sufficient to assess long term trends with a defined level of confidence. Weather quality is defined as measurements of quality sufficient to identify relative spatial patterns and short term variation. For more details, refer to Newton J.A., Feely R. A., Jewett E. B., Williamson P. & Mathis J., 2015. Global Ocean Acidification Observing Network: Requirements and Governance Plan. Second Edition, GOA-ON, http://www.goa-on.org/docs/GOA-ON_plan_print.pdf. |
| [approval_document](approval_document.md) | Filename(s), links and/or DOIs to access files of permitting documents, separated by commas |
| [arrangement](arrangement.md) | The grid arrangement of orthogonal physical quantities (e.g., Arakawa A, Arakawa B, Arakawa C). |
| [atmospheric_forcing](atmospheric_forcing.md) | Atmospheric forcing data source(s). |
| [atmospheric_pressure_sensor](atmospheric_pressure_sensor.md) | Atmospheric pressure sensor. |
| [author_list_for_citation](author_list_for_citation.md) | Author list in the format of Lastname1, Firstname1 Middlename1; Lastname2, Firstname2 Middlename2; ... |
| [bathymetry](bathymetry.md) | Bathymetry data source(s). |
| [biological_subject](biological_subject.md) | Taxonomy (species, genus, or community) being studied (e.g., Crassostrea gigas, coral reef community). |
| [blank_correction](blank_correction.md) | Whether the reported variables were corrected for blank, and if so, how they were corrected. |
| [boundary_conditions](boundary_conditions.md) | Boundary condition data source(s). |
| [box](box.md) | A bounding box defined by two corner points — the southwest (lower-left) corner followed by the northeast (upper-right) corner. Per science-on-schema.org, each point is written as `<latitude> <longitude>` in decimal degrees (WGS 84), with all four values space-separated: `"<minLat> <minLon> <maxLat> <maxLon>"`. Example: `"39.3280 120.1633 40.445 123.7878"`. See https://github.com/ESIPFed/science-on-schema.org/blob/main/guides/Dataset.md#spatial-coverage |
| [calculation_method_and_parameters](calculation_method_and_parameters.md) | Information about how the variable was calculated and the parameters used in calculation, e.g.: Calculation software = CO2SYSv1 (MATLAB) Input variables = pH and DIC (column header names 'ph_t_insitu' and 'dic' in associated dataset file) Additional information = the dissociation constants of Lueker et al., 2000 for carbonic acid, etc. |
| [calculation_software_version](calculation_software_version.md) | Version of the software used to calculate reported values from raw values. |
| [calibration](calibration.md) | Calibration information for this instrument. |
| [calibration_certificates](calibration_certificates.md) | Information about calibration certificates. Ideally, the certificate should be made available in a PDF file with filename listed here. |
| [calibration_files](calibration_files.md) | A list of supplementary file names containing coefficients and techniques used to calibrate the instruments used in data collection. The named files can be found within the relevant documents folder accompanying the submitted data files. |
| [calibration_location](calibration_location.md) | Factory calibration, lab calibration, or field calibration. |
| [calibration_temperature](calibration_temperature.md) | Temperature at which calibration was performed. |
| [changes_to_evolution_of_permit_criteria](changes_to_evolution_of_permit_criteria.md) | e.g., changes of discharge pH and basis for changes |
| [codebase](codebase.md) | Link to model code repository. |
| [colocated_operations](colocated_operations.md) | A description is required if any nearby operations exist that may influence the waters over the time period covered by this data. This might be a nearby mCDR project, a facility that discharges water with different characteristics than the inflow (e.g., a desalination plant), frequent boating operations, etc. |
| [comment_type](comment_type.md) | The kind of consultation these comments came from. |
| [comments](comments.md) | Additional comments about the sensor. |
| [concentration](concentration.md) | Concentrations of the CO2 standard gases that are used to calibrate the CO2 sensor, e.g., 260, 350, 510ppm. |
| [concentration_basis](concentration_basis.md) | Whether measurements are expressed per unit volume or per unit mass (for DIC, TA, etc.) |
| [correction_description](correction_description.md) | Description of how the preservative effect was corrected for. |
| [correction_for_unpurified_dye](correction_for_unpurified_dye.md) | Correction method applied if dye was not purified. |
| [country](country.md) | The country in which the organization belongs. |
| [cpu_gpu_details](cpu_gpu_details.md) | Details about CPU/GPU hardware or link to specifications. |
| [crm_batch_number](crm_batch_number.md) | Batch number of the Certified Reference Material. |
| [crm_manufacturer](crm_manufacturer.md) | Manufacturer of the Certified Reference Material (e.g., Scripps, JAMSTEC). |
| [curve_fitting_method](curve_fitting_method.md) | Curve fitting method used to determine the alkalinity. |
| [data_access_date](data_access_date.md) | The date by when this dataset will be openly available on a public repository. Only used when data_accessibility is scheduled_access; leave empty otherwise. |
| [data_access_link](data_access_link.md) | URL to access this dataset, if it is already archived or published elsewhere. DOIs are preferred if available (e.g., https://doi.org/10.25921/xxxx-xxx). Required for open access, optional otherwise. |
| [data_accessibility](data_accessibility.md) | Level of access to this dataset. Open Access data are freely available now, without restriction. Conditional Access data are available upon request, subject to review. Scheduled Access data will become openly available after a specified date; choose it for any data that are not openly available yet. |
| [data_conflicts_and_unreported_data](data_conflicts_and_unreported_data.md) | If data exist that are or have been used by the project but are not provided due to conflicts (e.g., geopolitical or other), data availability (e.g., a dataset is no longer available), it may be noted here. |
| [data_product_type](data_product_type.md) | One of the three choices: (a) Originally collected dataset (e.g., a dataset collected from a research cruise or laboratory experiment), (b) Data compilation product (e.g., SOCAT, GLODAP), or (c) Derived product (e.g., gridded products, or model output). |
| [data_submitter](data_submitter.md) | Information about the individual submitting the dataset(s), including contact information |
| [dataset_type](dataset_type.md) | Selected controlled vocabularies for data types relevant to mCDR have been referenced from NASA's SeaBASS metadata system and are provided below, for additional data types of optical characteristics see the [SeaBASS controlled definitions list](https://seabass.gsfc.nasa.gov/wiki/metadataheaders#data_type). Additional data types have been included to meet the needs of mCDR field projects. |
| [dataset_type_custom](dataset_type_custom.md) | Custom "data type" when an appropriate value is not found in the controlled vocabulary list for mCDR Data Type and the corresponding `data_type` field is set to "other". |
| [dataset_variable_name](dataset_variable_name.md) | The name for the variable as it is identified in the dataset data file. This could be the column header in a CSV or the variable name in a NetCDF file. Standard common recommended column header names can be found in protocol documentation [here](https://www.carbontosea.org/oae-data-protocol/1-0-0/#column-header-name). |
| [dataset_variable_name_qc_flag](dataset_variable_name_qc_flag.md) | If applicable, the column header name used for the quality control flag corresponding to this variable. |
| [dataset_variable_name_raw](dataset_variable_name_raw.md) | If applicable, the column header name used for the raw data corresponding to this variable. |
| [datasets](datasets.md) |  |
| [description](description.md) | A narrative description of the thing. |
| [detector_type](detector_type.md) | Type of the CO2 gas detector (E.g., Infrared) |
| [dosing_delivery_type](dosing_delivery_type.md) | Type of dosing delivery method. See Controlled Vocabularies for definitions. |
| [dosing_depth](dosing_depth.md) | Depth in meters. If this is variable, please include the schedule of depth changes and depths, or as a vector in meters with the data. |
| [dosing_description](dosing_description.md) | Please be descriptive. Information about the dosing mechanism must be included (outflow from pipe, diffuser, doser, manual placement) E.g., outflow from existing facility pipe directly to ocean, manual riverine introduction, coastal distribution at three separate 30 meter long sections, pier-based diffuser to intercoastal bay, distributed from stationary barge 10 miles offshore. |
| [dosing_dispersal_hydrologic_location](dosing_dispersal_hydrologic_location.md) | Descriptive dosing location |
| [dosing_location](dosing_location.md) | Provide latitude and longitude in decimal degrees. Depending on your method of dispersal, this information may be provided as a point source, vector, or bounding box. If provided as a vector, the latitude and longitude values should be included in the dosing data file. |
| [dosing_location_file](dosing_location_file.md) | Exact filename, URL and/or DOI to access the location file. Format should be one of GeoJSON or Shapefile. |
| [dosing_regimen](dosing_regimen.md) | A human readable summary description of the dosing regimen / frequency. Exact details must be provided in the corresponding dosing file with exact timestamps for dosing on/off schedule. |
| [drying_method](drying_method.md) | Method used to dry the gas stream for marine air measurements. |
| [dye_correction_method](dye_correction_method.md) | Method used to correct for dye effects. |
| [dye_purified](dye_purified.md) | Whether the dye has been purified. |
| [email](email.md) | Contact email address. |
| [end_date](end_date.md) |  |
| [end_datetime](end_datetime.md) | End date and time of experiment in UTC ISO-8601 |
| [equilibration](equilibration.md) | Whether the feedstock was pre-equilibrated or unequilibrated |
| [equilibrator](equilibrator.md) | Equilibrator used for CO2 measurement. |
| [equilibrator_pressure_sensor](equilibrator_pressure_sensor.md) | Pressure sensor for the equilibrator. |
| [equilibrator_temperature_sensor](equilibrator_temperature_sensor.md) | Temperature sensor for the equilibrator. |
| [equilibrator_type](equilibrator_type.md) | Type of the equilibrator for the CO2 measurement. |
| [experiment_id](experiment_id.md) | The experiment to which the data belong. Any naming convention that produces a unique ID is usable. The recommended naming convention is: Project ID + Experiment type + Optional numerical indicator to differentiate between various experiments of the same type for a project. A two digit consecutive number beginning with 01 Letters, numbers, hyphens (`-`) and underscores (`_`) only, starting with a letter or number, up to 64 characters. |
| [experiment_leads](experiment_leads.md) | Provide details for each experiment lead / principal investigator (PI) including: Name, institutional information (name, address), phone, email, ID type (e.g., ORCID, etc), researcher ID, and role. |
| [experiment_type_custom](experiment_type_custom.md) | A short label or description of the experiment type, for experiments whose `experiment_types` include "other". |
| [experiment_types](experiment_types.md) | The type(s) of mCDR experiment conducted. See Controlled Vocabularies section for definitions. |
| [experiments](experiments.md) |  |
| [fair_use_data_request](fair_use_data_request.md) | A statement from the data producer regarding how this dataset should be used. |
| [field_replicate_information](field_replicate_information.md) | Repetition of sample collection and measurement, e.g., triplicate samples. |
| [filenames](filenames.md) |  |
| [frequency](frequency.md) | How often the instrument was calibrated. |
| [funder](funder.md) |  |
| [funding](funding.md) | Include the name of the funder, funder country, project title, project ID, and the project start and end dates. If there is no funding source (e.g., in the case of commercial projects), leave this field empty. |
| [genesis](genesis.md) |  |
| [geo](geo.md) | Entities that have a somewhat fixed, physical extension. (imported from schema.org) |
| [grid_details](grid_details.md) | Details about the model grid(s). Use multiple entries for nested grid configurations. |
| [grid_geometry](grid_geometry.md) | Descriptive structure of the grid (e.g., latitude-longitude, unstructured triangular, tripolar). |
| [grid_name](grid_name.md) | Name of the grid (e.g., 'inner grid', 'L1', 'global'). |
| [grid_type](grid_type.md) | Role of this grid in a nested or multi-grid configuration. |
| [hardware_configuration](hardware_configuration.md) | Details about the computational hardware used for the simulation. |
| [headspace_gas_flow_rate](headspace_gas_flow_rate.md) | Flow rate (in L/min) of the gas from the equilibrator to the CO2 analyzer. |
| [headspace_volume](headspace_volume.md) | Volume (in mL) of headspace (water displaced in the flask plus volume of the tubing). |
| [horizontal_resolution_range](horizontal_resolution_range.md) | Description of horizontal resolution (e.g., '3.3 km', '1/12 degree'). |
| [hplc_lab](hplc_lab.md) | The name of the lab where the HPLC analysis was run (e.g., 'NASA_GSFC' |
| [hplc_lab_technician](hplc_lab_technician.md) | Name and contact information for HPLC technician. |
| [identifier](identifier.md) | A unique identifier for the thing |
| [identifier_type](identifier_type.md) | Type of Researcher ID (e.g., ORCID, ResearcherID). |
| [initial_conditions](initial_conditions.md) | Initial condition data source(s). |
| [input_details](input_details.md) | Details about input data sources used to drive the model on this grid. |
| [instrument_type](instrument_type.md) | Type of instrument used to analyze samples or measure continuously. |
| [instrument_type_custom](instrument_type_custom.md) |  |
| [is_derived_value](is_derived_value.md) | Indicates that the field in question is a derived value as opposed to one measured directly. |
| [is_provided_as_a_file](is_provided_as_a_file.md) | Indicates that the field in question is provided as a file. The value used here is intended to be a summary range or general area of coverage. |
| [last_calibration_date](last_calibration_date.md) | Date and time of most recent calibration in UTC. |
| [latitude](latitude.md) | Latitude in decimal degrees of a location. For example 37.42242 (WGS 84). |
| [license](license.md) | Link a Dataset to its license to document legal constraints by adding a schema:license property. The guide recommends providing a URL that unambiguously identifies a specific version of the license used, but for many licenses it is hard to determine what that URL should be. Thus, we recommend that the license URL be drawn from the [SPDX license list](https://spdx.org/licenses/), which provides a curated list of licenses and their properties that is well maintained. For each SPDX entry, SPDX provides a canonical URL for the license (e.g., http://spdx.org/licenses/CC0-1.0), a unique licenseId (e.g., CC0-1.0), and other metadata about the license. |
| [life_stage](life_stage.md) | Life stage of the organism at time of measurement. |
| [life_stage_custom](life_stage_custom.md) | Custom life stage description when "other" is selected. |
| [line](line.md) | A line is a point-to-point path consisting of two or more points. A line is expressed as a series of two or more point objects separated by space. |
| [location](location.md) | Location of the sensor. |
| [location_and_height](location_and_height.md) | Location and height of the marine air intake. |
| [long_name](long_name.md) | Full descriptive name of the variable. |
| [longitude](longitude.md) | Longitude in decimal degrees of a location. For example -122.08585 (WGS 84). |
| [machine](machine.md) | Name of the machine or cluster (e.g., 'Perlmutter'). |
| [manufacturer](manufacturer.md) | Manufacturer name of the instrument. |
| [marine_air_measurement](marine_air_measurement.md) | Information about CO2 measurements in marine air. |
| [max_depth_in_m](max_depth_in_m.md) | Maximum depth of observation in meters. Use negative numbers for depths below sea level. |
| [max_height_in_m](max_height_in_m.md) | Maximum height of observation (in meters) for above ground aerial coverage. |
| [mcdr_forcing_description](mcdr_forcing_description.md) | Description of the mCDR forcing applied in the simulation (e.g., the alkalinity perturbation). Required when simulation_type is "perturbation". |
| [mcdr_pathway](mcdr_pathway.md) | The Marine Carbon Dioxide Removal (MCDR) pathway being studied. |
| [measured](measured.md) | Whether CO2 in marine air was measured. |
| [measurement_frequency](measurement_frequency.md) | How often measurements are taken, e.g., every 140 seconds except during calibration. |
| [measurement_interval](measurement_interval.md) | How often marine air CO2 is measured, e.g., 5 readings in a group every 5 hours. |
| [measurement_researcher](measurement_researcher.md) | The name of the PI whose research team measured or derived this parameter. |
| [measurement_temperature](measurement_temperature.md) | Temperature at which pH was measured. |
| [memory](memory.md) | Memory available (e.g., '512 GB DDR4'). |
| [metadata_builder_version](metadata_builder_version.md) | Version of the Metadata Builder that wrote the file, in the same form as schema_version. |
| [meteorological_and_tidal_data](meteorological_and_tidal_data.md) | Include links to relevant open datasets if referenced in the experiment but not provided in the submission. |
| [method_reference](method_reference.md) | Citation or reference for the calibration method. |
| [min_depth_in_m](min_depth_in_m.md) | Minimum depth of observation in meters. Use negative numbers for depths below sea level. |
| [min_height_in_m](min_height_in_m.md) | Minimum height of observation (in meters) for above ground aerial coverage. |
| [missing_value_indicators](missing_value_indicators.md) | The indicator used to represent missing values in the data file, e.g., -999, NaN, etc. |
| [model](model.md) | Model number or name of the instrument. |
| [model_component_type](model_component_type.md) | The type of model component (physics, BGC/ecosystem, or other). |
| [model_component_type_custom](model_component_type_custom.md) |  |
| [model_components](model_components.md) | Components of the model (e.g., physics, biogeochemistry). |
| [model_configuration](model_configuration.md) | Links to model configuration files or documentation. |
| [n_nodes](n_nodes.md) | Number of nodes in the grid (for unstructured grids). |
| [n_x](n_x.md) | Number of grid points in the x-direction. |
| [n_y](n_y.md) | Number of grid points in the y-direction. |
| [n_z](n_z.md) | Number of vertical coordinate levels. |
| [name](name.md) | A human-readable name for the thing. |
| [number_of_nonzero_standards](number_of_nonzero_standards.md) | How many non-zero gas standards were used for the calibration. |
| [observation_type](observation_type.md) |  |
| [operating_system](operating_system.md) | Operating system used (e.g., 'Linux'). |
| [other_detailed_information](other_detailed_information.md) | Any additional information about this variable. |
| [output_frequency](output_frequency.md) | Frequency of model output (e.g., 'hourly mean', 'daily mean'). |
| [owner](owner.md) | Institution that owns the platform. |
| [parallelization](parallelization.md) | Parallelization details (e.g., '3 nodes, 108 ntasks per node'). |
| [pco2_reported_temperature](pco2_reported_temperature.md) | In Celsius. The input could be a constant temperature value, or something like, in-situ temperature, temperature of analysis, etc. |
| [permit_id](permit_id.md) | The unique identifier or number associated with this permit. |
| [permit_type](permit_type.md) | The category of permit (E.g., experimental permit, commercial permit) |
| [permits](permits.md) | Associated permit number(s). |
| [permitting_authority](permitting_authority.md) | The group that issued the permit. |
| [ph_of_standards](ph_of_standards.md) | pH values of the calibration standards used. |
| [ph_reported_temperature](ph_reported_temperature.md) | The input could be a constant temperature value, or something like, in-situ temperature, temperature of analysis, etc. |
| [phone](phone.md) | Contact phone number. |
| [physical_site_description](physical_site_description.md) | Provide information to help characterize the field site and provide context when interpreting the data. For example, descriptions of tidal patterns, climatological conditions, notable geological characteristics, the geographical and marine setting (coastal, intertidal, island region, sheltered environment), and characteristic meteorological events. If possible based on the file type of this submission, please include useful maps or figures here. Links to relevant datasets, cruise reports, etc may be provided here. |
| [platform_id](platform_id.md) | Synonymous with glider ID, cruise ID. A unique name assigned to oceanographic assets such as buoys, moorings, floats, drifters, towed vehicles like the Scanfish or StingRay. This is synonymous with the BCO-DMO “platform” parameter (https://www.bco-dmo.org/parameter/932), NERC “platform type” term (https://vocab.nerc.ac.uk/collection/W06/current/CLSS0001/), and the “platform_id” term within the Climate and Forecast (CF) metadata conventions (https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html). e.g., ICES platform code (e.g., 33RO). |
| [platform_info](platform_info.md) |  |
| [platform_type](platform_type.md) | For Platform Type definitions, see: https://vocab.nerc.ac.uk/collection/L06/current/ |
| [precision](precision.md) | Precision of the instrument measurements. |
| [preservative](preservative.md) | As described, e.g., Mercury Chloride. |
| [previous_or_ongoing_colocated_research](previous_or_ongoing_colocated_research.md) | This field is required for co-located operations that potentially impact the project results. If previous or on-going mCDR field operations have occurred in the study domain by any project developer, they may be mentioned here either as a description, and/or if a reference to the study exists in the form of a data set, publication, etc, the DOI or other identifying information should be provided. Please provide direct links to data when available. |
| [processing_code](processing_code.md) | If applicable, link to any code for processing of raw forcing and input data listed in the fields above. |
| [processing_of_input_data](processing_of_input_data.md) | Narrative description of any processing applied to input data before use in the model. |
| [project](project.md) |  |
| [project_id](project_id.md) | The project to which the submitted data belong. A unique project identifier that can be used to link project data across data submissions, and link baseline data to intervention data, for example. If no Project ID has been assigned, one may be generated by combining: lead organizer surname and first initial or company, a unique date, and location. Any method that creates a unique ID that will link all project data is acceptable. Letters, numbers, hyphens (`-`) and underscores (`_`) only, starting with a letter or number, up to 64 characters. |
| [project_leads](project_leads.md) | Provide details for each project lead / principal investigator (PI) including: Name, institutional information (name, address), phone, email, ID type (e.g., ORCID, etc), researcher ID, and role. |
| [protocol_version](protocol_version.md) | Version of the OAE Data Management Protocol the schema is based on. |
| [public_comments](public_comments.md) | Public comment documents, each with a link or DOI and an optional description. Please group/concatenate all public comments associated with a specific consultation (e.g., for permitting, non-mandated consultations on a specific topic, or informal public input such as unsolicited comments and media attention) into a single document if possible, and link to it here. |
| [qc_flag_scheme](qc_flag_scheme.md) | Describe what the quality control flags stand for, e.g., 0 = interpolated or calculated data 1 = not evaluated/quality unknown 2 = acceptable 3 = questionable 4 = known bad 6 = median of replicates 9 = missing value" |
| [qc_researcher](qc_researcher.md) | The name of the PI whose research team QCed this parameter. |
| [qc_researcher_institution](qc_researcher_institution.md) | The institution of the PI whose research team QCed this parameter. |
| [qc_steps_taken](qc_steps_taken.md) | Describe what QC steps have been taken to improve the quality of the data (e.g., DOI, software and settings used, outlier removal, etc.). If quality control procedures are described in a separate document uploaded with the data, provide the name of the document here. |
| [quantitative_or_qualitative](quantitative_or_qualitative.md) | Whether this variable captures quantitative (numerical) or qualitative (categorical/textual) data. |
| [raw_data_calculation_method](raw_data_calculation_method.md) | The method used to calculate reported values from raw sensor data. |
| [references](references.md) | Links or DOIs to any reference(s) relevant to the model components/development, specific model configuration, model validation etc. |
| [region](region.md) | Region covered by the grid. |
| [related_links](related_links.md) | Links to websites or documents related to the external research project. |
| [resolution](resolution.md) | Resolution of the CO2 sensor. |
| [river_sediment_flux_details](river_sediment_flux_details.md) | River and/or sediment flux data source(s). |
| [role](role.md) | Role of the investigator in the experiment (e.g., chief scientist, data submitter). |
| [sample_preservation](sample_preservation.md) | How the samples were preserved for analysis. |
| [sampling](sampling.md) |  |
| [sampling_instrument_type](sampling_instrument_type.md) |  |
| [sampling_instrument_type_custom](sampling_instrument_type_custom.md) |  |
| [sampling_method](sampling_method.md) | Method used to collect samples. |
| [schema_class](schema_class.md) | The schema class name for this variable (e.g., "DiscretePHVariable"). Auto-populated by the metadata builder. |
| [schema_version](schema_version.md) | Version of the OAE Data Schema the file follows, such as 0.7.0, numbered separately from protocol_version. A file built from an unreleased commit reads 0.7.0+dev.3c014f73: the last release, then the commit. |
| [sea_names](sea_names.md) | Names of the seas where the data collection takes place, See Controlled Vocabularies section for definitions. |
| [seawater_intake_depth](seawater_intake_depth.md) | Water depth of the seawater intake. |
| [seawater_intake_location](seawater_intake_location.md) | Whereabouts of the seawater intake. |
| [seawater_volume](seawater_volume.md) | Volume (in mL) of seawater in the flask. |
| [sediment_sampling_depth](sediment_sampling_depth.md) | Depth that sediment was collected below sediment surface. If provided as a variable (recommended), please list the column header name here. |
| [sediment_sampling_water_depth](sediment_sampling_water_depth.md) | Water depth where sediment was collected. If provided as a variable (recommended), please list the column header name here. |
| [sediment_type](sediment_type.md) | e.g., mud, sand, etc. |
| [serial_number](serial_number.md) | Serial number of the instrument. |
| [simulation_type](simulation_type.md) | The type(s) of model simulation (e.g., counterfactual, perturbation, or both). |
| [social_context_site_description](social_context_site_description.md) | Details may include: - Commercial, recreational, ecological, and cultural uses of study site - Industrial site history - Demographics of site area - Notable events that may impact local sentiment to mCDR (for example: site had significant toxic spill in past decade, local positive support for offshore wind farming, frequent HAB site) -Ecologically protected species, economically significant operations in the marine environment - In study areas with nearby state or federal jurisdiction borders, potential conflicts with other countries or permits from foreign governments should be described. - Links to relevant social science surveys, engaged community groups, etc. |
| [social_research_conducted_to_date](social_research_conducted_to_date.md) | A description of any social research conducted to date. If provided as a separate file, list filename here. Information may include: - Description of Community engagement research approach conducted and results - Stakeholder mapping method and link to output |
| [social_study_site_characterization](social_study_site_characterization.md) | Time period and location description for the social study (e.g., "2023-2024, coastal communities in Maine, USA"). |
| [social_study_type](social_study_type.md) | The type of social science study this variable comes from. |
| [social_study_type_custom](social_study_type_custom.md) | Custom study type description when "other" is selected. |
| [spatial_coverage](spatial_coverage.md) | Latitude/longitude bounds of project site (e.g., boundary domain of observations or relevant activities), expressed as a schema.org GeoShape bounding box. |
| [species_identification_code](species_identification_code.md) | Species reference code from a taxonomic database (e.g., WoRMS AphiaID 140656, ITIS TSN 79861). |
| [spin_up_protocol](spin_up_protocol.md) | Description of the model spin-up process. |
| [standard_gas_info](standard_gas_info.md) | Standard gases used for calibration. |
| [standard_identifier](standard_identifier.md) | A term from a community vocabulary that identifies this variable. CF standard names (NERC P07) are recommended. |
| [standard_type_and_production](standard_type_and_production.md) | Details on the standard (e.g., type of dye used) and how or where it was produced. |
| [standard_used](standard_used.md) | Type of standard used to calibrate the pH measurement. |
| [standard_used_custom](standard_used_custom.md) | Name of the standard used, when it is not in the list. |
| [start_date](start_date.md) |  |
| [start_datetime](start_datetime.md) | Start date and time of experiment in UTC ISO-8601 |
| [storage](storage.md) | Storage available (e.g., '44 PB'). |
| [storage_method](storage_method.md) | How the samples were stored before the measurement. |
| [taxonomic_code_system](taxonomic_code_system.md) | Which taxonomic code system the identification code refers to. |
| [technique_description](technique_description.md) | Details of the calibration technique used. |
| [temperature_correction_method](temperature_correction_method.md) | Method used to correct pH for temperature. |
| [temporal_coverage](temporal_coverage.md) | Start date and end date (if known) of the project in ISO-8601 interval format (YYYY-MM-DD/YYY-MM-DD). If the end date is not known, use open-ended format YYYY-MM-DD/.. |
| [term](term.md) |  |
| [tidal_forcing](tidal_forcing.md) | Tidal forcing data source(s). |
| [time_period](time_period.md) | The time period during which the permit will be applicable, or expected duration of the permit. |
| [time_stepping_scheme](time_stepping_scheme.md) | Time-stepping method and time step used in the simulation. |
| [titration_cell_type](titration_cell_type.md) | Whether the titration cell is open or closed. |
| [titration_type](titration_type.md) | Type of the titration used to determine alkalinity. |
| [traceability_to_wmo_standards](traceability_to_wmo_standards.md) | Information about traceability of standard gases to WMO standards. |
| [tracer_concentration](tracer_concentration.md) | Fixed concentration or provide link/source to tracer concentration separately in the dosing file. Please include whether concentration is directly measured or a derived value. If this is a variable included with your data, please note so here as 'tracer concentration provided as a variable' and use 'tracer_concentration' for your column header name. |
| [tracer_details](tracer_details.md) | state the kind of tracer used (e.g. rhodamine, or a specific gas) |
| [tracer_form](tracer_form.md) | The form of tracer upon delivery to the ocean (e.g. gas or dye-release) |
| [tracer_form_custom](tracer_form_custom.md) | If "other" was selected for Tracer Form, please specify the custom tracer form here. |
| [uncertainty](uncertainty.md) | It is recommended to provide uncertainty for each data point in the data file. Else provide a single value representative of the dataset. If uncertainty is provided as a variable, please list the column header name here. |
| [uncertainty_definition](uncertainty_definition.md) | A description of the uncertainties involved in this method. |
| [unit](unit.md) |  |
| [units](units.md) | Unit of measurement for this variable. |
| [uri](uri.md) |  |
| [url](url.md) | The URL of the linked resource. |
| [variable_type](variable_type.md) | High-level classification of the variable. Determines which standard identifiers are available and, combined with genesis and sampling, which schema class to use. |
| [variables](variables.md) | The variables in this dataset, each with its own metadata. |
| [vented](vented.md) | Is the equilibrator vented or not? |
| [version](version.md) | Release version of the model component. |
| [vertical_coordinate_type](vertical_coordinate_type.md) | The vertical grid coordinate type (e.g. z-coordinate, z*-coordinate, terrain-following coordinate, isopycnal coordinate) |
| [vertical_coverage](vertical_coverage.md) | Minimum and maximum depths of observation in meters. |
| [vertical_resolution_range](vertical_resolution_range.md) | Description of vertical resolution (e.g., 'Max. 4 m near surface, stretching to 500 m at depth'). |
| [volume](volume.md) | The total volume (in liters) of the CO2 equilibrator. |
| [water_flow_rate](water_flow_rate.md) | Flow rate (in L/min) of the flow through seawater. |
| [water_vapor_correction_method](water_vapor_correction_method.md) | How the water vapor pressure inside the equilibrator was determined. |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [AlkalinityFeedstockForm](AlkalinityFeedstockForm.md) | Physical form of the alkalinity feedstock upon ocean delivery |
| [AlkalinityFeedstockProcessing](AlkalinityFeedstockProcessing.md) | Methods used to process alkalinity feedstock |
| [AnalyzingInstrumentType](AnalyzingInstrumentType.md) |  |
| [AppropriateUseQuality](AppropriateUseQuality.md) |  |
| [CalibrationLocation](CalibrationLocation.md) | Where the calibration was performed. |
| [ConcentrationBasis](ConcentrationBasis.md) | Whether concentration measurements are expressed per unit volume or per unit mass. |
| [DataAccessibility](DataAccessibility.md) | Level of access to a dataset. |
| [DataProductType](DataProductType.md) |  |
| [DatasetType](DatasetType.md) | Type of dataset being submitted. This usually |
| [DosingDeliveryType](DosingDeliveryType.md) | Types of dosing delivery methods |
| [EquilibrationStatus](EquilibrationStatus.md) | Equilibration status of the alkalinity feedstock |
| [ExperimentType](ExperimentType.md) | Types of mCDR experiments |
| [FeedstockType](FeedstockType.md) | Types of materials used for alkalinity addition, as sourced from NCEI's OCADS controlled vocabulary: https://www.ncei.noaa.gov/access/ocean-carbon-acidification-data-system/vocabularies/alkalinization-types.html |
| [GenesisType](GenesisType.md) |  |
| [GridType](GridType.md) | Type of grid in a multi-grid or nested model configuration |
| [HydrologicLocation](HydrologicLocation.md) | Hydrologic location types for dosing |
| [LifeStage](LifeStage.md) | Life stage of the biological subject. |
| [MassConcentrationUnit](MassConcentrationUnit.md) |  |
| [MCDRPathway](MCDRPathway.md) | Type of marine Carbon Dioxide Removal (mCDR) pathways. |
| [ModelComponentType](ModelComponentType.md) | Type of model component |
| [ModelVariableType](ModelVariableType.md) | Classification of a variable output by a model simulation. Used in place of VariableType on ModelOutputVariable. Model output covers a different set of quantities than field measurement (velocities and fluxes rather than sampling-based observations), so this enum is different than VariableType. |
| [ObservationType](ObservationType.md) |  |
| [PHCalibrationStandard](PHCalibrationStandard.md) | Standard used to calibrate a pH measurement. |
| [PlatformType](PlatformType.md) | Platform categories from the SeaVoX L06 vocabulary. |
| [ProtocolVersion](ProtocolVersion.md) | Versions of the OAE Data Management Protocol this schema can follow. |
| [PublicCommentType](PublicCommentType.md) |  |
| [QuantitativeQualitative](QuantitativeQualitative.md) | Whether the socioeconomic data is quantitative or qualitative. |
| [ResearcherIDType](ResearcherIDType.md) |  |
| [SamplingInstrumentType](SamplingInstrumentType.md) |  |
| [SamplingType](SamplingType.md) |  |
| [SeaNames](SeaNames.md) | Sea areas from the SeaDataNet C16 vocabulary. |
| [SimulationType](SimulationType.md) | Type of model simulation dataset |
| [SocialStudyType](SocialStudyType.md) | Type of social study conducted. |
| [TaxonomicCodeSystem](TaxonomicCodeSystem.md) | Taxonomic code system used for species identification. |
| [TitrationCellType](TitrationCellType.md) |  |
| [TracerForm](TracerForm.md) | Forms of tracer used in tracer studies |
| [VariableType](VariableType.md) | High-level classification of the variable. Determines which schema class to use in combination with genesis (measured/calculated) and sampling (discrete/continuous). |


## Types

| Type | Description |
| --- | --- |
| [Boolean](Boolean.md) | A binary (true or false) value |
| [Curie](Curie.md) | a compact URI |
| [Date](Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](Datetime.md) | The combination of a date and time |
| [Decimal](Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal specification |
| [Doi](Doi.md) | A Digital Object Identifier (DOI) for a digital object such as a document, dataset, or software package. |
| [Double](Double.md) | A real number that conforms to the xsd:double specification |
| [Float](Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](Integer.md) | An integer |
| [Jsonpath](Jsonpath.md) | A string encoding a JSON Path. The value of the string MUST conform to JSON Point syntax and SHOULD dereference to zero or more valid objects within the current instance document when encoded in tree form. |
| [Jsonpointer](Jsonpointer.md) | A string encoding a JSON Pointer. The value of the string MUST conform to JSON Point syntax and SHOULD dereference to a valid object within the current instance document when encoded in tree form. |
| [Ncname](Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model. |
| [Objectidentifier](Objectidentifier.md) | A URI or CURIE that represents an object in the model. |
| [Sparqlpath](Sparqlpath.md) | A string encoding a SPARQL Property Path. The value of the string MUST conform to SPARQL syntax and SHOULD dereference to zero or more valid objects within the current instance document when encoded as RDF. |
| [String](String.md) | A character string |
| [Time](Time.md) | A time object represents a (local) time of day, independent of any particular day |
| [Uri](Uri.md) | a complete URI |
| [Uriorcurie](Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
