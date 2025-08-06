#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-wssri.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Water Supply Sustainability Risk Index (wssri)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'wssri',
        'name' : 'Water Supply Sustainability Risk Index',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Climate and Water Stress',

        # source
        'source_institution' : 'Tetra Tech Inc. (published in ES&T)',
        'source_link' : 'https://pubs.acs.org/doi/10.1021/es2030774',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/wssri.zip',
        'citation' : 'Roy, Sujoy B., et al. "Projecting water withdrawal and supply for future decades in the US under climate change scenarios." Environmental science & technology 46.5 (2012): 2545-2556.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'wssri' : {
                'title' : 'Water Supply Sustainability Risk Index',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlOrBr',
                    'label' : 'Total Index'
                },
                'description' : 'Total Water Supply Sustainability Index',
                'scale' : 'continuous (0-5)',
                'units' : '-'
            }
        },
        'parameters' : {
            'climate_change' : {
                'title' : 'Climate Change Effects',
                'type' : 'radio',
                'opts' : {
                    'cc' : 'With Climate Change Effects',
                    'ncc' : 'No Climate Change Effects',
                }
            }
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """WSSRI scores are pulled directly from the Supporting Information of the published paper (see citation). Though originally provided on a discrete scale of 0-5, we treat the scores as continuous values to facilitate resolution conversion.
    *Note: The original dataset is provided across two files which have been compressed into a single zip file within the SAWS AWS S3 Bucket and can be accessed via the download link above."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = {}
    data.data_dict['raw']['climate_change'] = load_data_from_url(data.download_link, zipped=True, filepath='es2030774_si_006.xls').drop_duplicates() # some rows are repeated twice by accident
    data.data_dict['raw']['no_climate_change'] = load_data_from_url(data.download_link, zipped=True, filepath='es2030774_si_007.xls').drop_duplicates()

    # merge datasets into single dataframe
    data.data_dict['raw']['merged'] = data.data_dict['raw']['climate_change'].merge(
        data.data_dict['raw']['no_climate_change'],
        how='outer',
        on=['FIPS', 'STATE_NAME', 'COUNTY NAME'],
        suffixes=('_cc', '_ncc')
    )
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'FIPS'          : 'geoid',
        'Total Index _ncc' : 'wssri-ncc',
        'Total Index _cc'  : 'wssri-cc',
    }
    df = configure_columns(data.data_dict['raw']['merged'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Total Index' : {
            'description' : 'Total Water Supply Sustainability Index',
            'scale' : 'discrete (1-5)',
            'units' : '-'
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
        'wssri' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')