#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-d2fgw.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Depth to Fresh Groundwater (d2fgw)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_roots
from project_utils import scale_to_geo_unit_cols_dict, saws_scales

import pandas as pd
import numpy as np

if __name__ == '__main__':

    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'd2fgw',
        'name' : 'Depth to Fresh Groundwater',
        'level' : 2,
        'type' : 'standard',
        'category' : 'Fresh Surface and Groundwater',

        # source/roots
        'source_institution' : 'Internally Developed',
        'roots' : ['aqprop'],

        # attributes, parameters, time
        'attributes' : {
            'depth' : {
                'title' : 'Depth',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Depth (ft)'
                },
                'description' : 'depth to fresh groundwater',
                'scale' : 'continuous (≥0)',
                'units' : 'ft'
            },
        },
        'parameters' : {},
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """The `aqprop` dataset provides estimated depths to the water table in units of meters, which we simply convert to feet for ease of comparison to other datasets."""
    }
    data = Dataset(metadata_dict)

    for scale in saws_scales:
        print(f'Processing {scale} data...', end='\r')
        ##########################################
        ### LOAD ROOT DATASETS
        ##########################################
        # load root datasets
        data.data_dict['roots'] = load_roots(scale, *data.roots)

        ##########################################
        ### PROCESSING AND CALCULATIONS
        ##########################################
        # pull relevant info from root df
        df = data.data_dict['roots']['aqprop'][[scale_to_geo_unit_cols_dict[scale], 'depth_to_water']].copy()

        # convert depth to ft
        df['depth'] = df['depth_to_water'].astype(float) * 3.28084  # convert meters to feet

        # add to data dict
        data.data_dict[scale] = df[[scale_to_geo_unit_cols_dict[scale], 'depth']].copy()

        print(f'Finished processing {scale} data.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')