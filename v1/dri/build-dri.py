#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-dri.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Drought Risk Index (dri)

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
        'code' : 'dri',
        'name' : 'Drought Risk Index',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Climate and Water Stress',

        # source
        'source_institution' : 'FEMA',
        'source_link' : 'https://hazards.fema.gov/nri/',
        'download_link' : 'https://hazards.fema.gov/nri/Content/StaticDocuments/DataDownload//NRI_Table_Counties/NRI_Table_Counties.zip',
        'citation' : 'Federal Emergency Management Agency. (2023). FEMA National Risk Index Data v 1.19.0 [Dataset]. Department of Homeland Security. https://hazards.fema.gov/nri/data-resources',
        'update_frequency' : 'continuous',

        # attributes, parameters, time
        'attributes' : {
            'drought_risk' : {
                'title' : 'Drought Risk',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlOrBr',
                    'label' : 'Drought Risk ($/year)'
                },
                'description' : 'Drought Risk Index value based on event likelihood and associated loss',
                'scale' : 'continuous (≥0)',
                'units' : '$/year'
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """Drought Risk Index values are pulled directly from FEMA's National Risk Index for Natural Hazards and filtered to only include points in CONUS."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='NRI_Table_Counties.csv')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'STCOFIPS' : 'geoid',
        'DRGT_RISKV' : 'drought_risk'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'DRGT_RISKV' : {
            'description' : 'Drought Risk Index value based on event likelihood and associated loss',
            'scale' : 'continuous (≥0)',
            'units' : '$'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # pad geoid with leading zeros
    df['geoid'] = df['geoid'].astype(str).str.zfill(5)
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
    ### CONVERT TO OTHER RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'drought_risk' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')