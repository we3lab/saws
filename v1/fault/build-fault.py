#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-fault.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Major Fault Lines (fault)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, dict_from_df, load_saws_gdf, scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'fault',
        'name' : 'Major Fault Lines',
        'level' : 1,
        'type' : 'overlay',
        'native_resolution' : 'custom',
        'category' : 'Geographic and Hydrogeologic Features',

        # source
        'source_institution' : 'USGS, Stanford University',
        'source_link' : 'https://earthworks.stanford.edu/catalog/stanford-tt369vk9000',
        'download_link' : 'https://earthworks.stanford.edu/download/file/stanford-tt369vk9000-geojson.json',
        'citation' : 'King, Philip B.. Arndt, Raymond E.. Schruben, Paul G.. Bawiec, Walter J.. Beikman, Helen M.. (2005). Fault Lines: Geology of the Conterminous United States, 2005. [Shapefile]. Geological Survey (U.S.). https://purl.stanford.edu/tt369vk9000',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'fault_type' : {
                'title' : 'Fault Type',
                'value_type' : 'categorical',
                'categories' : ['Fault', 'Low Angle Detachment Fault', 'Normal Fault','Inferred Fault', 'Thrust Fault'],
                'legend' : {
                    'colormap' : 'tab10',
                    'label' : 'Fault Type'
                },
                'description' : 'type of fault line',
                'scale' : '-',
                'units' : '-'
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """This dataset has been directly extracted from its source and formatted for compatibility with the SAWS database."""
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
        'text' : 'fault_type',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'text' : {
            'description' : 'type of fault line',
            'scale' : '-',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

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