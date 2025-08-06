# Proximity to Coastline (coastprox)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | coastprox |
| *Dataset Title*                | Proximity to Coastline |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | coast |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Distance | distance_to_coast | distance from centroid of geographic unit to nearest coastline | continuous (≥0) | km | all |


### Parameters
None

## Processing Steps
Here, we use the GeoPandas `.distance()` function to calculate the minimum distance between each geographic unit's centroid and its nearest coastline.
