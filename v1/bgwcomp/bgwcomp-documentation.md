# Brackish Groundwater Composition (bgwcomp)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwcomp |
| *Dataset Title*                | Brackish Groundwater Composition |
| *Institution(s)*               | Stanford University |
| *Date Accessed*                | 2025-07-03 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | grid1 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | Not Yet Available |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/brackish_groundwater_compositions.geojson |
| *Citation*                     | Under Review |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| mean_conc_mgL | mean estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |
| min_conc_mgL | minimum estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |
| q1_conc_mgL | first quartile estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |
| median_conc_mgL | median estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |
| q3_conc_mgL | third quartile estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |
| max_conc_mgL | maximum estimated concentration of species in brackish groundwater in grid cell | continuous (≥0) | m3 |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Concentration | concentration | concentration of species in brackish groundwater | continuous (≥0) | mg/L | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Species | species | Boron (B)<br>Barium (Ba)<br>Bromine (Br)<br>Carbon (C)<br>Calcium (Ca)<br>Chlorine (Cl)<br>Iron (Fe)<br>Potassium (K)<br>Lithium (Li)<br>Magnesium (Mg)<br>Manganese (Mn)<br>Sodium (Na)<br>Sulfate (SO$_4$)<br>Silicon (Si)<br>Strontium (Sr)<br>Total Dissolved Solids (TDS) | B<br>Ba<br>Br<br>C<br>Ca<br>Cl<br>Fe<br>K<br>Li<br>Mg<br>Mn<br>Na<br>SO4<br>Si<br>Sr<br>TDS |
| Statistic | stat | Mean<br>Min<br>25th Percentile<br>Median (50th Percentile)<br>75th Percentile<br>Max | mean<br>min<br>q1<br>q2<br>q3<br>max |


## Processing Steps
Adkins et al (2025, under review) provide a dataset including statistical estimations of ion concentrations in brackish groundwater at a 1˚ grid resolution. We convert these values to SAWS resolutions using our areally weighted averaging transformation.
