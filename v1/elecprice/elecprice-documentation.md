# Industrial Electricity Prices (elecprice)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | elecprice |
| *Dataset Title*                | Industrial Electricity Prices |
| *Institution(s)*               | EIA |
| *Date Accessed*                | 2025-06-24 |
| *Update Frequency*             | annual |
| *Native Geospatial Resolution* | emmr |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2025, 2040, 1) |
| *Source Link*                  | https://www.eia.gov/outlooks/aeo/ |
| *Download Link*                | https://api.eia.gov/v2/aeo/2025/data/[API PARAMS] |
| *Citation*                     | U.S. Energy Information Administration. Annual Energy Outlook 2025. U.S. Department of Energy, (2025) https://www.eia.gov/outlooks/aeo/. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| prce_real_idal_NA_elc_NA | Electricity: End-Use Prices: Industrial | continuous (≥0) | 2024 cents/kWh |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Industrial Electricity Price | electricity_price | mean annual price for industrial electricity across state | continuous (≥0) | $/kWh | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Scenario | scenario | Low Oil and Gas Supply<br>Low Oil Price<br>High Oil Price<br>Low Economic Growth<br>High Economic Growth<br>Reference case<br>High Oil and Gas Supply<br>Alternative Electricity<br>Low Zero-Carbon Technology Cost<br>High Zero-Carbon Technology Cost | lowogs<br>lowprice<br>highprice<br>lm2025<br>hm2025<br>ref2025<br>highogs<br>nocaa111<br>lowZTC<br>highZTC |


## Processing Steps
We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected industrial electricity prices as an annual average across 25 Electricity Market Module Regions (EMMRs). We convert these values from cents/kWh to $/kWh and then convert to SAWS resolutions using an areally weighted mean.

Note that in order to run the `build-elecprice.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly.
