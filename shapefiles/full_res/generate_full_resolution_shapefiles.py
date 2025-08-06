#######################################################################################

# PROJECT: SAWS
# FILE NAME: generate_full_resolution_shapefiles.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# This python file contains the code used to generate the full resolution shapefiles
# that serve as a basis for those used throughout SAWS. The files stored directly in 
# the shapefiles directory of the SAWS repository have been compressed through boundary
# smoothing to reduce file size and processing time. Polygon areas and extent of
# overlap between polygons were calculated prior to compression.

# Note: This script takes approximately 12 minutes to run, so it is not intended to be run
# repeatedly. Instead, this script is designed to be run once to generate and save
# full resolution shapefiles for those who want to reference them.

#######################################################################################
#######################################################################################

import geopandas as gpd
import requests
import zipfile
import io
import os
import shutil
from shapely import intersection_all
from shapely.geometry import LinearRing, Polygon
import sys

# add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from project_utils import saws_crs, saws_scales

##########################################
### LOAD DATA
##########################################
def load_raw_shapefiles():
    """
    Loads raw boundary shapefiles from URLs.

    Returns:
    gdf_dict : dict
        Dictionary with key, value pairs corresponding to scale and appropraite geodataframe.
        Available Keys – 'county', 'state', 'nation', 'huc2', 'huc4', 'huc6', 'huc8'
    
    """

    # dictionary of public URLs where files can be accessed
    # Note that the hydrologic unit shapefiles ('huc') are loaded from a zipfile stored in the 
    # SAWS AWS S3 Bucket. This file represents a subset of the USGS Watershed Boundary Dataset
    # which can be downloaded at the following link:
    # https://prd-tnm.s3.amazonaws.com/StagedProducts/Hydrography/WBD/National/GPKG/WBD_National_GPKG.zip
    url_dict = { 
        'county' : 'https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_county_20m.zip',
        'state'  : 'https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_state_20m.zip',
        'nation' : 'https://www2.census.gov/geo/tiger/GENZ2018/shp/cb_2018_us_nation_20m.zip',
        'huc'    : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/WBD_National_HU.zip'
    }

    # dictionary to store all resulting geodataframes
    gdf_dict = {}

    for scale, url in url_dict.items():
        # send request and check response status
        response = requests.get(url)
        if response.status_code != 200:
            response.raise_for_status()
        
        # political boundaries
        if scale != 'huc':
            gdf_dict[scale] = gpd.read_file(response.content).to_crs(saws_crs)
        
        # hydrologic unit boundaries
        else:
            with zipfile.ZipFile(io.BytesIO(response.content)) as wbd_zip:
                wbd_zip.extractall('extracted_data')
                for scale in ['huc2', 'huc4', 'huc6', 'huc8']:
                    filepath = os.path.join('extracted_data', 'WBD_National_HU', f'WBDHU{scale[-1]}.geojson')
                    gdf_dict[scale] = gpd.read_file(filepath).to_crs(saws_crs)
                shutil.rmtree('extracted_data') # remove temporary directory
    
    return gdf_dict

##########################################
### CONFIGURE COLUMNS
##########################################
def configure_shapefile_columns(gdf_dict):
    """
    Renames and reorders columns in geodataframes.

    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with new column configuration.

    """
    dict_of_config_dicts = {
        'county' : {
            'GEOID'   : 'geoid',
            'STATEFP' : 'statefp',
            'NAME'    : 'county_name',
            'geometry': 'geometry'
        },

        'state' : {
            'STATEFP' : 'statefp',
            'STUSPS'  : 'state_alpha',
            'NAME'    : 'state_name',
            'geometry': 'geometry'
        },

        'nation' : {
            'NAME'     : 'nation_name',
            'geometry' : 'geometry'
        },

        'huc2' : {
            'huc2'     : 'huc2',
            'name'     : 'huc_name',
            'geometry' : 'geometry'
        },

        'huc4' : {
            'huc4'     : 'huc4',
            'name'     : 'huc_name',
            'geometry' : 'geometry'
        },

        'huc6' : {
            'huc6'     : 'huc6',
            'name'     : 'huc_name',
            'geometry' : 'geometry'
        },

        'huc8' : {
            'huc8'     : 'huc8',
            'name'     : 'huc_name',
            'geometry' : 'geometry'
        }
    }

    for scale, config_dict in dict_of_config_dicts.items():
        gdf_dict[scale] = gdf_dict[scale][config_dict.keys()].rename(columns=config_dict).copy()
    
    return gdf_dict

##########################################
### REPAIR INVALID GEOMETRIES
##########################################
def repair_invalid_geometries(gdf_dict):
    """
    Repairs invalid geometries in geodataframes.

    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with fully valid geometries.

    """
    for scale, gdf in gdf_dict.items():
        gdf['geometry'] = gdf['geometry'].make_valid()
        
    return gdf_dict

##########################################
### CLIP BORDERS TO MAINLAND US
##########################################
def clip_gdfs_to_mainland(gdf_dict):
    """
    Clips boundaries of geodataframes to the mainland contiguous United States
    such that all external boundaries are identical.

    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with boundaries clipped to mainland CONUS.

    """
    # dissolve all geometries and extract largest polygon (mainland)
    mainland_polys = {}
    for scale, gdf in gdf_dict.items():
        mainland_gdf = gdf.dissolve().explode().reset_index(drop=True)
        mainland_poly = mainland_gdf.geometry.loc[mainland_gdf.geometry.area.idxmax()]
        mainland_polys[scale] = Polygon(shell=mainland_poly.exterior) # makes sure there aren't any holes
        
    # take intersection of all mainland geometries
    mainland_mask = intersection_all(list(mainland_polys.values()))

    # clip remaining boundaries based on nation to get mainland for each
    for scale, gdf in gdf_dict.items():
        gdf_dict[scale] = gpd.clip(gdf_dict[scale], mask=mainland_mask)

    return gdf_dict

##########################################
### SPLIT HUCS BY STATE
##########################################
def split_hucs_by_states(gdf_dict):
    """
    Splits polygons in HUC geodataframes by state.

    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with HUCs split by state.

    """
    state_gdf = gdf_dict['state']

    for scale, huc_gdf in gdf_dict.items():
        if scale.startswith('huc'):
            # overlay state and huc dataframes
            overlay_gdf = gpd.overlay(huc_gdf, state_gdf, how='intersection')

            # identify huc number
            huc_col = scale
            huc_num = huc_col[3:]

            # add hucid column
            hucids = overlay_gdf[huc_col] + '_' + overlay_gdf['state_alpha']
            overlay_gdf.insert(0, f'huc{huc_num}id', hucids)

            gdf_dict[scale] = overlay_gdf

    return gdf_dict

##########################################
### ADD AREA COLUMN
##########################################
def insert_area_m2(gdf_dict):
    """
    Calculates the area of each polygon for each dataframe.

    Arguments:
    gdf_dict : dict

    Returns:
    gdf_dict : dict
        Updated dictionary of geodataframes with an area_m2 column.

    """

    for scale, gdf in gdf_dict.items():
        # determine which index to insert area column
        insert_loc = gdf.columns.get_loc('geometry')
        
        # insert area column
        gdf.insert(insert_loc, 'area_m2', gdf.geometry.area)
    
    return gdf_dict

##########################################
### EXPORT FINAL SHAPEFILES
##########################################
def export_shapefiles(gdf_dict):
    """
    Exports all geodataframes to local directory.

    Arguments:
    gdf_dict : dict

    """
    for scale, gdf in gdf_dict.items():
        filename = f'conus_{scale}_boundaries_full_res.geojson'
        gdf_dict[scale].to_file(filename, driver='GeoJSON')

    return


##########################################
##########################################
### MAIN
##########################################
##########################################
if __name__ == "__main__":

    # load raw shapefile
    print('Loading raw shapefiles...', end='\r')
    gdf_dict = load_raw_shapefiles()
    print('Finished loading raw shapefiles.', end='\n')

    # configure columns
    print('Configuring dataframe columns...', end='\r')
    gdf_dict = configure_shapefile_columns(gdf_dict)
    print('Finished configuring dataframe columns.', end='\n')

    # repair invalid geometries
    print('Repairing invalid geometries...', end='\r')
    gdf_dict = repair_invalid_geometries(gdf_dict)
    print('Finished repairing invalid geometries.', end='\n')

    # clip to conus
    print('Clipping boundaries to mainland...', end='\r')
    gdf_dict = clip_gdfs_to_mainland(gdf_dict)
    print('Finished clipping boundaries to mainland.', end='\n')

    # overlay states on hucs
    print('Splitting HUCs by state...', end='\r')
    gdf_dict = split_hucs_by_states(gdf_dict)
    print('Finished splitting HUCs by state.', end='\n')

    # insert area_m2 column
    print('Calculating polygon areas...', end='\r')
    gdf_dict = insert_area_m2(gdf_dict)
    print('Finished calculating polygon areas.', end='\n')

    # export shapefiles
    print('Exporting all files to full_res directory...', end='\r')
    export_shapefiles(gdf_dict)
    print('Finished exporting all files to full_res directory.', end='\n')

    print('Full resolution shapefile generation complete!')