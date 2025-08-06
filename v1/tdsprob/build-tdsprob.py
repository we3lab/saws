#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-tdsprob.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# TDS Exceedance Probabilities

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import configure_columns, filter_to_conus, raster_to_scale
from project_utils import load_saws_gdf, saws_scales, load_saws_gdf, scale_to_geo_unit_cols_dict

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
        'code' : 'tdsprob',
        'name' : 'TDS Exceedance Probabilities',
        'level' : 1,
        'type' : 'standard',
        'native_resolution' : 'raster',
        'category' : 'Water Quality and Composition',

        # source
        'source_institution' : 'USGS',
        'source_link' : 'https://www.usgs.gov/mission-areas/water-resources/science/brackish-groundwater-assessment',
        'download_link' : 'https://saws-database.s3.us-east-2.amazonaws.com/raw_data/usgs_probable_tds_ranges.zip',
        'citation' : 'Stanton, J. S., Anning, D. W., Brown, C. J., Moore, R. B., McGuire, V. L., Qi, S., Harris, A. C., Dennehy, K. F., McMahon, P. B., Degnan, J. R., & Böhlke, J. K. (2017). Brackish groundwater in the United States. In Brackish groundwater in the United States (USGS Numbered Series 1833; Professional Paper, Vol. 1833, p. 202). U.S. Geological Survey. https://doi.org/10.3133/pp1833',
        'update_frequency' : 'None Planned',

        # attributes, parameters, time
        'attributes' : {
            'probability' : {
                'title' : 'Exceedance Probability',
                'value_type' : 'numeric',
                'categories' : None,
                'legend' : {
                    'colormap' : 'RdYlBu_r',
                    'label' : 'Probability'
                },
                'description' : 'probability of exceeding TDS concentration at a given depth',
                'scale' : 'continuous (0-1)',
                'units' : '-'
            }
        },
        'parameters' : {
            'tds' : {
                'title' : 'TDS',
                'type' : 'radio',
                'opts' : {
                    'tds1k' : '1,000 mg/L',
                    'tds3k' : '3,000 mg/L',
                    'tds10k' : '10,000 mg/L',
                }
            },
            'depth' : {
                'title' : 'Depth',
                'type' : 'radio',
                'opts' : {
                    'depth500' : '500 ft',
                    'depth1500' : '1,500 ft',
                    'depth3000' : '3,000 ft',
                }
            }
        },
        'time' : {},

        # narrative of processing steps
        'processing_steps' : """The raw data for this dataset comes in the form of 9 raster files that report the probability of exceeding TDS concentrations of 1000, 3000, and 10000 mg/L at depths of 500, 1500, and 3000 ft. These rasters were provided directly to us by Jennifer Stanton at USGS, but can be downloaded directly from the download link listed above. Raw values range from 0-1000 to preserve significant figures and were divided by 1000 to obtain fractional probabilities. For example, a value of 500 menas that there is an estimated 50% probability of exceeding the threshold concentration. See pages 23-26 and 38-40 in USGS Professional Paper 1833 for more information. We convert each raster to each of the SAWS scales by calculating the mean probability within each polygon."""
    }
    data = Dataset(metadata_dict)

    ##########################################
    ### LOAD RAW DATA
    ##########################################
    print('Loading raw data...', end='\r')
    # load zip file from URL into temporary directory
    # this dataset requires special handling since it is in a particular format
    response = requests.get(data.download_link)
    if response.status_code != 200:
        response.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(response.content)) as zip_file:
        zip_file.extractall('extracted_data')
    print('Finished loading raw data.', end='\n')

    ##########################################
    ### PROCESS RASTERS INTO SHAPEFILES
    ##########################################
    print('Conducting dataset-specific processing...', end='\r')
    # define set of concentrations/depths to process
    tds_values = ['1k','3k', '10k']
    depth_values = ['500', '1500', '3000']

    # loop through scales and depths to process each raster into a dataframe
    for scale in saws_scales:
        gdf = load_saws_gdf(scale, full_res=True)
        for tds in tds_values:
            for depth in depth_values:
                # construct file name
                file_name = f'pr{tds}{depth}'
                raster_path = os.path.join('extracted_data', 'usgs_probable_tds_ranges', file_name)
                if not os.path.exists(raster_path):
                    raise FileNotFoundError(f"File {raster_path} does not exist.")
                # polygonize raster by scale
                results_dict = raster_to_scale(raster_path, gdf, scale_to_geo_unit_cols_dict[scale], aggregation_method='mean')

                # add results to gdf
                gdf[file_name]=gdf[scale_to_geo_unit_cols_dict[scale]].map(results_dict)/1000 # divide by 1000 to convert to fractional probability

                # filter to conus
                gdf = filter_to_conus(gdf, scale)

        # save data to data_dict
        data.data_dict[scale] = gdf[[scale_to_geo_unit_cols_dict[scale]] + [f'pr{tds}{depth}' for tds in tds_values for depth in depth_values]]

    # delete extracted data directory
    shutil.rmtree('extracted_data')
    print('Finished conducting dataset-specific processing.', end='\n')

    ##########################################
    ### CONFIGURE COLUMNS
    ##########################################
    print('Configuring columns...', end='\r')
    # configure columns with new names and ordering
    for scale in saws_scales:
        col_config_dict = {scale_to_geo_unit_cols_dict[scale] : scale_to_geo_unit_cols_dict[scale] }
        col_config_dict.update({f'pr{tds}{depth}': f'probability-tds{tds}_depth{depth}' for tds in tds_values for depth in depth_values})
        data.data_dict[scale] = configure_columns(data.data_dict[scale], col_config_dict)

    # save information on original variables for documentation
    data.original_variables = {
        'prXkY' : {
            'description' : 'probability of exceeding X mg/L TDS at depth of Y ft',
            'scale' : 'continuous (0-1)',
            'units' : '-'
        }
    }
    print('Finished configuring columns.', end='\n')


    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')