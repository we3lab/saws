# UIC Injection Well Inventory (uicinv)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | uicinv |
| *Dataset Title*                | UIC Injection Well Inventory |
| *Institution(s)*               | EPA |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | Irregular (years) |
| *Native Geospatial Resolution* | state |
| *SAWS Geospatial Resolutions*  | state |
| *Time Horizon*                 |  |
| *Source Link*                  | https://www.epa.gov/uic/uic-injection-well-inventory |
| *Download Link*                | https://www.epa.gov/system/files/other-files/2023-11/state_fy22_inventory.xlsx |
| *Citation*                     | US Environmental Protection Agency, UIC Injection Well Inventory (2022). https://www.epa.gov/uic/uic-injection-well-inventory. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Class I Hazardous Wells | deep injection wells for hazardous waste | integer (≥0) | number of wells |
| Class I Other Wells | deep injection wells for non-hazardous industrial waste, municipal wastewater, and radioactive waste | integer (≥0) | number of wells |
| Class II Disposal Wells | oil and gas disposal wells | integer (≥0) | number of wells |
| Class II Recovery Wells | oil and gas enhanced recovery wells | integer (≥0) | number of wells |
| Class II Other Wells | other oil and gas related injection wells | integer (≥0) | number of wells |
| Class III Sites |  sites with solution mining wells | integer (≥0) | number of sites |
| Class III Wells | solution mining wells | integer (≥0) | number of wells |
| Class IV Wells | shallow hazardous and radioactive injection wells | integer (≥0) | number of wells |
| Class V Wells | wells for injection of non-hazardous fluids into or above underground sources of drinking water | integer (≥0) | number of wells |
| Class VI Wells | wells used for geologic sequestrationo of carbon dioxide | integer (≥0) | number of wells |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Count | count | number of wells (or sites) in state | integer (≥0) | number of wells/sites | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Class | class | Class I<br>Class II<br>Class III<br>Class IV<br>Class V<br>Class VI<br>All Classes | c1<br>c2<br>c3<br>c4<br>c5<br>c6<br>all |
| Subcategory | type | Hazardous Wells<br>Disposal Wells<br>Recovery Wells<br>Injection Sites<br>Other Wells<br>Total Wells | haz<br>disp<br>rec<br>sites<br>other<br>total |


## Processing Steps
EPA has published an inventory of UIC injection wells in the United States by state. The most recent inventory available is from 2022 and includes well counts for Class I-VI injection wells, with some classes broken up into subcategories. We adopt these counts directly, summing across subcategories where necessary to get total Class well counts.
