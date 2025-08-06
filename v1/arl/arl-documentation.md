# Water Supply Adoption Readiness Levels (arl)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | arl |
| *Dataset Title*                | Water Supply Adoption Readiness Levels |
| *Institution(s)*               | Stanford University |
| *Date Accessed*                | 2025-07-10 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | state |
| *SAWS Geospatial Resolutions*  | state |
| *Time Horizon*                 |  |
| *Source Link*                  | N/A |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_arls.xlsx |
| *Citation*                     | Developed by Meerashree Sundara Raju |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| bgw_readiness_level | level of readiness for adoption of bracksih groundwater | discrete (1-4) | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Adoption Readiness Level | arl | level of readiness for adoption of water supply | categorical | - | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Water Supply | water_supply | Brackish Groundwater | bgw |


## Processing Steps
This dataset was developed internally by Meerashree Sundara Raju through extensive literature review and data collection. The dataset is currently limited to brackish groundwater but will be updated in future versions with additional water supplies.. Adoption Readiness Levels (ARLs) were assigned to each state based on available evidence of plans for or implementation of brackish groundwater as a water supply within the state. ARLs range from 1 to 4 and are defined as follows:

| ARL | Description |
|-----|-------------|
| 1   | No mention of brackish groundwater observed in state's strategic water supply plans or policies. No discussions, funding, or regulatory actions related to brackish groundwater observed. |
| 2   | State acknowledges brackish groundwater as a potential resource in state water plans, but was not found to have funded any programs, policies, or infrastructure investments related to brackish groundwater development. |
| 3   | State has allocated funds or announced investments for brackish groundwater research, exploration, or development. May include pilot projects, feasibility studies, or planning grants. |
| 4   | Brackish groundwater is actively being used as part of the state's water supply portfolio. Infrastructure, desalination projects, or state-supported initiatives exist. Permitting or policy incentives may be in place to promote use of brackish groundwater. |

A complete set of assigned ARLs, justification for each assignment, and associated sources can be found at the download link listed above.
    
