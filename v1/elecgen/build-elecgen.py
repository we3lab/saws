#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-elecgen.py
# AUTHOR: Emily Winn and Caroline Adkins
# LAST UPDATED: June 2025

# Electricity Generation (elecgen)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import configure_columns, load_raw_eia_data, load_data_from_url
from project_utils import dict_from_df

import pandas as pd

if __name__ == '__main__':

    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'elecgen',
        'name' : 'Electricity Generation',
        'level' : 1,
        'type' : 'overlay',
        'native_resolution' : 'emmr',
        'category' : 'Energy and Electricity',

        # source
        'source_institution' : 'EIA',
        'source_link' : 'https://www.eia.gov/outlooks/aeo/',
        'download_link' : 'https://api.eia.gov/v2/aeo/2025/data/[API PARAMS]',
        'citation' : 'U.S. Energy Information Administration. Annual Energy Outlook 2025. U.S. Department of Energy, (2025) https://www.eia.gov/outlooks/aeo/.',
        'update_frequency' : 'annual',

        # attributes, parameters, time
        'attributes' : {
            'popup_name' : {
                'include_as_attribute' : False
            },
            'generation' : {
                'title' : 'Generation',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlOrBr',
                    'label' : 'Generation (BkWh)'
                },
                'description' : 'total electricity generation',
                'scale' : 'continuous (≥0)',
                'units' : 'BkWh'
            }
        },
        'parameters' : {
            'scenario' : {
                'title' : 'Scenario',
                'type' : 'dropdown',
                'opts' : {
                    'lowogs': 'Low Oil and Gas Supply',
                    'lowprice': 'Low Oil Price',
                    'highprice': 'High Oil Price',
                    'lm2025': 'Low Economic Growth',
                    'hm2025': 'High Economic Growth',
                    'ref2025': 'Reference case',
                    'highogs': 'High Oil and Gas Supply',
                    'nocaa111' : 'Alternative Electricity',
                    'lowZTC': 'Low Zero-Carbon Technology Cost',
                    'highZTC': 'High Zero-Carbon Technology Cost'
                }
            },
            'fuel_type' : {
                'title' : 'Fuel Type',
                'type' : 'dropdown',
                'opts' : {
                    'bgm' : 'Biogenic Municipal Waste',
                    'cl' : 'Coal',
                    'distgen' : 'Distributed Generation',
                    'geothm' : 'Geothermal',
                    'hdg' : 'Hydrogen',
                    'hydcnv' : 'Hydropower',
                    'ng' : 'Natural Gas',
                    'nuc' : 'Nuclear',
                    'ofw' : 'Offshore Wind',
                    'pet' : 'Petroleum',
                    'pps' : 'Pumped Storage/Other',
                    'slrphtvl' : 'Solar Photovoltaic',
                    'slrtherm' : 'Solar Thermal',
                    'wbm' : 'Wood and Other Biomass',
                    'wnd' : 'Onshore Wind',
                    'total' : 'Total'
                }
            }
        },
        'time' : {
            'Year' : (2025, 2040, 1)
        },

        # narrative of processing steps
        'processing_steps' : """We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected electricity generation across 25 Electricity Market Module Regions (EMMRs). Because electricity generation is not distributed uniformly within these regions, we cannot readily disaggregate this data, so it is provided at its native resolution.

Note that in order to run the `build-elecgen.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # set up EIA API params
    api_key = str(input("Please enter your EIA API key. If you do not have one, you can register for one at https://www.eia.gov/opendata/register.php: "))
    emmr_list = ['flrc','mcc','mce','mcs','mcw','nenycli','npccne','npccupny',
                'pjmce','pjmd','pjme','pjmw','serccnt','serce','sercsoes','swppc','swppno','swppso',
                'tre','weccb','wecccan','wecccas','weccrks','weccsw','wenwpp']
    fuel_list = ['bgm_NA','cl_NA','distgen_NA','geothm_NA','hdg_NA','hyd_cnv','ng_NA','nuc_NA','ofw_NA','pet_NA','pps_NA','slr_phtvl','slr_therm','wbm_NA','wnd_NA','teg_NA']

    raw_df = pd.DataFrame()

    for fuel in fuel_list:
        params = {
            "api_key" : api_key,
            "frequency": "annual",
            "data[0]" : "value",
            "facets[regionId][]": [
                    "5-1",
                    "5-10",
                    "5-11",
                    "5-12",
                    "5-13",
                    "5-14",
                    "5-15",
                    "5-16",
                    "5-17",
                    "5-18",
                    "5-19",
                    "5-2",
                    "5-20",
                    "5-21",
                    "5-22",
                    "5-23",
                    "5-24",
                    "5-25",
                    "5-3",
                    "5-4",
                    "5-5",
                    "5-6",
                    "5-7",
                    "5-8",
                    "5-9"
                ],
            "facets[scenario][]": [
                    "aeo2023ref"
                    "alttrnp",
                    "highZTC",
                    "highogs",
                    "highprice",
                    "hm2025",
                    "lm2025",
                    "lowZTC",
                    "lowogs",
                    "lowprice",
                    "nocaa111",
                    "ref2025"
                ],
            "facets[seriesId][]": [f'gen_NA_elep_NA_{fuel}_{emmr}_blnkwh' for emmr in emmr_list],
            "sort[0][column]" : "period",
            "sort[0][direction]" : "asc",
            "sort[1][column]" : "regionId",
            "sort[1][direction]" : "asc",
            "start" : "2025",
            "end" : "2040",
            "offset": 0,
            "length": 5000
        }

        # load data with params
        raw_df = pd.concat((raw_df, load_raw_eia_data(params)), ignore_index=True)

    data.data_dict['raw'] = raw_df

    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'regionId' : 'region_id',
        'regionName' : 'region_name',
        'period' : 'year',
        'scenario' : 'scenario',
        'seriesId' : 'series_id',
        'value' : 'value'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'gen_NA_elep_NA_bgm_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Biogenic Municipal Waste',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_cl_NA' : {
            'description' : 'Electricity : Electric Power Sector : Generation : Coal',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_distgen_NA' : {
            'description' : 'Electricity : Electric Power Sector : Generation : Distributed Generation',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_geothm_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Geothermal',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_hdg_NA' : {
            'description' : 'Electricity : Electric Power Sector : Generation : Hydrogen',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_hyd_cnv' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Hydropower',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_ng_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Natural Gas',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_nuc_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Nuclear',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_ofw_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Offshore Wind',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_pet_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Petroleum',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_pps_NA' : {
            'description' : 'Electricity : Electric Power Sector : Generation : Pumped Storage/Other',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_slr_phtvl' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Solar Photovoltaic',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_slr_therm' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Solar Thermal',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_wbm_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Wood and Other Biomass',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_wnd_NA' : {
            'description' : 'Renewable Energy : Electric Power Sector : Electricity Generation : Onshore Wind',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        },
        'gen_NA_elep_NA_teg_NA' : {
            'description' : 'Electricity : Electric Power Sector : Generation : Total Generation',
            'scale' : 'continuous (≥0)',
            'units' : 'BkWh'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # make sure values are read as floats
    df['value'] = df['value'].astype(float)

    # map region id's to codes
    region_ids_to_codes = {
        '5-1' : 'TRE',
        '5-2' : 'FRCC',
        '5-3' : 'MISW',
        '5-4' : 'MISC',
        '5-5' : 'MISE',
        '5-6' : 'MISS',
        '5-7' : 'ISNE',
        '5-8' : 'NYCW',
        '5-9' : 'NYUP',
        '5-10' : 'PJME',
        '5-11' : 'PJMW',
        '5-12' : 'PJMC',
        '5-13' : 'PJMD',
        '5-14' : 'SRCA',
        '5-15' : 'SRSE',
        '5-16' : 'SRCE',
        '5-17' : 'SPPS',
        '5-18' : 'SPPC',
        '5-19' : 'SPPN',
        '5-20' : 'SRSG',
        '5-21' : 'CANO',
        '5-22' : 'CASO',
        '5-23' : 'NWPP',
        '5-24' : 'RMRG',
        '5-25' : 'BASIN'
    }
    df['region_id'] = df['region_id'].map(region_ids_to_codes)

    # replace / with - in region names and add region code in parentheses
    df['region_name'] = df['region_name'].str.replace('/', '-') + ' (' + df['region_id'] + ')'
    region_codes_to_names = dict_from_df(df, 'region_id', 'region_name')

    # extract fuel type from series id
    df['fuel_type'] = df['series_id'].apply(lambda x: ''.join(x.split('_')[4:6]).replace('NA', '').replace('teg','total'))

    # pivot the dataframe to match SAWS structure
    df_wide = df.pivot(index='region_id', columns=['scenario', 'fuel_type', 'year'], values='value')
    df_wide.columns = [f"generation-{scen}_{fuel}-{year}" for scen, fuel, year in df_wide.columns]
    df_wide = df_wide.reset_index()
    df = df_wide.copy()

    # merge with EMM shapefile
    emmr_url = 'https://www.eia.gov/outlooks/aeo/images/zip/EMM_GIS_shapefile.zip'
    emmr_gdf = gdf = load_data_from_url(emmr_url, zipped=True, filepath='25_EMM_Regions_Final_20200115.shp')
    emmr_gdf['geometry'] = emmr_gdf['geometry'].make_valid()
    df = emmr_gdf[['eGrid_Reg','geometry']].merge(df, left_on='eGrid_Reg', right_on='region_id', how='right')
    df.drop(columns=['eGrid_Reg'], inplace=True)

    # replace region id with region name for popup
    df['popup_name'] = df['region_id'].map(region_codes_to_names)

    # reorder columns
    df = df[['popup_name'] + [col for col in df.columns if col.startswith('generation')] + ['geometry']]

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