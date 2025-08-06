#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-mcl.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Drinking Water Quality Standards (MCL)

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
        'code' : 'mcl',
        'name' : 'Drinking Water Quality Standards',
        'level' : 1,
        'type' : 'fixed',
        'native_resolution' : 'state',
        'category' : 'Water Rights, Law, and Policy',

        # source
        'source_institution' : 'Internally Developed',
        'source_link' : '',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/state_primary_drinking_water_standards.csv',
        'citation' : 'N/A',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'mcl' : {
                'title' : 'Maximum Contaminant Level',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'cividis',
                    'label' : 'Concentration (mg/L or pCi/L)'
                },
                'description' : 'state determined maximum contaminant level (MCL) for species in drinking water',
                'scale' : 'continuous (≥0)',
                'units' : 'mg/L or pCi/L'
            }
        },
        'parameters' : {
            'species' : {
                'title' : 'Species',
                'type' : 'dropdown',
                'opts' : {
                    'ag' : 'Silver (Ag)',
                    'al' : 'Aluminum (Al)',
                    'as' : 'Arsenic (As)',
                    'ba' : 'Barium (Ba)',
                    'be' : 'Beryllium (Be)',
                    'cd' : 'Cadmium (Cd)',
                    'cr' : 'Chromium (Cr)',
                    'cu' : 'Copper (Cu)',
                    'f' : 'Fluoride (F)',
                    'hg' : 'Mercury (Hg)',
                    'ni' : 'Nickel (Ni)',
                    'no2' : 'Nitrite (NO2 as N)',
                    'no3' : 'Nitrate (NO3 as N)',
                    'pb' : 'Lead (Pb)',
                    'ra' : 'Radium (Ra226 and Ra228)',
                    'sb' : 'Antimony (Sb)',
                    'se' : 'Selenium (Se)',
                    'so4' : 'Sulfate (SO4)',
                    'tds' : 'Total Dissolved Solids (TDS)',
                    'tl' : 'Thallium (Tl)',
                    'tritium' : 'Tritium (3H)',
                    'u' : 'Uranium (U)'
                }
            }
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """Here, we have compiled information on state-level primary drinking water standards from each state's Department of Environmental Protection or equivalent. For a list of sources/links from which this data was taken, please download the raw dataset at the link above."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, na_values='-')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        col : col for col in data.data_dict['raw'].columns if col not in ['state', 'statefp', 'mcl_source_name', 'mcl_source_link']
    }
    col_config_dict.update({
        'Ra226_Ra228_pCiL' : 'Ra_pCiL',
        'NO3_mgL_N' : 'NO3_mgLN',
        'NO2_mgL_N' : 'NO2_mgLN',
    })
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Sb_mgL' : {
            'description' : 'state primary drinking water standard for antimony',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Al_mgL' : {
            'description' : 'state primary drinking water standard for aluminum',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'As_mgL' : {
            'description' : 'state primary drinking water standard for arsenic',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Ba_mgL' : {
            'description' : 'state primary drinking water standard for barium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Be_mgL' : {
            'description' : 'state primary drinking water standard for beryllium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Cd_mgL' : {
            'description' : 'state primary drinking water standard for cadmium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Cr_mgL' : {
            'description' : 'state primary drinking water standard for chromium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Cu_mgL' : {
            'description' : 'state primary drinking water standard for copper',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'F_mgL' : {
            'description' : 'state primary drinking water standard for fluoride',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Pb_mgL' : {
            'description' : 'state primary drinking water standard for lead',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Hg_mgL' : {
            'description' : 'state primary drinking water standard for mercury',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Ni_mgL' : {
            'description' : 'state primary drinking water standard for nickel',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'NO3_mgL_N' : {
            'description' : 'state primary drinking water standard for nitrate (as N)',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L N'
        },
        'NO2_mgL_N' : {
            'description' : 'state primary drinking water standard for nitrite (as N)',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L N'
        },
        'Se_mgL' : {
            'description' : 'state primary drinking water standard for selenium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Ag_mgL' : {
            'description' : 'state primary drinking water standard for silver',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'SO4_mgL' : {
            'description' : 'state primary drinking water standard for sulfate',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Tl_mgL' : {
            'description' : 'state primary drinking water standard for thallium',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'Ra226_Ra228_pCiL' : {
            'description' : 'state primary drinking water standard for radium 226 and 228 (combined)',
            'scale' : 'continuous (≥0)',
            'units' : 'pCi/L'
        },
        'Tritium_pCiL' : {
            'description' : 'state primary drinking water standard for tritium',
            'scale' : 'continuous (≥0)',
            'units' : 'pCi/L'
        },
        'U_ugL' : {
            'description' : 'state primary drinking water standard for uranium',
            'scale' : 'continuous (≥0)',
            'units' : 'ug/L'
        },
        'TDS_mgL' : {
            'description' : 'state primary drinking water standard for total dissolved solids',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # convert uranium column from ug/L to mg/L
    df['U_ugL'] = df['U_ugL'].astype(float) / 1000.0  # convert to mg/L

    # melt df to get one value column
    df = df.melt(id_vars=['state_alpha'], var_name='species', value_name='value')

    # split attribute into name and units
    df[['species', 'units']] = df['species'].str.split('_', expand=True)
    df['column_name'] = 'mcl-' + df['species'].str.lower()

    # pivot dataframe to have one column per column name
    df = df.pivot(index='state_alpha', columns='column_name', values='value').reset_index()
    df.columns.name = None  # remove name from columns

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