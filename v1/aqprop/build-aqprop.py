#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-aqprop.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Aquifer Properties (aqprop)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, saws_scales, load_saws_gdf, scale_to_geo_unit_cols_dict

import geopandas as gpd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'aqprop',
        'name' : 'Aquifer Properties',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'grid05',
        'category' : 'Geographic and Hydrogeologic Features',

        # source
        'source_institution' : 'PNNL',
        'source_link' : 'https://data.msdlive.org/records/h2wjr-te507',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/aquifer_properties.zip',
        'citation' : 'Niazi, H., Watson, D., Hejazi, M., Yonkofski, C., Ferencz, S., Vernon, C., Graham, N., Wild, T., & Yoon, J. (2024). Global Geo-processed Data of Aquifer Properties by 0.5° Grid, Country and Water Basins. MultiSector Dynamics-Living, Intuitive, Value-adding, Environment. https://doi.org/10.57931/2484226',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'porosity' : {
                'title' : 'Porosity',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Porosity (%)'
                },
                'description' : 'soil porosity',
                'scale' : 'continuous (0-1)',
                'units' : '-'
            },
            'aquifer_thickness' : {
                'title' : 'Aquifer Thickness',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Porosity (%)'
                },
                'description' : 'aquifer thickness',
                'scale' : 'continuous (≥0)',
                'units' : 'm'
            },
            'depth_to_water' : {
                'title' : 'Depth to Groundwater',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Depth to Groundwater (m)'
                },
                'description' : 'depth to groundwater',
                'scale' : 'continuous (≥0)',
                'units' : 'm'
            },
            'recharge' : {
                'title' : 'Recharge Rate',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Rate (m/year)'
                },
                'description' : 'long-term annual averaged recharge rates',
                'scale' : 'continuous (≥0)',
                'units' : 'm/year'
            },
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """Here, we use PNNL's Global Geo-processed Data of Aquifer Properties by 0.5° Grid, Country and Water Basins. This data provides gridded (0.5 x 0.5 degrees) estimates of soil porosity and permeability as well as aquifer thickness and depth to groundwater. We convert this gridded data to the SAWS resolutions using an areal-weighted averaging process. Null values are filled with the nearest non-null neighbor."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='aquifer_properties/inputs_recharge_plus_lakes.shp')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'GrdClID' : 'grid_cell_id',
        'Country' : 'country',
        'Porosty' : 'porosity',
        'Aqfr_th' : 'aquifer_thickness',
        'Dpth_t_' : 'depth_to_water',
        'Recharg' : 'recharge',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Porosty' : {
            'description' : 'soil porosity',
            'scale' : 'continuous (0-1)',
            'units' : '-'
        },
        'Aqfr_th' : {
            'description' : 'aquifer thickness',
            'scale' : 'continuous (≥0)',
            'units' : 'm'
        },
        'Dpth_t_' : {
            'description' : 'depth to groundwater',
            'scale' : 'continuous (≥0)',
            'units' : 'm'
        },
        'Recharg' : {
            'description' : 'long-term annual averaged recharge rates',
            'scale' : 'continuous (≥0)',
            'units' : 'm/year'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # filter to US
    df = df[df['country'] == 'United States'].drop(columns=['country'])

    # clip to mainland US
    us_df = load_saws_gdf('nation', full_res=True)
    df = gpd.clip(df, us_df.total_bounds)

    # make geometry valid
    df['geometry'] = df['geometry'].make_valid()

    # format grid cell id as integer
    df['grid_cell_id'] = df['grid_cell_id'].astype(int)

    # reset index
    df = df.reset_index(drop=True)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'porosity' : 'mean',
        'aquifer_thickness' : 'mean',
        'depth_to_water' : 'mean',
        'recharge' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'grid_cell_id', aggregation_dict, 
                                                    null_to_neg=True, save_matrix=False))

    # interpolate missing values in converted data with nearest neighbor
    for scale, df in data.data_dict.items():
        if scale not in saws_scales:
            continue
        else:
            geo_unit_col = scale_to_geo_unit_cols_dict[scale]
            # get geometry data for scale
            gdf = load_saws_gdf(scale).merge(df, on=scale_to_geo_unit_cols_dict[scale], how='right')
            # identify the nearest neighbors for null values
            interpolate_df = gpd.sjoin_nearest(gdf[gdf.isna().any(axis=1)], 
                                            gdf[~gdf.isna().any(axis=1)], 
                                            how='left', distance_col='distance')
            # fill null values with values from nearest neighbors
            df.set_index(geo_unit_col, inplace=True)
            for i, row in interpolate_df.iterrows():
                null_cell = row[f'{geo_unit_col}_left']
                fill_cell = row[f'{geo_unit_col}_right']
                interpolate_cols = ['porosity', 'aquifer_thickness', 'depth_to_water', 'recharge']
                df.loc[null_cell, interpolate_cols] = df.loc[fill_cell, interpolate_cols].values
            df.reset_index(inplace=True, drop=False)

    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')