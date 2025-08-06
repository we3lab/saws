#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwarl.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Water Supply Adoption Readiness Levels (arl)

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
        'code' : 'arl',
        'name' : 'Water Supply Adoption Readiness Levels',
        'level' : 1,
        'type' : 'fixed',
        'native_resolution' : 'state',
        'category' : 'Water Rights, Law, and Policy',

        # source
        'source_institution' : 'Stanford University',
        'source_link' : 'N/A',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_arls.xlsx',
        'citation' : 'Developed by Meerashree Sundara Raju',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'arl' : {
                'title' : 'Adoption Readiness Level',
                'value_type' : 'categorical',
                'categories' : [1, 2, 3, 4],
                'legend' : {
                    'colormap' : 'RdYlGn',
                    'label' : 'Level'
                },
                'description' : 'level of readiness for adoption of water supply',
                'scale' : 'categorical',
                'units' : '-'
            },
            'popup_description' : {
                'include_as_attribute' : False
            }
        },
        'parameters' : {
            'water_supply' : {
                'title' : 'Water Supply',
                'type' : 'dropdown',
                'opts' : {
                    'bgw' : 'Brackish Groundwater'
                },
            }
    },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """This dataset was developed internally by Meerashree Sundara Raju through extensive literature review and data collection. The dataset is currently limited to brackish groundwater but will be updated in future versions with additional water supplies.. Adoption Readiness Levels (ARLs) were assigned to each state based on available evidence of plans for or implementation of brackish groundwater as a water supply within the state. ARLs range from 1 to 4 and are defined as follows:

| ARL | Description |
|-----|-------------|
| 1   | No mention of brackish groundwater observed in state's strategic water supply plans or policies. No discussions, funding, or regulatory actions related to brackish groundwater observed. |
| 2   | State acknowledges brackish groundwater as a potential resource in state water plans, but was not found to have funded any programs, policies, or infrastructure investments related to brackish groundwater development. |
| 3   | State has allocated funds or announced investments for brackish groundwater research, exploration, or development. May include pilot projects, feasibility studies, or planning grants. |
| 4   | Brackish groundwater is actively being used as part of the state's water supply portfolio. Infrastructure, desalination projects, or state-supported initiatives exist. Permitting or policy incentives may be in place to promote use of brackish groundwater. |

A complete set of assigned ARLs, justification for each assignment, and associated sources can be found at the download link listed above.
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
        'state_alpha' : 'state_alpha',
        'bgw_readiness_level' : 'arl-bgw',
        'bgw_description' : 'popup_description-bgw'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'bgw_readiness_level' : {
            'description' : 'level of readiness for adoption of bracksih groundwater',
            'scale' : 'discrete (1-4)',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, data.native_resolution)

    # sort by geo unit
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