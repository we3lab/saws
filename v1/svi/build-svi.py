#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-svi.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Social Vulnerability Index (svi)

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
        'code' : 'svi',
        'name' : 'Social Vulnerability Index',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Social and Demographic Factors',

        # source
        'source_institution' : 'CDC/ATSDR',
        'source_link' : 'https://www.atsdr.cdc.gov/place-health/php/svi/svi-interactive-map.html?CDC_AAref_Val=https://www.atsdr.cdc.gov/placeandhealth/svi/interactive_map.html',
        'download_link' : 'https://svi.cdc.gov/Documents/Data/2022/csv/states_counties/SVI_2022_US_county.csv',
        'citation' : 'Centers for Disease Control and Prevention/ Agency for Toxic Substances and Disease Registry/ Geospatial Research, Analysis, and Services Program. CDC/ATSDR Social Vulnerability Index 2022 Database U.S. https://www.atsdr.cdc.gov/placeandhealth/svi/data_documentation_download.html',
        'update_frequency' : '2 years (paused in 2025)',

        # attributes, parameters, time
        'attributes' : {
            'score' : {
                'title' : 'Score',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Score'
                },
                'description' : 'overall sum of SVI series themes',
                'scale' : 'continuous (≥0)',
                'units' : '-'
            },

            'rank' : {
                'title' : 'Rank',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlGnBu',
                    'label' : 'Rank'
                },
                'description' : 'overall percentile ranking of SPL_THEMES',
                'scale' : 'continuous (0-1)',
                'units' : '-'
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """SVI Scores are pulled directly from the original database and filtered to only include points in CONUS.

*Note: Because the CDC reports SVI Scores for Connecticut county equivalents instead of counties, we assign each county the SVI Score of the county equivalent with which it is most closely aligned geographically (see table below).*

| geoid | planning region ID |
| ----- | ------------------ |
| 09001 | 09190              |
| 09003 | 09110              |
| 09005 | 09160              |
| 09007 | 09130              |
| 09009 | 09170              |
| 09011 | 09180              |
| 09013 | 09110              |
| 09015 | 09150              |
"""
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
        'FIPS' : 'geoid',
        'SPL_THEMES' : 'score',
        'RPL_THEMES' : 'rank'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'SPL_THEMES' : {
            'description' : 'overall sum of SVI series themes',
            'scale' : 'continuous (≥0)',
            'units' : '-'
        },
        'RPL_THEMES' : {
            'description' : 'overall percentile ranking of SPL_THEMES',
            'scale' : 'continuous (0-1)',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # pad geoid with leading zeros
    df['geoid'] = df['geoid'].astype(str).str.zfill(5)

    # svi provides connecticut data in planning regions instead of counties
    # we reassign county labels to closest water planning region
    temp_df = load_saws_gdf('county')[['geoid']].copy()
    geoid_to_prid_dict = dict_from_df(temp_df, 'geoid', 'geoid')
    geoid_to_prid_dict.update({
        '09001': '09190',
        '09003': '09110',
        '09005': '09160',
        '09007': '09130',
        '09009': '09170',
        '09011': '09180',
        '09013': '09110',
        '09015': '09150'
    })
    temp_df['prid'] = temp_df['geoid'].map(geoid_to_prid_dict)
    for col in df.columns:
        if col == 'geoid':
            continue
        prid_to_value_dict = dict_from_df(df, 'geoid', col) # geoids here still represent prids
        temp_df[col] = temp_df['prid'].map(prid_to_value_dict)
    df = temp_df.drop(columns=['prid']).copy()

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
    aggregation_dict = {attribute : 'mean' for attribute in df.columns if attribute != 'geoid'}
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, scale_to_geo_unit_cols_dict[data.native_resolution], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')