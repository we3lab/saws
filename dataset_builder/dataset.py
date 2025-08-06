#######################################################################################

# PROJECT: SAWS
# FILE NAME: dataset.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: June 2025

# This module defines the dataset class and methods for building SAWS datasets.

#######################################################################################
#######################################################################################

import requests
import pandas as pd
import geopandas as gpd
import zipfile
import io
import shutil
import yaml

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from project_utils import saws_crs, saws_scales

class Dataset:
    def __init__(self, metadata_dict):
        # assign attributes based on metadata dictionary
        for key, value in metadata_dict.items():
            setattr(self, key, value)

        # determine available resolutions based on dataset type
        if self.type not in ['standard', 'overlay', 'fixed']:
            raise ValueError(f"Dataset type '{self.type}' not recognized. Must be 'standard', 'overlay', or 'fixed'.")
        elif self.type == 'standard':
            self.available_resolutions = saws_scales # resolutions at which dataset is available
        elif self.type == 'overlay' or self.type == 'fixed':
            self.available_resolutions = [self.native_resolution]
        
        # set up an empty dictionary for data_dict
        self.data_dict = {} # will store all dataframes for this dataset

    def __str__(self):
        return f"{self.name} ({self.code})"
    
    def __repr__(self):
        return f"{self.name} ({self.code})"
    
    def get_app_metadata(self):
        """
        This function generates a metadata dictionary for the dataset and returns it.
        This metadata dictionary only includes information relevant to to the SAWS
        web application.

        """
        metadata_dict = {
            'dataset_title' : self.name,
            'dataset_code' : self.code,
            'dataset_level' : self.level,
            'dataset_type' : self.type,
            'dataset_category' : self.category,
            'attributes' : self.attributes,
            'parameters' : self.parameters,
            'time' : self.time,
            'available_resolutions' : self.available_resolutions,
        }
        return metadata_dict

    def to_markdown(self):
        """
        This function generates a documentation .md file for the dataset and returns it.

        """
        ### UNIVERSAL DOCUMENTATION ###
        # build the table rows for attributes
        attribute_rows = ""
        for attribute_code, attribute_dict in self.attributes.items():
            if attribute_dict.get('include_as_attribute', True) == False:
                continue
            else:
                title = attribute_dict.get('title', '')
                description = attribute_dict.get('description', '')
                scale = attribute_dict.get('scale', '')
                units = attribute_dict.get('units', '')
                applicable_params = attribute_dict.get('applicable_parameters', 'all')
                attribute_rows += f"| {title} | {attribute_code} | {description} | {scale} | {units} | {applicable_params} |\n"

        # build the table rows for parameters
        parameter_rows = ""
        for parameter_code, parameter_dict in self.parameters.items():
            title = parameter_dict.get('title', '')
            opts = parameter_dict.get('opts', {})
            option_codes = '<br>'.join(opts.keys())
            option_names = '<br>'.join(str(v) for v in opts.values())
            parameter_rows += f"| {title} | {parameter_code} | {option_names} | {option_codes} |\n"
        if parameter_rows != "":
            parameter_text = f"""### Parameters
| Parameter Name | Parameter Code | Option Names | Option Codes |
| -------------- | ---------------| -------------| -------------|
{parameter_rows}"""
        else:
            parameter_text = """### Parameters
None"""

        # build the time horizon string
        time_string = '<br>'.join([f'{k}: {v}'for k, v in self.time.items()])

        ##### LEVEL 1 ONLY #####
        if self.level == 1:
            # header
            header = header = f"""# {self.name} ({self.code})
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | {self.code} |
| *Dataset Title*                | {self.name} |
| *Institution(s)*               | {self.source_institution or ''} |
| *Date Accessed*                | {pd.Timestamp.now().strftime('%Y-%m-%d')} |
| *Update Frequency*             | {self.update_frequency} |
| *Native Geospatial Resolution* | {self.native_resolution} |
| *SAWS Geospatial Resolutions*  | {', '.join(self.available_resolutions)} |
| *Time Horizon*                 | {time_string} |
| *Source Link*                  | {self.source_link or ''} |
| *Download Link*                | {self.download_link or ''} |
| *Citation*                     | {self.citation or ''} |"""

            # table rows for original variables
            ogvar_rows = ""
            for var_col, var_dict in self.original_variables.items():
                description = var_dict.get('description', '')
                scale = var_dict.get('scale', '')
                units = var_dict.get('units', '')
                ogvar_rows += f"| {var_col} | {description} | {scale} | {units} |\n"
        
        ##### LEVEL 2 AND 3 ONLY #####
        elif self.level == 2:
            # header
            header = f"""# {self.name} ({self.code})
## Metadata
| Property | Value |
| -------- | ----- |
| *Dataset Code*                 | {self.code} |
| *Dataset Title*                | {self.name} |
| *Institution(s)*               | {self.source_institution or ''} |
| *Root Dataset(s)*              | {', '.join(self.roots)} |
| *SAWS Geospatial Resolutions*  | {', '.join(self.available_resolutions)} |
| *Time Horizon*                 | {time_string} |"""
        
        ##### FULL MARKDOWN STRING #####
        if self.level == 1:
            md_text = f"""{header}

## Original Variables
| Column Name | Description                                                             | Scale | Units |
| ----------- | ----------------------------------------------------------------------- | ----- | ----- |
{ogvar_rows}

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
{attribute_rows}

{parameter_text}

## Processing Steps
{self.processing_steps or 'No processing steps documented.'}
"""
        
        elif self.level == 2:
            md_text = f"""{header}

## SAWS Variables

### Attributes
| Name           | Code        | Description                                            | Scale | Units | Applicable Parameters |
| -------------- | ----------- | ------------------------------------------------------ | ----- | ----- | --------------------- |
{attribute_rows}

{parameter_text}

## Processing Steps
{self.processing_steps or 'No processing steps documented.'}
"""
            
        return md_text

    def export(self):
        """
        This function exports the dataset with the following folder structure:
        
        [dataset_code]/
            ├── build-[dataset_code].py (script to build dataset)
            ├── data/ (folder with all data files)
            ├── [dataset_code]-metadata.yaml (metadata file for dataset)
            └── [dataset_code]-documentation.md (documentation file for dataset)
        
        """
        # export data to data/ folder in current working directory
        if self.type == 'standard' or self.type == 'fixed': # for standard or fixed datasets, save df_dict dataframes to .csv files
            for scale in saws_scales:
                filename = f'{scale}-{self.code}.csv'
                exportdir = os.path.join(os.getcwd(), 'data')
                if not os.path.exists(exportdir):
                    os.makedirs(exportdir)
                filepath = os.path.join(exportdir, filename)
                try:
                    self.data_dict[scale].to_csv(filepath, index=False)
                except:
                    continue
        elif self.type == 'overlay': # for overlay datasets, save gdf as .geojson
            filename = f'overlay-{self.code}.geojson'
            exportdir = os.path.join(os.getcwd(), 'data')
            if not os.path.exists(exportdir):
                os.makedirs(exportdir)
            filepath = os.path.join(exportdir, filename)
            self.data_dict['overlay'].to_file(filepath, driver='GeoJSON')
        else:
            raise ValueError(f"Dataset type '{self.type}' not recognized. Must be 'standard', 'overlay', or 'fixed'.")
        
        # save app metadata to [dataset_code]-metadata.yaml
        metadata_dict = self.get_app_metadata()
        filename = f'{self.code}-metadata.yaml'
        with open(filename, 'w') as f:
            yaml.dump(metadata_dict, f, sort_keys=False)

        # write documentation template to [dataset_code]-documentation.md
        doc_text = self.to_markdown()
        filename = f'{self.code}-documentation.md'
        with open(filename, 'w') as f:
            f.write(doc_text)
        
        return
  


