#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-climate.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Temperature and Precipitation Projections (climate)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, dict_from_df, load_saws_gdf, scale_to_geo_unit_cols_dict

import requests
import json
import pandas as pd
import numpy as np

def load_climate_explorer_data(rcp):
    """
    This function builds a dataframe of climate projections (min temp,
    max temp, avg temp, and precipitation) for all US counties for the
    specified RCP from 2000-2050.
    
    Note: This code is based on a Jupyter Notebook created by The Climate Explorer
    team. The original notebook can be found at the following link:
    https://crt-climate-explorer.nemac.org/vendor/ACIS_data_download.ipynb
    
    """
    # set parameters
    start = "2000-01"
    end = "2050-12" # projections stop after 2099
    states = 'AL,AK,AZ,AR,CA,CO,CT,DE,DC,FL,GA,HI,ID,IL,IN,IA,KS,KY,LA,ME,MT,NE,NV,NH,NJ,NM,NY,NC,ND,OH,OK,OR,MD,MA,MI,MN,MS,MO,PA,RI,SC,SD,TN,TX,UT,VT,VA,WA,WV,WI,WY'
    elements = [{"name":"maxt","interval":"mly","duration":"mly","reduce":"mean","area_reduce":"county_mean"},
                {"name":"avgt","interval":"mly","duration":"mly","reduce":"mean","area_reduce":"county_mean"},
                {"name":"mint","interval":"mly","duration":"mly","reduce":"mean","area_reduce":"county_mean"},
                {"name":"pcpn","interval":"mly","duration":"mly","reduce":"sum","area_reduce":"county_mean"}] #min/max/avg temp & precipitation

    # set base URL and pull json data down using requests
    base_url = 'http://grid2.rcc-acis.org/GridData' 
    input_dict = {"state": states,"grid":f"loca:wmean:{rcp}",
                "sdate": start, "edate": end, 
                "elems": elements}
    while True: # keep trying until successful
        try:
            with requests.post(base_url, json=input_dict) as response:
                rawjson = response.content
        except:
            print('failed')
            continue
        else:
            break

    # convert raw json to python variable
    newdata = json.loads(rawjson)['data']

    # Loop to convert the JSON data into a dataframe
    final = pd.DataFrame(columns=['county', 'month', 'mint', 'maxt', 'avgt', 'pcpn'])

    for i in range(len(newdata)):
        mint = pd.DataFrame(newdata[i][1], index = ['mint']).transpose()
        maxt = pd.DataFrame(newdata[i][2], index = ['maxt']).transpose()
        avgt = pd.DataFrame(newdata[i][3], index = ['avgt']).transpose()
        pcpn = pd.DataFrame(newdata[i][4], index = ['pcpn']).transpose()
        combined_onemonth = pd.concat([mint,maxt,avgt,pcpn], axis=1)
        combined_onemonth.insert(0,'month',newdata[i][0])
        combined_onemonth = combined_onemonth.reset_index().rename(columns = {'index':'county'})
        combined_onemonth
        final = pd.concat([final, combined_onemonth])
    
    return final

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'climate',
        'name' : 'Temperature and Precipitation Projections',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Climate and Water Stress',

        # source
        'source_institution' : 'NOAA/National Environmental Modeling and Analysis Center (NEMAC)',
        'source_link' : 'https://crt-climate-explorer.nemac.org',
        'download_link' : '',
        'citation' : 'U.S. Federal Government, 2020: U.S. Climate Resilience Toolkit Climate Explorer. [Online] https://crt-climate-explorer.nemac.org/.',
        'update_frequency' : 'Unknown',
        # attributes, parameters, time
        'attributes' : {
            'mint' : {
                'title' : 'Minimum Temperature',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'gist_heat_r',
                    'label' : 'Temperature (˚F)'
                },
                'description' : 'lowest temperature throughout month ',
                'scale' : 'continuous',
                'units' : '˚F'
            },
            'maxt' : {
                'title' : 'Maximum Temperature',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'gist_heat_r',
                    'label' : 'Temperature (˚F)'
                },
                'description' : 'highest temperature throughout month ',
                'scale' : 'continuous',
                'units' : '˚F'
            },
            'avgt' : {
                'title' : 'Average Temperature',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'gist_heat_r',
                    'label' : 'Temperature (˚F)'
                },
                'description' : 'average temperature throughout month ',
                'scale' : 'continuous',
                'units' : '˚F'
            },
            'pcpn' : {
                'title' : 'Precipitation',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Temperature (˚F)'
                },
                'description' : 'highest temperature throughout month ',
                'scale' : 'continuous',
                'units' : '˚F'
            },
        },
        'parameters' : {
            'rcp' : {
                'title' : 'Representative Concentration Pathway',
                'type' : 'categorical',
                'opts' : {
                    'rcp45' : 'RCP 4.5',
                    'rcp85' : 'RCP 8.5'
                }
            }
        },
        'time' : {
            'Year' : (2000, 2050, 5),
            'Month': (1, 12, 1),
        },

        # narrative of processing steps
        'processing_steps' : """This dataset was created using the Climate Explorer API to download climate projections for all US counties from 2000-2050. The data includes minimum, maximum, and average temperatures, as well as precipitation. The data is aggregated by month and county, and we extract values directly from the raw datasets generated by the API call."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # load raw data using climate explorer API
    data.data_dict['raw'] = {}
    for rcp in ['rcp45', 'rcp85']:
        data.data_dict['raw'][rcp] = load_climate_explorer_data(rcp)

    # merge dataframes for rcp45 and rcp85
    data.data_dict['merged'] = pd.DataFrame(columns=['county','rcp','month','mint','maxt','avgt','pcpn'])
    for rcp, rcp_df in data.data_dict['raw'].items():
        rcp_df['rcp'] = rcp
        data.data_dict['merged'] = pd.concat([data.data_dict['merged'], rcp_df], ignore_index=True)

    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'county' : 'geoid',
        'rcp' : 'rcp',
        'month' : 'date',
        'mint' : 'mint',
        'maxt' : 'maxt',
        'avgt' : 'avgt',
        'pcpn' : 'pcpn'
    }
    df = configure_columns(data.data_dict['merged'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'mint' : {
            'description' : 'minimum temperature during month',
            'scale' : 'continuous',
            'units' : '˚F'
        },
        'maxt' : {
            'description' : 'maximum temperature during month',
            'scale' : 'continuous',
            'units' : '˚F'
        },
        'avgt' : {
            'description' : 'average temperature during month',
            'scale' : 'continuous',
            'units' : '˚F'
        },
        'pcpn' : {
            'description' : 'total precipitation during month',
            'scale' : 'continuous (≥0)',
            'units' : 'inches'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # split date into month and year
    df[['year', 'month']] = df['date'].str.split('-', expand=True)
    df.drop(columns=['date'], inplace=True)

    # pull data at 5 year intervals
    df = df[df['year'].isin(np.arange(2000, 2055, 5).astype(str))].copy()

    # restructure dataframe
    df_long = df.melt(
        id_vars=['geoid', 'rcp', 'year', 'month'],
        value_vars=['mint', 'maxt', 'avgt', 'pcpn'],
        var_name='attribute',
        value_name='value'
    )
    df_long['column_name'] = df_long['attribute'] + '-' + df_long['rcp'] + '-' + df_long['year'] + '_' + df_long['month']

    df_wide = df_long.pivot(index='geoid',columns='column_name', values='value').reset_index()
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
        'mint' : 'mean',
        'maxt' : 'mean',
        'avgt' : 'mean',
        'pcpn' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')
