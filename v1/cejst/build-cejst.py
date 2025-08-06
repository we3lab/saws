#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-cejst.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Disadvantaged Communities (cejst)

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
        'code' : 'cejst',
        'name' : 'Disadvantaged Communities',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'census',
        'category' : 'Social and Demographic Factors',

        # source
        'source_institution' : 'Climate Program Portal (formerly CEQ)',
        'source_link' : 'https://climateprogramportal.org/resource/climate-and-economic-justice-screening-tool-cejst/',
        'download_link' : 'https://12cf57a2.delivery.rocketcdn.me/wp-content/uploads/2025/02/2.0-communities.xlsx',
        'citation' : 'Climate Program Portal. Unofficial Climate and Economic Justice Screening Tool (CEJST) 2.0. (2025) https://climateprogramportal.org/resource/climate-and-economic-justice-screening-tool-cejst/',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'pct_disadvantaged' : {
                'title' : 'Percent Disadvantaged',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'OrRd',
                    'label' : 'Percent of Population'
                },
                'description' : 'percent of population classified as disadvantaged',
                'scale' : 'continuous (0-1)',
                'units' : '-'
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """The Climate and Economic Justice Screening Tool (CEJST) was initially established by CEQ in response to President Biden's Executive Order 14008, which established the Justice40 initiative. As of January 22, 2025, the tool is no longer available on the White House/CEQ website, but several groups have archived the underlying data, which we use here. 

The original tool classifies census tracts as disadvantaged based on indicators of burdens (e.g. climate change, health, housing, pollution, workforce, etc.):
    *A community is classified as disadvantaged if it is in a census tract that is (1) at or above the threshold for one or more environmental, climate, or other burdens, and (2) at or above the threshold for an associated socioeconomic burden. In addition, a census tract that is completely surrounded by disadvantaged communities and is at or above the 50% percentile for low income is also considered disadvantaged.*

Here, we use the most recent CEJST data to calculate the percent of a county's population classified as disadvantaged and then convert to the other SAWS resolutions using our areally weighted averaging transformation."""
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
        'Census tract 2010 ID' : 'census_id',
        'Identified as disadvantaged' : 'disadvantaged',
        'Total population' : 'population'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Identified as disadvantaged' : {
            'description' : 'boolean indicator of whether census tract is considered disadvantaged according to CEJST criteria',
            'scale' : 'boolean (T/F)',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    
    # identify county geoid based on census tract
    df['geoid'] = df['census_id'].astype(str).str.zfill(11).str[:5]

    # calculate disadvantaged population in each census tract
    df['pop_disadvantaged'] = df['population'] * df['disadvantaged'].astype(int)

    # groupby geoid and calculate total disadvantaged population and total population
    df = df.groupby('geoid').agg({'population':'sum', 'pop_disadvantaged':'sum'}).reset_index()

    # calculate percent disadvantaged
    df['pct_disadvantaged'] = df['pop_disadvantaged'] / df['population']

    # drop unnecessary columns
    df = df.drop(columns=['population', 'pop_disadvantaged'])

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, 'county')

    # sort by geo unit
    df = df.sort_values(scale_to_geo_unit_cols_dict['county']).reset_index(drop=True)
    print('Finished filterting and sorting geographic units.', end='\n')

    ##########################################
    ### CONVERT TO OTHER RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'pct_disadvantaged' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, 'county', scale_to_geo_unit_cols_dict['county'], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')