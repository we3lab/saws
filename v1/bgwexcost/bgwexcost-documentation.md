# Operational Cost of Brackish Groundwater Extraction (bgwexcost)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | bgwexcost |
| *Dataset Title*                | Operational Cost of Brackish Groundwater Extraction |
| *Institution(s)*               | Internally Developed |
| *Root Dataset(s)*              | bgwexen, elecprice |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 | Year: (2025, 2040, 1) |

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Extraction Cost | cost | energy cost to lift brackish groundwater to the surface | continuous (≥0) | $/m3 | all |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Scenario | scenario | Low Oil and Gas Supply<br>Low Oil Price<br>High Oil Price<br>Low Economic Growth<br>High Economic Growth<br>Reference case<br>High Oil and Gas Supply<br>Alternative Electricity<br>Low Zero-Carbon Technology Cost<br>High Zero-Carbon Technology Cost | lowogs<br>lowprice<br>highprice<br>lm2025<br>hm2025<br>ref2025<br>highogs<br>nocaa111<br>lowZTC<br>highZTC |


## Processing Steps
We calculate the cost of extracting brackish groundwater by multiplying the energy required to lift the water to the surface (in kWh/m3) by the price of electricity (in $/kWh). The energy required is derived from the `bgwexen' dataset. The price of electricity is sourced from the 'elecprice' dataset, which provides average electricity prices across different regions.
