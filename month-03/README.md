# Month 3: Geospatial Python and automation

## The question
Which AMAC settlement areas intersect a 200 m buffer around a mapped waterway?
The analysis counts exposed settlement polygons overall and by settlement type.

## What the pipeline does
The five stages load the AMAC settlement polygons and waterway lines; reproject
and repair their geometries; create and dissolve 200 m buffers, classify the
settlements, and summarize the results; validate the exposure flags; and export
the outputs. The summary includes total and within-buffer counts and percentages
overall and by settlement type.

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Ensure the two inputs listed below are present under
   `month-03/week-14/data/`.
3. From the repository root, run `uv run month-03/week-14/pipeline.py`
   ([pipeline.py](week-14/pipeline.py)).

## Inputs
| File | Source | Notes |
|---|---|---|
| [SETTLEMENTS _IN_AMAC.gpkg](week-14/data/SETTLEMENTS%20_IN_AMAC.gpkg) | GRID3 Settlement Extents, clipped to AMAC | Layer `SETTLEMENTS _IN_AMAC`; 23,086 settlement polygons. |
| [Waterway.gpkg](week-14/data/Waterway.gpkg) | QuickOSM / OpenStreetMap | Layer `Waterway`; 515 waterway lines. |

See [Data_Notes.md](../Data_Notes.md) for source details.

## Outputs
| File | What it holds |
|---|---|
| [settlement_exposure.gpkg](week-14/outputs/settlement_exposure.gpkg) | Layer `settlement_exposure`; all settlement polygons with a `within_200m` flag. |
| [settlement_exposure.csv](week-14/outputs/settlement_exposure.csv) | Non-spatial settlement attributes and exposure flags. |
| [exposure_summary.csv](week-14/outputs/exposure_summary.csv) | Overall and settlement-type counts and percentages. |
| [settlement_exposure_map.png](week-14/outputs/settlement_exposure_map.png) | Map of settlement polygons, the 200 m buffer, and waterways. |
| [pipeline.log](week-14/outputs/pipeline.log) | Pipeline log with input counts and analysis results. |

## Findings
The pipeline loaded 23,086 settlement polygons and 515 waterways. It classified
4,670 settlements (20.23%) as intersecting a 200 m waterway buffer, using the
polygon footprints rather than settlement centroids.

## Limitations
The current inputs do not include complete ward boundaries or population data,
so the pipeline cannot calculate exposure percentages by ward or estimate
residents affected. The result uses geometric intersection: any part of a
settlement polygon touching the buffer counts as within 200 m. This differs
slightly from the earlier Month 1 summary's 4,654 result, so treat the counts
as method-dependent. Proximity does not mean flooding; the analysis does not
account for water levels, terrain, drainage, or flood history. Incomplete
settlement and OpenStreetMap waterway coverage can also understate exposure.

## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline