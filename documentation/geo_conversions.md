# Geospatial Conversions
To support integration of datasets provided in different native resolutions, we have developed an areally weighted geospatial conversion process capable of aggregating "up" from finer to coarser resolutions, or transforming data from one resolution to another, when they occur across similar length scales. Under this schema, the attribute value of a given polygon in a new resolution is calculated as a weighted sum of attribute values in all overlapping polygons in the original resolution, where weights are determined by the area of overlap between polygons, and desired aggregation scheme. Figure 1 further illustrates this process further. When aggregating by mean, as is necessary for attributes with a non-areally dependent value (e.g., concentrations of chemical species in water, depth of the water table, etc.), attribute values from all overlapping polygons (A, B, C, and D in Figure 1) are weighted by the fraction of the target polygon (E) they occupy. When aggregating by sum, as is necessary for attributes with an areally-dependent value (e.g., population, available volume of water, etc.), attribute values from all overlapping polygons (A, B, C, D) are weighted by the fraction of their area occupied by the target polygon (E).

<p align="center">
<img width=600 src="/images/geo_conversion_fig.png">
</p>
<p align="center">
Fig. 1 Diagram illustrating areally weighted geospatial conversion process. 
</p>

These calculations require knowledge of the fraction of overlap between all units in one resolution with all units in the other. We have provided overlap matrices with this information for key resolution pairs in the [`dataset_builder/overlap_matrices`](/dataset_builder/overlap_matrices/) folder, and the code to generate new overlap matrices can be found in the [`transformation`](/dataset_builder/transformation.py) module of the [`dataset_builder`](/dataset_builder/) package.

## Performing Geospatial Conversions
To actually perform geospatial conversions, we use the `geo_convert()` function in [`transformation.py`](/dataset_builder/transformation.py). This function loads or generates the appropriate geospatial conversion matrix, modifies its values to represent areal fractions instead of total areas (see Figure 1), and then multiplies it by the original data to obtain values for units in the target resolution. Note that we are unable to disaggregate data from coarser to finer resolutions, and any attempts to do so will result in error.