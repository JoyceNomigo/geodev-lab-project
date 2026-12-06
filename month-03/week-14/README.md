# Week 14: Month 1 settlement exposure pipeline

Run from the repository root:

```powershell
uv run month-03/week-14/pipeline.py
```

The pipeline reads `data/SETTLEMENTS _IN_AMAC.gpkg` (layer
`SETTLEMENTS _IN_AMAC`) and `data/Waterway.gpkg` (layer `Waterway`), reprojects
them to EPSG:32632, buffers waterways by 200 m, and flags settlement polygons
that intersect the dissolved buffer.

It writes the classified GeoPackage, settlement CSV, exposure summary, map,
and `pipeline.log` to `outputs/`. The summary gives overall and settlement-type
counts and percentages.

No AMAC ward-boundary layer is currently included. The map therefore has no
ward outlines, and the summary does not report ward-level percentages. Do not
use the Ibadan wards layer in `week-10/data` for the AMAC study area.
