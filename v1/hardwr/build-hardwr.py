#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-hardwr.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Western Water Rights Allocations (hardwr)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import configure_columns
from project_utils import load_saws_gdf, load_saws_gdf, scale_to_geo_unit_cols_dict, saws_scales, saws_crs

import geopandas as gpd
import pandas as pd
import requests
import zipfile
import io
import shutil

if __name__ == '__main__':

    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'hardwr',
        'name' : 'Western Water Rights Allocations',
        'level' : 1,
        'type' : 'fixed',
        'native_resolution' : 'state',
        'category' : 'Water Rights, Law, and Policy',

        # source
        'source_institution' : 'Nature Scientific Data (Penn State)',
        'source_link' : 'https://data.msdlive.org/records/z0h32-ne023',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/stateWaterRightsHarmonized.zip',
        'citation' : 'Lisk, M.D., Grogan, D.S., Zuidema, S. et al. Harmonized Database of Western U.S. Water Rights (HarDWR) v.1. Sci Data 11, 598 (2024). https://doi.org/10.1038/s41597-024-03434-6',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'allocation_vol' : {
                'title' : 'Allocation Volume',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Volume (AF/year)'
                },
                'description' : 'maximum flow of total allocations for water source, beneficial use, and sector type',
                'scale' : 'continuous (≥0)',
                'units' : 'AF/year'
            },
        },
        'parameters' : {
            'source' : {
                'title' : 'Water Source',
                'type' : 'dropdown',
                'opts' : {
                    'gw': 'Groundwater', 
                    'sw': 'Surface Water', 
                    'uk': 'Unspecified'}
            },
            'allocation_use' : {
                'title' : 'Allocation Beneficial Use',
                'type' : 'dropdown',
                'opts' : {
                    'ir': 'Agriculture Irrigation',
                    'ls': 'Livestock',
                    'do': 'Domestic',
                    'aq': 'Aquaculture',
                    'ci': 'Commercial/Industrial',
                    'fl': 'In-stream Flow',
                    'ps': 'Public Supply',
                    'rc': 'Aquifer Recharge',
                    'fi': 'Fire',
                    'rec': 'Recreation',
                    'rs': 'Reservoir Storage',
                    'mi': 'Mining',
                    'hp': 'Hydroelectric',
                    'ot': 'Other',
                    'uk': 'Unspecified'
                }
            },
            'owner_class' : {
                'title' : 'Owner Classification',
                'type' : 'dropdown',
                'opts' : {
                    'priv': 'Private',
                    'gov': 'Government',
                    'natam': 'Native American'
                }
            },

        },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """The HarDWR dataset provides a thorough record of water rights in the Western United States. For each state included in the dataset, information is provided on the right owner class, beneficial use, water source, and the allocated volume. To standardize this dataset for inclusion in SAWS, we sort points to geographic unit and then group rights by owner class, beneficial use, and water source to get the total allocation for each combination of categories in each geograhpic unit. While the original categories for beneficial use and water source are retained, we consolidate ownership class into three categories: Private, Government, and Native American."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # load zip file from URL into temporary directory
    # this dataset requires special handling since it is in a unique format
    response = requests.get(data.download_link)
    if response.status_code != 200:
        response.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(response.content)) as zip_file:
        zip_file.extractall('extracted_data')

    states = ['arizona', 'california', 'colorado', 'idaho', 'montana', 'nevada', 'newMexico', 'oregon', 'utah', 'washington', 'wyoming']
    # load the shapefiles into geodataframes
    for state in states:
        file_path = f'extracted_data/{state}/{state}StatePOD.shp'
        if os.path.exists(file_path):
            data.data_dict[f'raw_{state}'] = gpd.read_file(file_path).to_crs(saws_crs)
        else:
            raise FileNotFoundError(f"Shapefile for {state} not found in extracted data.")

    # delete extracted data directory
    shutil.rmtree('extracted_data')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    for state in states:
        col_config_dict = {
            'state' : 'state_name',
            'FIPS' : 'statefp',
            'ownerClas0' : 'owner_class',
            'allocatio1' : 'allocation_use',
            'source' : 'water_source',
            'AF' : 'allocation_vol',
            'geometry' : 'geometry'
        }
        data.data_dict[f'config_{state}'] = configure_columns(data.data_dict[f'raw_{state}'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'ownerClassification' : {
            'description' : 'A classification of the types of owners for water rights.',
            'scale' : 'categorical',
            'units' : '-'
        },
        'allocationBeneficialUse' : {
            'description' : 'From the numerous state water use categories, WaDE categorized them into 21 categories for WestDAAT. This column is the original WaDE category for the allocation water use.',
            'scale' : 'categorical',
            'units' : '-'
        },
        'source' : {
            'description' : 'A categorization of where the water is coming from, which can be either `surface water`, `groundwater`, or `unspecified`.',
            'scale' : 'categorical',
            'units' : '-'
        },
        'AF' : {
            'description' : 'The maximum volume of the allocation in acre feet. For those records that did not have a reported AF but did have a cubic feet per second value, the value was converted to acre foot per year, which is assumed to be equivalent.',
            'scale' : 'continuous (≥0)',
            'units' : 'AF/year'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # iterate through scales to process data to that scale
    for scale in saws_scales:
        scale_gdf = load_saws_gdf(scale, full_res=True)
        scale_df = pd.DataFrame()
        for state in states:
            # pull data for state
            df = data.data_dict[f'config_{state}'].copy()

            # sort points to geo units
            df[scale_to_geo_unit_cols_dict[scale]] = gpd.sjoin(df, scale_gdf, how='left', predicate='within')[scale_to_geo_unit_cols_dict[scale]]

            # group by owner class, allocation use, water source, and geo unit and aggregate to sum allocation volume
            df = df.groupby([scale_to_geo_unit_cols_dict[scale]]+['owner_class', 'allocation_use', 'water_source']).agg({'allocation_vol': 'sum'}).reset_index()

            # concatenate to scale_df
            scale_df = pd.concat([scale_df, df], ignore_index=True)
        
        # map owner class, allocation use, and water source to param codes
        owner_class_dict = {
            'Private' : 'priv',
            'Bureau of Land Management (USBLM)' : 'gov',
            'Department of Agriculture (USDA)' : 'gov',
            'Fish and Wildlife Service (USFWS)' : 'gov',
            'Forest Service (USFS)' : 'gov',
            'National Park Service (USNPS)' : 'gov',
            'United States of America' : 'gov',
            'Bureau Reclamation (USBR)' : 'gov',
            'Federal Aviation Administration (USFAA)' : 'gov',
            'Reclamation Contractor' : 'gov',
            'Native American' : 'natam',
            'Military' : 'gov',
            'Department of Energy (USDOE)' : 'gov'
        }
        allocation_use_dict = {
            'Agriculture Irrigation' : 'ir',
            'Livestock' : 'ls',
            'Domestic' : 'do',
            'Aquaculture' : 'aq',
            'Commercial/Industrial' : 'ci',
            'In-stream Flow' : 'fl',
            'Public Supply' : 'ps',
            'Aquifer Recharge' : 'rc',
            'Fire' : 'fi',
            'Recreation' : 'rec',
            'Reservoir Storage' : 'rs',
            'Mining' : 'mi',
            'Hydroelectric' : 'hp',
            'Other' : 'ot',
            'Unspecified' : 'uk'
        }
        water_source_dict = {
            'Groundwater' : 'gw',
            'Surface Water' : 'sw',
            'Unspecified' : 'uk'
        }
        scale_df['owner_class'] = scale_df['owner_class'].map(owner_class_dict)
        scale_df['allocation_use'] = scale_df['allocation_use'].map(allocation_use_dict)
        scale_df['water_source'] = scale_df['water_source'].map(water_source_dict)

        # use param codes to make new column name
        scale_df['new_colname'] = 'allocation_vol-' + scale_df['water_source'] + '_' + scale_df['allocation_use'] + '_' + scale_df['owner_class']

        # reaggregate by geo unit and new column name
        scale_df = scale_df.groupby([scale_to_geo_unit_cols_dict[scale], 'new_colname']).agg({'allocation_vol': 'sum'}).reset_index()

        # pivot to SAWS format
        scale_df = scale_df.pivot(index=scale_to_geo_unit_cols_dict[scale], columns='new_colname', values='allocation_vol').reset_index().copy()
        scale_df.columns.name = None

        # merge to full nationwide dataframe for geo unit
        scale_df = scale_gdf[[scale_to_geo_unit_cols_dict[scale]]].merge(scale_df, on=scale_to_geo_unit_cols_dict[scale], how='left')

        # save to dict
        data.data_dict[scale] = scale_df.copy()

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')