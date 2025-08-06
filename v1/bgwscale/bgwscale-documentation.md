# Problematic Scalants for Brackish Groundwater Desalination (bgwscale)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwscale |
| *Dataset Title*                | Problematic Scalants for Brackish Groundwater Desalination |
| *Institution(s)*               | Stanford University |
| *Date Accessed*                | 2025-07-09 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | grid1 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | N/A |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_si_mean_compositions.geojson |
| *Citation*                     | Developed by Carson Tucker |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| fs.feed.silica_concentration | concentration of silica after concentration | continuous (≥0) | mg/L |
| fs.concentrated.silica_concentration | concentration of silica in feed water | continuous (≥0) | mg/L |
| fs.feed.scaling_tendencies[XX] | scaling tendency of scalant XX in feed water | continuous | - |
| fs.concentrated.scaling_tendencies[XX] | scaling tendency of scalant XX after concentration | continuous | - |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Scaling Tendencies | scaling_tendency | scaling tendency of species | continuous | - | ['water', 'scalant', 'recovery', 'ph'] |
| Problematic Scalants | problematic_scalants | number of scalants with scaling tendency ≥ 1 | discrete (0-8) | - | ['water', 'recovery', 'ph'] |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Water Type | water | Feed<br>Concentrated | feed<br>conc |
| Scalant | scalant | Halite (NaCl)<br>Calcite (CaCO3)<br>Gypsum (CaSO4)<br>Anhydrite (CaSO4)<br>Glauberite (Na2Ca(SO4)2)<br>Brucite (Mg(OH)2)<br>Celestite (SrSO4)<br>Barite (BaSO4)<br>Silica (SiO2) | halite<br>calcite<br>gypsum<br>anhydrite<br>glauberite<br>brucite<br>celestite<br>barite<br>silica |
| Recovery | recovery | 10%<br>20%<br>30%<br>40%<br>50%<br>60%<br>70%<br>80%<br>90% | r10<br>r20<br>r30<br>r40<br>r50<br>r60<br>r70<br>r80<br>r90 |
| pH | ph | 5.5<br>6.0<br>6.5<br>7.0<br>7.5<br>8.0 | ph5o5<br>ph6o0<br>ph6o5<br>ph7o0<br>ph7o5<br>ph8o0 |


## Processing Steps
This dataset represents the scaling tendencies of common scalants in brackish water desalination processes, specifically for reverse osmosis (RO) systems. The data is based on a model developed by Carson Tucker at Stanford University using [WaterTAP](https://watertap.readthedocs.io/en/stable/).

**Flowsheet** The flowsheet used in this analaysis consists of a feed block, which is processed into subsequent feed and concentrated blocks in Reaktoro.

**Scalants** The scalants considered in this analysis are:
- Halite ($NaCl$)
- Calcite ($CaCO_3$)
- Gypsum ($CaSO_4 \cdot 2H_2O$)
- Anhydrite ($CaSO_4$)
- Glauberite ($Na_2Ca(SO_4)_2$)
- Brucite ($Mg(OH)_2$)
- Celestite ($SrSO_4$)
- Barite ($BaSO_4$)

**Feed Compositions** Feed compositions were extracted from Adkins et al (2025, under review) for each cell in a 1˚ grid of CONUS. We adopt the mean concentration of each species provided in the dataset for each grid cell.

**Flowsheet Parameters** The flowsheet parameters are fixed as follows:

*Process Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| feed temperature | 25 | ˚C |
| feed pressure | 101325 | Pa |

**Parameter Sweep** With fixed parameters in place, we sweep over recovery rates of 10-90% in increments of 10, and pH values from 5.5-8.0 in increments of 0.5.

**Infeasible Compositions**
Because the methods used by Adkins et al (2025) to generate grid compositions involve averaging several samples in a given region, the reported concentrations for some grid cells are physically infeasible and thus cannot be used in this analysis. For example, some grid cells have a reported Cl concentration of 0, which is highly unlikely in brackish groundwater. We do not report results for these grid cells, instead leaving a null value to represent a lack of data.

**SAWS Processing**
We execute the flowsheet described above to generate estimated scaling tendencies in the feed water and after concentration. Because silica values are generated as concentrations rather than scaling indices, we calculate a scaling tendency for silica by dividing concentrations by 115 mg/L, the estimated solubility of amorphous silica at 25˚C for near neutral pH values (Morey et al, 1964). We convert to SAWS resolutions using our areally weighted averaging transformation.

    
