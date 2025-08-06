# Social Vulnerability Index (svi)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | svi |
| *Dataset Title*                | Social Vulnerability Index |
| *Institution(s)*               | CDC/ATSDR |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | 2 years (paused in 2025) |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://www.atsdr.cdc.gov/place-health/php/svi/svi-interactive-map.html?CDC_AAref_Val=https://www.atsdr.cdc.gov/placeandhealth/svi/interactive_map.html |
| *Download Link*                | https://svi.cdc.gov/Documents/Data/2022/csv/states_counties/SVI_2022_US_county.csv |
| *Citation*                     | Centers for Disease Control and Prevention/ Agency for Toxic Substances and Disease Registry/ Geospatial Research, Analysis, and Services Program. CDC/ATSDR Social Vulnerability Index 2022 Database U.S. https://www.atsdr.cdc.gov/placeandhealth/svi/data_documentation_download.html |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| SPL_THEMES | overall sum of SVI series themes | continuous (≥0) | - |
| RPL_THEMES | overall percentile ranking of SPL_THEMES | continuous (0-1) | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Score | score | overall sum of SVI series themes | continuous (≥0) | - | all |
| Rank | rank | overall percentile ranking of SPL_THEMES | continuous (0-1) | - | all |


### Parameters
None

## Processing Steps
SVI Scores are pulled directly from the original database and filtered to only include points in CONUS.

*Note: Because the CDC reports SVI Scores for Connecticut county equivalents instead of counties, we assign each county the SVI Score of the county equivalent with which it is most closely aligned geographically (see table below).*

| geoid | planning region ID |
| ----- | ------------------ |
| 09001 | 09190              |
| 09003 | 09110              |
| 09005 | 09160              |
| 09007 | 09130              |
| 09009 | 09170              |
| 09011 | 09180              |
| 09013 | 09110              |
| 09015 | 09150              |

