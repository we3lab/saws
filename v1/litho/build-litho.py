#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-litho.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Subsurface Lithology (litho)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus
from project_utils import load_saws_gdf, saws_scales, load_saws_gdf, scale_to_geo_unit_cols_dict

import geopandas as gpd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'litho',
        'name' : 'Subsurface Lithology',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'custom',
        'category' : 'Geographic and Hydrogeologic Features',

        # source
        'source_institution' : 'USGS',
        'source_link' : 'https://www.usgs.gov/data/generalized-lithology-conterminous-united-states',
        'download_link' : 'https://www.sciencebase.gov/catalog/file/get/598b471de4b09fa1cb0eacfd?f=__disk__35%2Fa3%2F45%2F35a3452eaa95b42a6693a5f9205fcd78af174636',
        'citation' : 'Anning, D.W. and Ator, S.W., 2017, Generalized lithology for the conterminous United States: U.S. Geological Survey data release, https://doi.org/10.5066/F7R78D4N.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'rocktype' : {
                'title' : 'Rock Type',
                'value_type' : 'categorical',
                'categories' : ['Carbonate Rocks', 'Coarse Clastic Sediments/Rocks', 'Fine Clastic Sediemnts/Rocks', 
                                'Variable Clastic Sediments/Rocks', 'Evaporites', 'Metamorphic Rocks', 'Mafic Plutonic Igneous Rocks',
                                'Felsic Plutonic Igneous Rocks', 'Mafic Volcanic Igneous Rocks', 'Felsic Volcanic Igneous Rocks',
                                'Water or Ice','No Classification'],
                'legend' : {
                    'colormap' : 'Spectral',
                    'label' : 'Rock Type'
                },
                'description' : 'generalized lithologic classes (rocktypes)',
                'scale' : 'categorical',
                'units' : '-'
            }
        },
        'parameters' : {},
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """USGS has published a shapefile of generalized lithologic classes for the conterminous United States "as reassigned from the USGS state geologic map compilation." Here, we overlay the SAWS resolution boundaries over this map and identify the lithologic class that occupies a majority of each geographic unit. See below for a complete table of rock types.

| Rocktype Number | Rocktype Code | Short Rocktype Name | Full Rocktype Name |
|------------------------|---------------------------|----------------------------|---------------------------|
| 1 | CARB | Carbonate Rocks | Carbonate rocks such as limestone and dolostone. |
| 2 | CLAST_C | Coarse Clastic Sediments/Rocks | Clastic sediments/rocks primarily made of sands, gravels, cobbles, or larger clasts. |
| 3 | CLAST_F | Fine Clastic Sediemnts/Rocks | Clastic sediments/rocks primarily made of fine-grained materials such as shale, siltstone, claystone, mudstone, etc. |
| 4 | CLAST_U | Variable Clastic Sediments/Rocks | Clastic sediments/rocks of unknown or highly variable clast sizes. |
| 5 | EVAP | Evaporites | Evaporites or playas. |
| 6 | META | Metamorphic Rocks | Metamorphic rocks. |
| 7 | PLUT_OTH | Mafic Plutonic Igneous Rocks | Igneous, generally mafic, other less quartz-rich plutonic rocks. |
| 8 | PLUT_QTZ | Felsic Plutonic Igneous Rocks | Igneous, generally felsic, quartz-rich plutonic rocks. |
| 9 | VOLC_OTH | Mafic Volcanic Igneous Rocks | Igenous, generally mafic, volcanic rocks. |
| 10 | VOLC_QTZ | Felsic Volcanic Igneous Rocks | Igneous, generally felsic, quartz-rich volcanic rocks. |
| 11 | WATER | Water or Ice | Water or ice. |
| 12 | NONE | No Classification | No classification. | """
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    data.data_dict['raw'] = load_data_from_url(data.download_link, zipped=True, filepath='geol_poly_albers_anning/geol_poly_albers_anning.shp')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    col_config_dict = {
        'rocktype' : 'rocktype_num',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'rocktype' : {
            'description' : 'rock type reference code',
            'scale' : 'categorical',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # dissolve by rocktype number
    df = df.dissolve(by='rocktype_num', as_index=False, sort=True)

    # add columns with rocktype code and name
    rocktype_num_to_name_dict = { # we don't use this dictionary here but keep for records
        1: 'Carbonate Rocks',
        2: 'Coarse Clastic Sediments/Rocks',
        3: 'Fine Clastic Sediemnts/Rocks',
        4: 'Variable Clastic Sediments/Rocks',
        5: 'Evaporites',
        6: 'Metamorphic Rocks',
        7: 'Mafic Plutonic Igneous Rocks',
        8: 'Felsic Plutonic Igneous Rocks',
        9: 'Mafic Volcanic Igneous Rocks',
        10:'Felsic Volcanic Igneous Rocks',
        11:'Water or Ice',
        12:'No Classification'
    }

    df['rocktype'] = df['rocktype_num'].map(rocktype_num_to_name_dict)

    # reorder columns
    df = df[['rocktype', 'geometry']].copy()

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    # loop through scales and convert
    for scale in saws_scales:
        gdf = load_saws_gdf(scale, full_res=True)

        # overlay scale map on lithology map
        overlap_gdf = gpd.overlay(df, gdf, how='intersection')
        overlap_gdf['overlap_area'] = overlap_gdf['geometry'].area
            
        # identify rocktype with the largest overlap
        max_overlap = overlap_gdf.groupby(scale_to_geo_unit_cols_dict[scale])['overlap_area'].idxmax()
        unit_to_rocktype_num_dict = dict(zip(max_overlap.index, overlap_gdf.loc[max_overlap.values, 'rocktype']))

        # assign rocktype to each unit
        gdf['rocktype'] = gdf[scale_to_geo_unit_cols_dict[scale]].map(unit_to_rocktype_num_dict)

        # filter to conus
        gdf = filter_to_conus(gdf, scale)

        data.data_dict[scale] = gdf[[scale_to_geo_unit_cols_dict[scale], 'rocktype']].copy()
    
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')