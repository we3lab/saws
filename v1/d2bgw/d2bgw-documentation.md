# Depth to Brackish Groundwater (d2bgw)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | d2bgw |
| *Dataset Title*                | Depth to Brackish Groundwater |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | tdsprob, aqprop |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Depth | depth | median probable depth to brackish groundwater | continuous (0-3000) | ft | all |


### Parameters
None

## Processing Steps
We follow the same methods used in Adkins et al (2025) (under review) to estimate the median depth to brackish groundwater based on the USGS TDS exceedance probabilities provided in the `tdsprob` dataset:

Given the way these exceedance probabilities are defined, the three points in the 1000 mg/L TDS layer can be effectively treated as three points along a CDF of depth to brackish groundwater. If we assume that brackish groundwater cannot be found above the water table, then we can also use the `depth_to_groundwater` attribute of the `aqprop` dataset as a fourth point along the CDF where P = 0.

Under these assumptions, we parameterize a lognormal distribution for depth to brackish groundwater, implementing a piecewise function where lognormal fitting is infeasible, and backcalculate the distribution's median value. We cap depths at 3000 ft, as the USGS exceedance probabilities do not provide us with any information beyond that depth.
    
