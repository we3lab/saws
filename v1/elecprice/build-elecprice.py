#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-elecprice.py
# AUTHOR: Emily Winn and Caroline Adkins
# LAST UPDATED: June 2025

# Industrial Electricity Prices (elecprice)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import configure_columns, load_data_from_url, load_raw_eia_data
from dataset_builder.transformation import convert_to_saws_resolutions


if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'elecprice',
        'name' : 'Industrial Electricity Prices',
        'level' : 1,
        'type' : 'standard',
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
            'electricity_price' : {
                'title' : 'Industrial Electricity Price',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'cividis_r',
                    'label' : 'Mean Annual Price ($/kWh)'
                },
                'description' : 'mean annual price for industrial electricity across state',
                'scale' : 'continuous (≥0)',
                'units' : '$/kWh'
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
            }
        },
        'time' : {
            'Year' : (2025, 2040, 1)
        },

        # narrative of processing steps
        'processing_steps' : """We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected industrial electricity prices as an annual average across 25 Electricity Market Module Regions (EMMRs). We convert these values from cents/kWh to $/kWh and then convert to SAWS resolutions using an areally weighted mean.

Note that in order to run the `build-elecprice.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # set up EIA API params
    api_key = str(input("Please enter your EIA API key. If you do not have one, you can register for one at https://www.eia.gov/opendata/register.php: "))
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
        "facets[seriesId][]": [
                "prce_NA_idal_NA_elc_NA_flrc_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_mcc_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_mce_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_mcs_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_mcw_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_nenycli_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_npccne_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_npccupny_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_pjmce_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_pjmd_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_pjme_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_pjmw_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_serccnt_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_serce_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_sercsoes_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_swppc_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_swppno_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_swppso_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_tre_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_weccb_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_wecccan_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_wecccas_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_weccrks_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_weccsw_y13cntpkwh",
                "prce_NA_idal_NA_elc_NA_wenwpp_y13cntpkwh"
            ],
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
    data.data_dict['raw'] = load_raw_eia_data(params)

    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'period' : 'year',
        'scenario' : 'scenario',
        'regionId' : 'region_id',
        'regionName' : 'region_name',
        'value' : 'value'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'prce_real_idal_NA_elc_NA' : {
            'description' : 'Electricity: End-Use Prices: Industrial',
            'scale' : 'continuous (≥0)',
            'units' : '2024 cents/kWh'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # convert values to $ per kWh
    df['value'] = df['value'].astype(float) / 100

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

    # pivot the dataframe to match SAWS structure
    df_wide = df.pivot(index='region_id', columns=['scenario', 'year'], values='value')
    df_wide.columns = [f"electricity_price-{scen}-{year}" for scen, year in df_wide.columns]
    df_wide = df_wide.reset_index()
    df = df_wide.copy()

    # merge with EMM shapefile
    emmr_url = 'https://www.eia.gov/outlooks/aeo/images/zip/EMM_GIS_shapefile.zip'
    emmr_gdf = gdf = load_data_from_url(emmr_url, zipped=True, filepath='25_EMM_Regions_Final_20200115.shp')
    emmr_gdf['geometry'] = emmr_gdf['geometry'].make_valid()
    df = emmr_gdf[['eGrid_Reg','geometry']].merge(df, left_on='eGrid_Reg', right_on='region_id', how='right')
    df.drop(columns=['eGrid_Reg'], inplace=True)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'electricity_price' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'region_id', aggregation_dict, save_matrix=True))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')
    
