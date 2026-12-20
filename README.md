# Building plan — realistic presentation set

Reconstructed, redrawn presentation drawings of the photographed G+2 house plan:
three floor plans and the front elevation, as scalable SVG plus a self-contained
HTML viewer.

## Open it

Double-click `index.html`. It works straight from disk (no server, no internet):
every drawing is inlined, and the **Download SVG** button saves the active sheet.

## Contents

| File | Drawing |
| --- | --- |
| `svg/ground-floor.svg` | A-101 Ground floor — 2 bedrooms, C. toilet, U-stair, corridor, living & dining, kitchen |
| `svg/first-floor.svg` | A-102 First floor — 5 bedrooms, shared toilet, corridor, U-stair |
| `svg/second-floor.svg` | A-103 Second floor — 5 bedrooms, shared toilet, stair landing |
| `svg/front-elevation.svg` | A-104 Front elevation — gable + two hip roofs, stone piers, balconies, water tank |
| `reference/` | Rectified copies of the original scans, for side-by-side checking (kept locally, not published) |
| `src/` | Python generators (see below) |

Each SVG is a single standalone file with its own `<defs>`, so it opens in any
browser, Illustrator, Inkscape or Figma.

## Drawings

### A-101 · Ground floor
<img src="svg/ground-floor.svg" alt="Ground floor plan — A-101" width="820">

### A-102 · First floor
<img src="svg/first-floor.svg" alt="First floor plan — A-102" width="820">

### A-103 · Second floor
<img src="svg/second-floor.svg" alt="Second floor plan — A-103" width="820">

### A-104 · Front elevation
<img src="svg/front-elevation.svg" alt="Front elevation — A-104" width="820">

## Viewer

- **Tabs** switch sheets; **Download SVG** exports the one you are looking at.
- **Zoom**: wheel, `+` / `-`, double-click. **Pan**: drag. `0` fits to screen.
- **Layers**: Dimensions / Furniture / Labels toggle independently, so you can
  read the plan as a clean layout or a furnished one.
- Each sheet carries a title block, north arrow (plans), level markers
  (elevation), dimension chains, grid columns and a finish legend.

## Regenerating

```
python src/gen_floors.py     # ground / first / second
python src/gen_elev.py       # front elevation
python src/build_site.py     # rebuilds index.html from the SVGs
```

`src/plan_common.py` holds the shared drawing kit: floor finishes (timber,
porcelain, ceramic, terrazzo), walls with poche and drop shadow, doors with
swing arcs, windows with glazing and reflections, beds, sofas, dining sets,
kitchen and sanitary fittings, stairs, dimension chains, sheet frame.

## Drawing conventions

- Model space is in **centimetres**: the house is 1100 × 820 cm, outer walls
  20 cm, drawn at 1.25 px/cm and labelled 1:100.
- Levels on the elevation are taken from the original: ±0.00, +1.00, +3.00,
  +4.00, +6.00, +7.00, +9.00 eaves, +9.70 pier head / tank base, +10.35 side
  hips, +12.00 main ridge.
- Roof: G-32 C.I.S. sheeting, 5 × 7.5 cm purlins, Ø10 cm eucalyptus rafters;
  walls quartz-painted H.C.B; piers random rubble stone.

## Caveat

The source is a photograph of a hand-drafted set, so a few dimension chains in
the original are internally inconsistent. Rooms follow the drawn proportions and
the legible dimensions; where the two disagreed the drawn geometry won, so this
reads correctly but is **not a construction document** — have the architect's
original checked before building.
