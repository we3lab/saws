# Proximity to Fault Line (faultprox)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | faultprox |
| *Dataset Title*                | Proximity to Fault Line |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | fault |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Distance | distance_to_fault | distance from centroid of geographic unit to nearest fault line | continuous (≥0) | km | all |


### Parameters
None

## Processing Steps
Here, we use the GeoPandas `.distance()` function to calculate the minimum distance between each geographic unit's centroid and its nearest fault line.
