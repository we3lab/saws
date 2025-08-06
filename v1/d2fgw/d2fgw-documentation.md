# Depth to Fresh Groundwater (d2fgw)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | d2fgw |
| *Dataset Title*                | Depth to Fresh Groundwater |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | aqprop |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Depth | depth | depth to fresh groundwater | continuous (≥0) | ft | all |


### Parameters
None

## Processing Steps
The `aqprop` dataset provides estimated depths to the water table in units of meters, which we simply convert to feet for ease of comparison to other datasets.
