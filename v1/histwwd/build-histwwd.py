#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-histwwd.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Historical Water Withdrawals (histwwd)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import scale_to_geo_unit_cols_dict

import pandas as pd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'histwwd',
        'name' : 'Historical Water Withdrawals',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Water Use',

        # source
        'source_institution' : 'USGS',
        'source_link' : 'https://water.usgs.gov/watuse/data/',
        'download_link' : {
            2000 : 'https://water.usgs.gov/watuse/data/2000/usco2000.txt',
            2005 : 'https://water.usgs.gov/watuse/data/2005/usco2005.txt',
            2010 : 'https://water.usgs.gov/watuse/data/2010/usco2010.txt',
            2015 : 'https://www.sciencebase.gov/catalog/file/get/5af3311be4b0da30c1b245d8?f=__disk__eb%2F74%2Feb%2Feb74ebb41169c76aaf374990bd5a71cac82604c1'
        },
        'citation' : 'Dieter, C.A., Linsey, K.S., Caldwell, R.R., Harris, M.A., Ivahnenko, T.I., Lovelace, J.K., Maupin, M.A., and Barber, N.L., 2018, Estimated Use of Water in the United States County-Level Data for 2015 (ver. 2.0, June 2018): U.S. Geological Survey data release, https://doi.org/10.5066/F7TB15V5.',
        'update_frequency' : '5 years',

        # attributes, parameters, time
        'attributes' : {
            'population' : {
                'title' : 'Population',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'OrRd',
                    'label' : 'Population (thousands)'
                },
                'description' : 'population',
                'scale' : 'continuous (≥0)',
                'units' : 'thousands of people',
                'applicable_parameters' : ['population_type']
            },
            'withdrawals' : {
                'title' : 'Withdrawals',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Withdrawals (MGD)'
                },
                'description' : 'water withdrawals',
                'scale' : 'continuous (≥0)',
                'units' : 'MGD',
                'applicable_parameters' : ['sector', 'water_type']
            },
            'irrigated_area' : {
                'title' : 'Irrigated Area',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Area (thousands of acres)'
                },
                'description' : 'area of irrigated land',
                'scale' : 'continuous (≥0)',
                'units' : 'thousands of acres',
                'applicable_parameters' : ['irrigation_type']
            },
            'power' : {
                'title' : 'Power Generated',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'gist_heat_r',
                    'label' : 'Power (GWh)'
                },
                'description' : 'power generated',
                'scale' : 'continuous (≥0)',
                'units' : 'GWh',
                'applicable_parameters' : ['cooling_type']
            },
        },
        'parameters' : {
            'population_type' : {
                'title' : 'Population Type',
                'type' : 'dropdown',
                'opts' : {
                    'do' : 'Served by Domestic Self-Supply',
                    'ps' : 'Served by Public Supply',
                    'total' : 'Total'
                },
            },
            'sector' : {
                'title' : 'Sector',
                'type' : 'dropdown',
                'opts' : {
                    'ps' : 'Public Supply',
                    'do' : 'Domestic Self-Supply',
                    'in' : 'Industrial Self-Supply',
                    'ic' : 'Irrigation (Crop)',
                    'ig' : 'Irrigation (Golf)',
                    'ir' : 'Irrigation (Total)',
                    'li' : 'Livestock',
                    'aq' : 'Aquaculture',
                    'mi' : 'Mining',
                    'po' : 'Thermoelectric (Once Through)',
                    'pc' : 'Thermoelectric (Closed Loop/Recirculated)',
                    'pt' : 'Thermoelectric (Total)',
                    'total' : 'Total'
                }
            },
            'water_type' : {
                'title' : 'Water Type',
                'type' : 'dropdown',
                'opts' : {
                    'fsw' : 'Fresh Surface Water',
                    'fgw' : 'Fresh Groundwater',
                    'ssw' : 'Saline Surface Water',
                    'sgw' : 'Saline Groundwater',
                    'tsw' : 'Total Surface Water',
                    'tgw' : 'Total Groundwater',
                    'tfw' : 'Total Fresh Water',
                    'tsa' : 'Total Saline Water',
                    'rww' : 'Reclaimed Wastewater',
                    'total' : 'Total'
                }
            },
            'irrigation_type' : {
                'title' : 'Irrigation Type',
                'type' : 'dropdown',
                'opts' : {
                    'ic' : 'Crop',
                    'ig' : 'Golf',
                    'ir' : 'Total'
                }
            },
            'cooling_type' : {
                'title' : 'Cooling Type',
                'type' : 'dropdown',
                'opts' : {
                    'po' : 'Once Through',
                    'pc' : 'Closed Loop/Recirculated',
                    'pt' : 'Total'
                }
            }
        },
        'time' : {
            'Year' : (2000, 2015, 5)
        },

        # narrative of processing steps
        'processing_steps' : """The original USGS datasets report county level withdrawals by sector at 5 year intervals. To ensure consistency in sector definitions, we pull data starting in 2000 through the most recent update in 2015. We pull values for withdrawals (across all water types and sectors), population, and power generation directly from the USGS datasets and filter to only include counties in CONUS. Values that are not reported are retained as NaN in the final datasets."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = {} # raw data stored in dictionary with years as keys
    for year, url in data.download_link.items():
        sep = ',' if year == 2015 else '\t'
        header = 1 if year == 2015 else 0
        # load from url
        raw_df = load_data_from_url(url, sep=sep, header=header, na_values=['--', ''])
        
        # drop any rows or columns that have all null values
        raw_df = raw_df.dropna(how='all', axis=0).reset_index(drop=True)
        raw_df = raw_df.dropna(how='all', axis=1).reset_index(drop=True)

        #  make sure year is reported in columns
        if 'YEAR' not in raw_df.columns:
            raw_df.insert(0, 'YEAR', year)
        else:
            raw_df = raw_df[['YEAR'] + [col for col in raw_df.columns if col != 'YEAR']]
            
        # save to data_dict
        data.data_dict['raw'][year] = raw_df.copy()  

    # merge all years into a single DataFrame
    def reshape_water_use_df(df):
        id_vars = [col for col in df.columns if col in ['STATE', 'STATEFIPS', 'COUNTY', 'COUNTYFIPS', 'FIPS', 'YEAR']]
        value_vars = [col for col in df.columns if col not in id_vars]
        id_vars = ['STATE', 'FIPS', 'YEAR']
        df = df[id_vars + value_vars].copy()

        # melt the dataframe to long format
        df_long = df.melt(id_vars=id_vars, value_vars=value_vars, 
                        var_name='raw_col', value_name='value')

        # split the raw column into sector and water_type
        df_long[['sector', 'water_type']] = df_long['raw_col'].str.split('-', n=1, expand=True)

        # determine the attribute type
        def get_attribute(col):
            if col.endswith('Pop'):
                return 'population'
            elif col.split('-')[1] == 'IrTot':
                return 'irrigated_area'
            elif col.split('-')[1] == 'Power':
                return 'power'
            elif col.split('-')[1].startswith(('W','RecWW')):
                return 'withdrawals'
            else:
                return 'other'

        df_long['attribute'] = df_long['raw_col'].apply(get_attribute)

        # reorder and return final columns
        return df_long[id_vars + ['raw_col', 'attribute', 'sector', 'water_type', 'value']]  

    data.data_dict['merged'] = None
    for year, raw_df in data.data_dict['raw'].items():
        new_df = reshape_water_use_df(raw_df)
        if data.data_dict['merged'] is None:
            data.data_dict['merged'] = new_df.copy()
        else:
            data.data_dict['merged'] = pd.concat([data.data_dict['merged'], new_df], ignore_index=True)

    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'FIPS' : 'geoid',
        'YEAR' : 'year',
        'raw_col' : 'original_column',
        'attribute' : 'attribute',
        'sector' : 'sector',
        'water_type' : 'water_type',
        'value' : 'value'
    }
    df = configure_columns(data.data_dict['merged'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'TP-TotPop' : {
            'description' : 'Total population',
            'scale' : 'continuous (≥0)',
            'units' : 'thousands of people'
        },
        '*-TOPop' : {
            'description' : 'total population served',
            'scale' : 'continuous (≥0)',
            'units' : 'thousands of people'
        },
        '*-SSPop' : {
            'description' : 'population served by self-supply',
            'scale' : 'continuous (≥0)',
            'units' : 'thousands of people'
        },
        '*-WSWFr' : {
            'description' : 'fresh surface water withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WGWFr' : {
            'description' : 'fresh groundwater withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WSWSa' : {
            'description' : 'saline surface water withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WGWSa' : {
            'description' : 'saline groundwater withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WSaTo' : {
            'description' : 'total saline water withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WSWTo' : {
            'description' : 'total surface water withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WGWTo' : {
            'description' : 'total groundwater withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-WFrTo' : {
            'description' : 'total fresh water withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-RecWW' : {
            'description' : 'reclaimed wastewater use',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-Wtotl' : {
            'description' : 'total withdrawals',
            'scale' : 'continuous (≥0)',
            'units' : 'MGD'
        },
        '*-IrTot' : {
            'description' : 'acres irrigated',
            'scale' : 'continuous (≥0)',
            'units' : 'thousands of acres'
        },
        '*-Power' : {
            'description' : 'power generated',
            'scale' : 'continuous (≥0)',
            'units' : 'GWh'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # pad geoid with leading zeros
    df['geoid'] = df['geoid'].astype(int).astype(str).str.zfill(5)

    # drop rows with 'other' attribute type
    df = df[df['attribute'] != 'other'].reset_index(drop=True)

    # map sectors to new codes
    sector_mapping = {
        'PS' : 'ps',
        'DO' : 'do',
        'IN' : 'in',
        'IC' : 'ic',
        'IG' : 'ig',
        'IT' : 'ir',
        'IR' : 'ir',
        'LS' : 'li',
        'LI' : 'li',
        'LA' : 'aq',
        'AQ' : 'aq',
        'MI' : 'mi',
        'PO' : 'po',
        'PE' : 'pc',
        'PC' : 'pc',
        'PT' : 'pt',
        'TO' : 'total',
        'TP' : '' # total population not associated with a sector but should be retained
    }
    df['sector'] = df['sector'].map(sector_mapping)

    # map water types to new codes
    water_type_mapping = {
        'WSWFr' : 'fsw',
        'WGWFr' : 'fgw',
        'WSWSa' : 'ssw',
        'WGWSa' : 'sgw',
        'WSaTo' : 'tsa',
        'WSWTo' : 'tsw',
        'WGWTo' : 'tgw',
        'WFrTo' : 'tfw',
        'RecWW' : 'rww',
        'Wtotl' : 'total',
        'WTotl' : 'total',
        'TOPop' : 'total',
        'SSPop' : 'total',
        'TotPop': '', # no parameter set for non withdrawal-related attributes
        'IrTot' : '',
        'Power' : ''
    }
    df['water_type'] = df['water_type'].map(water_type_mapping)
    df.dropna(subset=['water_type'], inplace=True)

    # pivot dataframe to SAWS format
    def generate_new_column_name(row):
        """
        Generate a new column name based on the attribute, sector, and water type.
        """
        if row['attribute'] == 'population':
            if row['sector'] == '':
                sector = 'total'
            else:
                sector = row['sector']
            return f"population-{sector}-{row['year']}"
        elif row['attribute'] == 'withdrawals':
            return f"withdrawals-{row['sector']}_{row['water_type']}-{row['year']}"
        elif row['attribute'] == 'irrigated_area':
            return f"irrigated_area-{row['sector']}-{row['year']}"
        elif row['attribute'] == 'power':
            return f"power-{row['sector']}-{row['year']}"
    df['column_name'] = df.apply(generate_new_column_name, axis=1)

    df_wide = df.pivot(index='geoid', columns='column_name', values='value').reset_index()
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

    # drop columns that have all zero or NaN values
    df = df.drop(columns = df.columns[df.nunique() <= 1])

    print('Finished filterting and sorting geographic units.', end='\n')

    ##########################################
    ### CONVERT TO OTHER RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'population' : 'sum',
        'irrigated_area' : 'sum',
        'withdrawals' : 'sum'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 
                                                    scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict,
                                                    null_to_neg=True))

    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')