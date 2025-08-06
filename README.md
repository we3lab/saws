<p align="center">
<img width=600 src="images/saws_logo_with_title_vertical.png">
</p>

## Introduction
SAWS is designed to serve as a centralized database of drivers and barriers to the adoption of alternative, non-traditional water sources across the contiguous United States. Our database spans a diverse set of influential factors in this space, touching on the political, economic, social, technological, environmental, and legal considerations of water supply portfolio planning. This repository contains the functions necessary to retrieve, clean, reformat, and compile raw datasets into the SAWS database. For a more interactive data exploration and query experience, please visit the SAWS web app. This repository only supports database creation and updating.

## Navigating the Repository
In this section, we provide details on the organizational structure of the SAWS repository and how to use it. Understanding some of these details, however, requires first understanding the structure of the SAWS database, which can be broken down into three levels, as illustrated in Figure 1. Level 1 datasets are those that have been pulled directly (with minimal processing) from a public source and reorganized into the standardized SAWS format. Level 2 datasets are those that have been newly developed for the purposes of SAWS using information from Level 1 datasets. Level 3 datasets represent the highest level viability metrics that are used to compare viability across water supplies and geographic regions. Note that the database contained in this repository only includes Level 1 and 2 datasets. Level 3 datasets can be created using the SAWS Web Application.

<p align="center">
<img width=80% src="images/saws_database_structure.png">
</p>
<p align="center">
Fig. 1 Diagram of SAWS database structure.
</p>

### Project Utilities
The [`project_utils.py`](project_utils.py) script contains global variables and functions to be used throughout the SAWS project. 

### Shapefiles
Most Level 1 datasets, along with all Level 2 datasets, are provided to users at six geospatial resolutions – county, state, HUC-2, HUC-4, HUC-6, and HUC-8 – which are hereafter referred to collectively as "SAWS-supported resolutions." The [`shapefiles/`](shapefiles) folder contains the official SAWS .geojson files corresponding to each resolution as well as the code used to generate them. For details on shapefile processing, see [`shapefiles_generation.md`](shapefiles/shapefiles_generation.md).

### Dataset Builder
The [`dataset_builder/`](dataset_builder) directory contains a Python package that supports development of datasets of all levels. The [`Dataset`](dataset_builder/dataset.py) class is used to set up a SAWS dataset and assign the appropriate metadata. The [`processing`](dataset_builder/processing.py) module contains functions that can be used to load and clean a variety of data. The [`transformation`](dataset_builder/transformation.py) module contains functions that can be used to convert data between geospatial resolutions. For information on how these conversions are conducted, see [`geo_conversions.md`](documentation/geo_conversions.md).

### Documentation
The [`documentation/`](documentation) directory contains a series of markdown files that contain information on how the database is built and processed. See the table below for a description of each file.

| File | Description |
|-------|-------------|
| [Reading a SAWS Dataset](documentation/read_a_dataset.md) | instructions for interpreting SAWS dataset structures and nomenclature |
| [Generating Geographic Boundary Shapefiles for SAWS-Supported Resolutions](documentation/shapefiles_generation.md) | sources and methods used for generating shapefiles for SAWS-supported resolutions |
| [Geospatial Conversions](documentation/geo_conversions.md) | methods for converting between geospatial resolutions |

### Images
The [`images/`](images) directory contains figures used throughout the documentation in this repository. It does not contain any figures from the database itself.

### SAWS v1.0 Database
The [`v1/`](v1) directory contains all of the metadata, data, and documentation for the v1.0 database, as well as the code used to generate it. The directory contains one folder per dataset, labeled by the dataset's reference code. Each dataset folder is structured as follows:

```
└── [DATASET CODE]/
    ├── build-[DATASET CODE].py -- script used to build dataset, metadata, and documentation
    ├── [DATASET CODE]-metadata.yaml -- dataset metadata to be used for visualization
    ├── [DATASET CODE]-documentation.md -- markdown file with information on data sourcing and processing
    └── data/ -- dataset files at all available resolutions
        ├── county-[DATASET CODE].csv
        ├── huc2-[DATASET CODE].csv
        ├── huc4-[DATASET CODE].csv
        ├── huc6-[DATASET CODE].csv
        ├── huc8-[DATASET CODE].csv
        ├── state-[DATASET CODE].csv
            OR
        └── overlay-[DATASET CODE].geojson
```

## SAWS Database
| Category | Title | Reference Code | Processing Script | Documentation |
|----------|-------|----------------|-------------------|---------------|
| **Social and Demographic Factors** | Social Vulnerability Index | `svi` | [build-svi.py](v1/svi/build-svi.py) | [svi-documentation.md](v1/svi/svi-documentation.md) |
|            | Population Projections | `pop` | [build-pop.py](v1/pop/build-pop.py) | [pop-documentation.md](v1/pop/pop-documentation.md) |
|            | Disadvantaged Communities | `cejst` | [build-cejst.py](v1/cejst/build-cejst.py) | [cejst-documentation.md](v1/cejst/cejst-documentation.md) |
| **Water Use** | Historical Water Withdrawals | `histwwd` | [build-histwwd.py](v1/histwwd/build-histwwd.py) | [histwwd-documentation.md](v1/histwwd/histwwd-documentation.md) |
|            | Water Footprints of Production | `wfp` | [build-wfp.py](v1/wfp/build-wfp.py) | [wfp-documentation.md](v1/wfp/wfp-documentation.md) |
| **Geographic and Hydrogeologic Features** | Subsurface Lithology | `litho` | [build-litho.py](v1/litho/build-litho.py) | [litho-documentation.md](v1/litho/litho-documentation.md) |
|            | Aquifer Properties | `aqprop` | [build-aqprop.py](v1/aqprop/build-aqprop.py) | [aqprop-documentation.md](v1/aqprop/aqprop-documentation.md) |
|            | Coastlines | `coast` | [build-coast.py](v1/coast/build-coast.py) | [coast-documentation.md](v1/coast/coast-documentation.md) |
|            | Proximity to Coastline | `coastprox` | [build-coastprox.py](v1/coastprox/build-coastprox.py) | [coastprox-documentation.md](v1/coastprox/coastprox-documentation.md) |
|            | Major Fault Lines | `fault` | [build-fault.py](v1/fault/build-fault.py) | [fault-documentation.md](v1/fault/fault-documentation.md) |
|            | Proximity to Fault Line | `faultprox` | [build-faultprox.py](v1/faultprox/build-faultprox.py) | [faultprox-documentation.md](v1/faultprox/faultprox-documentation.md) |
| **Fresh Surface and Groundwater** | Depth to Fresh Groundwater | `d2fgw` | [build-d2fgw.py](v1/d2fgw/build-d2fgw.py) | [d2fgw-documentation.md](v1/d2fgw/d2fgw-documentation.md) |
|            | Baseflow | `bsflow` | [build-bsflow.py](v1/bsflow/build-bsflow.py) | [bsflow-documentation.md](v1/bsflow/bsflow-documentation.md) |
|            | Operational Cost of Fresh Groundwater Extraction | `fgwexcost` | [build-fgwexcost.py](v1/fgwexcost/build-fgwexcost.py) | [fgwexcost-documentation.md](v1/fgwexcost/fgwexcost-documentation.md) |
|            | Soil Moisture | `soilmoi` | [build-soilmoi.py](v1/soilmoi/build-soilmoi.py) | [soilmoi-documentation.md](v1/soilmoi/soilmoi-documentation.md) |
|            | Evapotranspiration | `et` | [build-et.py](v1/et/build-et.py) | [et-documentation.md](v1/et/et-documentation.md) |
|            | Snow Water Equivalent | `snoweq` | [build-snoweq.py](v1/snoweq/build-snoweq.py) | [snoweq-documentation.md](v1/snoweq/snoweq-documentation.md) |
|            | Energy Requirements for Fresh Groundwater Extraction | `fgwexen` | [build-fgwexen.py](v1/fgwexen/build-fgwexen.py) | [fgwexen-documentation.md](v1/fgwexen/fgwexen-documentation.md) |
|            | Streamflow | `stflow` | [build-stflow.py](v1/stflow/build-stflow.py) | [stflow-documentation.md](v1/stflow/stflow-documentation.md) |
|            | Quickflow | `qkflow` | [build-qkflow.py](v1/qkflow/build-qkflow.py) | [qkflow-documentation.md](v1/qkflow/qkflow-documentation.md) |
| **Energy and Electricity** | Industrial Electricity Prices | `elecprice` | [build-elecprice.py](v1/elecprice/build-elecprice.py) | [elecprice-documentation.md](v1/elecprice/elecprice-documentation.md) |
|            | Electricity Generation | `elecgen` | [build-elecgen.py](v1/elecgen/build-elecgen.py) | [elecgen-documentation.md](v1/elecgen/elecgen-documentation.md) |
|            | Industrial Electricity Emissions Intensity | `gridco2` | [build-gridco2.py](v1/gridco2/build-gridco2.py) | [gridco2-documentation.md](v1/gridco2/gridco2-documentation.md) |
| **Brackish Groundwater** | Depth to Brackish Groundwater | `d2bgw` | [build-d2bgw.py](v1/d2bgw/build-d2bgw.py) | [d2bgw-documentation.md](v1/d2bgw/d2bgw-documentation.md) |
|            | Operational Cost of Brackish Groundwater Extraction | `bgwexcost` | [build-bgwexcost.py](v1/bgwexcost/build-bgwexcost.py) | [bgwexcost-documentation.md](v1/bgwexcost/bgwexcost-documentation.md) |
|            | Specific Energy Consumption of Brackish Groundwater Desalination | `bgwsec` | [build-bgwsec.py](v1/bgwsec/build-bgwsec.py) | [bgwsec-documentation.md](v1/bgwsec/bgwsec-documentation.md) |
|            | Brackish Groundwater Composition | `bgwcomp` | [build-bgwcomp.py](v1/bgwcomp/build-bgwcomp.py) | [bgwcomp-documentation.md](v1/bgwcomp/bgwcomp-documentation.md) |
|            | Levelized Cost of Brackish Groundwater Desalination | `bgwlcow` | [build-bgwlcow.py](v1/bgwlcow/build-bgwlcow.py) | [bgwlcow-documentation.md](v1/bgwlcow/bgwlcow-documentation.md) |
|            | Brackish Groundwater Availability | `bgwavail` | [build-bgwavail.py](v1/bgwavail/build-bgwavail.py) | [bgwavail-documentation.md](v1/bgwavail/bgwavail-documentation.md) |
|            | Energy Requirements for Brackish Groundwater Extraction | `bgwexen` | [build-bgwexen.py](v1/bgwexen/build-bgwexen.py) | [bgwexen-documentation.md](v1/bgwexen/bgwexen-documentation.md) |
|            | Problematic Scalants for Brackish Groundwater Desalination | `bgwscale` | [build-bgwscale.py](v1/bgwscale/build-bgwscale.py) | [bgwscale-documentation.md](v1/bgwscale/bgwscale-documentation.md) |
| **Water Rights, Law, and Policy** | Water Rights Allocation Doctrines | `wrdoc` | [build-wrdoc.py](v1/wrdoc/build-wrdoc.py) | [wrdoc-documentation.md](v1/wrdoc/wrdoc-documentation.md) |
|            | Drinking Water Quality Standards | `mcl` | [build-mcl.py](v1/mcl/build-mcl.py) | [mcl-documentation.md](v1/mcl/mcl-documentation.md) |
|            | Western Water Rights Allocations | `hardwr` | [build-hardwr.py](v1/hardwr/build-hardwr.py) | [hardwr-documentation.md](v1/hardwr/hardwr-documentation.md) |
|            | Water Supply Adoption Readiness Levels | `arl` | [build-arl.py](v1/arl/build-arl.py) | [arl-documentation.md](v1/arl/arl-documentation.md) |
| **Water Service Administration and Infrastructure** | UIC Injection Well Inventory | `uicinv` | [build-uicinv.py](v1/uicinv/build-uicinv.py) | [uicinv-documentation.md](v1/uicinv/uicinv-documentation.md) |
|            | Public Water Service Areas | `wsa` | [build-wsa.py](v1/wsa/build-wsa.py) | [wsa-documentation.md](v1/wsa/wsa-documentation.md) |
|            | Municipal Desalination Facilities | `desal` | [build-desal.py](v1/desal/build-desal.py) | [desal-documentation.md](v1/desal/desal-documentation.md) |
| **Climate and Water Stress** | Drought Risk Index | `dri` | [build-dri.py](v1/dri/build-dri.py) | [dri-documentation.md](v1/dri/dri-documentation.md) |
|            | Water Supply Sustainability Risk Index | `wssri` | [build-wssri.py](v1/wssri/build-wssri.py) | [wssri-documentation.md](v1/wssri/wssri-documentation.md) |
|            | Temperature and Precipitation Projections | `climate` | [build-climate.py](v1/climate/build-climate.py) | [climate-documentation.md](v1/climate/climate-documentation.md) |
| **Water Quality and Composition** | TDS Exceedance Probabilities | `tdsprob` | [build-tdsprob.py](v1/tdsprob/build-tdsprob.py) | [tdsprob-documentation.md](v1/tdsprob/tdsprob-documentation.md) |

## Authors
- Caroline Adkins, Stanford University, cadkins@stanford.edu
- Carson Tucker, Stanford University, carsont@stanford.edu
- Emily Winn, Stanford University, emruwinn@stanford.edu
- Meerashree Sundara Raju, Stanford University, meerasr@stanford.edu
- Meagan Mauter, Stanford University, mauter@stanford.edu

## Citation
Manuscript in preparation.

## License
This project is licensed under the MIT License. Please see the [LICENSE.md](https://github.com/we3lab/saws) file for details.

## Acknowledgements
The development of SAWS was made possible through the generous support of the National Science Foundation and ExxonMobil. We are especially grateful to ExxonMobil for not only funding this work, but also for providing expert guidance and continued support throughout the project. We thank Lexunit for their collaboration in developing the SAWS web application and for their dedication to building an accessible, user-friendly platform. We also extend our sincere appreciation to the many academic, government, and industry experts who provided valuable input on data selection, processing methodologies, and indicators of viability. Their insights were instrumental in shaping the foundation of this tool.

## Notes
This material is based upon work supported by ExxonMobil as well as the National Science Foundation Graduate Research Fellowship Program under Grant No. DGE-2146755. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the National Science Foundation or ExxonMobil. Any reference to Exxon Mobil Corporation or its affiliates (“ExxonMobil”) funding, work with, or collaboration with the noted third-party organizations does not constitute or imply an endorsement by ExxonMobil of any or all of the positions of such organizations.

## Contact Us
Please contact Caroline Adkins (cadkins@stanford.edu) with any questions.


