#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-coast.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Coastlines (coast)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, dict_from_df, load_saws_gdf, scale_to_geo_unit_cols_dict

import geopandas as gpd
from shapely.ops import linemerge
from shapely.geometry import MultiLineString

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'coast',
        'name' : 'Coastlines',
        'level' : 1,
        'type' : 'overlay',
        'native_resolution' : 'custom',
        'category' : 'Geographic and Hydrogeologic Features',

        # source
        'source_institution' : 'US Census Bureau',
        'source_link' : 'https://www.census.gov/cgi-bin/geo/shapefiles/index.php',
        'download_link' : 'https://www2.census.gov/geo/tiger/TIGER2024/COASTLINE/tl_2024_us_coastline.zip',
        'citation' : 'U.S. Census Bureau, "tl_2024_us_coastline", TIGER/Line Shapefiles, 2024, https://www2.census.gov/geo/tiger/TIGER2024/COASTLINE/.',
        'update_frequency' : 'Annually',

        # attributes, parameters, time
        'attributes' : {
            'popup_name' : {
                'title' : 'Coastline Name',
                'value_type' : 'categorical',
                'categories' : ['Atlantic', 'Gulf', 'Pacific'],
                'legend' : {
                    'colormap' : 'tab10',
                    'label' : 'Coastline'
                },
                'description' : 'name of coastline',
                'scale' : '-',
                'units' : '-',
                'include_as_attribute' : True
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """We have retrieved geometry data for the coastlines of the United States from the US Census Bureau TIGER/Line shapefiles for 2024. Here, we filter the original shapefile to only include seawater coastlines of the mainland US. Because the output file is quite large and contains an unnecessary level of detail, we also provide a simplified data file `overlay-coast-simplified.geojson` that has been simplified in GeoPandas using a 1000 m tolerance. This file is intended for use in web applications and other visualizations where a high level of detail is not required, but is used in any downstream calculations (e.g. in generating the `coastprox` dataset).""",
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='tl_2024_us_coastline.shp')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'NAME' : 'popup_name',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'NAME' : {
            'description' : 'name of coastline',
            'scale' : '-',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # clip to conus
    st_df = load_saws_gdf('state')
    df = gpd.clip(df, st_df.total_bounds)

    # drop great lakes
    df = df[df['popup_name'] != 'Great Lakes']

    # dissolve by coast name
    df = df.dissolve(by='popup_name', as_index=False)

    # retain only longest linestring for each coast (drop small islands)
    for i, row in df.iterrows():
        merged = linemerge(row['geometry'])

        if isinstance(merged, MultiLineString):
            main_coastline = max(merged.geoms, key=lambda x: x.length)
        else:
            main_coastline = merged
        
        df.loc[i, 'geometry'] = main_coastline

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### SAVE TO DATA DICT
    ##########################################
    print('Saving to data dictionary...', end='\r') # fixed type, can't convert resolution
    data.data_dict.update({'overlay' : df})
    print('Finished saving to data dictionary.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')

    ##########################################
    ### SIMPLIFY AND EXPORT
    ##########################################
    print('Generating simplified version...', end='\r')
    df['geometry'] = df['geometry'].simplify(tolerance=1000)
    df.to_file('data/overlay-coast-simplified.geojson', driver='GeoJSON')
    print('Finished generating simplified version.', end='\n')