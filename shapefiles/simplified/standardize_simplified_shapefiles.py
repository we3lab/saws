#######################################################################################

# PROJECT: SAWS
# FILE NAME: standardize_simplified_shapefiles.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# This python file contains the code used to standardize the shapefiles simplified
# on mapshaper.org (see shapefiles_generation.md for more details) to the same
# exterior boundary.

#######################################################################################
#######################################################################################

import geopandas as gpd
from shapely.geometry import Polygon
from shapely import intersection_all
import os
import sys

# add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from project_utils import saws_crs, saws_scales, scale_to_geo_unit_cols_dict, shapefile_dir

##########################################
### LOAD DATA
##########################################
def load_shapefiles():
    """
    Loads simplified shapefiles from local directory.

    Returns:
    gdf_dict : dict
        Dictionary with key, value pairs corresponding to scale and appropraite geodataframe.
        Available Keys – 'county', 'state', 'nation', 'huc2', 'huc4', 'huc6', 'huc8'

    """
    gdf_dict = {}
    for scale in saws_scales:
        gdf = gpd.read_file(f'conus_{scale}_boundaries_simplified.json').set_crs(saws_crs, allow_override=True)
        gdf['geometry'] = gdf['geometry'].make_valid()
        gdf_dict[scale] = gdf.copy()
    return gdf_dict

##########################################
### STANDARDIZE BOUNDARIES
##########################################
def standardize_boundaries(gdf_dict):
    """
    Standardizes the exterior boundaries of all geodataframes in gdf_dict.
    
    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with standardized exterior boundaries.

    """

    mainland_polys = {scale: Polygon(shell=gdf.geometry.union_all().exterior) for scale, gdf in gdf_dict.items()}
    mainland_mask = intersection_all(list(mainland_polys.values()))

    for scale, gdf in gdf_dict.items():
        # clip to standard exterior boundary
        gdf = gpd.clip(gdf_dict[scale], mask=mainland_mask)

        # remove geometries that are not polygons
        geo_col = scale_to_geo_unit_cols_dict[scale]
        gdf = gdf.explode()[gdf.explode().geometry.geom_type == 'Polygon'].dissolve(by=geo_col)

        gdf_dict[scale] = gdf.copy()
    
    return gdf_dict

##########################################
### EXPORT FINAL SHAPEFILES
##########################################
def export_shapefiles(gdf_dict):
    """
    Exports all geodataframes to shapefiles directory.

    Arguments:
    gdf_dict : dict

    """
    for scale, gdf in gdf_dict.items():
        filename = f'conus_{scale}_boundaries.geojson'
        gdf_dict[scale].to_file(os.path.join(shapefile_dir, filename), driver='GeoJSON')

    return

##########################################
##########################################
### MAIN
##########################################
##########################################
if __name__ == "__main__":
    gdf_dict = {}

    # load simplified shapefiles and make sure geometries are valid
    print('Loading simplified shapefiles...', end='\r')
    gdf_dict = load_shapefiles()
    print('Finished loading simplified shapefiles.', end='\n')

    # standardize exterior boundaries for all gdfs
    print('Standardizing exterior boundaries...', end='\r')
    gdf_dict = standardize_boundaries(gdf_dict)
    print('Finished standardizing exterior boundaries.', end='\n')

    # export shapefiles
    print('Exporting all files to shapefile directory...', end='\r')
    export_shapefiles(gdf_dict)
    print('Finished exporting all files to shapefile directory.', end='\n')

    print('Shapefile standardization complete!')