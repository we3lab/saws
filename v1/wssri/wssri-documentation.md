# Water Supply Sustainability Risk Index (wssri)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | wssri |
| *Dataset Title*                | Water Supply Sustainability Risk Index |
| *Institution(s)*               | Tetra Tech Inc. (published in ES&T) |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://pubs.acs.org/doi/10.1021/es2030774 |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/wssri.zip |
| *Citation*                     | Roy, Sujoy B., et al. "Projecting water withdrawal and supply for future decades in the US under climate change scenarios." Environmental science & technology 46.5 (2012): 2545-2556. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Total Index | Total Water Supply Sustainability Index | discrete (1-5) | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Water Supply Sustainability Risk Index | wssri | Total Water Supply Sustainability Index | continuous (0-5) | - | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Climate Change Effects | climate_change | With Climate Change Effects<br>No Climate Change Effects | cc<br>ncc |


## Processing Steps
WSSRI scores are pulled directly from the Supporting Information of the published paper (see citation). Though originally provided on a discrete scale of 0-5, we treat the scores as continuous values to facilitate resolution conversion.
    *Note: The original dataset is provided across two files which have been compressed into a single zip file within the SAWS AWS S3 Bucket and can be accessed via the download link above.
