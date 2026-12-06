# Month 3: Geospatial Python and automation

## The question
Which wards in Ibadan North are farthest from a health facility, and how many
people live in those wards? The analysis also shows how much of each ward lies
outside a 2 km radius of the mapped facilities.

## What the pipeline does
The five stages load the ward, facility, population, and raster data; reproject
and repair the vector geometries; calculate ward indicators; check facility
counts and buffer percentages; and export the results. Indicators include ward
area, facilities within each ward, distance from each ward centroid to the
nearest facility, the share of ward area beyond 2 km of all facilities, mean
elevation, mean NDVI, and 2024 population.

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Ensure the five inputs listed below are present under `month-03/week-10/data/`.
3. From the repository root: `uv run month-03/week-14/pipeline.py`

## Inputs
| File | Source | Notes |
|---|---|---|
| [wards.gpkg](week-10/data/processed/wards.gpkg) | In-repository Week 10 data | GeoPackage layer `wards`; 12 ward polygons. |
| [health_facilities.csv](week-10/data/raw/health_facilities.csv) | In-repository Week 10 data | 41 facility records with names, types, latitude, and longitude. |
| [ward_population.csv](week-10/data/raw/ward_population.csv) | In-repository Week 10 data | 2024 population values keyed by ward name; all 12 names matched in this run. |
| [dem.tif](week-10/data/raw/dem.tif) | In-repository Week 10 data | Elevation raster used to calculate mean elevation per ward. |
| [ndvi.tif](week-10/data/processed/ndvi.tif) | Derived Week 10 project data | NDVI raster used to calculate mean NDVI per ward. |

The repository does not record the upstream sources for the facility and
population tables or the raster products.

## Outputs
| File | What it holds |
|---|---|
| [ward_indicators.gpkg](week-14/outputs/ward_indicators.gpkg) | Spatial output, layer `ward_indicators`, with ward geometries and all indicators. |
| [ward_indicators.csv](week-14/outputs/ward_indicators.csv) | Non-spatial table of ward attributes and indicators. |
| [facility_reach_map.png](week-14/outputs/facility_reach_map.png) | Choropleth of the ward area beyond 2 km of facilities, with facility locations. |
| [pipeline.log](week-14/outputs/pipeline.log) | Run log with stage counts, checks, and output location. |

## Findings
The run covered 12 wards and counted all 41 facility points; all 12 population
records matched, totaling 385,800 people. Five wards had no facility point
within their boundaries. Agbowo and Samonda had the greatest centroid-to-facility
distances, 3.87 km and 3.53 km, and both had 100% of their area outside the
2 km facility buffers; their recorded populations are 52,300 and 41,200.

## Limitations
Distances are straight-line measurements from ward centroids, and the 2 km
coverage uses circular buffers; neither represents travel time, road access,
facility capacity, or service quality. A facility count within a ward does not
measure access for every resident, and ward-level raster means hide variation
within each ward. The input source files do not document upstream provenance.
Each input ward polygon measures 4.88 km², so verify the boundaries before
relying on area comparisons.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline