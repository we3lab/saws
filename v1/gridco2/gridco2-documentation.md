# Industrial Electricity Emissions Intensity (gridco2)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | gridco2 |
| *Dataset Title*                | Industrial Electricity Emissions Intensity |
| *Institution(s)*               | EIA |
| *Date Accessed*                | 2025-06-24 |
| *Update Frequency*             | annual |
| *Native Geospatial Resolution* | region |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2025, 2040, 1) |
| *Source Link*                  | https://www.eia.gov/outlooks/aeo/ |
| *Download Link*                | https://api.eia.gov/v2/aeo/2025/data/[API PARAMS] |
| *Citation*                     | U.S. Energy Information Administration. Annual Energy Outlook 2025. U.S. Department of Energy, (2025) https://www.eia.gov/outlooks/aeo/. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| emi_co2_idal_NA_elc_NA | Energy Use : Industrial : Electricity | continuous (≥0) | 2024 cents/kWh |
| cnsm_enu_idal_NA_elc_NA | Carbon Dioxide : Industrial : Electricity | continuous (≥0) | MMmt CO$_2$ |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Emissions Intensity | emissions_intensity | carbon dioxide emissions per unit of electricity consumed by the industrial sector | continuous (≥0) | kg CO$_2$/kWh | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Scenario | scenario | Low Oil and Gas Supply<br>Low Oil Price<br>High Oil Price<br>Low Economic Growth<br>High Economic Growth<br>Reference case<br>High Oil and Gas Supply<br>Alternative Electricity<br>Low Zero-Carbon Technology Cost<br>High Zero-Carbon Technology Cost | lowogs<br>lowprice<br>highprice<br>lm2025<br>hm2025<br>ref2025<br>highogs<br>nocaa111<br>lowZTC<br>highZTC |


## Processing Steps
We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected industrial electricity emissions and consumption across US regions. We then convert consumption to units of kWh using a conversion factor of 1 quad = 293071070172.22 kWh. The emissions intensity is calculated by dividing the emissions by the consumption, resulting in a value in kg CO$_2$ per kWh. We convert to SAWS resolutions using our areally weighted averaging transformation.

Note that in order to run the `build-gridco2.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly.
