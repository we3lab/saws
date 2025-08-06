#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-pop.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Population Projections (pop)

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
        'code' : 'pop',
        'name' : 'Population Projections',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Social and Demographic Factors',

        # source
        'source_institution' : 'NASA Socioeconomic Data and Applications Center (also published in Nature Scientific Data by FSU)',
        'source_link' : 'https://osf.io/9ynfc/',
        'download_link' : 'https://osf.io/download/uh5sj/',
        'citation' : 'Hauer, Mathew E. "Population projections for US counties by age, sex, and race controlled to shared socioeconomic pathway." Scientific data 6.1 (2019): 1-15.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'population' : {
                'title' : 'Population',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'OrRd',
                    'label' : 'Population (number of people)'
                },
                'description' : 'Total population',
                'scale' : 'continuous (≥0)',
                'units' : 'number of people'
            }
        },
        'parameters' : {
            'ssp' : {
                'title' : 'Shared Socioeconomic Pathway',
                'type' : 'radio',
                'opts' : {
                    'ssp1' : 'SSP1',
                    'ssp2' : 'SSP2',
                    'ssp3' : 'SSP3',
                    'ssp4' : 'SSP4',
                    'ssp5' : 'SSP5',
                }
            }
        },
        'time' : {
            'Year' : (2020,2100,5)
        },

        # narrative of processing steps
        'processing_steps' : """The original dataset quantifies population projections for US counties by demographic subgroup. Here, we collapse these subgroups to get total county population projections for each county-year under each of the 5 Shared Socioeconomic Pathways (SSPs)."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='SSP_asrc.csv').groupby(['YEAR', 'STATE', 'COUNTY', 'GEOID']).agg({
            'SSP1': 'sum',
            'SSP2': 'sum',
            'SSP3': 'sum',
            'SSP4': 'sum',
            'SSP5': 'sum'
        }).reset_index() # group by year, state, county, and geoid to get total population projections for each SSP for each county
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
            'YEAR' : 'year',
            'GEOID': 'geoid',
            'SSP1' : 'ssp1',
            'SSP2' : 'ssp2',
            'SSP3' : 'ssp3',
            'SSP4' : 'ssp4',
            'SSP5' : 'ssp5'
        }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'SSP1' : {
            'description' : 'Total population under SSP1',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'SSP2' : {
            'description' : 'Total population under SSP2',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'SSP3' : {
            'description' : 'Total population under SSP3',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'SSP4' : {
            'description' : 'Total population under SSP4',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        },
        'SSP5' : {
            'description' : 'Total population under SSP5',
            'scale' : 'continuous (≥0)',
            'units' : 'number of people'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # pad geoid with leading zeros
    df['geoid'] = df['geoid'].astype(str).str.zfill(5)

    # reformat dataframe to get ssp_years as columns and one row per geoid
    df_long = df.melt(id_vars=['year', 'geoid'], var_name='ssp', value_name='population')
    df_long['new_column_names'] = 'population-' + df_long['ssp'] + '-' + df_long['year'].astype(str)
    df_wide = df_long.pivot(index='geoid', columns='new_column_names', values='population').reset_index()
    df_wide.columns.name = None
    df = df_wide.copy()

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
        'population' : 'sum'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')