#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-desal.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Municipal Desalination Facilities (desal)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus, lat_long_to_point
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, dict_from_df, load_saws_gdf, scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'desal',
        'name' : 'Municipal Desalination Facilities',
        'level' : 1,
        'type' : 'overlay',
        'native_resolution' : 'point',
        'category' : 'Water Service Administration and Infrastructure',

        # source
        'source_institution' : 'USBR and APM Research Labs',
        'source_link' : 'https://www.apmresearchlab.org/10x-desalination',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/municipal_desal_facilities.xlsx',
        'citation' : 'Sypher, Katherine. (2021) “Water in Crisis: Is Desalination a Solution?” APM Research Lab, https://www.apmresearchlab.org/10x-desalination.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'popup_name' : {
                'include_as_attribute' : False,
            },
            'year_online' : {
                'title' : 'Year Online',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Reds',
                    'label' : 'Year'
                },
                'description' : 'year that facility came online',
                'scale' : 'discrete (years)',
                'units' : '-'
            },
            'facility_type' : {
                'title' : 'Facility Type',
                'value_type' : 'categorical',
                'categories' : ['Reverse Osmosis', 'Brackish Water Reverse Osmosis', 'Seawater Reverse Osmosis', 'Electrodialysis',
                                'Nanofiltration','Ultrafiltration/Reverse Osmosis','Nanofiltration/Reverse Osmosis', 'Nanofiltration/Brackish Water Reverse Osmosis',
                                'Microfiltration/Reverse Osmosis', 'Ultrafiltration/Nanofiltration', 'Microfiltration/Nanofiltration',
                                'Electrodialysis Reversal', 'Electrodialysis Reversal/Microfiltration/Reverse Osmosis/Evap',
                                'Microfiltration/Reverse Osmosis/AOP',
                                'Reverse Osmosis/Vibratory Sheer Enhanced Process'],
                'legend' : {
                    'colormap' : 'tab20',
                    'label' : 'Facility Type'
                },
                'description' : 'type of treatment employed at desalination facility',
                'scale' : 'categorical',
                'units' : '-',
            },
            'purpose' : {
                'title' : 'Purpose',
                'value_type' : 'categorical',
                'categories' : ['Drinking Water', 'Wastewater Treatment', 'Recharge', 'Reuse',
                                'Water Research Foundation', 'Advanced Treatment'],
                'legend' : {
                    'colormap' : 'tab20',
                    'label' : 'Purpose'
                },
                'description' : 'reported purpose for desalination facility',
                'scale' : 'categorical',
                'units' : '-',
            },
            'max_capacity' : {
                'title' : 'Maximum Capacity',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Maximum Capacity (MGD)'
                },
                'description' : 'maximum capacity of desalination facility',
                'scale' : 'continuous (≥0)',
                'units' : 'MGD'
            },
            'water_source' : {
                'title' : 'Water Source',
                'value_type' : 'categorical',
                'categories' : ['Groundwater', 'Surface Water', 'Surface Water/Groundwater', 'Ocean Water', 'Wastewater', 'Other'],
                'legend' : {
                    'colormap' : 'tab20',
                    'label' : 'Water Source'
                },
                'description' : 'source of feed water for desalination facility',
                'scale' : 'categorical',
                'units' : '-',
            },
            'concentrate_disposal' : {
                'title' : 'Concentrate Disposal',
                'value_type' : 'categorical',
                'categories' : ['Sewer', 'Evaporation Pond', 'Ocean Outfall',
                                'Surface Water Discharge', 'Deep Well Injection',
                                'Groundwater Percolation'],
                'legend' : {
                    'colormap' : 'tab20',
                    'label' : 'Concentrate Disposal Method'
                },
                'description' : 'method of concentrate disposal for desalination facility',
                'scale' : 'categorical',
                'units' : '-'
            }
        },
        'parameters' : {},
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """The information in this dataset was gathered from the APM Research Lab's report on desalination facilities in the United States as well as a USBR report on municipal desalination facilities. More information on the source and formatting of the raw dataset can be found in the README sheet of the excel file available at the download link above. Here, we pull that data directly and reorganize to match the SAWS standardized format."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, sheet_name='Summary')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'Facility Name' : 'popup_name',
        'State' : 'state_alpha',
        'Latitude' : 'latitude',
        'Longitude' : 'longitude',
        'Year Online' : 'year_online',
        'Type' : 'facility_type',
        'Purpose' : 'purpose',
        'Capacity (Max. MGD)' : 'max_capacity',
        'Water Source' : 'water_source',
        'Concentrate Disposal' : 'concentrate_disposal'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'Year Online' : {
            'description' : 'year that facility came online',
            'scale' : 'discrete (years)',
            'units' : '-'
        },
        'Type' : {
            'description' : 'type of treatment employed at desalination facility',
            'scale' : 'categorical',
            'units' : '-'
        },
        'Purpose' : {
            'description' : 'reported purpose for desalination facility',
            'scale' : 'categorical',
            'units' : '-'
        },
        'Capacity (Max. MGD)' : {
            'description' : 'maximum capacity of desalination facility',
            'scale' : 'continuous (≥0)',
            'units' : 'million gallons per day'
        },
        'Water Source' : {
            'description' : 'source of feed water for desalination facility',
            'scale' : 'categorical',
            'units' : '-'
        },
        'Concentrate Disposal' : {
            'description' : 'method of concentrate disposal for desalination facility',
            'scale' : 'categorical',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # convert latitude and longitude to point geometry
    df = lat_long_to_point(df, 'latitude', 'longitude')
    df.drop(columns=['latitude', 'longitude'], inplace=True)

    # drop non numeric values for year online and convert to integer type
    df.loc[~df['year_online'].apply(lambda x: str(x).isdigit()), 'year_online'] = None
    df['year_online'] = df['year_online'].astype('Int64')

    # replace concentrate disposal codes with written out values
    cd_map = {
        'SS' : 'Sewer',
        'EP' : 'Evaporation Pond',
        'OO' : 'Ocean Outfall',
        'SW' : 'Surface Water Discharge',
        'GW' : 'Groundwater Percolation',
        'DWI': 'Deep Well Injection',
    }
    df['concentrate_disposal'] = df['concentrate_disposal'].map(cd_map)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, 'state')

    # sort by geo unit
    df = df.sort_values(scale_to_geo_unit_cols_dict['state']).reset_index(drop=True)
    print('Finished filterting and sorting geographic units.', end='\n')

    # move state alpha to popup name and drop
    df['popup_name'] = df['popup_name'] + ' (' + df['state_alpha'] + ')'
    df.drop(columns=['state_alpha'], inplace=True)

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
