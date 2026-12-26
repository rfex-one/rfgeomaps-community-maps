# RFGeoMaps Open Community Geodata (`rfgeomaps-community-maps`)

Open-license (`CC BY 4.0` data & schemas / `Apache-2.0` validation scripts) companion repository for **RFeX GIS Community Edition (`rfex-gis-ce`)** and open geospatial RF workflows.

## What Is Included

| Folder / File | Contents | License |
| --- | --- | --- |
| `LINEAGE_AND_LICENSE_MANIFEST.json` | Machine-readable open-data provenance, upstream attribution, SHA-256 release asset manifest, and **EQ2025 Sagaing Fault quarantine notice** | CC BY 4.0 |
| `community_clutter_20m/` | Authoritative 14-class Open Community LULC schema (`CLASS_DEFINITIONS.csv`), **15-Unit State/Region rollout manifest** (`state_region_manifest_15.json` — 14 States & Regions + Nay Pyi Taw), QGIS symbology (`RFGeoMaps_LULC_2026.qml`), `SHA256SUMS.txt`, and lineage notes | CC BY 4.0 |
| `schemas/` | Machine-readable JSON Schema (`community_14class_schema.json`) for 2026 `20 m` and 2027 `15 m` GEM-15 community packs | CC BY 4.0 |
| `open_5city_showcase/` | Public open-data catalog & attribution manifests for 5 open-government 3D cities (`Zurich 0.5m`, `Amsterdam 0.5m`, `Auckland 1m`, `Tokyo 1m`, `NYC 1m`) | CC BY 4.0 / Upstream Open |
| `roadmap_2027_15m_gem15.md` | Public roadmap detailing the **2026 `20 m` -> 2027 `15 m` (GEM-15 aligned)** Community Clutter & Open DTM upgrade | CC BY 4.0 |
| `v1.0.0-vectors-2026` *(Release)* | **Nationwide + 15 separate State/Region Bilingual Myanmar Unicode (`မြန်မာဘာသာ`) + English (`EN`) 2026 Vector Packs** (`.gpkg` + `.qgz` Map Themes) + 5 non-building **Overture 2026** GeoParquet layers — **zero building footprints** | CC BY 4.0 / ODbL-1.0 / CDLA-Permissive-2.0 / MIMU |
| `scripts/` | Deterministic provenance & schema validator (`validate_open_geodata.py`) | Apache-2.0 |

## EQ2025 Sagaing Fault Quarantine Notice

> **Important Seismic Baseline Notice (28 March 2025 M7.7 Sagaing Fault Earthquake):**
> Pre-EQ2025 elevation baselines (Copernicus GLO-30 DEM and pre-March-2025 optical/DSM sources) covering the **Sagaing Fault rupture corridor** (Sagaing, Mandalay, Nay Pyi Taw, Kyaukse, Meiktila, and Bago) are **quarantined from post-earthquake vertical displacement, subsidence, or structural clearance claims** and are explicitly tagged as pre-EQ2025 reference elevation data until verified post-earthquake elevation baselines are published.

## Open Community vs. Commercial Enterprise Scope

- **Open Community (Free, `CC BY 4.0`):** Paired **`20 m` 14-Class Open LULC** (single merged Class 13 `Built-Up & Settlements`) + **`20 m` Bare-Earth DTM** (grid-aligned together for GIS, NGO mapping, and Microwave / xHaul Fresnel $F_1$ & LOS studies) packaged by **15 States & Regions (`14` States/Regions + `Nay Pyi Taw Union Territory`)** + 5 open-government 3D city benchmark manifests. For users who also want upstream **`15 m` bare-earth elevation**, we provide a clean direct reference to **Google GEM-15** (*"This dataset is produced by Google"*, `CC BY 4.0`, pre-EQ2025 baseline) rather than duplicating Google's upstream files.
- **Non-Commercial Humanitarian & Post-EQ2025 Reference (`CC BY-NC 4.0`, Segregated Repo):** Population Census Atlas and `CC BY-NC 4.0` Maxar Open Data (`opengeos/maxar-open-data` *Earthquake-Myanmar-March-2025*) STAC catalog pointers live strictly in the separate non-commercial repository [`myanmar-dop-2024-population-atlas`](https://github.com/rfex-one/myanmar-dop-2024-population-atlas) — never mixed into this `CC BY 4.0` repository.
- **Commercial Enterprise (`rfgeomaps.com`):** Higher-resolution (`10 m / 5 m / 2 m / 1 m / 0.5 m LoD2`) urban and regional RF clutter, calibrated building/vegetation AGL height rasters, post-EQ2025 commercial updates, and enterprise population grids delivered under a signed Commercial Data License Agreement with full QA validation reports.

## Upstream Open Sources & Attribution

- **MIMU (Myanmar Information Management Unit):** Official Myanmar administrative boundaries (`ADM0`–`ADM5`), towns, villages, and bilingual Myanmar/English P-Code reference — https://themimu.info/
- **Overture Maps Foundation (2026):** Open transportation, water, land-use, infrastructure, and places GeoParquet datasets (`CDLA-Permissive-2.0` / `ODbL-1.0`) — https://overturemaps.org/ *(Building footprints are intentionally excluded from this free community release.)*
- **OpenStreetMap Contributors (2026):** Roads, railways, waterways, and bilingual `name:my` / `name:en` POIs (`ODbL-1.0`) — https://www.openstreetmap.org/copyright
- **Google GEM-15 (Optional External Upstream Reference):** 15 m bare-earth elevation (*"This dataset is produced by Google"*, `CC BY 4.0`) — linked directly as an external upstream resource rather than re-hosted.

## Release Assets (`<2 GB` COG & Vector Packs + SHA-256 Verification)

Large Cloud-Optimized GeoTIFF (`.tif`) and Vector (`.gpkg` / `.parquet`) assets are distributed via **GitHub Releases** (never committed to Git history) so clones stay lightweight:

- **[`v1.0.0`](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0):** All **15 States & Regions** paired `20 m` 14-Class Open LULC `COG.tif` + `20 m` Bare-Earth DTM `COG.tif` + Nationwide `20 m` LULC mosaic + QGIS `.qml` + `SHA256SUMS_15STATES.txt`.
- **[`v1.0.0-vectors-2026`](https://github.com/rfex-one/rfgeomaps-community-maps/releases/tag/v1.0.0-vectors-2026):** Nationwide + **15 separate State/Region** Bilingual Myanmar Unicode (`မြန်မာဘာသာ`) + English (`EN`) 2026 GeoPackages (`.gpkg`) & QGIS `.qgz` projects (MIMU + OSM 2026) + 5 non-building Overture 2026 GeoParquet layers (**zero building footprints**).

## Validation

```bash
python scripts/validate_open_geodata.py
```

Commercial datasets are delivered under a signed Commercial Data License Agreement with full QA validation reports. Community Edition schemas and open datasets are licensed under `CC BY 4.0`.
