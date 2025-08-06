# Public Water Service Areas (wsa)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | wsa |
| *Dataset Title*                | Public Water Service Areas |
| *Institution(s)*               | USGS |
| *Date Accessed*                | 2025-07-10 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | custom |
| *SAWS Geospatial Resolutions*  | custom |
| *Time Horizon*                 |  |
| *Source Link*                  | https://data.usgs.gov/datacatalog/data/USGS:608035dcd34e8564d6835790 |
| *Download Link*                | https://www.sciencebase.gov/catalog/file/get/608035dcd34e8564d6835790?f=__disk__eb%2F77%2F19%2Feb7719921c39783bc3dcd1453d260ac36bbd08e7 |
| *Citation*                     | Buchwald, C.A., Houston, N.A., Stewart, J.S., York, B.C., and Valseth, K.J., 2022, <i>Public-supply water service areas within the conterminous United States, 2017</i>: U.S. Geological Survey data release, https://doi.org/10.5066/P9I22Z24. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| WSA_NAME | name of water service area | categorical | - |
| TPOLYPOP | total population within water service area | continuous (≥0) | number of people |
| TPOLYSRV | total population served by water service area | continuous (≥0) | number of people |
| WSA_SQKM | area of coverage for water service area | continuous (≥0) | sqkm |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| System Size | system_size | size of water service area based on population served | categorical | - | [] |
| Population | population | population | integer (≥0) | number of people | ['pop_type'] |
| Area | area | land area of water service area | continuous (≥0) | sqkm | [] |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Population Type | pop_type | Total<br>Served | total<br>served |


## Processing Steps
USGS published a shapefile with the boundaries of water service areas (WSA) for community water systems (CWS) within the conterminous United States in 2022, representing areas of active service between 2010 and 2020. Here, for simplicity, we take the centroid of each system to give a rough approximation of each WSA's location, and classify system sizes based on the population served and the EPA's classifications of public water systems (see [here](https://echo.epa.gov/help/drinking-water-qlik-dashboard-help#pws) for details):

    | System Size | Population Served |
    |-------------|-------------------|
    | Very Small | ≤ 500 people |
    | Small | 501-3,300 people |
    | Medium | 3,301-10,000 people |
    | Large | 10,001-100,000 people |
    | Very Large | > 100,000 people |
    
