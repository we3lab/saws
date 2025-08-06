#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-wrdoc.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Water Rights Allocation Doctrines (wrdoc)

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
        'code' : 'wrdoc',
        'name' : 'Water Rights Allocation Doctrines',
        'level' : 1,
        'type' : 'fixed',
        'native_resolution' : 'state',
        'category' : 'Water Rights, Law, and Policy',

        # source
        'source_institution' : 'National Agricultural Law Center (University of Arkansas) & West Virginia University College of Law',
        'source_link' : 'http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/state_water_rights_doctrines.csv',
        'citation' : 'Richardson, J. J., and Aloi, I. (n.d.). An Agricultural & Food Law Consortium Project: Water Rigths Tables. http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'doc' : {
                'title' : 'Doctrine',
                'value_type' : 'categorical',
                'categories' : ['Riparian', 'Reasonable Use', 'Prior Appropriation', 'Absolute Dominion', 'Correlative Rights', 'Restatement of Torts', 'Hybrid'],
                'legend' : {
                    'colormap' : 'tab10',
                    'label' : 'Doctrine'
                },
                'description' : 'doctrine used to adjudicate water rights within the state',
                'scale' : '-',
                'units' : '-'
            }
        },
        'parameters' : {
            'water_type' : {
                'title' : 'Water Type',
                'type' : 'radio',
                'opts' : {
                    'sw' : 'Surface Water',
                    'gw' : 'Groundwater',
                }
            }
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """The National Agricultural Law Center has published [Water Rights Tables](http://nationalaglawcenter.org/wp-content/uploads/assets/articles/Water-Rights-Tables-Richardson.pdf) that list the water rights allocation doctrines that, according to state common law, govern surface water and percolating groundwater in each US state. Here, we have compiled all of the information from these tables into a single dataset. Relevant notes on these doctrines for some states can be found in the [raw data file](https://saws-database.s3.us-east-2.amazonaws.com/raw_data/state_water_rights_doctrines.csv)."""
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
        'sw_doctrine' : 'doc-sw',
        'gw_doctrine' : 'doc-gw'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'sw_doctrine' : {
            'description' : 'doctrine used by state to adjudicate surface water rights',
            'scale' : '-',
            'units' : '-'
        },
        'gw_doctrine' : {
            'description' : 'doctrine used by state to adjudicate groundwater rights',
            'scale' : '-',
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