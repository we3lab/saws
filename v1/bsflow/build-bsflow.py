#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bsflow.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Baseflow (bsflow)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, load_saws_gdf, scale_to_geo_unit_cols_dict

import pandas as pd
import geopandas as gpd
import numpy as np

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'bsflow',
        'name' : 'Baseflow',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'huc12',
        'category' : 'Fresh Surface and Groundwater',

        # source
        'source_institution' : 'USGS',
        'source_link' : 'https://www.sciencebase.gov/catalog/item/66fd7083d34edc655a85f049',
        'download_link' : 'https://prod-is-usgs-sb-prod-content.s3.amazonaws.com/66fd7083d34edc655a85f049/nhm_wrf_ensemble_baseflow_mm.csv?AWSAccessKeyId=AKIAI7K4IX6D4QLARINA&Expires=1751568334&Signature=IDdhoJbLQvvmqY1Q3WPHYzEeHW4%3D',
        'citation' : 'Martinez, A.J., Padilla, J.A., and Gorski, G., 2025, Monthly ensemble outputs from the National Hydrologic Model Precipitation-Runoff Modeling System and the Weather Research and Forecasting model hydrologic modeling system for the conterminous United States, Alaska, Hawaii, and Puerto Rico for water years 2010–2020: U.S. Geological Survey data release, https://doi.org/10.5066/P1RBMDUT.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'baseflow' : {
                'title' : 'Baseflow',
                'value_type' : 'numeric',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Baseflow (mm)'
                },
                'description' : 'The component of total streamflow that is derived from subsurface sources with generally longer travel times than quickflow. Baseflow sustains streamflow when no immediate precipitation has occurred and is a mixture of water sourced from deep or shallow groundwater and/or soil moisture.',
                'scale' : 'continuous (≥0)',
                'units' : 'mm'
            },
        },
        'parameters' : {},
        'time' : {
            'Year' : (2009, 2020, 1),
            'Month': (1, 12, 1),
        }, 
        
        # narrative of processing steps
        'processing_steps' : """As part of its Integrated Water Availability Assessment, USGS generated estimated baseflow values at the HUC-12 resolution for monthly time steps from October 2009 to September 2020. We first aggregate these values to the HUC-8 resolution using an areally weighted averaging transformation before converting to the other SAWS resolutions.
        """
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link)
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'HUC' : 'huc12'
    }
    col_config_dict.update({col : f'baseflow-{col}' for col in data.data_dict['raw'].columns if col != 'HUC'})
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Ensemble Baseflow' : {
            'description' : 'the component of total streamflow that is derived from subsurface sources with generally longer travel times than quickflow',
            'scale' : 'continuous (≥0)',
            'units' : 'mm'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # pad huc12 id to 12 digits
    df['huc12'] = df['huc12'].apply(lambda x: str(x).zfill(12))

    # aggregate to huc8 resolution
    # load huc12 geodataframe
    huc12_url = 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/WBD_NATIONAL_HUC12.zip'
    huc12_gdf = load_data_from_url(huc12_url, zipped=True, filepath='WBD_NATIONAL_HUC12.shp')

    # overlay with state boundaries
    st_gdf = load_saws_gdf('state', full_res=True)
    huc12_gdf = gpd.overlay(huc12_gdf, st_gdf, how='intersection')

    # generate huc12id from huc12 and state alpha
    huc12_gdf['huc12id'] = huc12_gdf['huc12'] + '_' + huc12_gdf['state_alpha']

    # merge geometry to data
    df = huc12_gdf[['huc12id','huc12','geometry']].merge(df, on='huc12', how='left')
    df.drop(columns=['huc12'], inplace=True)
    df.set_index('huc12id', inplace=True)

    # create an empty huc8 dataframe to store data
    huc8_gdf = load_saws_gdf('huc8')
    data_cols = [col for col in df.columns if col not in ('huc12id', 'geometry')]
    huc8_df = pd.DataFrame(index=huc8_gdf['huc8id'], columns=data_cols)

    # iterate through huc8 regions, find nested huc12 regions, and calculate weighted average (faster than overlap matrix)
    for huc8id in huc8_df.index:
        huc8 = huc8id.split('_')[0]
        state_alpha = huc8id.split('_')[1]
        huc_data = df[(df.index.str.startswith(huc8)) & (df.index.str.endswith(state_alpha))].copy()
        huc_data.dropna(subset=data_cols, inplace=True) # drop rows with null values in data cols so whole unit doesn't become na
        huc_data['area'] = huc_data['geometry'].area
        huc_data['frac_area'] = huc_data['area'] / huc_data['area'].sum() # calculate fraction of area
        conv_factors = huc_data['frac_area'].values.reshape(1,-1)
        conv_data = np.matmul(conv_factors, huc_data[data_cols].values) # multiply conversion factors by data values
        huc8_df.loc[huc8id,:] = conv_data

    # reset index
    huc8_df.reset_index(drop=False, inplace=True)

    # make sure data cols are represented as floats
    huc8_df[data_cols] = huc8_df[data_cols].astype(float)

    # overwrite df with huc8 resolution
    df = huc8_df.copy()

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, 'huc8')

    # sort by geo unit
    df = df.sort_values(scale_to_geo_unit_cols_dict['huc8']).reset_index(drop=True)
    print('Finished filterting and sorting geographic units.', end='\n')

    ##########################################
    ### CONVERT TO OTHER RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'baseflow' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, 'huc8', scale_to_geo_unit_cols_dict['huc8'], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')