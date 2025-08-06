# Reading a SAWS Dataset
The SAWS database is systematically structured to facilitate integrated use and visualization of underlying datasets. This document describes how to leverage that structure to properly interpret SAWS datasets and the associated metadata.

## Metadata
The metadata for each dataset is contained in a `.yaml` file in the dataset's directory. The table below describes what each element of the metadata file means:

| Metadata Element | Sub-Element | Description |
|------------------|-------------|-------------|
| dataset_title | | Human-readable title for the dataset |
| dataset_code | | Machine-readable reference code fo the dataset |
| dataset_level | | Machine- and human-readable integer representing this dataset's level within the SAWS database (1 or 2) |
| dataset_type | | Machine- and human-readable identifier representing the dataset type (standard - typical SAWS dataset available at all supported resolutions; fixed - only available for a fixed subset of supported resolutions; overlay - only available at custom non-SAWS-supported resolution, comes with its own geometric data) |
| dataset_category | | Higher level category used to sort datasets into more digestible groups |
| attributes | | Dictionary of attributes for this dataset, where keys represent machine-readable attribute codes |
| | title | Human-readable title for this attribute |
| | value_type | (numerical or categorical) Type of value that this attribute takes on |
| | categories | (list or None) Ordered list of categorical values this attribute can take on |
| | legend | Dictionary of parameters to use when creating figure legends for this attribute (colormap and label) |
| | description | Narrative description of attribute |
| | scale | Numerical scale that attribute falls on |
| | units | Units of attribute values |
| | applicable_parameters | List of parameter codes that are applicable for this attribute. If this element is not found in the metadata, it can be assumed that all parameters apply to the attribute. If set to an empty list, then no parameters apply to this attribute |
| | include_as_attribute | (only applicable for special attributes, see below) boolean indicator of whether a special attribute should be included as a traditional attribute in the Data Explorer/Map Builder sidebars (True), or whether it should just be used in the popup window (False) |
| parameters | | Dictionary of parameters for this dataset, where keys represent machine-readable parameter codes |
| | title | Human-readable title for this parameter |
| | type | (dropdown, radio, slider) Indicates the type of widget that should be used to select the parameter value |
| | opts | Dictionary of parameter options where keys are codes (how parameter value is represented in dataset column name) and values are titles (how parameter value should be represented in the GUI) |
| time | | Dictionary of time components for dataset where keys are the titles of the time component (e.g. Year, Month) and values are three-element tuples representing the first and last values and step size, respectively. For example 'Year' : (2020, 2040, 5) corresponds to a slider wit options (2020, 2025, 2030, 2035, 2040) labeled 'Year'. |
| available_resolutions | | List of resolution codes for which this dataset is available | 

## Data Files
Each SAWS dataset directory includes a folder called `data` which contain all of the available data files for that dataset. Data files are named in the format `[RESOLUTION CODE]-[DATASET CODE]` and are either provided in `.csv` format (for SAWS-supported resoultions) or `.geojson` (for custom resolutions). Files provided in custom resolutions (dataset type: overlay) are named with resolution code `overlay`.

Within each data file, you will find a geospatial unit identifier column (except for overlay datasets, that simply have a geometry column to identify different geographic units), and one or more feature columns. Each feature column represents a unique combination of the attribute, parameter, and time options available for the dataset. For example, our Population Projections dataset (code: `pop`) reports projected population under the 5 Shared Socioeconomic Pathways for the years 2020-2100 at five-year intervals, leaving us with attribute `Population`, parameter `Shared Socioeconomic Pathways` with options `SSP1`, `SSP2`, `SSP3`, `SSP4`, `SSP5`, and years `2020`, `2025`, `2030`, `2035`, ... , `2085`, `2090`, `2095`, `2100`. We use the column headers for each feature to indicate which combination of options the column represents in format `[ATTRIBUTE CODE]-[PARAMETER CODES]-[TIME CODES]` (Figure 1). For datasets that have multiple parameters, parameter codes are separated by an underscore (`_`). Time codes are formatted as `YYYY` for a year or `YYYY_MM` for a specific month within a year. Interpretations of attribute and parameter codes, as well as more information on data sourcing and processing, can be found in the `[DATASET CODE]-documentation.md` file within each dataset directory.

<p align="center">
<img width=600 src="/images/anatomy_of_column_header.png">
</p>
<p align="center">
Fig. 1 Anatomy of a SAWS feature column header. In this example, we see a feature called "withdrawals_mgd" that has three associated parameters with respective values "pc", "ir", and "ssp1", reported for the year 2020.
</p>

## Special Attributes
Some attribute codes in SAWS datasets have special meaning when being processed for use in the SAWS web application. These attributes start with the string `popup_` and are designated for use in building the popup window associated with that dataset. When a special attribute is listed in the metadata file with `include_as_attribute` equal to `True`, it should be treated as a standard attribute in addition to its special behavior. When `include_as_attribute == False`, it should not be included in the standard attribute dropdown list, but rather only be used with respect to its special behavior as follows:

| Attribute Code | Description | Behavior |
|----------------|-------------|----------|
| popup_name | sample name/site name | should be included as title for pop-up window when unit is clicked |
| popup_description | narrative description of sample value | should be included as normal text under pop-up window value |