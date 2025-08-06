# Historical Water Withdrawals (histwwd)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | histwwd |
| *Dataset Title*                | Historical Water Withdrawals |
| *Institution(s)*               | USGS |
| *Date Accessed*                | 2025-08-06 |
| *Update Frequency*             | 5 years |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2000, 2015, 5) |
| *Source Link*                  | https://water.usgs.gov/watuse/data/ |
| *Download Link*                | {2000: 'https://water.usgs.gov/watuse/data/2000/usco2000.txt', 2005: 'https://water.usgs.gov/watuse/data/2005/usco2005.txt', 2010: 'https://water.usgs.gov/watuse/data/2010/usco2010.txt', 2015: 'https://www.sciencebase.gov/catalog/file/get/5af3311be4b0da30c1b245d8?f=__disk__eb%2F74%2Feb%2Feb74ebb41169c76aaf374990bd5a71cac82604c1'} |
| *Citation*                     | Dieter, C.A., Linsey, K.S., Caldwell, R.R., Harris, M.A., Ivahnenko, T.I., Lovelace, J.K., Maupin, M.A., and Barber, N.L., 2018, Estimated Use of Water in the United States County-Level Data for 2015 (ver. 2.0, June 2018): U.S. Geological Survey data release, https://doi.org/10.5066/F7TB15V5. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| TP-TotPop | Total population | continuous (≥0) | thousands of people |
| *-TOPop | total population served | continuous (≥0) | thousands of people |
| *-SSPop | population served by self-supply | continuous (≥0) | thousands of people |
| *-WSWFr | fresh surface water withdrawals | continuous (≥0) | MGD |
| *-WGWFr | fresh groundwater withdrawals | continuous (≥0) | MGD |
| *-WSWSa | saline surface water withdrawals | continuous (≥0) | MGD |
| *-WGWSa | saline groundwater withdrawals | continuous (≥0) | MGD |
| *-WSaTo | total saline water withdrawals | continuous (≥0) | MGD |
| *-WSWTo | total surface water withdrawals | continuous (≥0) | MGD |
| *-WGWTo | total groundwater withdrawals | continuous (≥0) | MGD |
| *-WFrTo | total fresh water withdrawals | continuous (≥0) | MGD |
| *-RecWW | reclaimed wastewater use | continuous (≥0) | MGD |
| *-Wtotl | total withdrawals | continuous (≥0) | MGD |
| *-IrTot | acres irrigated | continuous (≥0) | thousands of acres |
| *-Power | power generated | continuous (≥0) | GWh |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Population | population | population | continuous (≥0) | thousands of people | ['population_type'] |
| Withdrawals | withdrawals | water withdrawals | continuous (≥0) | MGD | ['sector', 'water_type'] |
| Irrigated Area | irrigated_area | area of irrigated land | continuous (≥0) | thousands of acres | ['irrigation_type'] |
| Power Generated | power | power generated | continuous (≥0) | GWh | ['cooling_type'] |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Population Type | population_type | Served by Domestic Self-Supply<br>Served by Public Supply<br>Total | do<br>ps<br>total |
| Sector | sector | Public Supply<br>Domestic Self-Supply<br>Industrial Self-Supply<br>Irrigation (Crop)<br>Irrigation (Golf)<br>Irrigation (Total)<br>Livestock<br>Aquaculture<br>Mining<br>Thermoelectric (Once Through)<br>Thermoelectric (Closed Loop/Recirculated)<br>Thermoelectric (Total)<br>Total | ps<br>do<br>in<br>ic<br>ig<br>ir<br>li<br>aq<br>mi<br>po<br>pc<br>pt<br>total |
| Water Type | water_type | Fresh Surface Water<br>Fresh Groundwater<br>Saline Surface Water<br>Saline Groundwater<br>Total Surface Water<br>Total Groundwater<br>Total Fresh Water<br>Total Saline Water<br>Reclaimed Wastewater<br>Total | fsw<br>fgw<br>ssw<br>sgw<br>tsw<br>tgw<br>tfw<br>tsa<br>rww<br>total |
| Irrigation Type | irrigation_type | Crop<br>Golf<br>Total | ic<br>ig<br>ir |
| Cooling Type | cooling_type | Once Through<br>Closed Loop/Recirculated<br>Total | po<br>pc<br>pt |


## Processing Steps
The original USGS datasets report county level withdrawals by sector at 5 year intervals. To ensure consistency in sector definitions, we pull data starting in 2000 through the most recent update in 2015. We pull values for withdrawals (across all water types and sectors), population, and power generation directly from the USGS datasets and filter to only include counties in CONUS. Values that are not reported are retained as NaN in the final datasets.
