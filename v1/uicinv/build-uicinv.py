#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-uicinv.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# UIC Injection Well Inventory (uicinv)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from project_utils import scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'uicinv',
        'name' : 'UIC Injection Well Inventory',
        'level' : 1,
        'type' : 'fixed',
        'native_resolution' : 'state',
        'category' : 'Water Service Administration and Infrastructure',

        # source
        'source_institution' : 'EPA',
        'source_link' : 'https://www.epa.gov/uic/uic-injection-well-inventory',
        'download_link' : 'https://www.epa.gov/system/files/other-files/2023-11/state_fy22_inventory.xlsx',
        'citation' : 'US Environmental Protection Agency, UIC Injection Well Inventory (2022). https://www.epa.gov/uic/uic-injection-well-inventory.',
        'update_frequency' : 'Irregular (years)',

        # attributes, parameters, time
        'attributes' : {
            'count' : {
                'title' : 'Count',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGn',
                    'label' : 'Count'
                },
                'description' : 'number of wells (or sites) in state',
                'scale' : 'integer (≥0)',
                'units' : 'number of wells/sites'
            }
        },
        'parameters' : {
            'class' : {
                'title' : 'Class',
                'type' : 'dropdown',
                'opts' : {
                    'c1' : 'Class I',
                    'c2' : 'Class II',
                    'c3' : 'Class III',
                    'c4' : 'Class IV',
                    'c5' : 'Class V',
                    'c6' : 'Class VI',
                    'all': 'All Classes'
                }
            },
            'type' : {
                'title' : 'Subcategory',
                'type' : 'radio',
                'opts' : {
                    'haz' : 'Hazardous Wells',
                    'disp' : 'Disposal Wells',
                    'rec' : 'Recovery Wells',
                    'sites' : 'Injection Sites',
                    'other' : 'Other Wells',
                    'total' : 'Total Wells'
                }
            }
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """EPA has published an inventory of UIC injection wells in the United States by state. The most recent inventory available is from 2022 and includes well counts for Class I-VI injection wells, with some classes broken up into subcategories. We adopt these counts directly, summing across subcategories where necessary to get total Class well counts."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, na_values=['-'])
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'State' : 'state_alpha',
        'Class I Hazardous Wells' : 'count-c1_haz',
        ' Class I Other Wells' : 'count-c1_other',
        'Class II Disposal Wells' : 'count-c2_disp',
        'Class II Recovery Wells' : 'count-c2_rec',
        'Class II Other Wells' : 'count-c2_other',
        'Class III Sites' : 'count-c3_sites',
        'Class III Wells' : 'count-c3_total',
        'Class IV Wells' : 'count-c4_total',
        'Class V Wells' : 'count-c5_total',
        'Class VI Wells' : 'count-c6_total'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Class I Hazardous Wells' : {
            'description' : 'deep injection wells for hazardous waste',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class I Other Wells' : {
            'description' : 'deep injection wells for non-hazardous industrial waste, municipal wastewater, and radioactive waste',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class II Disposal Wells' : {
            'description' : 'oil and gas disposal wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class II Recovery Wells' : {
            'description' : 'oil and gas enhanced recovery wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class II Other Wells' : {
            'description' : 'other oil and gas related injection wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class III Sites' : {
            'description' : ' sites with solution mining wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of sites'
        },
        'Class III Wells' : {
            'description' : 'solution mining wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class IV Wells' : {
            'description' : 'shallow hazardous and radioactive injection wells',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class V Wells' : {
            'description' : 'wells for injection of non-hazardous fluids into or above underground sources of drinking water',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
        'Class VI Wells' : {
            'description' : 'wells used for geologic sequestrationo of carbon dioxide',
            'scale' : 'integer (≥0)',
            'units' : 'number of wells'
        },
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # replace NaN (originally '-') with 0
    df = df.fillna(0)
    # convert columns to numeric
    for col in df.columns:
        if col.startswith('count'):
            df[col] = df[col].astype(int)
    # add columns for total class counts
    for c in ['c1','c2','c3', 'c4', 'c5', 'c6']:
        if f'count-{c}_total' not in df.columns:
            df[f'count-{c}_total'] = df.filter(like=f'count-{c}').sum(axis=1)

    # sort columns by class
    df = df[['state_alpha'] + sorted([col for col in df.columns if col.startswith('count')])]

    # add column for total injection wells
    df['count-all_total'] = df.filter(like='_total').sum(axis=1)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, data.native_resolution)

    # sort by geoid
    df = df.sort_values(scale_to_geo_unit_cols_dict[data.native_resolution]).reset_index(drop=True)
    print('Finished filterting and sorting geographic units.', end='\n')

    ##########################################
    ### SAVE TO DATA DICT
    ##########################################
    print('Saving to data dictionary...', end='\r') # fixed type, can't convert resolution
    data.data_dict.update({data.native_resolution : df})
    print('Finished saving to data dictionary.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')