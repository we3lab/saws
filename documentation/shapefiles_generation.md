# Generating Geographic Boundary Shapefiles for SAWS-Supported Resolutions
The geographic shapefiles used throughout SAWS were adapted from US Cenus Bureau and USGS official boundary shapefiles.

## Original Sources
- [County Boundaries Shapefile](https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_county_20m.zip)
- [State Boundaries Shapefile](https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_state_20m.zip)
- [National Boundary Shapefile](https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_nation_20m.zip)
- [Watershed Boundaries Shapefile](https://prd-tnm.s3.amazonaws.com/StagedProducts/Hydrography/WBD/National/GPKG/WBD_National_GPKG.zip)

### Processing
These raw shapefiles were then processed to retain only relevant features and polygons within the contiguous United States (CONUS) in the SAWS designated coordinate reference system (CRS) (Contiguous Albers Equal Area Conic, ESRI:102003). Polygon areas were calculated in units of square meters after CRS conversion, ensuring use of the highest boundary resolution available for these calculations. Watersheds were divided along state lines to facilitate future state-level aggregations and relabeled with internally referenceble "HUC-IDs", in the format "HucCode_StateAlpha". For example, the portion of 8-digit hydrologic unit (HUC-8) 03090203 that falls in Florida received a HUC-ID of 03090203_FL.

The shapefiles output by this process were then simplified using [mapshaper](https://mapshaper.org), using the Visvalingam weighted area method under prevention of shape removal. Shapefiles were simplified to the following extents (0% representing maximum simplification, 100% representing no change):
- National Boundary: 20%
- State Boundaries: 20%
- County Boundaries: 20%
- HUC-8 Watersheds: 0.05%
- HUC-6 Watersheds: 0.30%
- HUC-4 Watersheds: 0.30%
- HUC-2 Watersheds: 0.30%

Simplified shapefiles, which can be found in the [`shapefiles/simplified/`](/shapefiles/simplified/) folder, were then re-standardized to the same exterior boundary using the [`standardize_simplified_shapefiles.py`](/shapefiles/simplified/standardize_simplified_shapefiles.py) script.


To obtain these shapefiles in their native resolutions, run the following command in the [`shapefiles/full_res/`](/shapefiles/full_res/) directory of your local fork of the SAWS repository.

```
python generate_full_resolution_shapefiles.py
```