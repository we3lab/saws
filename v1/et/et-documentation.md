# Evapotranspiration (et)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | et |
| *Dataset Title*                | Evapotranspiration |
| *Institution(s)*               | USGS |
| *Date Accessed*                | 2025-07-02 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | huc12 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2009, 2020, 1)<br>Month: (1, 12, 1) |
| *Source Link*                  | https://www.sciencebase.gov/catalog/item/66fd7083d34edc655a85f049 |
| *Download Link*                | https://prod-is-usgs-sb-prod-content.s3.amazonaws.com/66fd7083d34edc655a85f049/nhm_wrf_ensemble_evapotranspiration_mm.csv?AWSAccessKeyId=AKIAI7K4IX6D4QLARINA&Expires=1751572685&Signature=fyyUemwu4n04cCE%2F0MluYM3iozY%3D&allowOpen=true |
| *Citation*                     | Martinez, A.J., Padilla, J.A., and Gorski, G., 2025, Monthly ensemble outputs from the National Hydrologic Model Precipitation-Runoff Modeling System and the Weather Research and Forecasting model hydrologic modeling system for the conterminous United States, Alaska, Hawaii, and Puerto Rico for water years 2010–2020: U.S. Geological Survey data release, https://doi.org/10.5066/P1RBMDUT. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Ensemble Evapotranspiration | evapotranspiration | continuous (≥0) | mm |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Evapotranspiration | et | evapotranspiration | continuous (≥0) | mm | all |


### Parameters
None

## Processing Steps
As part of its Integrated Water Availability Assessment, USGS generated estimated evapotranspiration values at the HUC-12 resolution for monthly time steps from October 2009 to September 2020. As suggested by USGS, we first replace negative values with 0 before aggregating to the HUC-8 resolution using an areally weighted averaging transformation, and then convert to the other SAWS resolutions.
        
