# Water Footprints of Production (wfp)
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | wfp |
| *Dataset Title*                | Water Footprints of Production |
| *Institution(s)*               | Water Resources Research (UIUC) |
| *Date Accessed*                | 2025-06-27 |
| *Update Frequency*             | None Planned |
| *Native Geospatial Resolution* | county |
| *SAWS Geospatial Resolutions*  | county, state, huc8, huc6, huc4, huc2 |
| *Time Horizon*                 |  |
| *Source Link*                  | https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2017WR021923 |
| *Download Link*                | https://saws-database.s3.us-east-2.amazonaws.com/raw_data/USA+high+resolution+water+footprint+database.xlsx |
| *Citation*                     | Marston, Landon, et al. "High‐resolution water footprints of production of the United States." Water Resources Research 54.3 (2018): 2288-2316. |

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
| Table 1a - Crop water footprint (WF), County Level | blue water footprint of irrigated crops | continuous (≥0) | m3/year |
| Table 3a - Livestock water footprint (WF), County Level | blue water footprint of livestock | continuous (≥0) | m3/year |
| Table 4 - Commercial, industrial, and institutional (CII) water footprint (WF) and WF per unit of production (m3/$1000), CFS Area Level | blue water footprint of CII activities | continuous (≥0) | m3/year |
| Table 5a - Thermoelectric water footprint (WF), Plant Level | blue water footprint of thermoelectric power generation by plant | continuous (≥0) | m3/year |
| Table 6a - Mining water footprint (WF), County Level | blue water footprint of mining activities | continuous (≥0) | m3/year |


## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
| Crop Footprint | crop_wfp | surface and groundwater consumed in annual agricultural production | continuous (≥0) | m3/year | ['crop_type'] |
| Livestock Footprint | livestock_wfp | surface and groundwater consumed in annual livestock production | continuous (≥0) | m3/year | ['livestock_type'] |
| Commercial, Industrial, and Institutional Footprint | cii_wfp | surface and groundwater consumed in annual commercial, industrial, and institutional activities | continuous (≥0) | m$^3$/year | ['cii_type'] |
| Thermoelectric Footprint | thermo_wfp | surface and groundwater consumed in annual thermoelectric cooling | continuous (≥0) | m3/year | ['thermo_type'] |
| Mining Footprint | mining_wfp | surface and groundwater consumed in annual mining activities | continuous (≥0) | m3/year | ['mining_type'] |
| Dominant Sector | dominant_sector | the sector with the highest water footprint in the region | categorical | - | [] |


### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
| Crop Type | crop_type | All Crops<br>Berries<br>Cereals<br>Legumes<br>Nuts<br>Oilseeds<br>Silage<br>Tree and Vine Fruits<br>Tropical Fruits<br>Vegetables<br>Other Crops | all<br>berries<br>cereals<br>legumes<br>nuts<br>oilseeds<br>silage<br>treefruits<br>tropfruits<br>vegetables<br>other |
| Livestock Type | livestock_type | All Livestock<br>Beef and Other Cattle<br>Broilers and Other Chickens<br>Dairy Cows<br>Goats<br>Laying Hens<br>Hogs and Pigs<br>Sheep and Lambs<br>Turkeys | all<br>beefcattle<br>chickens<br>dairycows<br>goats<br>hens<br>pigs<br>sheep<br>turkeys |
| Commercial, Industrial, and Institutional Type | cii_type | All CII Activities<br>Agriculture, Forestry, Fishing and Hunting<br>Mining, Quarrying, and Oil and Gas Extraction<br>Utilities<br>Construction<br>Manufacturing<br>Wholesale Trade<br>Retail Trade<br>Transportation and Warehousing<br>Information<br>Finance and Insurance<br>Real Estate and Rental and Leasing<br>Professional, Scientific, and Technical Services<br>Management of Companies and Enterprises<br>Administrative and Support and Waste Management and Remediation Services<br>Educational Services<br>Health Care and Social Assistance<br>Arts, Entertainment, and Recreation<br>Accommodation and Food Services<br>Other Services (except Public Administration)<br>Public Administration | all<br>11<br>21<br>22<br>23<br>31<br>42<br>44<br>48<br>51<br>52<br>53<br>54<br>55<br>56<br>61<br>62<br>71<br>72<br>81<br>92 |
| Cooling Type | thermo_type | All Cooling Types<br>Recirculating<br>Once-Through | all<br>rc<br>ot |
| Mining Type | mining_type | All Mining Activities | all |


## Processing Steps
The original High Resolution Water Footprints of Production dataset provides estimated water use per year associated with various activities at various resolutions. Here, we process each activity category independently, and then combine all of the information into a single dataframe. Note that we exclude aquaculture data, as it is only provided at the state level and thus would be difficult to disaggregate.

**Crops**:
We aggregate crop water footprints by crop type using the following crop-to-category conversions:
| Crop Name | Assigned Category |
| --- | --- |
| ALMONDS  | nuts |
| APPLES  | treefruits |
| APRICOTS  | treefruits |
| ARTICHOKES  | vegetables |
| ASPARAGUS  | vegetables |
| AVOCADOS  | treefruits |
| BANANAS  | tropfruits |
| BARLEY  | cereals |
| BEANS, DRY EDIBLE, (EXCL LIMA)  | legumes |
| BEANS, DRY EDIBLE, LIMA  | legumes |
| BEANS, GREEN, LIMA  | legumes |
| BEANS, SNAP  | legumes |
| BEETS  | vegetables |
| BLACKBERRIES, INCL DEWBERRIES & MARIONBERRIES  | berries |
| BLUEBERRIES, TAME  | berries |
| BLUEBERRIES, WILD  | berries |
| BOYSENBERRIES  | berries |
| BROCCOLI  | vegetables |
| BRUSSELS SPROUTS  | vegetables |
| BUCKWHEAT  | cereals |
| CABBAGE, CHINESE  | vegetables |
| CABBAGE, HEAD  | vegetables |
| CABBAGE, MUSTARD  | vegetables |
| CAMELINA  | oilseeds |
| CANOLA  | oilseeds |
| CARROTS  | vegetables |
| CAULIFLOWER  | vegetables |
| CELERY  | vegetables |
| CHERRIES, SWEET  | treefruits |
| CHERRIES, TART  | treefruits |
| CHESTNUTS  | nuts |
| CHICORY  | vegetables |
| COFFEE  | other |
| CORN, GRAIN  | cereals |
| CORN, SILAGE  | silage |
| COTTON  | other |
| CRANBERRIES  | berries |
| CUCUMBERS  | vegetables |
| CURRANTS  | berries |
| DAIKON  | vegetables |
| DATES  | treefruits |
| DILL, OIL  | other |
| EGGPLANT  | vegetables |
| EMMER & SPELT  | cereals |
| ESCAROLE & ENDIVE  | vegetables |
| FIGS  | treefruits |
| FLAXSEED  | oilseeds |
| GARLIC  | vegetables |
| GINGER ROOT  | vegetables |
| GINSENG  | other |
| GRAPEFRUIT  | treefruits |
| GRAPES  | treefruits |
| GRASSES & LEGUMES, OTHER, SEED  | silage |
| GRASSES & LEGUMES TOTALS, SEED  | silage |
| GREENS, COLLARD  | vegetables |
| GREENS, KALE  | vegetables |
| GREENS, MUSTARD  | vegetables |
| GREENS, TURNIP  | vegetables |
| GUAR  | legumes |
| GUAVAS  | tropfruits |
| HAY & HAYLAGE  | silage |
| HAZELNUTS  | nuts |
| HERBS, DRY  | other |
| HOPS  | other |
| HORSERADISH  | vegetables |
| JOJOBA  | other |
| KIWIFRUIT  | treefruits |
| KUMQUATS  | treefruits |
| LEMONS  | treefruits |
| LENTILS  | legumes |
| LETTUCE  | vegetables |
| LIMES  | treefruits |
| LOGANBERRIES  | berries |
| MACADAMIAS  | nuts |
| MANGOES  | tropfruits |
| MELONS, CANTALOUP  | tropfruits |
| MELONS, HONEYDEW  | tropfruits |
| MELONS, WATERMELON  | tropfruits |
| MILLET, PROSO  | cereals |
| MINT, OIL  | other |
| MUSTARD, SEED  | oilseeds |
| NECTARINES  | treefruits |
| OATS  | cereals |
| OKRA  | vegetables |
| OLIVES  | treefruits |
| ONIONS, DRY  | vegetables |
| ONIONS, GREEN  | vegetables |
| ORANGES  | treefruits |
| PAPAYAS  | tropfruits |
| PARSLEY  | vegetables |
| PASSION FRUIT  | tropfruits |
| PEACHES  | treefruits |
| PEANUTS  | nuts |
| PEARS  | treefruits |
| PEAS, AUSTRIAN WINTER  | legumes |
| PEAS, CHINESE (SUGAR & SNOW)  | legumes |
| PEAS, DRY EDIBLE  | legumes |
| PEAS, DRY, SOUTHERN (COWPEAS)  | legumes |
| PEAS, GREEN, (EXCL SOUTHERN)  | legumes |
| PEAS, GREEN, SOUTHERN (COWPEAS)  | legumes |
| PECANS  | nuts |
| PEPPERS, BELL  | vegetables |
| PEPPERS, CHILE  | vegetables |
| PERSIMMONS  | treefruits |
| PINEAPPLES  | tropfruits |
| PISTACHIOS  | nuts |
| PLUM-APRICOT HYBRIDS, INCL PLUMCOTS & PLUOTS  | treefruits |
| PLUMS & PRUNES  | treefruits |
| POMEGRANATES  | treefruits |
| POPCORN, SHELLED  | cereals |
| POTATOES  | vegetables |
| PUMPKINS  | vegetables |
| RADISHES  | vegetables |
| RAPESEED  | oilseeds |
| RASPBERRIES  | berries |
| RHUBARB  | vegetables |
| RICE  | cereals |
| RYE  | cereals |
| SAFFLOWER  | oilseeds |
| SESAME  | oilseeds |
| SORGHUM, GRAIN  | cereals |
| SORGHUM, SILAGE  | silage |
| SORGHUM, SYRUP  | other |
| SOYBEANS  | oilseeds |
| SPINACH  | vegetables |
| SQUASH  | vegetables |
| STRAWBERRIES  | berries |
| SUGARBEETS  | other |
| SUGARCANE, SEED  | other |
| SUGARCANE, SUGAR  | other |
| SUNFLOWER  | oilseeds |
| SWEET CORN  | vegetables |
| SWEET POTATOES  | vegetables |
| TANGELOS  | treefruits |
| TANGERINES  | treefruits |
| TARO  | vegetables |
| TOBACCO  | other |
| TOMATOES, IN THE OPEN  | vegetables |
| TRITICALE  | cereals |
| TURNIPS  | vegetables |
| WALNUTS, ENGLISH  | nuts |
| WATERCRESS  | vegetables |
| WHEAT  | cereals |
| WILD RICE  | cereals |

**Livestock**:
We simply retain and rename the original livestock category classifications.

**Commercial, Industrial, and Institutional (CII)**:
First, we aggregate the CII water footprints by 2012 [NAICS category](https://www.census.gov/naics/?58967?yearbck=2012). Because these values are provided at the CFS area level, we disaggregate to the county level by assuming the fraction of a CFS area's footprint attributable to a given county is equal to the fractional area of the CFS area that the county occupies. We assign counties to a given CFS area based on the [2012 US Census definitions](https://www2.census.gov/programs-surveys/cfs/technical-documentation/geographies/list2012.xlsx), merging some CFS areas as done in the original dataset. Supporting information from 2012 was used as it was the most recent available data at the time the original WFP dataset was published.

**Thermoelectric**:
We extract the blue water footprint for once-through versus recirculating cooling system power plants and aggregate by county.

**Mining**:
We extract the blue water footprint for mining by county as reported.

        
