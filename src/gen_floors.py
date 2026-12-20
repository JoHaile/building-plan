"""Generate the three realistic floor-plan SVGs."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plan_common import *

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "svg")


def sheet_head(prefix, title, subtitle, number, note, legend):
    return sheet_frame(prefix, title, subtitle, number, note, legend) + paper_overlay()


def common_columns(coords):
    return "".join(column(x, y) for x, y in coords)


def ground_floor():
    p = "gf"
    g = [f'<g id="ground-floor-plan">']
    g.append(floor(p, 0, 0, 1100, 820, "tile", 1))
    # room floors
    g.append(floor(p, 20, 20, 335, 298, "wood"))
    g.append(floor(p, 355, 20, 575, 298, "stone"))
    g.append(floor(p, 595, 20, 748, 298, "bath"))
    g.append(floor(p, 768, 20, 1080, 298, "wood"))
    g.append(floor(p, 20, 318, 1080, 438, "tile"))
    g.append(floor(p, 20, 458, 1080, 800, "tile"))
    g.append(floor(p, 872, 458, 1080, 800, "kitchen"))
    g.append(floor(p, 20, 318, 1080, 438, "tile", .35))
    # rugs
    g.append(rug(p, 55, 70, 310, 275, "rug", "#c9d6d8", 8, .8))
    g.append(rug(p, 800, 55, 1065, 275, "rug", "#cfd7c9", 8, .7))
    g.append(rug(p, 60, 555, 470, 780, "rug", "#d5c8b8", 8, .62))

    # ---- exterior walls
    g.append(hwall(0, 1100, 0, 20, gaps=[(110, 230), (650, 710)]))
    g.append(hwall(0, 1100, 800, 20, gaps=[(60, 345), (395, 700), (895, 1035)]))
    g.append(vwall(20, 800, 0, 20, gaps=[(105, 205), (335, 405), (560, 630)]))
    g.append(vwall(20, 800, 1080, 20, gaps=[(135, 255), (590, 740)]))
    # ---- interior walls
    g.append(hwall(20, 1080, 298, 18, gaps=[(265, 335), (355, 575), (600, 670), (775, 853)]))
    g.append(vwall(20, 298, 335, 20))
    g.append(vwall(20, 298, 575, 20))
    g.append(vwall(20, 318, 748, 20))
    g.append(hwall(20, 870, 438, 20, gaps=[(485, 565), (770, 855)]))
    g.append(hwall(870, 1080, 438, 20, gaps=[(870, 952)]))  # kitchen north wall (door beside divider)
    # kitchen straight half-wall / counter divider
    g.append(f'<path d="M{X(870)} {Y(458)} L{X(870)} {Y(800)}" fill="none" stroke="#2f3b48" stroke-width="11" stroke-linecap="round" filter="url(#{p}ws)"/>')
    g.append(f'<path d="M{X(870)} {Y(458)} L{X(870)} {Y(800)}" fill="none" stroke="#d9c9ae" stroke-width="4" stroke-linecap="round"/>')
    # columns
    cols = [(10, 10), (380, 10), (760, 10), (1090, 10), (10, 308), (380, 308), (760, 308), (1090, 308),
            (10, 448), (380, 448), (760, 448), (870, 448), (1090, 448), (10, 810), (380, 810), (760, 810), (1090, 810)]
    g.append(common_columns(cols))

    # ---- openings
    g.append(bay_window_left(p, 0, 105, 205, depth=26))
    g.append(win_h(p, 110, 230, 0, 20, cols=2))
    g.append(win_h(p, 650, 710, 0, 20, cols=1))
    g.append(win_h(p, 60, 345, 800, 20, cols=4))
    g.append(win_h(p, 395, 700, 800, 20, cols=5))
    g.append(win_h(p, 895, 1035, 800, 20, cols=2))
    g.append(win_v(p, 1080, 135, 255, 20, cols=2))
    g.append(win_v(p, 1080, 590, 740, 20, cols=2))
    # doors
    g.append(door(p, 335, 307, 70, 270, 180))          # ground left bedroom
    g.append(door(p, 600, 307, 70, 270, 0))            # C toilet
    g.append(door(p, 775, 307, 78, 90, 0))             # ground right bedroom
    g.append(door(p, 20, 335, 70, 0, 90))              # corridor side entrance
    g.append(door(p, 20, 560, 68, 0, 90))              # living side door
    g.append(door(p, 565, 448, 78, 90, 180))           # corridor -> living/dining
    g.append(door(p, 855, 448, 78, 90, 180))           # corridor -> living/dining
    g.append(door(p, 880, 458, 72, 90, 0))             # corridor -> kitchen
    # (no main entry in the south wall)

    # ---- stairs
    g.append(stairs_u(p, 355, 25, 220, 265))

    # ---- furniture
    g.append(f'<g class="tog-furniture">')
    g.append(add_bed(p, 180, 132, 135, 195, "N", "blue"))
    g.append(add_bed(p, 952, 160, 140, 195, "E", "sage"))
    g.append(shower(p, 600, 26, 62))
    g.append(wc(p, 720, 52, 0))
    g.append(basin(p, 710, 266, 52, 38))
    # living
    g.append(sofa(p, 70, 735, 265, 62, 180, 3, "#8191a1", "#9aaaba"))
    g.append(side_table(p, 52, 762, 36))
    g.append(side_table(p, 356, 762, 36))
    g.append(armchair(p, 82, 642, 66, 62, 270, "#8797a7", "#a3b2c0"))
    g.append(coffee_table(p, 235, 660, 112, 52, 0))
    g.append(tv_console(p, 105, 470, 320, 40))
    g.append(dining_set(p, 610, 650, 185, 96, 0))
    # kitchen
    g.append(kitchen_counter(p, 1005, 462, 1080, 800, True))
    g.append(sink_double(p, 1042, 590, 68, 44, 90))
    g.append(hob(p, 1042, 700, 56, 78, 90))
    g.append(fridge_x(p, 880, 732, 936, 792, "FF"))
    g.append('</g>')

    # ---- labels
    g.append(label(p, 180, 262, ["G. BED ROOM"], 13.5, rot=0))
    g.append(label(p, 180, 278, ["3.15 × 2.78 m"], 9.5, rot=0, weight=500, color="#5c6a77"))
    g.append(label(p, 672, 185, ["C. TOILET"], 11.5, rot=-90))
    g.append(label(p, 895, 268, ["G. BED ROOM"], 13.5, rot=0))
    g.append(label(p, 895, 283, ["3.12 × 2.78 m"], 9.5, rot=0, weight=500, color="#5c6a77"))
    g.append(label(p, 250, 370, ["CORRIDOR", "P.C.C 1:2:4"], 13, rot=0))
    g.append(label(p, 245, 615, ["LIVING & DINING ROOM"], 15.5, rot=0))
    g.append(label(p, 245, 636, ["7.70 × 3.42 m"], 10, rot=0, weight=500, color="#5c6a77"))
    g.append(label(p, 952, 620, ["KITCHEN"], 12.5, rot=-90))

    # ---- dimensions
    d = []
    d.append(dim_h(p, 50, 1100, -92, "1050", ext_from=0))
    d.append(dim_h(p, 615, 1080, -92, "465", ext_from=0))
    d.append(dim_h(p, 50, 370, -62, "300", ext_from=0))
    d.append(dim_h(p, 370, 615, -62, "245", ext_from=0))
    d.append(dim_h(p, 615, 1080, -62, "465", ext_from=0))
    d.append(dim_h(p, 0, 373, -32, "373", ext_from=0))
    d.append(dim_h(p, 373, 513, -32, "140", ext_from=0))
    d.append(dim_h(p, 513, 585, -32, "72", ext_from=0))
    d.append(dim_h(p, 585, 645, -32, "60", ext_from=0))
    d.append(dim_h(p, 645, 1080, -32, "405", ext_from=0))
    d.append(dim_v(p, 0, 820, 1148, "820", ext_from=1100))
    d.append(dim_v(p, 0, 135, 1118, "135", ext_from=1100))
    d.append(dim_v(p, 135, 255, 1118, "120", ext_from=1100))
    d.append(dim_v(p, 255, 395, 1118, "140", ext_from=1100))
    d.append(dim_v(p, 395, 680, 1118, "285", ext_from=1100))
    d.append(dim_v(p, 680, 820, 1118, "140", ext_from=1100))
    d.append(dim_h(p, 0, 1100, 862, "1100", ext_from=820))
    d.append(dim_h(p, 0, 545, 892, "545", ext_from=820))
    d.append(dim_h(p, 545, 1100, 892, "505", ext_from=820))
    d.append(dim_h(p, 370, 610, 922, "240", ext_from=820))
    d.append(dim_h(p, 615, 1080, 922, "465", ext_from=820))
    d.append(dim_h(p, 0, 50, 922, "50", ext_from=820))
    d.append(dim_v(p, 0, 70, -48, "70", ext_from=0))
    d.append(dim_v(p, 70, 355, -48, "285", ext_from=0))
    d.append(dim_v(p, 355, 465, -48, "110", ext_from=0))
    d.append(dim_v(p, 465, 820, -48, "355", ext_from=0))
    g.append(f'<g class="tog-dims">{"".join(d)}</g>')

    g.append('</g>')
    inner = sheet_head(p, "GROUND FLOOR PLAN", "G+2 RESIDENCE  ·  REALISTIC PRESENTATION DRAWING", "A-101",
                       "11.00 m × 8.20 m  ·  G.F.A. 90.2 m²  ·  ALL DIMENSIONS IN CENTIMETRES",
                       [("wood", ("BEDROOM", "Timber plank")), ("tile", ("LIVING / DINING", "Porcelain tile")),
                        ("kitchen", ("KITCHEN", "Ceramic tile")), ("bath", ("TOILET", "Ceramic tile"))])
    inner += f'<text x="62" y="88" font-family="{SERIF}" font-size="27" font-weight="700" fill="#26333f" letter-spacing="1.4">GROUND FLOOR PLAN</text>'
    inner += f'<text x="64" y="108" font-family="{FONT}" font-size="12" font-weight="600" fill="#7a8794" letter-spacing="2.4">PROPOSED THREE-STOREY RESIDENCE  ·  SCALE 1:100</text>'
    inner += "".join(g)
    return wrap_svg(p, inner)


def first_floor():
    """Rebuilt from the hand sketch: two top bedrooms, central U-stair,
    corridor, three bottom bedrooms and a corner toilet at the east end."""
    p = "ff"
    g = [f'<g id="first-floor-plan">']
    # ---- floor finishes
    g.append(floor(p, 0, 0, 1100, 820, "tile", 1))
    g.append(floor(p, 20, 20, 408, 322, "wood"))
    g.append(floor(p, 671, 20, 1080, 322, "wood"))
    g.append(floor(p, 20, 337, 1080, 466, "tile"))
    g.append(floor(p, 20, 481, 490, 800, "wood"))
    g.append(floor(p, 505, 481, 664, 800, "wood"))
    g.append(floor(p, 679, 481, 1080, 800, "wood"))
    g.append(floor(p, 883, 337, 1080, 466, "bath"))
    g.append(rug(p, 75, 55, 350, 255, "rug", "#cdd8da", 8, .72))
    g.append(rug(p, 715, 55, 1055, 250, "rug", "#d8d2c1", 8, .68))
    g.append(rug(p, 45, 520, 330, 780, "rug", "#cbd7d8", 8, .66))
    g.append(rug(p, 750, 545, 1060, 775, "rug", "#ccd7cd", 8, .66))

    # ---- exterior walls
    g.append(hwall(0, 1100, 0, 20, gaps=[(90, 260), (470, 560), (740, 1000)]))
    g.append(hwall(0, 1100, 800, 20, gaps=[(80, 290), (520, 642), (810, 1000)]))
    g.append(vwall(20, 800, 0, 20, gaps=[(32, 110), (170, 275), (588, 668)]))
    g.append(vwall(20, 800, 1080, 20, gaps=[(80, 230), (380, 440), (560, 720)]))
    # ---- interior walls
    # top-row south wall: gaps for top-left door, open stair bay, top-right door
    g.append(hwall(20, 1080, 322, 15, gaps=[(326, 408), (423, 656), (671, 742)]))
    g.append(vwall(20, 322, 408, 15))                    # top-left bedroom / stair
    g.append(vwall(20, 322, 656, 15))                    # stair / top-right bedroom
    # corridor south wall: gaps for bottom-left and bottom-right doors
    g.append(hwall(20, 1080, 466, 15, gaps=[(418, 497), (672, 753)]))
    g.append(vwall(481, 800, 490, 15, gaps=[(548, 628)]))  # bottom-left / bottom-centre
    g.append(vwall(481, 800, 664, 15))                     # bottom-centre / bottom-right
    g.append(vwall(337, 466, 868, 15, gaps=[(350, 414)]))  # toilet west wall
    # columns
    cols = [(10, 10), (415, 10), (663, 10), (1090, 10),
            (10, 329), (415, 329), (663, 329), (1090, 329),
            (10, 473), (498, 473), (672, 473), (875, 473), (1090, 473),
            (10, 810), (498, 810), (672, 810), (1090, 810)]
    g.append(common_columns(cols))

    # ---- openings
    g.append(win_h(p, 90, 260, 0, 20, cols=3))
    g.append(win_h(p, 470, 560, 0, 20, cols=2))
    g.append(win_h(p, 740, 1000, 0, 20, cols=4))
    g.append(win_h(p, 80, 290, 800, 20, cols=3))
    g.append(win_h(p, 520, 642, 800, 20, cols=2))
    g.append(win_h(p, 810, 1000, 800, 20, cols=3))
    g.append(win_v(p, 0, 170, 275, 20, cols=2))
    g.append(win_v(p, 1080, 80, 230, 20, cols=3))
    g.append(win_v(p, 1080, 380, 440, 20, cols=1))
    g.append(win_v(p, 1080, 560, 720, 20, cols=3))
    # doors
    g.append(door(p, 20, 34, 76, 0, 90))          # top-left bedroom side door
    g.append(door(p, 20, 590, 76, 0, 90))         # bottom-left bedroom side door
    g.append(door(p, 328, 323, 80, 270, 0))       # top-left bedroom from corridor
    g.append(door(p, 742, 323, 68, 270, 180))     # top-right bedroom from corridor
    g.append(door(p, 494, 480, 74, 90, 180))      # bottom-left bedroom from corridor
    g.append(door(p, 753, 480, 72, 90, 180))      # bottom-right bedroom from corridor
    g.append(door(p, 498, 548, 76, 180, 90))      # bottom-left / bottom-centre
    g.append(door(p, 876, 350, 64, 0, 90))        # toilet from corridor
    # stairs
    g.append(stairs_u(p, 424, 25, 232, 290))

    # ---- furniture
    g.append('<g class="tog-furniture">')
    g.append(add_bed(p, 215, 122, 130, 185, "N", "grey"))
    g.append(add_bed(p, 955, 155, 140, 190, "E", "clay"))
    g.append(add_bed(p, 225, 690, 135, 190, "S", "blue"))
    g.append(add_bed(p, 584, 600, 120, 185, "N", "sage", lamps=False))
    g.append(add_bed(p, 955, 665, 140, 190, "E", "teal"))
    g.append(shower(p, 1002, 342, 72))
    g.append(wc(p, 1025, 438, 0))
    g.append(basin(p, 932, 438, 46, 28))
    g.append('</g>')

    # ---- labels
    g.append(label(p, 215, 288, ["BED ROOM"], 13))
    g.append(label(p, 835, 288, ["BED ROOM"], 13))
    g.append(label(p, 225, 404, ["CORRIDOR"], 12.5))
    g.append(label(p, 980, 390, ["C. TOILET"], 9.5, rot=-90))
    g.append(label(p, 190, 520, ["BED ROOM"], 13))
    g.append(label(p, 584, 745, ["BED ROOM"], 11.5))
    g.append(label(p, 845, 522, ["BED ROOM"], 13))

    # ---- dimensions
    d = []
    d.append(dim_h(p, 50, 1100, -92, "1050", ext_from=0))
    d.append(dim_h(p, 50, 415, -62, "365", ext_from=0))
    d.append(dim_h(p, 415, 662, -62, "247", ext_from=0))
    d.append(dim_h(p, 662, 1100, -62, "438", ext_from=0))
    d.append(dim_h(p, 0, 326, -32, "326", ext_from=0))
    d.append(dim_h(p, 326, 416, -32, "90", ext_from=0))
    d.append(dim_h(p, 416, 873, -32, "457", ext_from=0))
    d.append(dim_h(p, 873, 1080, -32, "207", ext_from=0))
    d.append(dim_v(p, 0, 820, 1148, "820", ext_from=1100))
    for y1, y2, t in [(0, 135, "135"), (135, 257, "122"), (257, 337, "80"), (337, 466, "129"),
                      (466, 590, "124"), (590, 690, "100"), (690, 820, "130")]:
        d.append(dim_v(p, y1, y2, 1118, t, ext_from=1100))
    d.append(dim_h(p, 0, 1100, 862, "1100", ext_from=820))
    d.append(dim_h(p, 0, 498, 892, "498", ext_from=820))
    d.append(dim_h(p, 498, 672, 892, "174", ext_from=820))
    d.append(dim_h(p, 672, 1100, 892, "428", ext_from=820))
    d.append(dim_h(p, 50, 418, 922, "368", ext_from=820))
    d.append(dim_h(p, 418, 498, 922, "80", ext_from=820))
    d.append(dim_h(p, 498, 672, 922, "174", ext_from=820))
    d.append(dim_h(p, 672, 753, 922, "81", ext_from=820))
    d.append(dim_h(p, 753, 1100, 922, "347", ext_from=820))
    d.append(dim_h(p, 0, 50, 922, "50", ext_from=820))
    d.append(dim_v(p, 0, 70, -48, "70", ext_from=0))
    d.append(dim_v(p, 70, 466, -48, "396", ext_from=0))
    d.append(dim_v(p, 466, 590, -48, "124", ext_from=0))
    d.append(dim_v(p, 590, 820, -48, "230", ext_from=0))
    g.append(f'<g class="tog-dims">{"".join(d)}</g>')
    g.append('</g>')
    inner = sheet_head(p, "FIRST FLOOR PLAN", "G+2 RESIDENCE  ·  REALISTIC PRESENTATION DRAWING", "A-102",
                       "11.00 m × 8.20 m  ·  G.F.A. 90.2 m²  ·  ALL DIMENSIONS IN CENTIMETRES",
                       [("wood", ("BEDROOM", "Timber plank")), ("tile", ("CORRIDOR", "Porcelain tile")),
                        ("bath", ("TOILET", "Ceramic tile")), ("stone", ("STAIR", "Terrazzo / stone"))])
    inner += f'<text x="62" y="88" font-family="{SERIF}" font-size="27" font-weight="700" fill="#26333f" letter-spacing="1.4">FIRST FLOOR PLAN</text>'
    inner += f'<text x="64" y="108" font-family="{FONT}" font-size="12" font-weight="600" fill="#7a8794" letter-spacing="2.4">FIVE BEDROOMS  ·  SHARED TOILET  ·  SCALE 1:100</text>'
    inner += "".join(g)
    return wrap_svg(p, inner)


def second_floor():
    """Re-uses the approved five-bedroom layout (previous first-floor plan)."""
    p = "sf"
    g = [f'<g id="second-floor-plan">']
    g.append(floor(p, 0, 0, 1100, 820, "tile", 1))
    g.append(floor(p, 20, 20, 320, 260, "wood"))
    g.append(floor(p, 340, 20, 580, 260, "stone"))
    g.append(floor(p, 600, 20, 1080, 260, "wood"))
    g.append(floor(p, 20, 278, 865, 385, "tile"))
    g.append(floor(p, 733, 385, 865, 445, "tile"))
    g.append(floor(p, 20, 400, 345, 800, "wood"))
    g.append(floor(p, 360, 400, 718, 800, "wood"))
    g.append(floor(p, 733, 460, 1080, 800, "wood"))
    g.append(floor(p, 880, 278, 1080, 435, "bath"))
    g.append(rug(p, 55, 60, 295, 235, "rug", "#cdd8da", 8, .72))
    g.append(rug(p, 640, 55, 1055, 235, "rug", "#d8d2c1", 8, .68))
    g.append(rug(p, 45, 520, 325, 770, "rug", "#cbd7d8", 8, .66))
    g.append(rug(p, 380, 520, 695, 770, "rug", "#d8cfc1", 8, .66))
    g.append(rug(p, 750, 550, 1060, 770, "rug", "#ccd7cd", 8, .66))

    # exterior walls
    g.append(hwall(0, 1100, 0, 20, gaps=[(85, 215), (440, 530), (760, 980)]))
    g.append(hwall(0, 1100, 800, 20, gaps=[(95, 270), (430, 560), (820, 980)]))
    g.append(vwall(20, 800, 0, 20, gaps=[(55, 205), (500, 570)]))
    g.append(vwall(20, 800, 1080, 20, gaps=[(135, 255), (345, 400), (540, 690)]))
    # interior
    g.append(hwall(20, 1080, 260, 18, gaps=[(255, 320), (340, 585), (600, 680)]))
    g.append(vwall(20, 260, 320, 20))
    g.append(vwall(20, 260, 580, 20))
    g.append(hwall(20, 733, 385, 15, gaps=[(352, 422)]))
    g.append(vwall(385, 800, 718, 15))
    g.append(vwall(385, 800, 345, 15))
    g.append(vwall(278, 450, 865, 15, gaps=[(285, 355)]))
    g.append(hwall(865, 1080, 435, 15))
    g.append(hwall(733, 865, 445, 15, gaps=[(745, 815)]))
    # columns
    cols = [(10, 10), (330, 10), (590, 10), (1090, 10), (10, 270), (330, 270), (590, 270), (1090, 270),
            (10, 395), (350, 395), (730, 395), (865, 395), (1090, 395),
            (10, 810), (350, 810), (725, 810), (1090, 810)]
    g.append(common_columns(cols))

    # openings
    g.append(bay_window_left(p, 0, 55, 205, depth=30))
    g.append(win_h(p, 85, 215, 0, 20, cols=2))
    g.append(win_h(p, 440, 530, 0, 20, cols=1))
    g.append(win_h(p, 760, 980, 0, 20, cols=4))
    g.append(win_h(p, 95, 270, 800, 20, cols=3))
    g.append(win_h(p, 430, 560, 800, 20, cols=2))
    g.append(win_h(p, 820, 980, 800, 20, cols=3))
    g.append(win_v(p, 1080, 135, 255, 20, cols=2))
    g.append(win_v(p, 1080, 345, 400, 20, cols=1))
    g.append(win_v(p, 1080, 540, 690, 20, cols=3))
    # doors
    g.append(door(p, 320, 269, 65, 270, 180))
    g.append(door(p, 600, 269, 80, 270, 0))
    g.append(door(p, 20, 500, 70, 0, 90))
    g.append(door(p, 352, 392, 70, 90, 0))
    g.append(door(p, 745, 452, 70, 90, 0))
    g.append(door(p, 872, 285, 70, 0, 90))
    # stairs
    g.append(stairs_u(p, 340, 25, 240, 235))

    # furniture
    g.append('<g class="tog-furniture">')
    g.append(add_bed(p, 175, 120, 135, 185, "N", "grey"))
    g.append(add_bed(p, 955, 145, 140, 190, "E", "clay"))
    g.append(add_bed(p, 240, 615, 135, 190, "E", "blue"))
    g.append(add_bed(p, 612, 615, 135, 190, "E", "sage"))
    g.append(add_bed(p, 955, 650, 140, 190, "E", "teal"))
    g.append(shower(p, 985, 285, 80))
    g.append(basin(p, 925, 400, 50, 36))
    g.append(wc(p, 1020, 400, -90))
    g.append('</g>')

    # labels
    g.append(label(p, 165, 235, ["BED ROOM"], 13))
    g.append(label(p, 835, 240, ["BED ROOM"], 13))
    g.append(label(p, 255, 335, ["CORRIDOR"], 12.5))
    g.append(label(p, 950, 360, ["C. TOILET"], 10.5, rot=-90))
    g.append(label(p, 175, 458, ["BED ROOM"], 13))
    g.append(label(p, 535, 458, ["BED ROOM"], 13))
    g.append(label(p, 865, 520, ["BED ROOM"], 13))

    # dims
    d = []
    d.append(dim_h(p, 50, 1100, -92, "1050", ext_from=0))
    d.append(dim_h(p, 50, 370, -62, "320", ext_from=0))
    d.append(dim_h(p, 370, 615, -62, "245", ext_from=0))
    d.append(dim_h(p, 615, 1080, -62, "485", ext_from=0))
    d.append(dim_h(p, 0, 373, -32, "373", ext_from=0))
    d.append(dim_h(p, 373, 513, -32, "140", ext_from=0))
    d.append(dim_h(p, 513, 1080, -32, "537", ext_from=0))
    d.append(dim_v(p, 0, 820, 1148, "820", ext_from=1100))
    for y1, y2, t in [(0, 135, "135"), (135, 255, "120"), (255, 335, "80"), (335, 395, "60"),
                      (395, 540, "145"), (540, 690, "150"), (690, 820, "130")]:
        d.append(dim_v(p, y1, y2, 1118, t, ext_from=1100))
    d.append(dim_h(p, 0, 1100, 862, "1100", ext_from=820))
    d.append(dim_h(p, 0, 545, 892, "545", ext_from=820))
    d.append(dim_h(p, 545, 1100, 892, "465", ext_from=820))
    d.append(dim_h(p, 50, 445, 922, "395", ext_from=820))
    d.append(dim_h(p, 445, 595, 922, "150", ext_from=820))
    d.append(dim_h(p, 595, 1100, 922, "505", ext_from=820))
    d.append(dim_h(p, 0, 50, 922, "50", ext_from=820))
    d.append(dim_v(p, 0, 70, -48, "70", ext_from=0))
    d.append(dim_v(p, 70, 465, -48, "395", ext_from=0))
    d.append(dim_v(p, 465, 575, -48, "110", ext_from=0))
    d.append(dim_v(p, 575, 820, -48, "245", ext_from=0))
    g.append(f'<g class="tog-dims">{"".join(d)}</g>')
    g.append('</g>')
    inner = sheet_head(p, "SECOND FLOOR PLAN", "G+2 RESIDENCE  ·  REALISTIC PRESENTATION DRAWING", "A-103",
                       "11.00 m × 8.20 m  ·  G.F.A. 90.2 m²  ·  ALL DIMENSIONS IN CENTIMETRES",
                       [("wood", ("BEDROOM", "Timber plank")), ("tile", ("CORRIDOR", "Porcelain tile")),
                        ("bath", ("TOILET", "Ceramic tile")), ("stone", ("STAIR", "Terrazzo / stone"))])
    inner += f'<text x="62" y="88" font-family="{SERIF}" font-size="27" font-weight="700" fill="#26333f" letter-spacing="1.4">SECOND FLOOR PLAN</text>'
    inner += f'<text x="64" y="108" font-family="{FONT}" font-size="12" font-weight="600" fill="#7a8794" letter-spacing="2.4">FIVE BEDROOMS  ·  SHARED TOILET  ·  SCALE 1:100</text>'
    inner += "".join(g)
    return wrap_svg(p, inner)


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        "ground-floor.svg": ground_floor(),
        "first-floor.svg": first_floor(),
        "second-floor.svg": second_floor(),
    }
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(content)
        print("wrote", name, len(content))


if __name__ == "__main__":
    main()
