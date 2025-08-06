# Levelized Cost of Brackish Groundwater Desalination (bgwlcow)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwlcow |
| *Dataset Title*                | Levelized Cost of Brackish Groundwater Desalination |
| *Institution(s)*               | Stanford University |
| *Date Accessed*                | 2025-07-08 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | grid1 |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | N/A |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_lcow_mean_compositions.geojson |
| *Citation*                     | Developed by Carson Tucker |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| fs.costing.LCOW | total cost per unit volume of treated water | continuous (≥0) | $/m3 |
| fs.costing.LCOW_components[total_capital_costs] | total capital cost per unit volume of treated water | continuous (≥0) | $/m3 |
| fs.costing.LCOW_components[total_operating_costs] | total operating cost per unit volume of treated water | continuous (≥0) | $/m3 |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Levelized Cost of Water | lcow | levelized cost of brackish groundwater desalination per unit volume of treated water | continuous (≥0) | $/m3 | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Expense Type | expense_type | Total<br>CAPEX<br>OPEX | total<br>capex<br>opex |
| Recovery | recovery | 50%<br>55%<br>60%<br>65%<br>70%<br>75%<br>80%<br>85%<br>90% | r50<br>r55<br>r60<br>r65<br>r70<br>r75<br>r80<br>r85<br>r90 |
| Electricity Price | electricity_price | 0.05 $/kWh<br>0.10 $/kWh<br>0.15 $/kWh<br>0.20 $/kWh | e5<br>e10<br>e15<br>e20 |


## Processing Steps
This dataset represents the cost of separations (reverse osmosis, RO) for a variety of different brackish groundwaters at different recovery rates and electricity prices. The data is based on a model developed by Carson Tucker at Stanford University using [WaterTAP](https://watertap.readthedocs.io/en/stable/).

**Flowsheet** The flowsheet used in this analaysis consists simply of a single stream feed water fed into a pump and subsequent RO module.

**Feed Compositions** Feed compositions were extracted from Adkins et al (2025, under review) for each cell in a 1˚ grid of CONUS. We adopt the mean concentration of each species provided in the dataset for each grid cell.

**Feed Processing** When processing feed compositions, we make the following assumptions:
- all $C$ is converted to $HCO_{3}^{-}$
- all $B$ is converted to $B(OH)_{4}^{-}$
- all $Si$ is converted to $SiO_2$ and is removed as part of TDS for charge neutrality calculations
- pH is set to 7.5 for all feed waters
- Temperature is set to 25˚C for all feed waters
- charge balance is achieved by adjusting the concentration of $Cl^-$

Given the composition of a feed water, we determine an equivalent concentration of NaCl that would have approximately the same osmotic pressure as the original feed composition. To do this, we first calculate the total number of osmotic particles in the feed water. Each dissolved species contributes one osmotic particle per mole if an ideal solution is assumed. Given the charge-neutral molar flow of each species ($\dot{n_j}$) we can calculate the total osmoles, $\dot{n}_{osm}$, in mol/s as:

$$
\dot{n}_{osm} = \sum_j \dot{n}_j
$$

Next, we find the equivalent NaCl molar flow. An ideal mole of NaCl dissociates into two particles, $Na^+$ and $Cl^-$, so it has a Van't Hoff factor ($i_{NaCl}$) of 2. Therefore, the equivalent molar flow of NaCl, $\dot{n_{NaCl}}$, is:

$$ \dot{n_{NaCl}} = \frac{\dot{n_{osm}}}{i_{NaCl}} $$

We can then convert to mass flow of NaCl, $\dot{m_{NaCl}}$, using the molar mass of NaCl ($M_{NaCl}$):

$$ \dot{m_{NaCl}} = \dot{n_{NaCl}} M_{NaCl} $$

To determine if we can assume an ideal solution, we check the ionic strength $I$ of the brackish groundwater:

$$ I = \frac{1}{2} \sum_j c_j z_j^2 $$

where $c_j$ is the molar concentration and $z_j$ is the charge of species $j$. If $I$ < 0.001 M, then we can assume an ideal solution. For most brackish groundwater compositions, $I$ ~ 0.001, so there may be slight error (~1-3\%) in the equivalent molar flow rate of NaCl.

**Flowsheet Parameters** The flowsheet parameters are set as follows:

*Process Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| feed temperature | 25 | ˚C |
| feed pressure | 101325 | Pa |
| feed pH | 7.5 | - |
| pump efficiency | 0.80 | - |
| permeate pressure | 101325 | Pa |
| feed channel height | 0.001 | m |
| spacer porosity | 0.85 | - |
| membrane water permeability | 1.51 | LMH/bar |
| membrane salt permeability | 0.126 | LMH/bar |
| minimum inlet velocity | 0.15 | m/s |
| maximum inlet velocity | 0.5 | m/s |
| maximum RO pressure | 85 | bar |

*Financial Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| pump capital cost | 1.908 | \$/W |
| RO membrane cost | 30 | \$/m$^2$ |
| membrane replacement rate | 20 | \%/year |
| investment factor | 1 | investment cost/equipment cost |
| maintenance, labor, and chemical factor | 3 | \% of investment |
| capital annualization factor | 0.1 | fraction of investment cost/year |
| utilization factor | 90 | \% |
| plant lifetime | 30 | years |

**Parameter Sweep** With fixed parameters in place, we sweep over recovery rates of 50-90% in increments of 5, and electricity prices from 0.05-0.20 \$/kWh in increments of 0.05.

**Effect of pH**
Brackish groundwater typcially has a pH ranging from 7-8, so we assume a value of 7.5. For this analysis, the pH only impacts the charge balance, so we do not expect to see a large difference in LCOW due to pH.

**Infeasible Compositions**
Because the methods used by Adkins et al (2025) to generate grid compositions involve averaging several samples in a given region, the reported concentrations for some grid cells are physically infeasible and thus cannot be used in this analysis. For example, some grid cells have a reported Cl concentration of 0, which is highly unlikely in brackish groundwater. We do not report results for these grid cells, instead leaving a null value to represent a lack of data.

**SAWS Processing**
After optimizing the flowsheet described above for minimum LCOW, we convert to SAWS resolutions using our areally weighted averaging transformation.

    
