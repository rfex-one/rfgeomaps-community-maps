# 2026 → 2027 Open Community Geodata Roadmap (20 m → 15 m GEM-15)

## 1. Current 2026 Release — 20 m Community Clutter (14-Class) & 20 m Open DTM
- **Spatial Resolution:** `20 m` (UTM / Web Mercator COG & PMTiles preview)
- **Taxonomy:** `14` general Land Use / Land Cover classes aligned with ESA WorldCover and IPCC Tier-1 categories (single generalized Class `13`: *Built-Up & Settlements*).
- **License:** `CC BY 4.0`
- **Ideal Use Cases:** Academic telecom propagation research, NGO/disaster-recovery mapping, student labs, and open-source GIS workflows in `rfex-gis-ce`.

## 2. Planned 2027 Community Upgrade — 15 m GEM-15 Aligned Clutter & 15 m Open DTM
- **Why 15 m in 2027?** With the global availability of **15 m open elevation baselines (GEM-15)** and next-generation multi-temporal Sentinel-2 / Landsat pan-sharpened composites, RFeX plans to upgrade the free Community Edition from `20 m` to **`15 m`** in **2027** under the same `CC BY 4.0` license.
- **Schema Compatibility:** The `14`-class integer encoding (`1..=14`, `0 = NoData`) remains **100% backward compatible** between `20 m (2026)` and `15 m (2027)` packs, so existing QGIS styles (`.qml`), `rfex-gis-ce` projects (`.rfexgis`), and academic scripts work without modification.
- **Commercial Separation Preserved:** Commercial telecom planning tiers retain proprietary multi-class urban density/height taxonomies, calibrated building & canopy AGL layers, and enterprise population datasets.

## 3. Target Milestones
| Milestone | Target | Deliverable |
| --- | --- | --- |
| `v1.0` | Q4 2026 | 14-class `20 m` schema + QGIS `.qml` + 5-city Open `0.5 m / 1 m` benchmark manifests |
| `v1.5` | H1 2027 | `15 m` GEM-15 open DTM pilot tiles + vertical RMSE validation notes |
| `v2.0` | H2 2027 | Full `15 m` Community Clutter (`14-Class`) + `15 m` Open DTM (`CC BY 4.0`) |
