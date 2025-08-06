#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwscale.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Problematic Scalants for Brackish Groundwater Desalination (bgwscale)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import dict_from_df, load_saws_gdf, saws_crs, saws_scales

import geopandas as gpd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'bgwscale',
        'name' : 'Problematic Scalants for Brackish Groundwater Desalination',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'grid1',
        'category' : 'Brackish Groundwater',

        # source
        'source_institution' : 'Stanford University',
        'source_link' : 'N/A',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_si_mean_compositions.geojson',
        'citation' : 'Developed by Carson Tucker',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'scaling_tendency' : {
                'title' : 'Scaling Tendencies',
                'value_type' : 'numeric',
                'categories' : None,
                'legend' : {
                    'colormap' : 'PuOr',
                    'label' : 'Scaling Tendency'
                },
                'description' : 'scaling tendency of species',
                'scale' : 'continuous',
                'units' : '-',
                'applicable_parameters' : ['water', 'scalant', 'recovery', 'ph']
            },
            'problematic_scalants' : {
                'title' : 'Problematic Scalants',
                'value_type' : 'numeric',
                'categories' : None,
                'legend' : {
                    'colormap' : 'cividis_r',
                    'label' : 'Count'
                },
                'description' : 'number of scalants with scaling tendency ≥ 1',
                'scale' : 'discrete (0-8)',
                'units' : '-',
                'applicable_parameters' : ['water', 'recovery', 'ph']
            }
        },
        'parameters' : {
            'water' : {
                'title' : 'Water Type',
                'type' : 'radio',
                'opts' : {
                    'feed' : 'Feed',
                    'conc' : 'Concentrated'
                },
            },
            'scalant' : {
                'title' : 'Scalant',
                'type' : 'dropdown',
                'opts' : {
                    'halite' : 'Halite (NaCl)',
                    'calcite' : 'Calcite (CaCO3)',
                    'gypsum' : 'Gypsum (CaSO4)',
                    'anhydrite' : 'Anhydrite (CaSO4)',
                    'glauberite' : 'Glauberite (Na2Ca(SO4)2)',
                    'brucite' : 'Brucite (Mg(OH)2)',
                    'celestite' : 'Celestite (SrSO4)',
                    'barite' : 'Barite (BaSO4)',
                    'silica' : 'Silica (SiO2)'
                }
            },
            'recovery' : {
                'title' : 'Recovery',
                'type' : 'slider',
                'opts' : {
                    'r10' : '10%',
                    'r20' : '20%',
                    'r30' : '30%',
                    'r40' : '40%',
                    'r50' : '50%',
                    'r60' : '60%',
                    'r70' : '70%',
                    'r80' : '80%',
                    'r90' : '90%'
                },
            },
            'ph' : {
                'title' : 'pH',
                'type' : 'slider',
                'opts' : {
                    'ph5o5' : 5.5,
                    'ph6o0' : 6.0,
                    'ph6o5' : 6.5,
                    'ph7o0' : 7.0,
                    'ph7o5' : 7.5,
                    'ph8o0' : 8.0
                },
            }
        },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : r"""This dataset represents the scaling tendencies of common scalants in brackish water desalination processes, specifically for reverse osmosis (RO) systems. The data is based on a model developed by Carson Tucker at Stanford University using [WaterTAP](https://watertap.readthedocs.io/en/stable/).

**Flowsheet** The flowsheet used in this analaysis consists of a feed block, which is processed into subsequent feed and concentrated blocks in Reaktoro.

**Scalants** The scalants considered in this analysis are:
- Halite ($NaCl$)
- Calcite ($CaCO_3$)
- Gypsum ($CaSO_4 \cdot 2H_2O$)
- Anhydrite ($CaSO_4$)
- Glauberite ($Na_2Ca(SO_4)_2$)
- Brucite ($Mg(OH)_2$)
- Celestite ($SrSO_4$)
- Barite ($BaSO_4$)

**Feed Compositions** Feed compositions were extracted from Adkins et al (2025, under review) for each cell in a 1˚ grid of CONUS. We adopt the mean concentration of each species provided in the dataset for each grid cell.

**Flowsheet Parameters** The flowsheet parameters are fixed as follows:

*Process Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| feed temperature | 25 | ˚C |
| feed pressure | 101325 | Pa |

**Parameter Sweep** With fixed parameters in place, we sweep over recovery rates of 10-90% in increments of 10, and pH values from 5.5-8.0 in increments of 0.5.

**Infeasible Compositions**
Because the methods used by Adkins et al (2025) to generate grid compositions involve averaging several samples in a given region, the reported concentrations for some grid cells are physically infeasible and thus cannot be used in this analysis. For example, some grid cells have a reported Cl concentration of 0, which is highly unlikely in brackish groundwater. We do not report results for these grid cells, instead leaving a null value to represent a lack of data.

**SAWS Processing**
We execute the flowsheet described above to generate estimated scaling tendencies in the feed water and after concentration. Because silica values are generated as concentrations rather than scaling indices, we calculate a scaling tendency for silica by dividing concentrations by 115 mg/L, the estimated solubility of amorphous silica at 25˚C for near neutral pH values (Morey et al, 1964). We convert to SAWS resolutions using our areally weighted averaging transformation.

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
    scalants = ['Halite', 'Calcite', 'Gypsum', 'Anhydrite', 'Glauberite', 'Brucite', 'Celestite', 'Barite']
    col_config_dict = {
        'grid_cell_id' : 'grid_cell_id',
        'state_name' : 'state_name',
        'recovery' : 'recovery',
        'fs.feed.pH' : 'ph',
        'fs.feed.silica_concentration' : 'scaling_tendency-feed_silica',
        'fs.concentrated.silica_concentration' : 'scaling_tendency-conc_silica'
    }
    col_config_dict.update({f'fs.feed.scaling_tendencies[{scalant}]' : f'scaling_tendency-feed_{scalant.lower()}' for scalant in scalants})
    col_config_dict.update({f'fs.concentrated.scaling_tendencies[{scalant}]' : f'scaling_tendency-conc_{scalant.lower()}' for scalant in scalants})
    col_config_dict.update({'geometry' : 'geometry'})
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'fs.feed.silica_concentration' : {
            'description' : 'concentration of silica after concentration',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'fs.concentrated.silica_concentration' : {
            'description' : 'concentration of silica in feed water',
            'scale' : 'continuous (≥0)',
            'units' : 'mg/L'
        },
        'fs.feed.scaling_tendencies[XX]' : {
            'description' : 'scaling tendency of scalant XX in feed water',
            'scale' : 'continuous',
            'units' : '-'
        },
        'fs.concentrated.scaling_tendencies[XX]' : {
            'description' : 'scaling tendency of scalant XX after concentration',
            'scale' : 'continuous',
            'units' : '-'
        },

    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # create unique grid id from cell id and state alpha
    st_df = load_saws_gdf('state')
    df['grid_cell_id'] = df['grid_cell_id'].astype(str) + '_' + df['state_name'].map(dict_from_df(st_df, 'state_name', 'state_alpha'))
    df = df.drop(columns=['state_name'])

    # drop rows with all NaN values (no solve)
    val_cols = [col for col in df.columns if col.startswith('scaling_tendency')]
    df = df[~df[val_cols].isna().all(axis=1)]

    # set up param columns to create suffixes for new colnames
    df['recovery'] = (df['recovery']*100).astype(str).str[0:2]
    df['ph'] = df['ph'].astype(str).str.replace('.', 'o')

    # convert silica concentrations to scaling tendencies using solubility of 115 mg/L as suggested by
    # Morey, George W., Robert Orville Fournier, and J. J. Rowe. "The solubility of amorphous silica at 25 C." Journal of Geophysical Research 69.10 (1964): 1995-2002.
    df['scaling_tendency-feed_silica'] = df['scaling_tendency-feed_silica'] / 115
    df['scaling_tendency-conc_silica'] = df['scaling_tendency-conc_silica'] / 115

    # set up column suffix
    df['col_suffix'] = '_r' + df['recovery'] + '_ph' + df['ph']

    # pivot so there's one set of columns per recovery and electricity price combination
    df_wide = df.pivot(index='grid_cell_id', columns='col_suffix', values=val_cols).reset_index()
    df_wide.columns = [''.join(col) for col in df_wide.columns]

    # add geometry data back in
    grid_cell_geo_dict = dict_from_df(df, 'grid_cell_id', 'geometry')
    df_wide['geometry'] = df_wide['grid_cell_id'].map(grid_cell_geo_dict)

    df = gpd.GeoDataFrame(df_wide, geometry='geometry', crs=saws_crs)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONVERT TO SAWS RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'scaling_tendency' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'grid_cell_id', aggregation_dict, null_to_neg=True, save_matrix=False))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### ADD FINAL ATTRIBUTE
    ##########################################
    for scale in saws_scales:
        df = data.data_dict[scale].copy()
        for r in data.parameters['recovery']['opts'].keys():
            for ph in data.parameters['ph']['opts'].keys():
                for water in data.parameters['water']['opts'].keys():
                    # pull relevant columns
                    rph_cols = [col for col in df.columns if col.endswith(f'{r}_{ph}')]
                    cols_to_check = [col for col in rph_cols if col.startswith(f'scaling_tendency-{water}')]

                    # count how many scalants have scaling tendency greater than or equal to 1
                    df[f'problematic_scalants-{water}_{r}_{ph}'] = (df[cols_to_check] >= 1).sum(axis=1)

        # udpate data dict
        data.data_dict[scale] = df.copy()

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')