#######################################################################################

# PROJECT: SAWS
# FILE NAME: build-d2bgw.py
# AUTHOR: Caroline Adkins
# LAST UPDATED: July 2025

# Depth to Brackish Groundwater (d2bgw)

#######################################################################################
#######################################################################################

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..","..")))

from dataset_builder.dataset import Dataset
from dataset_builder.processing import load_roots
from project_utils import scale_to_geo_unit_cols_dict, saws_scales

from scipy.stats import lognorm
from scipy.optimize import curve_fit
import numpy as np

if __name__ == '__main__':

    ##########################################
    ### METADATA
    ##########################################
    metadata_dict = {
        # identifiers
        'code' : 'd2bgw',
        'name' : 'Depth to Brackish Groundwater',
        'level' : 2,
        'type' : 'standard',
        'category' : 'Brackish Groundwater',

        # source/roots
        'source_institution' : 'Internally Developed',
        'roots' : ['tdsprob', 'aqprop'],

        # attributes, parameters, time
        'attributes' : {
            'depth' : {
                'title' : 'Depth',
                'value_type' : 'numerical',
                'categories' : None,
                'legend' : {
                    'colormap' : 'Blues',
                    'label' : 'Depth (ft)'
                },
                'description' : 'median probable depth to brackish groundwater',
                'scale' : 'continuous (0-3000)',
                'units' : 'ft'
            },
        },
        'parameters' : {},
        'time' : {},
        
        # narrative of processing steps
        'processing_steps' : """We follow the same methods used in Adkins et al (2025) (under review) to estimate the median depth to brackish groundwater based on the USGS TDS exceedance probabilities provided in the `tdsprob` dataset:

Given the way these exceedance probabilities are defined, the three points in the 1000 mg/L TDS layer can be effectively treated as three points along a CDF of depth to brackish groundwater. If we assume that brackish groundwater cannot be found above the water table, then we can also use the `depth_to_groundwater` attribute of the `aqprop` dataset as a fourth point along the CDF where P = 0.

Under these assumptions, we parameterize a lognormal distribution for depth to brackish groundwater, implementing a piecewise function where lognormal fitting is infeasible, and backcalculate the distribution's median value. We cap depths at 3000 ft, as the USGS exceedance probabilities do not provide us with any information beyond that depth.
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
        # pull relevant info from root dfs
        df = data.data_dict['roots']['tdsprob'][[scale_to_geo_unit_cols_dict[scale], 'probability-tds1k_depth500', 'probability-tds1k_depth1500', 'probability-tds1k_depth3000']].copy()
        df = df.merge(data.data_dict['roots']['aqprop'][[scale_to_geo_unit_cols_dict[scale], 'depth_to_water']].copy(), on=scale_to_geo_unit_cols_dict[scale], how='left')

        # write functions to support parameterization of lognormal cdf
        # define curve function
        def lognormal_cdf(x, sigma, mu, loc):
            return lognorm.cdf(x, s=sigma, scale=np.exp(mu), loc=loc)

        # function to fit curve and output parameters
        def fit_lognorm(depths, probabilities):
            """
            This function returns the fitted parameters, sigma and mu,
            for a lognormal distribution given a list of depths and
            associated probabilities of exceeding 1000 mg/L by that depth.

            """
            # fit the lognormal cdf to the provided data
            p0 = [1.0, np.log(1000), depths[0]] # initial guess for sigma, mu, loc
            bounds = ([0, -np.inf, -np.inf], [np.inf, np.inf, np.inf]) # bounds for sigma, mu, loc
            popt, _ = curve_fit(lognormal_cdf, depths, probabilities, p0=p0, bounds=bounds)

            # extract the fitted parameters
            sigma, mu, loc = popt

            return sigma, mu, loc

        # add empty columns to df to store params and median
        df['distribution'] = None
        df[['sigma', 'mu', 'loc']] = np.nan
        df[['x_values', 'y_values', 'slopes']] = None

        # iterate through each geographic unit and fit lognormal cdf
        for i, row in df.iterrows():
            # convert depth to water to ft from m
            depth_to_water_ft = row['depth_to_water'] * 3.28084

            # define depths and probabilities
            depths = [depth_to_water_ft, 500, 1500, 3000]
            probabilities = [0, row['probability-tds1k_depth500'], row['probability-tds1k_depth1500'],row[ 'probability-tds1k_depth3000']]

            # try to fit lognormal cdf
            try:
                df.loc[i, ['sigma', 'mu', 'loc']] = fit_lognorm(depths, probabilities)
                df.loc[i, 'distribution'] = 'lognormal'

            # if lognormal doesn't work, fit with piecewise
            except:
                df.loc[i, 'distribution'] = 'piecewise'
                x = depths
                y = [0, row['probability-tds1k_depth500'], row['probability-tds1k_depth1500'], 1] # assume pr1k3000 = 1
                slopes = [(y[i+1] - y[i]) / (x[i+1] - x[i]) for i in range(len(x) - 1)] # slopes between each point in the piecewise function

                df.at[i, 'x_values'] = x
                df.at[i, 'y_values'] = y
                df.at[i, 'slopes'] = slopes
            
        # use distributions to calculate median depth
        def get_median_depth(row):
            if row['distribution'] == 'lognormal':
                sigma = row['sigma']
                mu = row['mu']
                loc = row['loc']
                return min(3000, lognorm.ppf(0.5, s=sigma, loc=loc, scale=np.exp(mu)))
            elif row['distribution'] == 'piecewise':
                x_vals = row['x_values']
                y_vals = row['y_values']
                slopes = row['slopes']
                for i in range(len(y_vals) - 1):
                    y0, y1 = y_vals[i], y_vals[i+1]
                    if y0 <= 0.5 <= y1:
                        x0 = x_vals[i]
                        slope = slopes[i]
                        return min(3000, x0 + (0.5 - y0) / slope)

                    
        df['depth'] = df.apply(get_median_depth, axis=1)

        # add to data dict
        data.data_dict[scale] = df[[scale_to_geo_unit_cols_dict[scale], 'depth']].copy()

        print(f'Finished processing {scale} data.', end='\n')

    ##########################################
    ### EXPORT
    ##########################################
    print('Exporting datasets...', end='\r')
    data.export()
    print('Finished exporting datasets.', end='\n')