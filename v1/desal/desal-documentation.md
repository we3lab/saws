# Municipal Desalination Facilities (desal)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | desal |
| *Dataset Title*                | Municipal Desalination Facilities |
| *Institution(s)*               | USBR and APM Research Labs |
| *Date Accessed*                | 2025-08-06 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | point |
| *SAWS Geospatial Resolutions*  | point |
| *Time Horizon*                 |  |
| *Source Link*                  | https://www.apmresearchlab.org/10x-desalination |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/municipal_desal_facilities.xlsx |
| *Citation*                     | Sypher, Katherine. (2021) “Water in Crisis: Is Desalination a Solution?” APM Research Lab, https://www.apmresearchlab.org/10x-desalination. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Year Online | year that facility came online | discrete (years) | - |
| Type | type of treatment employed at desalination facility | categorical | - |
| Purpose | reported purpose for desalination facility | categorical | - |
| Capacity (Max. MGD) | maximum capacity of desalination facility | continuous (≥0) | million gallons per day |
| Water Source | source of feed water for desalination facility | categorical | - |
| Concentrate Disposal | method of concentrate disposal for desalination facility | categorical | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Year Online | year_online | year that facility came online | discrete (years) | - | all |
| Facility Type | facility_type | type of treatment employed at desalination facility | categorical | - | all |
| Purpose | purpose | reported purpose for desalination facility | categorical | - | all |
| Maximum Capacity | max_capacity | maximum capacity of desalination facility | continuous (≥0) | MGD | all |
| Water Source | water_source | source of feed water for desalination facility | categorical | - | all |
| Concentrate Disposal | concentrate_disposal | method of concentrate disposal for desalination facility | categorical | - | all |


### Parameters
None

## Processing Steps
The information in this dataset was gathered from the APM Research Lab's report on desalination facilities in the United States as well as a USBR report on municipal desalination facilities. More information on the source and formatting of the raw dataset can be found in the README sheet of the excel file available at the download link above. Here, we pull that data directly and reorganize to match the SAWS standardized format.
