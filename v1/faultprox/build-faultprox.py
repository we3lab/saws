#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-faultprox.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Proximity to Fault Line (faultprox)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_roots, filter_to_conus
from project_utils import saws_scales, load_saws_gdf, scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'faultprox',
        'name' : 'Proximity to Fault Line',
        'level' : 2,
        'type' : 'standard',
        'category' : 'Geographic and Hydrogeologic Features',

        # source/roots
        'source_institution' : 'Internally Developed',
        'roots' : ['fault'],

        # attributes, parameters, time
        'attributes' : {
            'distance_to_fault' : {
                'title' : 'Distance',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'bone_r',
                    'label' : 'Distance (km)'
                },
                'description' : 'distance from centroid of geographic unit to nearest fault line',
                'scale' : 'continuous (≥0)',
                'units' : 'km'
            },
        },
        'parameters' : {},
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """Here, we use the GeoPandas `.distance()` function to calculate the minimum distance between each geographic unit's centroid and its nearest fault line."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD ROOT DATASETS
    ##########################################
    print('Loading root datasets...', end='\r')

    # load root datasets
    data.data_dict['roots'] = load_roots('overlay', *data.roots)

    print('Finished loading root datasets.', end='\n')

    ##########################################
    ### PROCESSING AND CALCULATIONS
    ##########################################
    print('Conducting processing and calculations...', end='\r')
    # iterate through saws scales
    for scale in saws_scales:
        # load full resolution geodataframe
        df = load_saws_gdf(scale, full_res=True)[[scale_to_geo_unit_cols_dict[scale], 'geometry']].copy()

        # calculate minimum distance from centroid to coastline in km
        df['distance_to_fault'] = df['geometry'].apply(lambda poly: data.data_dict['roots']['fault'].distance(poly.centroid).min()/1000)

        # filter to conus
        df = filter_to_conus(df, scale)

        # add to data dictionary
        data.data_dict[scale] = df[[scale_to_geo_unit_cols_dict[scale], 'distance_to_fault']]

    print('Finished conducting processing and calculations.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')
