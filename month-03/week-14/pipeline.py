"""Month 1 waterway-proximity analysis pipeline.

Run from the root of your repository:
    uv run month-03/week-14/pipeline.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

import ward_tools as wt

# ---------- settings: the only part you edit for your own project ----------
DATA_DIR = (
    Path(__file__).resolve().parents[1]
    / "week-10"
    / "My_month1_Data"
    / "processed"
)
SETTLEMENTS = DATA_DIR / "SETTLEMENTS _IN_AMAC.gpkg"
SETTLEMENTS_LAYER = "SETTLEMENTS _IN_AMAC"
WATERWAYS = DATA_DIR / "Waterway.gpkg"
WATERWAYS_LAYER = "Waterway"
WORKING_CRS = "EPSG:32632"
BUFFER_M = 200
OUT_DIR = Path(__file__).resolve().parent / "outputs" / "month1"
# ---------------------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "month1_pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")


def load():
    """Read the AMAC settlement polygons and waterway lines."""
    settlements = wt.load_layer(SETTLEMENTS, SETTLEMENTS_LAYER)
    waterways = wt.load_layer(WATERWAYS, WATERWAYS_LAYER)
    log.info("Loaded %d settlements and %d waterways",
             len(settlements), len(waterways))
    return settlements, waterways


def prepare(settlements, waterways):
    """Reproject both layers and repair invalid geometries."""
    settlements = wt.prepare(settlements, WORKING_CRS)
    waterways = wt.prepare(waterways, WORKING_CRS)
    log.info("Prepared both layers in %s", WORKING_CRS)
    return settlements, waterways


def analyse(settlements, waterways):
    """Flag settlement polygons that intersect the dissolved 200 m buffer."""
    settlements, service_area = wt.classify_within_buffer(
        settlements, waterways, BUFFER_M, "within_200m"
    )

    by_type = (
        settlements.groupby("extent_type", dropna=False)["within_200m"]
        .agg(total_settlements="size", within_200m="sum")
        .reset_index()
    )
    by_type["outside_200m"] = (
        by_type["total_settlements"] - by_type["within_200m"]
    )
    by_type["pct_within_200m"] = (
        by_type["within_200m"] / by_type["total_settlements"] * 100
    ).round(2)

    total = len(settlements)
    within = int(settlements["within_200m"].sum())
    overall = pd.DataFrame(
        [{
            "extent_type": "ALL",
            "total_settlements": total,
            "within_200m": within,
            "outside_200m": total - within,
            "pct_within_200m": round(within / total * 100, 2),
        }]
    )
    summary = pd.concat([overall, by_type], ignore_index=True)
    log.info(
        "%d of %d settlements (%.2f%%) intersect the 200 m waterway buffer",
        within, total, within / total * 100,
    )
    return settlements, service_area, summary


def check(settlements):
    """Validate the exposure flags and note the missing ward-level inputs."""
    if not settlements["within_200m"].isin([True, False]).all():
        raise ValueError("Every settlement must have a within_200m classification")
    log.warning(
        "No ward-boundary layer is available for all settlements; "
        "ward-level exposure percentages are not calculated"
    )


def export(settlements, waterways, service_area, summary):
    """Write classified features, summary tables, and an exposure map."""
    settlements.to_file(
        OUT_DIR / "settlement_exposure.gpkg",
        layer="settlement_exposure",
        driver="GPKG",
    )
    settlements.drop(columns="geometry").to_csv(
        OUT_DIR / "settlement_exposure.csv", index=False
    )
    summary.to_csv(OUT_DIR / "exposure_summary.csv", index=False)

    fig, ax = plt.subplots(figsize=(9, 8))
    gpd.GeoDataFrame(
        geometry=[service_area], crs=settlements.crs
    ).plot(ax=ax, color="#74add1", alpha=0.3, edgecolor="none")
    settlements.loc[~settlements["within_200m"]].plot(
        ax=ax, color="#d9d9d9", linewidth=0
    )
    settlements.loc[settlements["within_200m"]].plot(
        ax=ax, color="#d73027", linewidth=0
    )
    waterways.plot(ax=ax, color="#2166ac", linewidth=0.35)
    ax.legend(
        handles=[
            Patch(facecolor="#d73027", label="Settlement intersects buffer"),
            Patch(facecolor="#d9d9d9", label="Settlement outside buffer"),
            Patch(facecolor="#74add1", alpha=0.3, label="200 m buffer"),
            Patch(color="#2166ac", label="Waterway"),
        ],
        loc="lower left",
    )
    ax.set_title("AMAC settlements within 200 m of waterways")
    ax.set_axis_off()
    fig.savefig(
        OUT_DIR / "settlement_exposure_map.png",
        dpi=150,
        bbox_inches="tight",
    )
    plt.close(fig)
    log.info("Wrote Month 1 outputs to %s", OUT_DIR)


def main():
    """Run the five pipeline stages: load, prepare, analyse, check, export."""
    start = time.perf_counter()
    settlements, waterways = load()
    settlements, waterways = prepare(settlements, waterways)
    settlements, service_area, summary = analyse(settlements, waterways)
    check(settlements)
    export(settlements, waterways, service_area, summary)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)


if __name__ == "__main__":
    main()
