# Week 14: Month 1 settlement exposure pipeline

Run from the repository root:

```powershell
uv run month-03/week-14/pipeline.py
```

The pipeline reads `data/SETTLEMENTS _IN_AMAC.gpkg` (layer
`SETTLEMENTS _IN_AMAC`) and `data/Waterway.gpkg` (layer `Waterway`), reprojects
them to EPSG:32632, buffers waterways by 200 m, and flags settlement polygons
that intersect the dissolved buffer.

Inputs:
- [SETTLEMENTS _IN_AMAC.gpkg](data/SETTLEMENTS%20_IN_AMAC.gpkg)
- [Waterway.gpkg](data/Waterway.gpkg)

It writes the following files to `outputs/`:
- [settlement_exposure.gpkg](outputs/settlement_exposure.gpkg)
- [settlement_exposure.csv](outputs/settlement_exposure.csv)
- [exposure_summary.csv](outputs/exposure_summary.csv)
- [settlement_exposure_map.png](outputs/settlement_exposure_map.png)
- [pipeline.log](outputs/pipeline.log)

The summary gives overall and settlement-type counts and percentages. See
[Month 3 README](../README.md) and [Data Notes](../../Data_Notes.md).

No AMAC ward-boundary layer is currently included. The map therefore has no
ward outlines, and the summary does not report ward-level percentages. Do not
use the Ibadan wards layer in `week-10/data` for the AMAC study area.
