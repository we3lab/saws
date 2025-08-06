# Subsurface Lithology (litho)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | litho |
| *Dataset Title*                | Subsurface Lithology |
| *Institution(s)*               | USGS |
| *Date Accessed*                | 2025-07-07 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | custom |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://www.usgs.gov/data/generalized-lithology-conterminous-united-states |
| *Download Link*                | https://www.sciencebase.gov/catalog/file/get/598b471de4b09fa1cb0eacfd?f=__disk__35%2Fa3%2F45%2F35a3452eaa95b42a6693a5f9205fcd78af174636 |
| *Citation*                     | Anning, D.W. and Ator, S.W., 2017, Generalized lithology for the conterminous United States: U.S. Geological Survey data release, https://doi.org/10.5066/F7R78D4N. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| rocktype | rock type reference code | categorical | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Rock Type | rocktype | generalized lithologic classes (rocktypes) | categorical | - | all |


### Parameters
None

## Processing Steps
USGS has published a shapefile of generalized lithologic classes for the conterminous United States "as reassigned from the USGS state geologic map compilation." Here, we overlay the SAWS resolution boundaries over this map and identify the lithologic class that occupies a majority of each geographic unit. See below for a complete table of rock types.

| Rocktype Number | Rocktype Code | Short Rocktype Name | Full Rocktype Name |
|------------------------|---------------------------|----------------------------|---------------------------|
| 1 | CARB | Carbonate Rocks | Carbonate rocks such as limestone and dolostone. |
| 2 | CLAST_C | Coarse Clastic Sediments/Rocks | Clastic sediments/rocks primarily made of sands, gravels, cobbles, or larger clasts. |
| 3 | CLAST_F | Fine Clastic Sediemnts/Rocks | Clastic sediments/rocks primarily made of fine-grained materials such as shale, siltstone, claystone, mudstone, etc. |
| 4 | CLAST_U | Variable Clastic Sediments/Rocks | Clastic sediments/rocks of unknown or highly variable clast sizes. |
| 5 | EVAP | Evaporites | Evaporites or playas. |
| 6 | META | Metamorphic Rocks | Metamorphic rocks. |
| 7 | PLUT_OTH | Mafic Plutonic Igneous Rocks | Igneous, generally mafic, other less quartz-rich plutonic rocks. |
| 8 | PLUT_QTZ | Felsic Plutonic Igneous Rocks | Igneous, generally felsic, quartz-rich plutonic rocks. |
| 9 | VOLC_OTH | Mafic Volcanic Igneous Rocks | Igenous, generally mafic, volcanic rocks. |
| 10 | VOLC_QTZ | Felsic Volcanic Igneous Rocks | Igneous, generally felsic, quartz-rich volcanic rocks. |
| 11 | WATER | Water or Ice | Water or ice. |
| 12 | NONE | No Classification | No classification. | 
