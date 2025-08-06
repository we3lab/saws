#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-wfp.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# Water Footprints of Production (wfp)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_data_from_url, configure_columns, filter_to_conus, lat_long_to_point
from dataset_builder.transformation import convert_to_saws_resolutions
from project_utils import load_saws_gdf, dict_from_df, load_saws_gdf, scale_to_geo_unit_cols_dict, saws_scales

import pandas as pd
from dataset_builder.transformation import geo_convert

def process_crops(crop_df):
    """
    This function processes the crops category from the WFP dataset.
    """
    # pad geoid
    crop_df['geoid'] = crop_df['geoid'].astype(str).str.zfill(5)

    # sort crops into categories, group by category and aggregate by sum
    crop_to_cat_dict = crop_categories = {
        "ALMONDS ": "nuts",
        "APPLES ": "treefruits",
        "APRICOTS ": "treefruits",
        "ARTICHOKES ": "vegetables",
        "ASPARAGUS ": "vegetables",
        "AVOCADOS ": "treefruits",
        "BANANAS ": "tropfruits",
        "BARLEY ": "cereals",
        "BEANS, DRY EDIBLE, (EXCL LIMA) ": "legumes",
        "BEANS, DRY EDIBLE, LIMA ": "legumes",
        "BEANS, GREEN, LIMA ": "legumes",
        "BEANS, SNAP ": "legumes",
        "BEETS ": "vegetables",
        "BLACKBERRIES, INCL DEWBERRIES & MARIONBERRIES ": "berries",
        "BLUEBERRIES, TAME ": "berries",
        "BLUEBERRIES, WILD ": "berries",
        "BOYSENBERRIES ": "berries",
        "BROCCOLI ": "vegetables",
        "BRUSSELS SPROUTS ": "vegetables",
        "BUCKWHEAT ": "cereals",
        "CABBAGE, CHINESE ": "vegetables",
        "CABBAGE, HEAD ": "vegetables",
        "CABBAGE, MUSTARD ": "vegetables",
        "CAMELINA ": "oilseeds",
        "CANOLA ": "oilseeds",
        "CARROTS ": "vegetables",
        "CAULIFLOWER ": "vegetables",
        "CELERY ": "vegetables",
        "CHERRIES, SWEET ": "treefruits",
        "CHERRIES, TART ": "treefruits",
        "CHESTNUTS ": "nuts",
        "CHICORY ": "vegetables",
        "COFFEE ": "other",
        "CORN, GRAIN ": "cereals",
        "CORN, SILAGE ": "silage",
        "COTTON ": "other",
        "CRANBERRIES ": "berries",
        "CUCUMBERS ": "vegetables",
        "CURRANTS ": "berries",
        "DAIKON ": "vegetables",
        "DATES ": "treefruits",
        "DILL, OIL ": "other",
        "EGGPLANT ": "vegetables",
        "EMMER & SPELT ": "cereals",
        "ESCAROLE & ENDIVE ": "vegetables",
        "FIGS ": "treefruits",
        "FLAXSEED ": "oilseeds",
        "GARLIC ": "vegetables",
        "GINGER ROOT ": "vegetables",
        "GINSENG ": "other",
        "GRAPEFRUIT ": "treefruits",
        "GRAPES ": "treefruits",
        "GRASSES & LEGUMES, OTHER, SEED ": "silage",
        "GRASSES & LEGUMES TOTALS, SEED ": "silage",
        "GREENS, COLLARD ": "vegetables",
        "GREENS, KALE ": "vegetables",
        "GREENS, MUSTARD ": "vegetables",
        "GREENS, TURNIP ": "vegetables",
        "GUAR ": "legumes",
        "GUAVAS ": "tropfruits",
        "HAY & HAYLAGE ": "silage",
        "HAZELNUTS ": "nuts",
        "HERBS, DRY ": "other",
        "HOPS ": "other",
        "HORSERADISH ": "vegetables",
        "JOJOBA ": "other",
        "KIWIFRUIT ": "treefruits",
        "KUMQUATS ": "treefruits",
        "LEMONS ": "treefruits",
        "LENTILS ": "legumes",
        "LETTUCE ": "vegetables",
        "LIMES ": "treefruits",
        "LOGANBERRIES ": "berries",
        "MACADAMIAS ": "nuts",
        "MANGOES ": "tropfruits",
        "MELONS, CANTALOUP ": "tropfruits",
        "MELONS, HONEYDEW ": "tropfruits",
        "MELONS, WATERMELON ": "tropfruits",
        "MILLET, PROSO ": "cereals",
        "MINT, OIL ": "other",
        "MUSTARD, SEED ": "oilseeds",
        "NECTARINES ": "treefruits",
        "OATS ": "cereals",
        "OKRA ": "vegetables",
        "OLIVES ": "treefruits",
        "ONIONS, DRY ": "vegetables",
        "ONIONS, GREEN ": "vegetables",
        "ORANGES ": "treefruits",
        "PAPAYAS ": "tropfruits",
        "PARSLEY ": "vegetables",
        "PASSION FRUIT ": "tropfruits",
        "PEACHES ": "treefruits",
        "PEANUTS ": "nuts",
        "PEARS ": "treefruits",
        "PEAS, AUSTRIAN WINTER ": "legumes",
        "PEAS, CHINESE (SUGAR & SNOW) ": "legumes",
        "PEAS, DRY EDIBLE ": "legumes",
        "PEAS, DRY, SOUTHERN (COWPEAS) ": "legumes",
        "PEAS, GREEN, (EXCL SOUTHERN) ": "legumes",
        "PEAS, GREEN, SOUTHERN (COWPEAS) ": "legumes",
        "PECANS ": "nuts",
        "PEPPERS, BELL ": "vegetables",
        "PEPPERS, CHILE ": "vegetables",
        "PERSIMMONS ": "treefruits",
        "PINEAPPLES ": "tropfruits",
        "PISTACHIOS ": "nuts",
        "PLUM-APRICOT HYBRIDS, INCL PLUMCOTS & PLUOTS ": "treefruits",
        "PLUMS & PRUNES ": "treefruits",
        "POMEGRANATES ": "treefruits",
        "POPCORN, SHELLED ": "cereals",
        "POTATOES ": "vegetables",
        "PUMPKINS ": "vegetables",
        "RADISHES ": "vegetables",
        "RAPESEED ": "oilseeds",
        "RASPBERRIES ": "berries",
        "RHUBARB ": "vegetables",
        "RICE ": "cereals",
        "RYE ": "cereals",
        "SAFFLOWER ": "oilseeds",
        "SESAME ": "oilseeds",
        "SORGHUM, GRAIN ": "cereals",
        "SORGHUM, SILAGE ": "silage",
        "SORGHUM, SYRUP ": "other",
        "SOYBEANS ": "oilseeds",
        "SPINACH ": "vegetables",
        "SQUASH ": "vegetables",
        "STRAWBERRIES ": "berries",
        "SUGARBEETS ": "other",
        "SUGARCANE, SEED ": "other",
        "SUGARCANE, SUGAR ": "other",
        "SUNFLOWER ": "oilseeds",
        "SWEET CORN ": "vegetables",
        "SWEET POTATOES ": "vegetables",
        "TANGELOS ": "treefruits",
        "TANGERINES ": "treefruits",
        "TARO ": "vegetables",
        "TOBACCO ": "other",
        "TOMATOES, IN THE OPEN ": "vegetables",
        "TRITICALE ": "cereals",
        "TURNIPS ": "vegetables",
        "WALNUTS, ENGLISH ": "nuts",
        "WATERCRESS ": "vegetables",
        "WHEAT ": "cereals",
        "WILD RICE ": "cereals"
    }
    crop_df['crop_category'] = crop_df['crop_name'].map(crop_to_cat_dict)
    crop_df = crop_df.groupby(['geoid', 'crop_category'], as_index=False).agg({'wfp_m3yr' : 'sum'})

    # create an all crops category and aggregate by geoid
    crop_df = pd.concat([
        crop_df,
        crop_df.groupby('geoid', as_index=False).agg({'wfp_m3yr' : 'sum'}).assign(crop_category='all')
    ], ignore_index=True).reset_index(drop=True)

    # pivot the dataframe to have crop categories as columns
    crop_df = crop_df.pivot(index='geoid', columns='crop_category', values='wfp_m3yr').reset_index()
    crop_df.rename(columns={col : f'crop_wfp-{col}' for col in crop_df.columns if col != 'geoid'}, inplace=True)

    return crop_df

def process_livestock(ls_df):
    """
    This function processes the livestock category from the WFP dataset.
    """
    # pad geoid
    ls_df['geoid'] = ls_df['geoid'].astype(str).str.zfill(5)

    # convert animal groups to categories
    animal_group_to_cat_dict = {
        'Beef and other cattle, including calves': 'beefcattle',
        'Broilers and other chickens': 'chickens',
        'Dairy cows': 'dairycows',
        'Goats': 'goats',
        'Hogs and pigs': 'pigs',
        'Laying hens': 'hens',
        'Sheep and lambs': 'sheep',
        'Turkeys': 'turkeys'
    }
    ls_df['animal_category'] = ls_df['animal_group'].map(animal_group_to_cat_dict)

    # create an all livestock category and aggregate by geoid
    ls_df = pd.concat([
        ls_df,
        ls_df.groupby('geoid', as_index=False).agg({'wfp_m3yr' : 'sum'}).assign(animal_category='all')
    ], ignore_index=True).reset_index(drop=True)

    # pivot the dataframe to have animal categories as columns
    ls_df = ls_df.pivot(index='geoid', columns='animal_category', values='wfp_m3yr').reset_index()
    ls_df.rename(columns={col : f'livestock_wfp-{col}' for col in ls_df.columns if col != 'geoid'}, inplace=True)

    return ls_df

def process_cii(cii_df):
    """
    This function processes the CII category from the WFP dataset.
    """
    # use census cfs to map wfp_cfs to counties (data sourced from US Census Bureau 2012: https://www2.census.gov/programs-surveys/cfs/technical-documentation/geographies/list2012.xlsx)
    # load raw cfs info from census bureau
    cfs_df = load_data_from_url('https://saws-database.s3.us-east-2.amazonaws.com/raw_data/list2012.xlsx', header=1, sheet_name='CFS Areas', usecols=['ANSI ST','ANSI CNTY','CFS12_AREA','CFS12_NAME'])

    # construct geoid from state and county fips and construct cfs code from state fips and cfs area
    cfs_df['geoid'] = cfs_df['ANSI ST'].astype(str).str.zfill(2) + cfs_df['ANSI CNTY'].astype(str).str.zfill(3)
    cfs_df['census_cfs'] = cfs_df['ANSI ST'].astype(str) + '-' + cfs_df['CFS12_AREA'].astype(str)
    cfs_df.drop(columns=['ANSI ST', 'ANSI CNTY', 'CFS12_AREA'], inplace=True)

    # map census cfs's to wfp cfs's
    cfs_dict = dict(zip(cfs_df['census_cfs'], cfs_df['census_cfs'])) # start with direct mapping
    cfs_dict.update({cfs : '9-XXXXX' for cfs in cfs_dict.keys() if cfs.startswith('9-')}) # map all 9- cfs's to 9-XXXXX
    for suffix in ('-148', '-176', '-178', '-312', '-408', '-428', '-440', '-476', '-47900'):
        cfs_dict.update({cfs : f'XX{suffix}' for cfs in cfs_dict.keys() if cfs.endswith(suffix)})
    cfs_df['wfp_cfs'] = cfs_df['census_cfs'].map(cfs_dict)

    # create a geodataframe for cfs
    c_gdf = load_saws_gdf('county')
    c_gdf['wfp_cfs'] = c_gdf['geoid'].map(dict_from_df(cfs_df, 'geoid', 'wfp_cfs'))
    c_gdf = c_gdf.dissolve(by='wfp_cfs', as_index=False).reset_index(drop=True)

    # categorize by first two digits of naics code and aggregate
    cii_df['naics_category'] = cii_df['naics_code'].astype(str).str[:2]
    cii_df = cii_df.groupby(['wfp_cfs', 'naics_category'], as_index=False).agg({'wfp_m3yr' : 'sum'})

    # pivot the dataframe to have naics categories as columns
    cii_df = cii_df.pivot(index='wfp_cfs', columns='naics_category', values='wfp_m3yr').reset_index()
    cii_df.rename(columns={col : f'cii_wfp-{col}' for col in cii_df.columns if col != 'wfp_cfs'}, inplace=True)

    # combine columns that map two naics codes to one category
    cii_df['cii_wfp-31'] = cii_df['cii_wfp-31'] + cii_df['cii_wfp-33']  # Manufacturing
    cii_df['cii_wfp-44'] = cii_df['cii_wfp-44'] + cii_df['cii_wfp-45']  # Retail Trade
    cii_df['cii_wfp-48'] = cii_df['cii_wfp-48'] + cii_df['cii_wfp-49']  # Transportation and Warehousing
    cii_df.drop(columns=['cii_wfp-33', 'cii_wfp-45', 'cii_wfp-49'], inplace=True)

    # merge cii info to geodataframe
    cii_df = c_gdf[['wfp_cfs','geometry']].merge(cii_df, on='wfp_cfs', how='right')

    # drop rows whose wfp_cfs starts with '2-' or '15-' (Hawaii and Alaska)
    cii_df = cii_df[~cii_df['wfp_cfs'].str.startswith(('2-', '15-'))].copy()

    # disaggregate to county resolution
    cii_df = geo_convert(cii_df, 'cfs', cii_df, 'wfp_cfs', 'county', load_saws_gdf('county'), 'geoid', {'cii_wfp':'sum'}, null_to_neg=True, save_matrix=True)

    # create a column for all CII activities
    cii_df['cii_wfp-all'] = cii_df[[col for col in cii_df.columns if col.startswith('cii_wfp-')]].sum(axis=1)

    return cii_df  

def process_thermo(thermo_df):
    """
    This function processes the thermoelectric category from the WFP dataset.
    """
    # pad geoid
    thermo_df['geoid'] = thermo_df['geoid'].astype(str).str.zfill(5)

    # aggregate by county and cooling type 
    thermo_df = thermo_df.groupby(['geoid','cooling_type'], as_index=False).agg({'wfp_m3yr' : 'sum'})

    # pivot the dataframe to have cooling types as columns
    thermo_df['cooling_type']=thermo_df['cooling_type'].map({'once-through':'ot', 'recirculating':'rc'})
    thermo_df = thermo_df.pivot(index='geoid', columns='cooling_type', values='wfp_m3yr').reset_index()
    thermo_df.rename(columns={col : f'thermo_wfp-{col}' for col in thermo_df.columns if col != 'geoid'}, inplace=True)

    # create a column for all thermo activities
    thermo_df['thermo_wfp-all'] = thermo_df[[col for col in thermo_df.columns if col.startswith('thermo_wfp-')]].sum(axis=1)

    return thermo_df

def process_mining(mining_df):
    """
    This function processes the mining category from the WFP dataset.
    """
    # pad geoid
    mining_df['geoid'] = mining_df['geoid'].astype(str).str.zfill(5)

    # rename column
    mining_df.rename(columns={'wfp_m3yr': 'mining_wfp-all'}, inplace=True)

    return mining_df


if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'wfp',
        'name' : 'Water Footprints of Production',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'county',
        'category' : 'Water Use',

        # source
        'source_institution' : 'Water Resources Research (UIUC)',
        'source_link' : 'https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2017WR021923',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/USA+high+resolution+water+footprint+database.xlsx',
        'citation' : 'Marston, Landon, et al. "High‐resolution water footprints of production of the United States." Water Resources Research 54.3 (2018): 2288-2316.',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'crop_wfp' : {
                'title' : 'Crop Footprint',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Blue Water Footprint (m$^3$/year)'
                },
                'description' : 'surface and groundwater consumed in annual agricultural production',
                'scale' : 'continuous (≥0)',
                'units' : 'm3/year',
                'applicable_parameters' : ['crop_type']
            },
            'livestock_wfp' : {
                'title' : 'Livestock Footprint',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Blue Water Footprint (m$^3$/year)'
                },
                'description' : 'surface and groundwater consumed in annual livestock production',
                'scale' : 'continuous (≥0)',
                'units' : 'm3/year',
                'applicable_parameters' : ['livestock_type']
            },
            'cii_wfp' : {
                'title' : 'Commercial, Industrial, and Institutional Footprint',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Blue Water Footprint (m$^3$/year)'
                },
                'description' : 'surface and groundwater consumed in annual commercial, industrial, and institutional activities',
                'scale' : 'continuous (≥0)',
                'units' : 'm$^3$/year',
                'applicable_parameters' : ['cii_type']
            },
            'thermo_wfp' : {
                'title' : 'Thermoelectric Footprint',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Blue Water Footprint (m$^3$/year)'
                },
                'description' : 'surface and groundwater consumed in annual thermoelectric cooling',
                'scale' : 'continuous (≥0)',
                'units' : 'm3/year',
                'applicable_parameters' : ['thermo_type']
            },
            'mining_wfp' : {
                'title' : 'Mining Footprint',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'magma_r',
                    'label' : 'Blue Water Footprint (m$^3$/year)'
                },
                'description' : 'surface and groundwater consumed in annual mining activities',
                'scale' : 'continuous (≥0)',
                'units' : 'm3/year',
                'applicable_parameters' : ['mining_type']
            },
            'dominant_sector' : {
                'title' : 'Dominant Sector',
                'value_type' : 'categorical',
                'categories' : ['Crop', 'Livestock', 'CII', 'Thermoelectric', 'Mining'],
                'legend' : {
                    'colormap' : 'tab10',
                    'label' : 'Dominant Sector'
                },
                'description' : 'the sector with the highest water footprint in the region',
                'scale' : 'categorical',
                'units' : '-',
                'applicable_parameters' : []
            }
        },
        'parameters' : {
            'crop_type' : {
                'title' : 'Crop Type',
                'type' : 'dropdown',
                'opts' : {
                    'all' : 'All Crops',
                    'berries' : 'Berries',
                    'cereals' : 'Cereals',
                    'legumes' : 'Legumes',
                    'nuts' : 'Nuts',
                    'oilseeds' : 'Oilseeds',
                    'silage' : 'Silage',
                    'treefruits' : 'Tree and Vine Fruits',
                    'tropfruits' : 'Tropical Fruits',
                    'vegetables' : 'Vegetables',
                    'other' : 'Other Crops',
                }
            },
            'livestock_type' : {
                'title' : 'Livestock Type',
                'type' : 'dropdown',
                'opts' : {
                    'all' : 'All Livestock',
                    'beefcattle' : 'Beef and Other Cattle',
                    'chickens' : 'Broilers and Other Chickens',
                    'dairycows' : 'Dairy Cows',
                    'goats' : 'Goats',
                    'hens' : 'Laying Hens',
                    'pigs' : 'Hogs and Pigs',
                    'sheep' : 'Sheep and Lambs',
                    'turkeys' : 'Turkeys'
                }
            },
            'cii_type' : {
                'title' : 'Commercial, Industrial, and Institutional Type',
                'type' : 'dropdown',
                'opts' : {
                    "all" : 'All CII Activities',
                    "11": "Agriculture, Forestry, Fishing and Hunting",
                    "21": "Mining, Quarrying, and Oil and Gas Extraction",
                    "22": "Utilities",
                    "23": "Construction",
                    "31": "Manufacturing",
                    "42": "Wholesale Trade",
                    "44": "Retail Trade",
                    "48": "Transportation and Warehousing",
                    "51": "Information",
                    "52": "Finance and Insurance",
                    "53": "Real Estate and Rental and Leasing",
                    "54": "Professional, Scientific, and Technical Services",
                    "55": "Management of Companies and Enterprises",
                    "56": "Administrative and Support and Waste Management and Remediation Services",
                    "61": "Educational Services",
                    "62": "Health Care and Social Assistance",
                    "71": "Arts, Entertainment, and Recreation",
                    "72": "Accommodation and Food Services",
                    "81": "Other Services (except Public Administration)",
                    "92": "Public Administration"
                }
            },
            'thermo_type' : {
                'title' : 'Cooling Type',
                'type' : 'dropdown',
                'opts' : {
                    'all' : 'All Cooling Types',
                    'rc' : 'Recirculating',
                    'ot' : 'Once-Through'
                }
            },
            'mining_type' : {
                'title' : 'Mining Type',
                'type' : 'radio',
                'opts' : {
                    'all' : 'All Mining Activities',
                }
            },
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """The original High Resolution Water Footprints of Production dataset provides estimated water use per year associated with various activities at various resolutions. Here, we process each activity category independently, and then combine all of the information into a single dataframe. Note that we exclude aquaculture data, as it is only provided at the state level and thus would be difficult to disaggregate.

**Crops**:
We aggregate crop water footprints by crop type using the following crop-to-category conversions:
| Crop Name | Assigned Category |
| --- | --- |
| ALMONDS  | nuts |
| APPLES  | treefruits |
| APRICOTS  | treefruits |
| ARTICHOKES  | vegetables |
| ASPARAGUS  | vegetables |
| AVOCADOS  | treefruits |
| BANANAS  | tropfruits |
| BARLEY  | cereals |
| BEANS, DRY EDIBLE, (EXCL LIMA)  | legumes |
| BEANS, DRY EDIBLE, LIMA  | legumes |
| BEANS, GREEN, LIMA  | legumes |
| BEANS, SNAP  | legumes |
| BEETS  | vegetables |
| BLACKBERRIES, INCL DEWBERRIES & MARIONBERRIES  | berries |
| BLUEBERRIES, TAME  | berries |
| BLUEBERRIES, WILD  | berries |
| BOYSENBERRIES  | berries |
| BROCCOLI  | vegetables |
| BRUSSELS SPROUTS  | vegetables |
| BUCKWHEAT  | cereals |
| CABBAGE, CHINESE  | vegetables |
| CABBAGE, HEAD  | vegetables |
| CABBAGE, MUSTARD  | vegetables |
| CAMELINA  | oilseeds |
| CANOLA  | oilseeds |
| CARROTS  | vegetables |
| CAULIFLOWER  | vegetables |
| CELERY  | vegetables |
| CHERRIES, SWEET  | treefruits |
| CHERRIES, TART  | treefruits |
| CHESTNUTS  | nuts |
| CHICORY  | vegetables |
| COFFEE  | other |
| CORN, GRAIN  | cereals |
| CORN, SILAGE  | silage |
| COTTON  | other |
| CRANBERRIES  | berries |
| CUCUMBERS  | vegetables |
| CURRANTS  | berries |
| DAIKON  | vegetables |
| DATES  | treefruits |
| DILL, OIL  | other |
| EGGPLANT  | vegetables |
| EMMER & SPELT  | cereals |
| ESCAROLE & ENDIVE  | vegetables |
| FIGS  | treefruits |
| FLAXSEED  | oilseeds |
| GARLIC  | vegetables |
| GINGER ROOT  | vegetables |
| GINSENG  | other |
| GRAPEFRUIT  | treefruits |
| GRAPES  | treefruits |
| GRASSES & LEGUMES, OTHER, SEED  | silage |
| GRASSES & LEGUMES TOTALS, SEED  | silage |
| GREENS, COLLARD  | vegetables |
| GREENS, KALE  | vegetables |
| GREENS, MUSTARD  | vegetables |
| GREENS, TURNIP  | vegetables |
| GUAR  | legumes |
| GUAVAS  | tropfruits |
| HAY & HAYLAGE  | silage |
| HAZELNUTS  | nuts |
| HERBS, DRY  | other |
| HOPS  | other |
| HORSERADISH  | vegetables |
| JOJOBA  | other |
| KIWIFRUIT  | treefruits |
| KUMQUATS  | treefruits |
| LEMONS  | treefruits |
| LENTILS  | legumes |
| LETTUCE  | vegetables |
| LIMES  | treefruits |
| LOGANBERRIES  | berries |
| MACADAMIAS  | nuts |
| MANGOES  | tropfruits |
| MELONS, CANTALOUP  | tropfruits |
| MELONS, HONEYDEW  | tropfruits |
| MELONS, WATERMELON  | tropfruits |
| MILLET, PROSO  | cereals |
| MINT, OIL  | other |
| MUSTARD, SEED  | oilseeds |
| NECTARINES  | treefruits |
| OATS  | cereals |
| OKRA  | vegetables |
| OLIVES  | treefruits |
| ONIONS, DRY  | vegetables |
| ONIONS, GREEN  | vegetables |
| ORANGES  | treefruits |
| PAPAYAS  | tropfruits |
| PARSLEY  | vegetables |
| PASSION FRUIT  | tropfruits |
| PEACHES  | treefruits |
| PEANUTS  | nuts |
| PEARS  | treefruits |
| PEAS, AUSTRIAN WINTER  | legumes |
| PEAS, CHINESE (SUGAR & SNOW)  | legumes |
| PEAS, DRY EDIBLE  | legumes |
| PEAS, DRY, SOUTHERN (COWPEAS)  | legumes |
| PEAS, GREEN, (EXCL SOUTHERN)  | legumes |
| PEAS, GREEN, SOUTHERN (COWPEAS)  | legumes |
| PECANS  | nuts |
| PEPPERS, BELL  | vegetables |
| PEPPERS, CHILE  | vegetables |
| PERSIMMONS  | treefruits |
| PINEAPPLES  | tropfruits |
| PISTACHIOS  | nuts |
| PLUM-APRICOT HYBRIDS, INCL PLUMCOTS & PLUOTS  | treefruits |
| PLUMS & PRUNES  | treefruits |
| POMEGRANATES  | treefruits |
| POPCORN, SHELLED  | cereals |
| POTATOES  | vegetables |
| PUMPKINS  | vegetables |
| RADISHES  | vegetables |
| RAPESEED  | oilseeds |
| RASPBERRIES  | berries |
| RHUBARB  | vegetables |
| RICE  | cereals |
| RYE  | cereals |
| SAFFLOWER  | oilseeds |
| SESAME  | oilseeds |
| SORGHUM, GRAIN  | cereals |
| SORGHUM, SILAGE  | silage |
| SORGHUM, SYRUP  | other |
| SOYBEANS  | oilseeds |
| SPINACH  | vegetables |
| SQUASH  | vegetables |
| STRAWBERRIES  | berries |
| SUGARBEETS  | other |
| SUGARCANE, SEED  | other |
| SUGARCANE, SUGAR  | other |
| SUNFLOWER  | oilseeds |
| SWEET CORN  | vegetables |
| SWEET POTATOES  | vegetables |
| TANGELOS  | treefruits |
| TANGERINES  | treefruits |
| TARO  | vegetables |
| TOBACCO  | other |
| TOMATOES, IN THE OPEN  | vegetables |
| TRITICALE  | cereals |
| TURNIPS  | vegetables |
| WALNUTS, ENGLISH  | nuts |
| WATERCRESS  | vegetables |
| WHEAT  | cereals |
| WILD RICE  | cereals |

**Livestock**:
We simply retain and rename the original livestock category classifications.

**Commercial, Industrial, and Institutional (CII)**:
First, we aggregate the CII water footprints by 2012 [NAICS category](https://www.census.gov/naics/?58967?yearbck=2012). Because these values are provided at the CFS area level, we disaggregate to the county level by assuming the fraction of a CFS area's footprint attributable to a given county is equal to the fractional area of the CFS area that the county occupies. We assign counties to a given CFS area based on the [2012 US Census definitions](https://www2.census.gov/programs-surveys/cfs/technical-documentation/geographies/list2012.xlsx), merging some CFS areas as done in the original dataset. Supporting information from 2012 was used as it was the most recent available data at the time the original WFP dataset was published.

**Thermoelectric**:
We extract the blue water footprint for once-through versus recirculating cooling system power plants and aggregate by county.

**Mining**:
We extract the blue water footprint for mining by county as reported.

        """
    }

    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # set up load parameters for each WFP category
    wfp_categories = {
        'crop' : {
            'sheet_name' : 'Table 1a. Crop (County)',
            'header_row' : 3,
            'cols_to_read' : ['FIPS', 'Crop', 'Irrigated Crops - Blue'],
            'new_col_names' : ['geoid', 'crop_name', 'wfp_m3yr'],
            'native_resolution' : 'county',
        },
        'livestock' : {
            'sheet_name' : 'Table 3a. Livestock (County)',
            'header_row' : 4,
            'cols_to_read' : ['FIPS', 'Animal Group', 'Representative'],
            'new_col_names' : ['geoid', 'animal_group', 'wfp_m3yr'],
            'native_resolution' : 'county'
        },
        'cii' : {
            'sheet_name' : 'Table 4. CII (CFS)',
            'header_row' : 4,
            'cols_to_read' : ['CFS Area','NAICS code', 'NAICS description', 'Representative'],
            'new_col_names' : ['wfp_cfs', 'naics_code', 'naics_description', 'wfp_m3yr'],
            'native_resolution' : 'cfs'
        },
        'thermo' : {
            'sheet_name' : 'Table 5a.Thermoelectric (Plant)',
            'header_row' : 6,
            'cols_to_read' : ['FIPS', 'Simplified Cooling System', 'Representative'],
            'new_col_names' : ['geoid', 'cooling_type', 'wfp_m3yr'],
            'native_resolution' : 'plant'
        },
        'mining' : {
            'sheet_name' : 'Table 6a. Mining (County)',
            'header_row' : 3,
            'cols_to_read' : ['FIPS', 'Representative'],
            'new_col_names' : ['geoid', 'wfp_m3yr'],
            'native_resolution' : 'county'
        }
    }

    # for each category, load the raw data
    for cat, cat_dict in wfp_categories.items():
        data.data_dict[f'raw_{cat}'] = load_data_from_url(data.download_link,
                                                        sheet_name=cat_dict['sheet_name'],
                                                        header=cat_dict['header_row'],
                                                        usecols=cat_dict['cols_to_read'],
                                                        na_values = '-')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # iterate through each category and configure columns
    for cat, cat_dict in wfp_categories.items():
        data.data_dict[f'config_{cat}'] = configure_columns(data.data_dict[f'raw_{cat}'], dict(zip(cat_dict['cols_to_read'], cat_dict['new_col_names'])))

    # save information on original variables for documentation
    data.original_variables = {
        'Table 1a - Crop water footprint (WF), County Level' : {
            'description' : 'blue water footprint of irrigated crops',
            'scale' : 'continuous (≥0)',
            'units' : 'm3/year'
        },
        'Table 3a - Livestock water footprint (WF), County Level' : {
            'description' : 'blue water footprint of livestock',
            'scale' : 'continuous (≥0)',
            'units' : 'm3/year'
        },
        'Table 4 - Commercial, industrial, and institutional (CII) water footprint (WF) and WF per unit of production (m3/$1000), CFS Area Level' : {
            'description' : 'blue water footprint of CII activities',
            'scale' : 'continuous (≥0)',
            'units' : 'm3/year'
        },
        'Table 5a - Thermoelectric water footprint (WF), Plant Level' : {
            'description' : 'blue water footprint of thermoelectric power generation by plant',
            'scale' : 'continuous (≥0)',
            'units' : 'm3/year'
        },
        'Table 6a - Mining water footprint (WF), County Level' : {
            'description' : 'blue water footprint of mining activities',
            'scale' : 'continuous (≥0)',
            'units' : 'm3/year'
        }
    }
    print('Finished configuring columns.', end='\n')

    ##########################################
    ### DATASET-SPECIFIC PROCESSING
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')

    # conduct category specific processing for each category
    data.data_dict['crop'] = process_crops(data.data_dict['config_crop'])
    data.data_dict['livestock'] = process_livestock(data.data_dict['config_livestock'])
    data.data_dict['cii'] = process_cii(data.data_dict['config_cii'])
    data.data_dict['thermo'] = process_thermo(data.data_dict['config_thermo'])
    data.data_dict['mining'] = process_mining(data.data_dict['config_mining'])

    # create one master dataframe to store all combined attributes
    df = load_saws_gdf('county')[['geoid']].copy()
    for category in ('crop', 'livestock', 'cii', 'thermo', 'mining'):
        # merge each category dataframe with the master dataframe
        df = df.merge(data.data_dict[category], on='geoid', how='left')

    # fill NaN values with 0
    df.fillna(0, inplace=True)

    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### FILTER AND SORT GEO UNITS
    ##########################################
    print('Filterng and sorting geographic units...', end='\r')
    # filter to conus
    df = filter_to_conus(df, data.native_resolution)

    # sort by geo unit
    df = df.sort_values(scale_to_geo_unit_cols_dict[data.native_resolution]).reset_index(drop=True)
    print('Finished filterting and sorting geographic units.', end='\n')

    ##########################################
    ### CONVERT TO OTHER RESOLUTIONS
    ##########################################
    print('Converting to other resolutions...', end='\r')
    aggregation_dict = {
        'crop_wfp' : 'sum',
        'livestock_wfp' : 'sum',
        'cii_wfp' : 'sum',
        'thermo_wfp' : 'sum',
        'mining_wfp' : 'sum'
    }
    data.data_dict.update(convert_to_saws_resolutions(df, 'county', scale_to_geo_unit_cols_dict['county'], aggregation_dict))
    print('Finished converting to other resolutions.', end='\n')

    ##########################################
    ### FINAL PROCESSING
    ##########################################
    print('Conducting final processing...', end='\r')
    # for each resolution, identify the dominant sector for each geographic unit
    for scale in saws_scales:
        df = data.data_dict[scale]
        df['dominant_sector'] = df[[col for col in df.columns if col.endswith('all')]].idxmax(axis=1).apply(lambda x: x.split('_wfp')[0]).map({
            'crop' : 'Crop',
            'livestock': 'Livestock',
            'cii' : 'CII',
            'thermo' : 'Thermoelectric',
            'mining' : 'Mining'
        })
        data.data_dict[scale] = df.copy()
    print('Finished conducting final processing.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')