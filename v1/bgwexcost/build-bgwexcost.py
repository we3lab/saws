#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwexcost.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Operational Cost of Brackish Groundwater Extraction (bgwexcost)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_roots, saws_scales
from project_utils import scale_to_geo_unit_cols_dict

import pandas as pd
import numpy as np


if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'bgwexcost',
        'name' : 'Operational Cost of Brackish Groundwater Extraction',
        'level' : 2,
        'type' : 'standard',
        'category' : 'Brackish Groundwater',

        # source/roots
        'source_institution' : 'Internally Developed',
        'roots' : ['bgwexen', 'elecprice'],

        # attributes, parameters, time
        'attributes' : {
            'cost' : {
                'title' : 'Extraction Cost',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'cividis_r',
                    'label' : 'Cost ($/m3)'
                },
                'description' : 'energy cost to lift brackish groundwater to the surface',
                'scale' : 'continuous (≥0)',
                'units' : '$/m3'
            },
        },
        'parameters' : {
                'scenario' : {
                    'title' : 'Scenario',
                    'type' : 'dropdown',
                    'opts' : {
                        'lowogs': 'Low Oil and Gas Supply',
                        'lowprice': 'Low Oil Price',
                        'highprice': 'High Oil Price',
                        'lm2025': 'Low Economic Growth',
                        'hm2025': 'High Economic Growth',
                        'ref2025': 'Reference case',
                        'highogs': 'High Oil and Gas Supply',
                        'nocaa111' : 'Alternative Electricity',
                        'lowZTC': 'Low Zero-Carbon Technology Cost',
                        'highZTC': 'High Zero-Carbon Technology Cost'
                    }
                }
            },
            'time' : {
                'Year' : (2025, 2040, 1)
            },
        
        # narrative of processing steps
        'processing_steps' : """We calculate the cost of extracting brackish groundwater by multiplying the energy required to lift the water to the surface (in kWh/m3) by the price of electricity (in $/kWh). The energy required is derived from the `bgwexen' dataset. The price of electricity is sourced from the 'elecprice' dataset, which provides average electricity prices across different regions."""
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
        energy_df = data.data_dict['roots']['bgwexen'].set_index(scale_to_geo_unit_cols_dict[scale])
        price_df = data.data_dict['roots']['elecprice'].set_index(scale_to_geo_unit_cols_dict[scale])

        # create an empty dataframe to store results
        df = pd.DataFrame(index=energy_df.index, columns = [col.replace('electricity_price', 'cost') for col in price_df.columns])

        # calculate operational cost as $/kWh * kWh/m3
        df.loc[:, :] = np.multiply(energy_df.values, price_df.values)
        
        # make sure value cols are read as floats
        df = df.astype(float)

        # reset index and save to data dict
        df = df.reset_index()
        data.data_dict[scale] = df.copy()

        print(f'Finished processing {scale} data.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')
        