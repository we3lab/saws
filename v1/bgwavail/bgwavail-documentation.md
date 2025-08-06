# Brackish Groundwater Availability (bgwavail)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwavail |
| *Dataset Title*                | Brackish Groundwater Availability |
| *Institution(s)*               | Stanford University |
| *Date Accessed*                | 2025-07-03 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | grid1 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | Not Yet Available |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/brackish_groundwater_availability.geojson |
| *Citation*                     | Under Review |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| mean_avail_m3 | mean estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |
| min_avail_m3 | minimum estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |
| q1_avail_m3 | first quartile estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |
| q2_avail_m3 | median estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |
| q3_avail_m3 | third quartile estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |
| max_avail_m3 | maximum estimated volume of brackish groundwater in grid cell | continuous (≥0) | m3 |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Volume | volume | estimated total volume of brackish groundwater present in shallowmost aquifers | continuous (≥0) | m3 | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Statistic | stat | Mean<br>Min<br>25th Percentile<br>Median (50th Percentile)<br>75th Percentile<br>Max | mean<br>min<br>q1<br>q2<br>q3<br>max |


## Processing Steps
Adkins et al (2025, under review) provide a dataset including statistical estimates of brackish groundwater volumes in CONUS aquifers at a 1˚ grid resolution. We convert these values to SAWS resolutions using our areally weighted averaging transformation.
