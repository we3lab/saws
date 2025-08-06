#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-bgwexen.py
# AUTHOR: Emily Winn and Caroline Adkins
# LAST UPDATED: July 2025

# Energy Requirements for Fresh Groundwater Extraction (fgwexen)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_roots
from project_utils import saws_scales, scale_to_geo_unit_cols_dict

if __name__ == '__main__':
    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'fgwexen',
        'name' : 'Energy Requirements for Fresh Groundwater Extraction',
        'level' : 2,
        'type' : 'standard',
        'category' : 'Fresh Surface and Groundwater',

        # source/roots
        'source_institution' : 'Internally Developed',
        'roots' : ['d2fgw'],

        # attributes, parameters, time
        'attributes' : {
            'extraction_energy' : {
                'title' : 'Extraction Energy',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'YlOrBr',
                    'label' : 'Energy (kWh/m$^3$)'
                },
                'description' : 'energy required to lift water to surface',
                'scale' : 'continuous (≥0)',
                'units' : 'kWh/m3'
            },
        },
        'parameters' : {},
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : r"""Here, we use a simple pump energy intensity equation, whereby we assume that the energy required to extract groundwater is equal to the specific weight of water times the distance across which it is pumped (depth of water), divided by the pump efficiency. For the purposes of this work, we assume a specific weight of water equal to 9.81 kN/m3 and a pump efficiency of 85%:
$$I = \frac{E}{V} = \frac{\gamma h}{\eta} = \frac{9.81 \frac{kN}{m^3} \cdot h}{0.85}$$
"""
    }
    data = Dataset(metadata_dict)

    for scale in saws_scales:
        print(f'Processing {scale} data...', end='\r')

        ##########################################
        ### LOAD ROOT DATASETS
        ##########################################
        # load root datasets
        data.data_dict['roots'] = load_roots(scale, *data.roots)

        ##########################################
        ### PROCESSING AND CALCULATIONS
        ##########################################
        # pull root data
        df = data.data_dict['roots']['d2fgw']

        # create dictionary of depth to energy calculations
        def depth_to_energy(depth, efficiency=0.85, gamma=9.81):
            """
            This function calculates the energy required to pump water from a given depth in kWh/m3.

            Arguments:
            depth : float
                The depth of the water table in feet.
            efficiency : float, default 0.85
                The efficiency of the pump (a value between 0 and 1)
            gamma : float, default 9.81
                The specific weight of water in units of kN/m3.

            Returns:
            energy_intensity : float
                The energy required to pump a unit of water from the given depth in units of kWh/m3.

            """
            # check for valid efficiency
            if efficiency <= 0 or efficiency > 1:
                raise ValueError('Pump efficiency must be a value between 0 and 1.')
            
            # convert feet to m
            depth = depth * 0.3048
            
            # calculate energy intensity in kJ/m3
            energy_intensity = (gamma * depth) / efficiency

            # convert from kJ/m³ to kWh/m³ by dividing by 3600 (1 kWh = 3600 kJ)
            energy_intensity = round(energy_intensity / 3600, 2)

            return energy_intensity

        # use dict to map depth values to energies
        df['extraction_energy'] = df['depth'].apply(depth_to_energy)

        # add to data dict
        data.data_dict[scale] = df[[scale_to_geo_unit_cols_dict[scale], 'extraction_energy']]

        print(f'Finished processing {scale} data.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')