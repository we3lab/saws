# Population Projections (pop)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | pop |
| *Dataset Title*                | Population Projections |
| *Institution(s)*               | NASA Socioeconomic Data and Applications Center (also published in Nature Scientific Data by FSU) |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2020, 2100, 5) |
| *Source Link*                  | https://osf.io/9ynfc/ |
| *Download Link*                | https://osf.io/download/uh5sj/ |
| *Citation*                     | Hauer, Mathew E. "Population projections for US counties by age, sex, and race controlled to shared socioeconomic pathway." Scientific data 6.1 (2019): 1-15. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| SSP1 | Total population under SSP1 | continuous (≥0) | number of people |
| SSP2 | Total population under SSP2 | continuous (≥0) | number of people |
| SSP3 | Total population under SSP3 | continuous (≥0) | number of people |
| SSP4 | Total population under SSP4 | continuous (≥0) | number of people |
| SSP5 | Total population under SSP5 | continuous (≥0) | number of people |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Population | population | Total population | continuous (≥0) | number of people | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Shared Socioeconomic Pathway | ssp | SSP1<br>SSP2<br>SSP3<br>SSP4<br>SSP5 | ssp1<br>ssp2<br>ssp3<br>ssp4<br>ssp5 |


## Processing Steps
The original dataset quantifies population projections for US counties by demographic subgroup. Here, we collapse these subgroups to get total county population projections for each county-year under each of the 5 Shared Socioeconomic Pathways (SSPs).
