# Drought Risk Index (dri)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | dri |
| *Dataset Title*                | Drought Risk Index |
| *Institution(s)*               | FEMA |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | continuous |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://hazards.fema.gov/nri/ |
| *Download Link*                | https://hazards.fema.gov/nri/Content/StaticDocuments/DataDownload//NRI_Table_Counties/NRI_Table_Counties.zip |
| *Citation*                     | Federal Emergency Management Agency. (2023). FEMA National Risk Index Data v 1.19.0 [Dataset]. Department of Homeland Security. https://hazards.fema.gov/nri/data-resources |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| DRGT_RISKV | Drought Risk Index value based on event likelihood and associated loss | continuous (≥0) | $ |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Drought Risk | drought_risk | Drought Risk Index value based on event likelihood and associated loss | continuous (≥0) | $/year | all |


### Parameters
None

## Processing Steps
Drought Risk Index values are pulled directly from FEMA's National Risk Index for Natural Hazards and filtered to only include points in CONUS.
