# Aquifer Properties (aqprop)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | aqprop |
| *Dataset Title*                | Aquifer Properties |
| *Institution(s)*               | PNNL |
| *Date Accessed*                | 2025-06-18 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | grid05 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://data.msdlive.org/records/h2wjr-te507 |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/aquifer_properties.zip |
| *Citation*                     | Niazi, H., Watson, D., Hejazi, M., Yonkofski, C., Ferencz, S., Vernon, C., Graham, N., Wild, T., & Yoon, J. (2024). Global Geo-processed Data of Aquifer Properties by 0.5° Grid, Country and Water Basins. MultiSector Dynamics-Living, Intuitive, Value-adding, Environment. https://doi.org/10.57931/2484226 |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Porosty | soil porosity | continuous (0-1) | - |
| Aqfr_th | aquifer thickness | continuous (≥0) | m |
| Dpth_t_ | depth to groundwater | continuous (≥0) | m |
| Recharg | long-term annual averaged recharge rates | continuous (≥0) | m/year |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Porosity | porosity | soil porosity | continuous (0-1) | - | all |
| Aquifer Thickness | aquifer_thickness | aquifer thickness | continuous (≥0) | m | all |
| Depth to Groundwater | depth_to_groundwater | depth to groundwater | continuous (≥0) | m | all |
| Recharge Rate | recharge | long-term annual averaged recharge rates | continuous (≥0) | m/year | all |

### Parameters
None

## Processing Steps
Here, we use PNNL's Global Geo-processed Data of Aquifer Properties by 0.5° Grid, Country and Water Basins. This data provides gridded (0.5 x 0.5 degrees) estimates of soil porosity and permeability as well as aquifer thickness and depth to groundwater. We convert this gridded data to the SAWS resolutions using an areal-weighted averaging process. Null values are filled with the nearest non-null neighbor.
