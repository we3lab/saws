# Western Water Rights Allocations (hardwr)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | hardwr |
| *Dataset Title*                | Western Water Rights Allocations |
| *Institution(s)*               | Nature Scientific Data (Penn State) |
| *Date Accessed*                | 2025-06-30 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | state |
| *SAWS Geospatial Resolutions*  | state |
| *Time Horizon*                 |  |
| *Source Link*                  | https://data.msdlive.org/records/z0h32-ne023 |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/stateWaterRightsHarmonized.zip |
| *Citation*                     | Lisk, M.D., Grogan, D.S., Zuidema, S. et al. Harmonized Database of Western U.S. Water Rights (HarDWR) v.1. Sci Data 11, 598 (2024). https://doi.org/10.1038/s41597-024-03434-6 |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| ownerClassification | A classification of the types of owners for water rights. | categorical | - |
| allocationBeneficialUse | From the numerous state water use categories, WaDE categorized them into 21 categories for WestDAAT. This column is the original WaDE category for the allocation water use. | categorical | - |
| source | A categorization of where the water is coming from, which can be either `surface water`, `groundwater`, or `unspecified`. | categorical | - |
| AF | The maximum volume of the allocation in acre feet. For those records that did not have a reported AF but did have a cubic feet per second value, the value was converted to acre foot per year, which is assumed to be equivalent. | continuous (≥0) | AF/year |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Allocation Volume | allocation_vol | maximum flow of total allocations for water source, beneficial use, and sector type | continuous (≥0) | AF/year | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Water Source | source | Groundwater<br>Surface Water<br>Unspecified | gw<br>sw<br>uk |
| Allocation Beneficial Use | allocation_use | Agriculture Irrigation<br>Livestock<br>Domestic<br>Aquaculture<br>Commercial/Industrial<br>In-stream Flow<br>Public Supply<br>Aquifer Recharge<br>Fire<br>Recreation<br>Reservoir Storage<br>Mining<br>Hydroelectric<br>Other<br>Unspecified | ir<br>ls<br>do<br>aq<br>ci<br>fl<br>ps<br>rc<br>fi<br>rec<br>rs<br>mi<br>hp<br>ot<br>uk |
| Owner Classification | owner_class | Private<br>Government<br>Native American | priv<br>gov<br>natam |


## Processing Steps
The HarDWR dataset provides a thorough record of water rights in the Western United States. For each state included in the dataset, information is provided on the right owner class, beneficial use, water source, and the allocated volume. To standardize this dataset for inclusion in SAWS, we sort points to geographic unit and then group rights by owner class, beneficial use, and water source to get the total allocation for each combination of categories in each geograhpic unit. While the original categories for beneficial use and water source are retained, we consolidate ownership class into three categories: Private, Government, and Native American.
