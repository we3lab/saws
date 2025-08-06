# Water Rights Allocation Doctrines (wrdoc)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | wrdoc |
| *Dataset Title*                | Water Rights Allocation Doctrines |
| *Institution(s)*               | National Agricultural Law Center (University of Arkansas) & West Virginia University College of Law |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | state |
| *SAWS Geospatial Resolutions*  | state |
| *Time Horizon*                 |  |
| *Source Link*                  | http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/state_water_rights_doctrines.csv |
| *Citation*                     | Richardson, J. J., and Aloi, I. (n.d.). An Agricultural & Food Law Consortium Project: Water Rigths Tables. http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| sw_doctrine | doctrine used by state to adjudicate surface water rights | - | - |
| gw_doctrine | doctrine used by state to adjudicate groundwater rights | - | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Doctrine | doc | doctrine used to adjudicate water rights within the state | - | - | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Water Type | water_type | Surface Water<br>Groundwater | sw<br>gw |


## Processing Steps
The National Agricultural Law Center has published [Water Rights Tables](http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf) that list the water rights allocation doctrines that, according to state common law, govern surface water and percolating groundwater in each US state. Here, we have compiled all of the information from these tables into a single dataset. Relevant notes on these doctrines for some states can be found in the [raw data file](https://saws-database.s3.us-east-2.amazonaws.com/raw_data/state_water_rights_doctrines.csv).
