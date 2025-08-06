# Electricity Generation (elecgen)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | elecgen |
| *Dataset Title*                | Electricity Generation |
| *Institution(s)*               | EIA |
| *Date Accessed*                | 2025-07-10 |
| *Update Frequency*             | annual |
| *Native Geospatial Resolution* | emmr |
| *SAWS Geospatial Resolutions*  | emmr |
| *Time Horizon*                 | Year: (2025, 2040, 1) |
| *Source Link*                  | https://www.eia.gov/outlooks/aeo/ |
| *Download Link*                | https://api.eia.gov/v2/aeo/2025/data/[API PARAMS] |
| *Citation*                     | U.S. Energy Information Administration. Annual Energy Outlook 2025. U.S. Department of Energy, (2025) https://www.eia.gov/outlooks/aeo/. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| gen_NA_elep_NA_bgm_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Biogenic Municipal Waste | continuous (≥0) | BkWh |
| gen_NA_elep_NA_cl_NA | Electricity : Electric Power Sector : Generation : Coal | continuous (≥0) | BkWh |
| gen_NA_elep_NA_distgen_NA | Electricity : Electric Power Sector : Generation : Distributed Generation | continuous (≥0) | BkWh |
| gen_NA_elep_NA_geothm_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Geothermal | continuous (≥0) | BkWh |
| gen_NA_elep_NA_hdg_NA | Electricity : Electric Power Sector : Generation : Hydrogen | continuous (≥0) | BkWh |
| gen_NA_elep_NA_hyd_cnv | Renewable Energy : Electric Power Sector : Electricity Generation : Hydropower | continuous (≥0) | BkWh |
| gen_NA_elep_NA_ng_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Natural Gas | continuous (≥0) | BkWh |
| gen_NA_elep_NA_nuc_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Nuclear | continuous (≥0) | BkWh |
| gen_NA_elep_NA_ofw_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Offshore Wind | continuous (≥0) | BkWh |
| gen_NA_elep_NA_pet_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Petroleum | continuous (≥0) | BkWh |
| gen_NA_elep_NA_pps_NA | Electricity : Electric Power Sector : Generation : Pumped Storage/Other | continuous (≥0) | BkWh |
| gen_NA_elep_NA_slr_phtvl | Renewable Energy : Electric Power Sector : Electricity Generation : Solar Photovoltaic | continuous (≥0) | BkWh |
| gen_NA_elep_NA_slr_therm | Renewable Energy : Electric Power Sector : Electricity Generation : Solar Thermal | continuous (≥0) | BkWh |
| gen_NA_elep_NA_wbm_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Wood and Other Biomass | continuous (≥0) | BkWh |
| gen_NA_elep_NA_wnd_NA | Renewable Energy : Electric Power Sector : Electricity Generation : Onshore Wind | continuous (≥0) | BkWh |
| gen_NA_elep_NA_teg_NA | Electricity : Electric Power Sector : Generation : Total Generation | continuous (≥0) | BkWh |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Generation | generation | total electricity generation | continuous (≥0) | BkWh | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Scenario | scenario | Low Oil and Gas Supply<br>Low Oil Price<br>High Oil Price<br>Low Economic Growth<br>High Economic Growth<br>Reference case<br>High Oil and Gas Supply<br>Alternative Electricity<br>Low Zero-Carbon Technology Cost<br>High Zero-Carbon Technology Cost | lowogs<br>lowprice<br>highprice<br>lm2025<br>hm2025<br>ref2025<br>highogs<br>nocaa111<br>lowZTC<br>highZTC |
| Fuel Type | fuel_type | Biogenic Municipal Waste<br>Coal<br>Distributed Generation<br>Geothermal<br>Hydrogen<br>Hydropower<br>Natural Gas<br>Nuclear<br>Offshore Wind<br>Petroleum<br>Pumped Storage/Other<br>Solar Photovoltaic<br>Solar Thermal<br>Wood and Other Biomass<br>Onshore Wind<br>Total | bgm<br>cl<br>distgen<br>geothm<br>hdg<br>hydcnv<br>ng<br>nuc<br>ofw<br>pet<br>pps<br>slrphtvl<br>slrtherm<br>wbm<br>wnd<br>total |


## Processing Steps
We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected electricity generation across 25 Electricity Market Module Regions (EMMRs). Because electricity generation is not distributed uniformly within these regions, we cannot readily disaggregate this data, so it is provided at its native resolution.

Note that in order to run the `build-elecgen.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly.
