# Disadvantaged Communities (cejst)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | cejst |
| *Dataset Title*                | Disadvantaged Communities |
| *Institution(s)*               | Climate Program Portal (formerly CEQ) |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | census |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://climateprogramportal.org/resource/climate-and-economic-justice-screening-tool-cejst/ |
| *Download Link*                | https://12cf57a2.delivery.rocketcdn.me/wp-content/uploads/2025/02/2.0-communities.xlsx |
| *Citation*                     | Climate Program Portal. Unofficial Climate and Economic Justice Screening Tool (CEJST) 2.0. (2025) https://climateprogramportal.org/resource/climate-and-economic-justice-screening-tool-cejst/ |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Identified as disadvantaged | boolean indicator of whether census tract is considered disadvantaged according to CEJST criteria | boolean (T/F) | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Percent Disadvantaged | pct_disadvantaged | percent of population classified as disadvantaged | continuous (0-1) | - | all |


### Parameters
None

## Processing Steps
The Climate and Economic Justice Screening Tool (CEJST) was initially established by CEQ in response to President Biden's Executive Order 14008, which established the Justice40 initiative. As of January 22, 2025, the tool is no longer available on the White House/CEQ website, but several groups have archived the underlying data, which we use here. 

The original tool classifies census tracts as disadvantaged based on indicators of burdens (e.g. climate change, health, housing, pollution, workforce, etc.):
    *A community is classified as disadvantaged if it is in a census tract that is (1) at or above the threshold for one or more environmental, climate, or other burdens, and (2) at or above the threshold for an associated socioeconomic burden. In addition, a census tract that is completely surrounded by disadvantaged communities and is at or above the 50% percentile for low income is also considered disadvantaged.*

Here, we use the most recent CEJST data to calculate the percent of a county's population classified as disadvantaged and then convert to the other SAWS resolutions using our areally weighted averaging transformation.
