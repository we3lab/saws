#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwlcow.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Levelized Cost of Brackish Groundwater Desalination (bgwlcow)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import dict_from_df, load_saws_gdf, saws_crs

import geopandas as gpd

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'bgwlcow',
        'name' : 'Levelized Cost of Brackish Groundwater Desalination',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'grid1',
        'category' : 'Brackish Groundwater',

        # source
        'source_institution' : 'Stanford University',
        'source_link' : 'N/A',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/bgw_lcow_mean_compositions.geojson',
        'citation' : 'Developed by Carson Tucker',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'lcow' : {
                'title' : 'Levelized Cost of Water',
                'value_type' : 'numeric',
                'categories' : None,
                'legend' : {
                    'colormap' : 'cividis_r',
                    'label' : 'LCOW ($/m3)'
                },
                'description' : 'levelized cost of brackish groundwater desalination per unit volume of treated water',
                'scale' : 'continuous (≥0)',
                'units' : '$/m3'
            },
        },
        'parameters' : {
            'expense_type' : {
                'title' : 'Expense Type',
                'type' : 'radio',
                'opts' : {
                    'total' : 'Total',
                    'capex' : 'CAPEX',
                    'opex'  : 'OPEX'
                },
            },
            'recovery' : {
                'title' : 'Recovery',
                'type' : 'slider',
                'opts' : {
                    'r50' : '50%',
                    'r55' : '55%',
                    'r60' : '60%',
                    'r65' : '65%',
                    'r70' : '70%',
                    'r75' : '75%',
                    'r80' : '80%',
                    'r85' : '85%',
                    'r90' : '90%'
                },
            },
            'electricity_price' : {
                'title' : 'Electricity Price',
                'type' : 'slider',
                'opts' : {
                    'e5' : '0.05 $/kWh',
                    'e10' : '0.10 $/kWh',
                    'e15' : '0.15 $/kWh',
                    'e20' : '0.20 $/kWh',
                },
            }
        },
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : r"""This dataset represents the cost of separations (reverse osmosis, RO) for a variety of different brackish groundwaters at different recovery rates and electricity prices. The data is based on a model developed by Carson Tucker at Stanford University using [WaterTAP](https://watertap.readthedocs.io/en/stable/).

**Flowsheet** The flowsheet used in this analaysis consists simply of a single stream feed water fed into a pump and subsequent RO module.

**Feed Compositions** Feed compositions were extracted from Adkins et al (2025, under review) for each cell in a 1˚ grid of CONUS. We adopt the mean concentration of each species provided in the dataset for each grid cell.

**Feed Processing** When processing feed compositions, we make the following assumptions:
- all $C$ is converted to $HCO_{3}^{-}$
- all $B$ is converted to $B(OH)_{4}^{-}$
- all $Si$ is converted to $SiO_2$ and is removed as part of TDS for charge neutrality calculations
- pH is set to 7.5 for all feed waters
- Temperature is set to 25˚C for all feed waters
- charge balance is achieved by adjusting the concentration of $Cl^-$

Given the composition of a feed water, we determine an equivalent concentration of NaCl that would have approximately the same osmotic pressure as the original feed composition. To do this, we first calculate the total number of osmotic particles in the feed water. Each dissolved species contributes one osmotic particle per mole if an ideal solution is assumed. Given the charge-neutral molar flow of each species ($\dot{n_j}$) we can calculate the total osmoles, $\dot{n}_{osm}$, in mol/s as:

$$
\dot{n}_{osm} = \sum_j \dot{n}_j
$$

Next, we find the equivalent NaCl molar flow. An ideal mole of NaCl dissociates into two particles, $Na^+$ and $Cl^-$, so it has a Van't Hoff factor ($i_{NaCl}$) of 2. Therefore, the equivalent molar flow of NaCl, $\dot{n_{NaCl}}$, is:

$$ \dot{n_{NaCl}} = \frac{\dot{n_{osm}}}{i_{NaCl}} $$

We can then convert to mass flow of NaCl, $\dot{m_{NaCl}}$, using the molar mass of NaCl ($M_{NaCl}$):

$$ \dot{m_{NaCl}} = \dot{n_{NaCl}} M_{NaCl} $$

To determine if we can assume an ideal solution, we check the ionic strength $I$ of the brackish groundwater:

$$ I = \frac{1}{2} \sum_j c_j z_j^2 $$

where $c_j$ is the molar concentration and $z_j$ is the charge of species $j$. If $I$ < 0.001 M, then we can assume an ideal solution. For most brackish groundwater compositions, $I$ ~ 0.001, so there may be slight error (~1-3\%) in the equivalent molar flow rate of NaCl.

**Flowsheet Parameters** The flowsheet parameters are set as follows:

*Process Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| feed temperature | 25 | ˚C |
| feed pressure | 101325 | Pa |
| feed pH | 7.5 | - |
| pump efficiency | 0.80 | - |
| permeate pressure | 101325 | Pa |
| feed channel height | 0.001 | m |
| spacer porosity | 0.85 | - |
| membrane water permeability | 1.51 | LMH/bar |
| membrane salt permeability | 0.126 | LMH/bar |
| minimum inlet velocity | 0.15 | m/s |
| maximum inlet velocity | 0.5 | m/s |
| maximum RO pressure | 85 | bar |

*Financial Parameters*
| Parameter | Value | Units |
|-----------|-------|-------|
| pump capital cost | 1.908 | \$/W |
| RO membrane cost | 30 | \$/m$^2$ |
| membrane replacement rate | 20 | \%/year |
| investment factor | 1 | investment cost/equipment cost |
| maintenance, labor, and chemical factor | 3 | \% of investment |
| capital annualization factor | 0.1 | fraction of investment cost/year |
| utilization factor | 90 | \% |
| plant lifetime | 30 | years |

**Parameter Sweep** With fixed parameters in place, we sweep over recovery rates of 50-90% in increments of 5, and electricity prices from 0.05-0.20 \$/kWh in increments of 0.05.

**Effect of pH**
Brackish groundwater typcially has a pH ranging from 7-8, so we assume a value of 7.5. For this analysis, the pH only impacts the charge balance, so we do not expect to see a large difference in LCOW due to pH.

**Infeasible Compositions**
Because the methods used by Adkins et al (2025) to generate grid compositions involve averaging several samples in a given region, the reported concentrations for some grid cells are physically infeasible and thus cannot be used in this analysis. For example, some grid cells have a reported Cl concentration of 0, which is highly unlikely in brackish groundwater. We do not report results for these grid cells, instead leaving a null value to represent a lack of data.

**SAWS Processing**
After optimizing the flowsheet described above for minimum LCOW, we convert to SAWS resolutions using our areally weighted averaging transformation.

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
        'grid_cell_id' : 'grid_cell_id',
        'state_name' : 'state_name',
        'recovery' : 'recovery',
        'fs.costing.electricity_cost' : 'electricity_price',
        'fs.costing.LCOW' : 'lcow-total',
        'fs.costing.LCOW_components[total_capital_costs]' : 'lcow-capex',
        'fs.costing.LCOW_components[total_operating_costs]' : 'lcow-opex',
        'geometry' : 'geometry'
    }
    df = configure_columns(data.data_dict['raw'], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'fs.costing.LCOW' : {
            'description' : 'total cost per unit volume of treated water',
            'scale' : 'continuous (≥0)',
            'units' : '$/m3'
        },
        'fs.costing.LCOW_components[total_capital_costs]' : {
            'description' : 'total capital cost per unit volume of treated water',
            'scale' : 'continuous (≥0)',
            'units' : '$/m3',
        },
        'fs.costing.LCOW_components[total_operating_costs]' : {
            'description' : 'total operating cost per unit volume of treated water',
            'scale' : 'continuous (≥0)',
            'units' : '$/m3',
        }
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
    val_cols = [col for col in df.columns if col.startswith('lcow')]
    df = df[~df[val_cols].isna().any(axis=1)]

    # set up param columns to create suffixes for new colnames
    df['recovery'] = (df['recovery']*100).astype(str).str[0:2]
    df['electricity_price'] = (df['electricity_price']*100).astype(str).str[0:-2]

    # set up column suffix
    df['col_suffix'] = '_r' + df['recovery'] + '_e' + df['electricity_price']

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
        'lcow' : 'mean'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, data.native_resolution, 'grid_cell_id', aggregation_dict, null_to_neg=True, save_matrix=False))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')