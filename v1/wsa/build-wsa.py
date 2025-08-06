#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-wsa.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Public Water Service Areas (wsa)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns

import numpy as np
import pandas as pd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'wsa',
        'name' : 'Public Water Service Areas',
        'level' : 1,
        'type' : 'overlay',
        'native_resolution' : 'custom',
        'category' : 'Water Service Administration and Infrastructure',

        # source
        'source_institution' : 'USGS',
        'source_link' : 'https://data.usgs.gov/datacatalog/data/USGS:608035dcd34e8564d6835790',
        'download_link' : 'https://www.sciencebase.gov/catalog/file/get/608035dcd34e8564d6835790?f=__disk__eb%2F77%2F19%2Feb7719921c39783bc3dcd1453d260ac36bbd08e7',
        'citation' : 'Buchwald, C.A., Houston, N.A., Stewart, J.S., York, B.C., and Valseth, K.J., 2022, <i>Public-supply water service areas within the conterminous United States, 2017</i>: U.S. Geological Survey data release, https://doi.org/10.5066/P9I22Z24.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'popup_name' : {
                'include_as_attribute': False
            },
            'system_size' : {
                'title' : 'System Size',
                'value_type' : 'categorical',
                'categories' : ['Very Small', 'Small', 'Medium', 'Large', 'Very Large'],
                'legend' : {
                    'colormap' : 'OrRd',
                    'label' : 'System Size'
                },
                'description' : 'size of water service area based on population served',
                'scale' : 'categorical',
                'units' : '-',
                'applicable_parameters' : []
            },
            'population' : {
                'title' : 'Population',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'OrRd',
                    'label' : 'Number of People'
                },
                'description' : 'population',
                'scale' : 'integer (≥0)',
                'units' : 'number of people',
                'applicable_parameters' : ['pop_type']
            },
            'area' : {
                'title' : 'Area',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Area (km$^2$)'
                },
                'description' : 'land area of water service area',
                'scale' : 'continuous (≥0)',
                'units' : 'sqkm',
                'applicable_parameters' : []
            }
        },
        'parameters' : {
            'pop_type' : {
                'title' : 'Population Type',
                'type' : 'radio',
                'opts' : {
                    'total' : 'Total',
                    'served' : 'Served',
                }
            }
        },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """USGS published a shapefile with the boundaries of water service areas (WSA) for community water systems (CWS) within the conterminous United States in 2022, representing areas of active service between 2010 and 2020. Here, for simplicity, we take the centroid of each system to give a rough approximation of each WSA's location, and classify system sizes based on the population served and the EPA's classifications of public water systems (see [here](https://echo.epa.gov/help/drinking-water-qlik-dashboard-help#pws) for details):

    | System Size | Population Served |
    |-------------|-------------------|
    | Very Small | ≤ 500 people |
    | Small | 501-3,300 people |
    | Medium | 3,301-10,000 people |
    | Large | 10,001-100,000 people |
    | Very Large | > 100,000 people |
    """
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='WSA_v1/WSA_v1.shp')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'WSA_NAME' : 'popup_name',
        'TPOLYPOP' : 'population-total',
        'TPOPSRV' : 'population-served',
        'WSA_SQKM' : 'area',
        'geometry' : 'geometry'

    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'WSA_NAME' : {
            'description' : 'name of water service area',
            'scale' : 'categorical',
            'units' : '-'
        },
        'TPOLYPOP' : {
            'description' : 'total population within water service area',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'TPOLYSRV' : {
            'description' : 'total population served by water service area',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'WSA_SQKM' : {
            'description' : 'area of coverage for water service area',
            'scale' : 'continuous (≥0)',
            'units' : 'sqkm'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # add a column for system size
    df['system_size'] = pd.cut(df['population-served'], bins=[0, 500, 3300, 10000, 100000, np.inf], labels=['Very Small', 'Small', 'Medium', 'Large', 'Very Large'], right=True)

    # set geometry to centroid of each polygon
    df['geometry'] = df['geometry'].centroid

    # reorder columns
    df = df[['popup_name', 'system_size', 'population-total', 'population-served', 'area', 'geometry']]

    print('Finished conducting dataset-specific processing.', end='\n')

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