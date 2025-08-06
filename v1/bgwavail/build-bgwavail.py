#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwavail.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Brackish Groundwater Availability (bgwavail)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns
from dataset_builder.transformation import convert_to_saws_resolutions

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'bgwavail',
        'name' : 'Brackish Groundwater Availability',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'grid1',
        'category' : 'Brackish Groundwater',

        # source
        'source_institution' : 'Stanford University',
        'source_link' : 'Not Yet Available',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/brackish_groundwater_availability.geojson',
        'citation' : 'Under Review',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'volume' : {
                'title' : 'Volume',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Volume (m$^3$)'
                },
                'description' : 'estimated total volume of brackish groundwater present in shallowmost aquifers',
                'scale' : 'continuous (≥0)',
                'units' : 'm3'
            },
        },
        'parameters' : {
            'stat' : {
                'title' : 'Statistic',
                'type' : 'dropdown',
                'opts' : {
                    'mean' : 'Mean',
                    'min' : 'Min',
                    'q1' : '25th Percentile',
                    'q2' : 'Median (50th Percentile)',
                    'q3' : '75th Percentile',
                    'max' : 'Max',
                },
            }
        },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """Adkins et al (2025, under review) provide a dataset including statistical estimates of brackish groundwater volumes in CONUS aquifers at a 1˚ grid resolution. We convert these values to SAWS resolutions using our areally weighted averaging transformation."""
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
        'grid_cell_id' : 'grid_cell_id',
        'state_alpha' : 'state_alpha',
        'mean_avail_m3' : 'volume-mean',
        'min_avail_m3' : 'volume-min',
        'q1_avail_m3' : 'volume-q1',
        'q2_avail_m3' : 'volume-q2',
        'q3_avail_m3' : 'volume-q3',
        'max_avail_m3' : 'volume-max',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'mean_avail_m3' : {
            'description' : 'mean estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        },
        'min_avail_m3' : {
            'description' : 'minimum estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        },
        'q1_avail_m3' : {
            'description' : 'first quartile estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        },
        'q2_avail_m3' : {
            'description' : 'median estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        },
        'q3_avail_m3' : {
            'description' : 'third quartile estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        },
        'max_avail_m3' : {
            'description' : 'maximum estimated volume of brackish groundwater in grid cell',
            'scale' : 'continuous (≥0)',
            'units' : 'm3'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # make unique grid cell id's by combining grid cell id with state alpha
    df['grid_cell_id'] = df['grid_cell_id'].astype(str) + '_' + df['state_alpha']
    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'volume' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'grid_cell_id', aggregation_dict, null_to_neg=True, save_matrix=False))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')