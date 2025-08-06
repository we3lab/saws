# TDS Exceedance Probabilities (tdsprob)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | tdsprob |
| *Dataset Title*                | TDS Exceedance Probabilities |
| *Institution(s)*               | USGS |
| *Date Accessed*                | 2025-07-07 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | raster |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://www.usgs.gov/mission-areas/water-resources/science/brackish-groundwater-assessment |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/usgs_probable_tds_ranges.zip |
| *Citation*                     | Stanton, J. S., Anning, D. W., Brown, C. J., Moore, R. B., McGuire, V. L., Qi, S., Harris, A. C., Dennehy, K. F., McMahon, P. B., Degnan, J. R., & Böhlke, J. K. (2017). Brackish groundwater in the United States. In Brackish groundwater in the United States (USGS Numbered Series 1833; Professional Paper, Vol. 1833, p. 202). U.S. Geological Survey. https://doi.org/10.3133/pp1833 |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| prXkY | probability of exceeding X mg/L TDS at depth of Y ft | continuous (0-1) | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Exceedance Probability | probability | probability of exceeding TDS concentration at a given depth | continuous (0-1) | - | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| TDS | tds | 1,000 mg/L<br>3,000 mg/L<br>10,000 mg/L | tds1k<br>tds3k<br>tds10k |
| Depth | depth | 500 ft<br>1,500 ft<br>3,000 ft | tds1k<br>tds3k<br>tds10k |


## Processing Steps
The raw data for this dataset comes in the form of 9 raster files that report the probability of exceeding TDS concentrations of 1000, 3000, and 10000 mg/L at depths of 500, 1500, and 3000 ft. These rasters were provided directly to us by Jennifer Stanton at USGS, but can be downloaded directly from the download link listed above. Raw values range from 0-1000 to preserve significant figures and were divided by 1000 to obtain fractional probabilities. For example, a value of 500 menas that there is an estimated 50% probability of exceeding the threshold concentration. See pages 23-26 and 38-40 in USGS Professional Paper 1833 for more information. We convert each raster to each of the SAWS scales by calculating the mean probability within each polygon.
