# Energy Requirements for Brackish Groundwater Extraction (bgwexen)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwexen |
| *Dataset Title*                | Energy Requirements for Brackish Groundwater Extraction |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | d2bgw |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Extraction Energy | extraction_energy | energy required to lift water to surface | continuous (≥0) | kWh/m3 | all |


### Parameters
None

## Processing Steps
Here, we use a simple pump energy intensity equation, whereby we assume that the energy required to extract groundwater is equal to the specific weight of water times the distance across which it is pumped (depth of water), divided by the pump efficiency. For the purposes of this work, we assume a specific weight of water equal to 9.81 kN/m3 and a pump efficiency of 85%:
$$I = \frac{E}{V} = \frac{\gamma h}{\eta} = \frac{9.81 \frac{kN}{m^3} \cdot h}{0.85}$$

