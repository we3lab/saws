#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-gridco2.py
# AUTHOR: Emily Winn and Caroline Adkins
# LAST UPDATED: June 2025

# Industrial Electricity Emissions Intensity (gridco2)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import configure_columns, load_raw_eia_data
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'gridco2',
        'name' : 'Industrial Electricity Emissions Intensity',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'region',
        'category' : 'Energy and Electricity',

        # source
        'source_institution' : 'EIA',
        'source_link' : 'https://www.eia.gov/outlooks/aeo/',
        'download_link' : 'https://api.eia.gov/v2/aeo/2025/data/[API PARAMS]',
        'citation' : 'U.S. Energy Information Administration. Annual Energy Outlook 2025. U.S. Department of Energy, (2025) https://www.eia.gov/outlooks/aeo/.',
        'update_frequency' : 'annual',

        # attributes, parameters, time
        'attributes' : {
            'emissions_intensity' : {
                'title' : 'Emissions Intensity',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'inferno_r',
                    'label' : 'Emissions Intensity (MMt CO$_2$/kWh)'
                },
                'description' : 'carbon dioxide emissions per unit of electricity consumed by the industrial sector',
                'scale' : 'continuous (≥0)',
                'units' : 'kg CO$_2$/kWh'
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
        'processing_steps' : """We use EIA's API to pull raw data from the 2025 Annual Energy Outlook, which reports projected industrial electricity emissions and consumption across US regions. We then convert consumption to units of kWh using a conversion factor of 1 quad = 293071070172.22 kWh. The emissions intensity is calculated by dividing the emissions by the consumption, resulting in a value in kg CO$_2$ per kWh. We convert to SAWS resolutions using our areally weighted averaging transformation.

Note that in order to run the `build-gridco2.py` script, you will need to register for an API key at https://www.eia.gov/opendata/register.php and input it when prompted. The script will then pull the raw data from the EIA API and process it accordingly."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # load emissions data
    api_key = str(input("Please enter your EIA API key. If you do not have one, you can register for one at https://www.eia.gov/opendata/register.php: "))
    params = {
        "api_key" : api_key,
        "frequency": "annual",
        "data[0]" : "value",
        "facets[regionId][]": [
            "1-1",
            "1-2",
            "1-3",
            "1-4",
            "1-5",
            "1-6",
            "1-7",
            "1-8",
            "1-9"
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
            "emi_co2_idal_NA_elc_NA_enc_millmetnco2",
            "emi_co2_idal_NA_elc_NA_esc_millmetnco2",
            "emi_co2_idal_NA_elc_NA_mdatl_millmetnco2",
            "emi_co2_idal_NA_elc_NA_mtn_millmetnco2",
            "emi_co2_idal_NA_elc_NA_neengl_millmetnco2",
            "emi_co2_idal_NA_elc_NA_pcf_millmetnco2",
            "emi_co2_idal_NA_elc_NA_soatl_millmetnco2",
            "emi_co2_idal_NA_elc_NA_wnc_millmetnco2",
            "emi_co2_idal_NA_elc_NA_wsc_millmetnco2",
            "cnsm_enu_idal_NA_elc_NA_enc_qbtu",
            "cnsm_enu_idal_NA_elc_NA_esc_qbtu",
            "cnsm_enu_idal_NA_elc_NA_mdatl_qbtu",
            "cnsm_enu_idal_NA_elc_NA_mtn_qbtu",
            "cnsm_enu_idal_NA_elc_NA_neengl_qbtu",
            "cnsm_enu_idal_NA_elc_NA_pcf_qbtu",
            "cnsm_enu_idal_NA_elc_NA_soatl_qbtu",
            "cnsm_enu_idal_NA_elc_NA_wnc_qbtu",
            "cnsm_enu_idal_NA_elc_NA_wsc_qbtu"
            ],
        "sort[0][column]" : "seriesId",
        "sort[0][direction]" : "asc",
        "sort[1][column]" : "period",
        "sort[1][direction]" : "asc",
        "sort[2][column]" : "regionId",
        "sort[2][direction]" : "asc",
        "start" : "2023",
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
        'seriesId' : 'attribute',
        'value' : 'value'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'emi_co2_idal_NA_elc_NA' : {
            'description' : 'Energy Use : Industrial : Electricity',
            'scale' : 'continuous (≥0)',
            'units' : '2024 cents/kWh'
        },
        'cnsm_enu_idal_NA_elc_NA' : {
            'description' : 'Carbon Dioxide : Industrial : Electricity',
            'scale' : 'continuous (≥0)',
            'units' : 'MMmt CO$_2$'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # map series to actual attribute names and split to two columns
    df['attribute'] = df['attribute'].str.split('_').str[0]
    df['value'] = df['value'].astype(float)
    df = df[df['attribute']=='cnsm'].merge(df[df['attribute']=='emi'], on=['year', 'scenario', 'region_id', 'region_name'], suffixes=('_consumption', '_emissions'), how='left')

    # convert consumption to kWh and calculate emissions intensity in kg CO2/kWh
    df['emissions_intensity'] = 1e9 * df['value_emissions'] / (df['value_consumption'] * 293071070172.22) # 1 quad = 293071070172.22 kWh, 1 MMt = 1e9 kg

    # pivot the dataframe to match SAWS structure
    df_wide = df.pivot(index='region_id', columns=['scenario', 'year'], values='emissions_intensity')
    df_wide.columns = [f"emissions_intensity-{scen}-{year}" for scen, year in df_wide.columns]
    df_wide = df_wide.reset_index()
    df = df_wide.copy()

    # build regional shapefile and merge
    st_gdf = load_saws_gdf('state')
    region_ids_to_states = {
        "1-1": ["CT", "ME", "MA", "NH", "RI", "VT"],
        "1-2": ["NJ", "NY", "PA"],
        "1-3": ["IL", "IN", "MI", "OH", "WI"],
        "1-4": ["IA", "KS", "MN", "MO", "NE", "ND", "SD"],
        "1-5": ["DE", "FL", "GA", "MD", "NC", "SC", "VA", "DC", "WV"],
        "1-6": ["AL", "KY", "MS", "TN"],
        "1-7": ["AR", "LA", "OK", "TX"],
        "1-8": ["AZ", "CO", "ID", "MT", "NV", "NM", "UT", "WY"],
        "1-9": ["AK", "CA", "HI", "OR", "WA"]
    }
    st_gdf['region_id'] = st_gdf['state_alpha'].map({state: region_id for region_id, states in region_ids_to_states.items() for state in states})
    st_gdf = st_gdf[['region_id','geometry']].dissolve(by='region_id', as_index=False)

    df = st_gdf[['region_id','geometry']].merge(df, on='region_id', how='right')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'emissions_intensity' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'region_id', aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')
