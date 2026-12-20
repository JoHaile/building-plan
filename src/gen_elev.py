"""Front elevation SVG (realistic presentation drawing)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from plan_common import FONT, SERIF, f, esc, W, H, paper_overlay, wrap_svg

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "svg")

SE = 0.90          # px per cm
EOX, EYB = 340, 1200

# ---- levels (cm)
Z_GF, Z_1F, Z_2F = 0, 300, 600
Z_EAVE, Z_PIER, Z_HIP, Z_RIDGE = 900, 970, 1040, 1200


def EX(x):
    return EOX + x * SE


def EY(z):
    return EYB - z * SE


def R(x1, z1, x2, z2, fill, extra=""):
    return (f'<rect x="{f(EX(x1))}" y="{f(EY(z2))}" width="{f((x2-x1)*SE)}" '
            f'height="{f((z2-z1)*SE)}" fill="{fill}" {extra}/>')


def poly(pts, fill, extra=""):
    s = " ".join(f"{f(EX(a))},{f(EY(b))}" for a, b in pts)
    return f'<polygon points="{s}" fill="{fill}" {extra}/>'


def pline(pts, stroke, w=1.5, extra=""):
    s = " ".join(f"{f(EX(a))},{f(EY(b))}" for a, b in pts)
    return f'<polyline points="{s}" fill="none" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def line(x1, z1, x2, z2, stroke, w=1.2, extra=""):
    return (f'<line x1="{f(EX(x1))}" y1="{f(EY(z1))}" x2="{f(EX(x2))}" y2="{f(EY(z2))}" '
            f'stroke="{stroke}" stroke-width="{w}" {extra}/>')


# ---------------------------------------------------------------- defs
def elev_defs(p):
    return f'''
  <linearGradient id="{p}glass" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#dcedf6"/><stop offset=".38" stop-color="#a9cddd"/>
    <stop offset=".72" stop-color="#74a5bf"/><stop offset="1" stop-color="#4f7f99"/>
  </linearGradient>
  <linearGradient id="{p}glassDark" x1="0" y1="0" x2=".6" y2="1">
    <stop offset="0" stop-color="#cfe6f1"/><stop offset=".5" stop-color="#8fb7cc"/><stop offset="1" stop-color="#456b82"/>
  </linearGradient>
  <linearGradient id="{p}wall" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#f6f0e4"/><stop offset=".55" stop-color="#efe7d8"/><stop offset="1" stop-color="#e2d8c6"/>
  </linearGradient>
  <linearGradient id="{p}wallSide" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e7ddcb"/><stop offset="1" stop-color="#f7f2e7"/>
  </linearGradient>
  <linearGradient id="{p}roofShade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".30"/>
    <stop offset=".45" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="1" stop-color="#2a1408" stop-opacity=".30"/>
  </linearGradient>
  <linearGradient id="{p}stoneShade" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#3d362c" stop-opacity=".30"/>
    <stop offset=".25" stop-color="#3d362c" stop-opacity="0"/>
    <stop offset=".8" stop-color="#3d362c" stop-opacity="0"/>
    <stop offset="1" stop-color="#3d362c" stop-opacity=".26"/>
  </linearGradient>
  <pattern id="{p}tiles" width="34" height="20" patternUnits="userSpaceOnUse" patternTransform="scale(.58)">
    <rect width="34" height="20" fill="#793c1b"/>
    <path d="M1,20 L1,4 Q17,-1 33,4 L33,20 Z" fill="#c0703a" stroke="#87471f" stroke-width="1.2"/>
    <path d="M1,20 L1,15.4 Q17,11 33,15.4 L33,20 Z" fill="#a45726" opacity=".55"/>
    <path d="M4,5 Q17,1.2 30,5" fill="none" stroke="#e2a26c" stroke-width="1" opacity=".55"/>
  </pattern>
  <pattern id="{p}stones" width="96" height="96" patternUnits="userSpaceOnUse">
    <rect width="96" height="96" fill="#eae4d6"/>
    <path d="M4,11 q9,-9 25,-6 q14,3 17,14 q2,13 -10,17 q-15,4 -24,-4 q-9,-8 -8,-21z" fill="#d5cdbd" stroke="#aea390" stroke-width="1.6"/>
    <path d="M54,5 q15,-4 25,6 q8,10 1,21 q-9,10 -22,4 q-11,-6 -10,-17 q1,-9 6,-14z" fill="#ded7c7" stroke="#aea390" stroke-width="1.6"/>
    <path d="M7,56 q17,-7 30,1 q10,7 6,20 q-7,13 -23,10 q-15,-2 -15,-17 q0,-9 2,-14z" fill="#e2dbcb" stroke="#aea390" stroke-width="1.6"/>
    <path d="M58,54 q13,-6 25,1 q9,8 5,21 q-6,12 -20,9 q-12,-2 -12,-16 q0,-8 2,-15z" fill="#cfc7b7" stroke="#aea390" stroke-width="1.6"/>
    <path d="M10,64 q14,-4 24,3" fill="none" stroke="#f6f1e6" stroke-width="1" opacity=".5"/>
  </pattern>
  <pattern id="{p}stipple" width="7" height="7" patternUnits="userSpaceOnUse">
    <circle cx="1.4" cy="1.6" r=".55" fill="#c9bda8" opacity=".55"/>
    <circle cx="5.2" cy="4.4" r=".42" fill="#d6cbb8" opacity=".5"/>
  </pattern>
  <linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#dfeaf2"/><stop offset=".55" stop-color="#eef3f6"/><stop offset="1" stop-color="#f7f2e8"/>
  </linearGradient>
  <filter id="{p}sh" x="-20%" y="-20%" width="150%" height="160%">
    <feDropShadow dx="3" dy="5" stdDeviation="5" flood-color="#2a2118" flood-opacity=".22"/>
  </filter>
  <filter id="{p}soft" x="-40%" y="-40%" width="180%" height="180%">
    <feGaussianBlur stdDeviation="7"/>
  </filter>
  <filter id="{p}pnoise" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 .55  0 0 0 0 .5  0 0 0 0 .42  0 0 0 .05 0"/>
  </filter>'''


# ---------------------------------------------------------------- parts
def glazing(p, x1, x2, z1, z2, cols=2, rows=1, transom=None, dark=False, uid="0"):
    """Glazed panel seen from outside."""
    px1, px2 = EX(x1), EX(x2)
    py1, py2 = EY(z2), EY(z1)
    w, h = px2 - px1, py2 - py1
    g = f"url(#{p}glassDark)" if dark else f"url(#{p}glass)"
    out = [f'<g>']
    # outer reveal
    out.append(f'<rect x="{f(px1-5)}" y="{f(py1-5)}" width="{f(w+10)}" height="{f(h+10)}" fill="#d8cfbd"/>')
    out.append(f'<rect x="{f(px1-2)}" y="{f(py1-2)}" width="{f(w+4)}" height="{f(h+4)}" fill="#5c564d"/>')
    out.append(f'<rect x="{f(px1)}" y="{f(py1)}" width="{f(w)}" height="{f(h)}" fill="{g}"/>')
    # reflections
    cid = f"{p}gc{uid}"
    out.append(f'<clipPath id="{cid}"><rect x="{f(px1)}" y="{f(py1)}" width="{f(w)}" height="{f(h)}"/></clipPath>')
    out.append(f'<g clip-path="url(#{cid})">')
    out.append(f'<polygon points="{f(px1+w*.06)},{f(py1)} {f(px1+w*.24)},{f(py1)} {f(px1+w*.52)},{f(py2)} {f(px1+w*.34)},{f(py2)}" fill="#ffffff" opacity=".24"/>')
    out.append(f'<polygon points="{f(px1+w*.58)},{f(py1)} {f(px1+w*.64)},{f(py1)} {f(px1+w*.42)},{f(py2)} {f(px1+w*.36)},{f(py2)}" fill="#ffffff" opacity=".15"/>')
    out.append(f'<rect x="{f(px1)}" y="{f(py1)}" width="{f(w)}" height="{f(h*.22)}" fill="#ffffff" opacity=".07"/>')
    out.append(f'<rect x="{f(px1)}" y="{f(py2-h*.16)}" width="{f(w)}" height="{f(h*.16)}" fill="#243746" opacity=".12"/>')
    out.append('</g>')
    # mullions
    for c in range(1, cols):
        xx = px1 + w * c / cols
        out.append(f'<rect x="{f(xx-2.2)}" y="{f(py1)}" width="4.4" height="{f(h)}" fill="#5c564d"/>')
        out.append(f'<rect x="{f(xx-1.0)}" y="{f(py1)}" width="1.4" height="{f(h)}" fill="#8d867a"/>')
    for r in range(1, rows):
        yy = py1 + h * r / rows
        out.append(f'<rect x="{f(px1)}" y="{f(yy-2.2)}" width="{f(w)}" height="4.4" fill="#5c564d"/>')
    if transom is not None:
        yy = EY(transom)
        out.append(f'<rect x="{f(px1)}" y="{f(yy-3)}" width="{f(w)}" height="6" fill="#4e4840"/>')
        out.append(f'<rect x="{f(px1)}" y="{f(yy-1.2)}" width="{f(w)}" height="1.6" fill="#96907f"/>')
    # frame edge highlight
    out.append(f'<rect x="{f(px1)}" y="{f(py1)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="#423d36" stroke-width="2.4"/>')
    out.append('</g>')
    return "".join(out)


def sill(x1, x2, z, t=10):
    px1, px2 = EX(x1), EX(x2)
    py = EY(z)
    return (f'<rect x="{f(px1-9)}" y="{f(py)}" width="{f(px2-px1+18)}" height="{f(t*SE)}" fill="#ded4c1" stroke="#b8ab95" stroke-width="1"/>'
            f'<rect x="{f(px1-9)}" y="{f(py)}" width="{f(px2-px1+18)}" height="{f(t*SE*.35)}" fill="#f1e9da" opacity=".8"/>')


def baluster(x, z, h=90, w=9.4, fill="#efe8db", stroke="#8d8271"):
    px, py = EX(x), EY(z)
    hp = h * SE
    hw = w * SE / 2
    k = hp / 62.0
    def P(a, b):
        return f"{f(px + a*hw)} {f(py - b*k)}"
    d = (f"M{P(-1,0)} L{P(1,0)} L{P(1,8)} L{P(.58,10)} C{P(.58,16)} {P(1.22,18)} {P(1.22,30)} "
         f"C{P(1.22,44)} {P(.58,46)} {P(.58,52)} L{P(1,54)} L{P(1,62)} L{P(-1,62)} L{P(-1,54)} "
         f"L{P(-.58,52)} C{P(-.58,46)} {P(-1.22,44)} {P(-1.22,30)} C{P(-1.22,18)} {P(-.58,16)} {P(-.58,10)} "
         f"L{P(-1,8)} Z")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'


def balustrade(x1, x2, z, h=95, spacing=17):
    px1, px2 = EX(x1), EX(x2)
    pz = EY(z)
    top = EY(z + h)
    n = max(2, int((x2 - x1) / spacing))
    out = [f'<g>']
    out.append(f'<rect x="{f(px1-4)}" y="{f(top-2)}" width="{f(px2-px1+8)}" height="{f(11)}" rx="2" fill="#e8e0d0" stroke="#9c907c" stroke-width="1.2"/>')
    out.append(f'<rect x="{f(px1-4)}" y="{f(top-2)}" width="{f(px2-px1+8)}" height="4" rx="1.6" fill="#f7f1e5"/>')
    out.append(f'<rect x="{f(px1-4)}" y="{f(pz-h*0.11)}" width="{f(px2-px1+8)}" height="{f(h*0.11)}" rx="2" fill="#ddd4c2" stroke="#9c907c" stroke-width="1.2"/>')
    for i in range(n):
        xx = x1 + (i + 0.5) * (x2 - x1) / n
        out.append(baluster(xx, z + h * 0.11, h * 0.84))
    out.append('</g>')
    return "".join(out)


def roof(pts, p, uid, barge=True, dark=0.0):
    """Tiled roof polygon with courses + shade."""
    s = " ".join(f"{f(EX(a))},{f(EY(b))}" for a, b in pts)
    cid = f"{p}rc{uid}"
    out = [f'<g filter="url(#{p}sh)">']
    out.append(f'<polygon points="{s}" fill="#6d3517"/>')
    out.append(f'<clipPath id="{cid}"><polygon points="{s}"/></clipPath>')
    out.append(f'<g clip-path="url(#{cid})">')
    out.append(f'<polygon points="{s}" fill="url(#{p}tiles)"/>')
    out.append(f'<polygon points="{s}" fill="url(#{p}roofShade)"/>')
    if dark:
        out.append(f'<polygon points="{s}" fill="#20140c" opacity="{dark}"/>')
    out.append('</g>')
    out.append(f'<polygon points="{s}" fill="none" stroke="#4a2510" stroke-width="3"/>')
    if barge:
        out.append(f'<polyline points="{s}" fill="none" stroke="#5b3a24" stroke-width="1.4" opacity=".5"/>')
    out.append('</g>')
    return "".join(out)


def stone_clad(p, x1, x2, z1, z2, seed=1):
    """Irregular rubble-stone cladding generated per pier (no visible repeat)."""
    rnd = random.Random(seed)
    xp1, xp2 = EX(x1), EX(x2)
    zp1, zp2 = EY(z2), EY(z1)
    w, h = xp2 - xp1, zp2 - zp1
    cid = f"{p}sc{seed}"
    out = [f'<g>',
           f'<clipPath id="{cid}"><rect x="{f(xp1)}" y="{f(zp1)}" width="{f(w)}" height="{f(h)}"/></clipPath>',
           f'<g clip-path="url(#{cid})">',
           f'<rect x="{f(xp1)}" y="{f(zp1)}" width="{f(w)}" height="{f(h)}" fill="#e6dfd1"/>']
    y = zp1
    while y < zp2 + 6:
        rh = 15 + rnd.random() * 11
        x = xp1 - rnd.random() * 20
        while x < xp2 + 6:
            sw = 16 + rnd.random() * 22
            cx, cy = x + sw / 2, y + rh / 2
            pts = []
            for (dx, dy) in ((-.5, -.5), (0, -.5), (.5, -.5), (.5, 0),
                             (.5, .5), (0, .5), (-.5, .5), (-.5, 0)):
                px_ = cx + dx * sw + rnd.uniform(-2.0, 2.0)
                py_ = cy + dy * rh + rnd.uniform(-1.5, 1.5)
                pts.append(f"{f(px_)},{f(py_)}")
            col = rnd.choice(["#d5cdbd", "#ded7c7", "#e6dfd0", "#cdc5b4", "#d9d2c2", "#e2dbcb"])
            out.append(f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="#a0968a" stroke-width="1.15"/>')
            out.append(f'<polyline points="{pts[0]} {pts[1]} {pts[2]} {pts[3]}" fill="none" stroke="#f9f6ee" stroke-width="1.1" opacity=".5"/>')
            out.append(f'<polyline points="{pts[5]} {pts[6]} {pts[7]}" fill="none" stroke="#9c9280" stroke-width="1" opacity=".45"/>')
            x += sw + 2.4
        y += rh + 2.4
    out.append(f'<rect x="{f(xp1)}" y="{f(zp1)}" width="{f(w)}" height="{f(h)}" fill="url(#{p}stoneShade)"/>')
    out.append('</g></g>')
    return "".join(out)


# ---------------------------------------------------------------- frame
def frame_bg(p):
    out = [f'<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    out.append(f'<rect x="18" y="18" width="{W-36}" height="{H-36}" fill="url(#{p}paper)" stroke="#b9ad97" stroke-width="1.6"/>')
    out.append(f'<rect x="28" y="28" width="{W-56}" height="{H-56}" fill="none" stroke="#cfc4b1" stroke-width="1"/>')
    for (cx_, cy_, dx, dy) in [(28, 28, 1, 1), (W-28, 28, -1, 1), (28, H-28, 1, -1), (W-28, H-28, -1, -1)]:
        out.append(f'<path d="M{cx_} {cy_+dy*26} V{cy_} H{cx_+dx*26}" fill="none" stroke="#7f8c99" stroke-width="2.4"/>')
    return "".join(out)


def frame_info(p, legend):
    out = []
    # title block
    tx, ty, tw, th = 62, H - 148, 726, 104
    out.append(f'<g><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#fffdf7" stroke="#b9ad97" stroke-width="1.4"/>'
               f'<rect x="{tx}" y="{ty}" width="8" height="{th}" fill="#3f5d6b"/>'
               f'<text x="{tx+26}" y="{ty+36}" font-family="{SERIF}" font-size="26" font-weight="700" fill="#24313d" letter-spacing="1.2">FRONT ELEVATION</text>'
               f'<text x="{tx+26}" y="{ty+60}" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#54626f" letter-spacing="1.4">G+2 RESIDENCE  ·  SOUTH FACADE</text>'
               f'<line x1="{tx+26}" y1="{ty+72}" x2="{tx+tw-24}" y2="{ty+72}" stroke="#d3c9b7" stroke-width="1"/>'
               f'<text x="{tx+26}" y="{ty+92}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#5d6b78">11.00 m WIDE  ·  RIDGE +12.00  ·  ALL LEVELS IN METRES</text>'
               f'<text x="{tx+tw-24}" y="{ty+92}" font-family="{FONT}" font-size="13" font-weight="700" fill="#2f3d4b" text-anchor="end" letter-spacing="1.4">SC 1:100</text>'
               f'<text x="{tx+tw-24}" y="{ty+34}" font-family="{SERIF}" font-size="19" font-weight="700" fill="#3f5d6b" text-anchor="end">No. A-104</text></g>')
    # legend
    lx, ly = W - 650, H - 136
    out.append(f'<g><rect x="{lx}" y="{ly}" width="588" height="86" rx="4" fill="#fffdf7" stroke="#c9bfad" stroke-width="1.2"/>')
    out.append(f'<text x="{lx+16}" y="{ly+22}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#6a7784" letter-spacing="1.6">MATERIALS</text>')
    for i, (kind, name) in enumerate(legend):
        cx_ = lx + 20 + i * 143
        cy_ = ly + 48
        fill = kind if kind.startswith("url") else f"url(#{p}{kind})"
        out.append(f'<rect x="{cx_}" y="{cy_}" width="24" height="24" rx="2" fill="{fill}" stroke="#9a8f7d" stroke-width="1"/>')
        out.append(f'<text x="{cx_+31}" y="{cy_+11}" font-family="{FONT}" font-size="11" font-weight="700" fill="#33414e">{esc(name[0])}</text>')
        out.append(f'<text x="{cx_+31}" y="{cy_+24}" font-family="{FONT}" font-size="9.5" font-weight="500" fill="#77838f">{esc(name[1])}</text>')
    out.append('</g>')
    # graphic scale bar bottom centre
    bx, by = 806, H - 84
    out.append(f'<g><text x="{bx}" y="{by-14}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#6a7784" letter-spacing="1.6">GRAPHIC SCALE</text>')
    for i in range(5):
        xx = bx + i * 46
        out.append(f'<rect x="{xx}" y="{by}" width="46" height="9" fill="{"#33414e" if i%2==0 else "#fffdf7"}" stroke="#33414e" stroke-width="1"/>')
    for i, lab in enumerate(["0", "1", "2", "3", "4", "5"]):
        out.append(f'<text x="{bx+i*46}" y="{by+22}" font-family="{FONT}" font-size="9.5" font-weight="600" fill="#55636f" text-anchor="middle">{lab}</text>')
    out.append(f'<text x="{bx+5*46+8}" y="{by+22}" font-family="{FONT}" font-size="9.5" font-weight="600" fill="#55636f">m</text></g>')
    return "".join(out)


# ---------------------------------------------------------------- main
def elevation():
    p = "el"
    g = []
    # ground
    g.append(f'<rect x="120" y="{f(EY(0))}" width="{W-240}" height="10" fill="#cfc4ae"/>')
    g.append(f'<rect x="120" y="{f(EY(0))}" width="{W-240}" height="3" fill="#8f8269"/>')
    g.append(f'<rect x="120" y="{f(EY(0)+10)}" width="{W-240}" height="16" fill="#ddd4c2" opacity=".65"/>')

    # ---------- main mass walls
    g.append(R(0, 0, 1100, Z_EAVE, f"url(#{p}wall)"))
    g.append(R(0, 0, 1100, Z_EAVE, f"url(#{p}stipple)", 'opacity=".5"'))
    # subtle vertical shading at edges
    g.append(R(0, 0, 40, Z_EAVE, "#000000", 'opacity=".05"'))
    g.append(R(1060, 0, 1100, Z_EAVE, "#000000", 'opacity=".05"'))
    # storey shadow lines
    for z in (Z_1F, Z_2F):
        g.append(line(0, z, 1100, z, "#c8bda9", 1.4, 'opacity=".7"'))
    # plinth: the original marks +0.30 at the threshold and +0.00 at grade
    g.append(R(0, 0, 1100, 30, "#cfc4ae"))
    g.append(R(0, 25, 1100, 33, "#b6a992"))
    # side returns (slight 3D at the right corner)
    g.append(f'<polygon points="{f(EX(1100))},{f(EY(0))} {f(EX(1100)+26)},{f(EY(0)-8)} {f(EX(1100)+26)},{f(EY(Z_EAVE)-10)} {f(EX(1100))},{f(EY(Z_EAVE))}" fill="#ded3bf" opacity=".95"/>')

    # bay layout, measured off the original elevation:
    # left quartz bay 0..520 | centre stone pier 520..600 | right quartz bay 600..1024 | stone corner 1024..1100
    XL0, XL1 = 0, 520
    XC0, XC1 = 520, 600
    XR0, XR1 = 600, 1024
    XE0, XE1 = 1024, 1100
    APEX = (XC0 + XC1) / 2          # main gable rides over the centre pier
    GB_L, GB_R = 240, 864           # gable springing points

    # ---------- LEFT BAY
    # ground floor windows
    g.append(glazing(p, 118, 246, 95, 258, cols=2, uid="a1"))
    g.append(sill(118, 246, 88))
    g.append(glazing(p, 330, 506, 30, 268, cols=2, transom=196, uid="a2"))
    g.append(sill(330, 506, 24))
    # 1st floor window
    g.append(glazing(p, 258, 506, Z_1F + 38, Z_1F + 262, cols=3, transom=Z_1F + 214, uid="a3"))
    g.append(sill(258, 506, Z_1F + 32))
    # 2nd floor windows
    g.append(glazing(p, 118, 246, Z_2F + 42, Z_2F + 262, cols=2, uid="a4"))
    g.append(glazing(p, 252, 372, Z_2F + 42, Z_2F + 262, cols=2, uid="a5"))
    g.append(glazing(p, 386, 506, Z_2F + 22, Z_2F + 264, cols=2, transom=Z_2F + 214, uid="a6"))
    g.append(sill(118, 246, Z_2F + 36))
    g.append(sill(252, 372, Z_2F + 36))
    # balconies drawn on top of the glazing
    g.append(R(0, Z_1F, 240, Z_1F + 18, "#e6dcc9"))
    g.append(R(0, Z_1F - 5, 240, Z_1F, "#c9bda7"))
    g.append(R(0, Z_1F - 5, 240, Z_1F + 2, "#fffdf8", 'opacity=".8"'))
    g.append(R(0, Z_1F - 26, 240, Z_1F - 5, "#6f6455", 'opacity=".13"'))
    g.append(balustrade(2, 236, Z_1F + 18, 92))
    g.append(R(0, Z_2F, XL1, Z_2F + 18, "#e6dcc9"))
    g.append(R(0, Z_2F - 5, XL1, Z_2F, "#c9bda7"))
    g.append(R(0, Z_2F - 5, XL1, Z_2F + 2, "#fffdf8", 'opacity=".8"'))
    g.append(R(0, Z_2F - 28, XL1, Z_2F - 5, "#6f6455", 'opacity=".13"'))
    g.append(balustrade(2, XL1 - 4, Z_2F + 18, 92))

    # ---------- RIGHT BAY
    # entrance screen: 4 lights, the middle two are the door leaves
    g.append(glazing(p, 620, 1000, 30, 282, cols=4, transom=226, dark=True, uid="b1"))
    for (a, b) in [(715, 810), (810, 905)]:
        hx = b - 12
        g.append(f'<rect x="{f(EX(a))}" y="{f(EY(226))}" width="{f((b-a)*SE)}" height="{f((226-30)*SE)}" fill="none" stroke="#332f29" stroke-width="3.4"/>')
        g.append(f'<rect x="{f(EX(a+3))}" y="{f(EY(70))}" width="{f((b-a-6)*SE)}" height="{f(25*SE)}" fill="#4a443c" opacity=".55"/>')
        g.append(f'<rect x="{f(EX(hx-2))}" y="{f(EY(150))}" width="{f(4*SE)}" height="{f(70*SE)}" rx="2" fill="#d8c9a8"/>')
        g.append(f'<rect x="{f(EX(hx+6))}" y="{f(EY(150))}" width="{f(4*SE)}" height="{f(70*SE)}" rx="2" fill="#d8c9a8"/>')
    # entrance steps, projected in front of the screen
    g.append(R(566, 0, 1054, 15, "#a2977f"))
    g.append(R(586, 15, 1034, 30, "#c2b79f"))
    g.append(line(566, 15, 1054, 15, "#6f6553", 1.8))
    g.append(line(586, 30, 1034, 30, "#6f6553", 1.8))
    g.append(R(566, 0, 1054, 3, "#6f6553"))
    # the tread above overhangs, so it shadows the riser below it
    g.append(R(586, 15, 1034, 21, "#4e4638", 'opacity=".30"'))
    # 1st + 2nd floor windows
    for z in (Z_1F, Z_2F):
        g.append(glazing(p, 640, 770, z + 38, z + 262, cols=2, transom=z + 214, uid=f"b{z}2"))
        g.append(glazing(p, 800, 992, z + 38, z + 262, cols=3, transom=z + 214, uid=f"b{z}3"))
        # balcony slab + balustrade on top of the glazing
        g.append(R(605, z, 1000, z + 18, "#e6dcc9"))
        g.append(R(600, z - 7, 1006, z, "#c9bda7"))
        g.append(R(600, z - 7, 1006, z, "#fffdf8", 'opacity=".8"'))
        g.append(R(605, z - 30, 1000, z - 7, "#6f6455", 'opacity=".13"'))
        g.append(balustrade(618, 988, z + 18, 92))

    # ---------- cornice / eave
    g.append(R(-50, Z_EAVE - 6, 1150, Z_EAVE + 34, "#efe7d7"))
    g.append(R(-50, Z_EAVE + 30, 1150, Z_EAVE + 40, "#d8cdb8"))
    g.append(line(-50, Z_EAVE + 12, 1150, Z_EAVE + 12, "#c8bca5", 1.2))
    g.append(f'<rect x="{f(EX(-50))}" y="{f(EY(Z_EAVE+40))}" width="{f(1200*SE)}" height="4" fill="#2b2118" opacity=".22"/>')

    # ---------- roof: central gable over the pier, two hips flanking it
    EB = Z_EAVE + 38
    g.append(roof([(-50, EB), (210, Z_HIP), (APEX, Z_RIDGE), (855, Z_HIP),
                   (975, 990), (1048, 1002), (1120, EB)], p, "base", barge=False, dark=.38))
    g.append(roof([(-50, EB), (210, Z_HIP), (470, EB)], p, "l", dark=.26))
    g.append(roof([(735, EB), (855, Z_HIP), (975, EB)], p, "r", dark=.26))
    g.append(roof([(975, EB), (1048, 1002), (1120, EB)], p, "c", dark=.30))
    # hip ridge caps first, so the gable hides the slopes that run behind it
    for (a, b, c) in [((-50, EB), (210, Z_HIP), (470, EB)),
                      ((735, EB), (855, Z_HIP), (975, EB)),
                      ((975, EB), (1048, 1002), (1120, EB))]:
        g.append(pline([a, b], "#4a3423", 4))
        g.append(pline([b, c], "#4a3423", 4))
    # the gable itself
    g.append(roof([(GB_L, EB), (APEX, Z_RIDGE), (GB_R, EB)], p, "m"))
    # the gable plane stands proud of the hips, so its barge casts a soft shadow onto them
    for (ax, az, bx, bz, sx) in [(GB_L, EB, APEX, Z_RIDGE, -1.0),
                                 (APEX, Z_RIDGE, GB_R, EB, 1.0)]:
        dx, dz = bx - ax, bz - az
        ln = math.hypot(dx, dz) or 1
        nx, nz = -dz / ln * sx, dx / ln * sx
        if nz < 0:
            nx, nz = -nx, -nz
        w = 30
        g.append(poly([(ax, az), (bx, bz),
                       (bx + nx * w, bz + nz * w), (ax + nx * w, az + nz * w)],
                      "#3a2412", 'opacity=".20"'))
    # barge boards
    g.append(pline([(GB_L, EB), (APEX, Z_RIDGE)], "#4a3423", 5))
    g.append(pline([(APEX, Z_RIDGE), (GB_R, EB)], "#4a3423", 5))
    g.append(pline([(GB_L, EB), (APEX, Z_RIDGE)], "#8a6a4a", 2))
    g.append(pline([(APEX, Z_RIDGE), (GB_R, EB)], "#8a6a4a", 2))
    g.append(f'<circle cx="{f(EX(APEX))}" cy="{f(EY(Z_RIDGE))}" r="7" fill="#3d2a1a"/>')
    g.append(f'<circle cx="{f(EX(APEX))}" cy="{f(EY(Z_RIDGE)-9)}" r="3.4" fill="#8a6a4a"/>')

    # ---------- stone piers (drawn over roof)
    for i, (x1, x2, ztop) in enumerate([(XC0, XC1, Z_PIER), (XE0, XE1, Z_EAVE + 30)]):
        g.append(stone_clad(p, x1, x2, 0, ztop, seed=11 + i * 7))
        g.append(f'<rect x="{f(EX(x1))}" y="{f(EY(ztop))}" width="{f((x2-x1)*SE)}" height="{f((ztop-Z_EAVE-20)*SE)}" fill="none" stroke="#9c917d" stroke-width="1.2"/>')
        # coping
        g.append(R(x1 - 9, ztop, x2 + 9, ztop + 13, "#ded5c4"))
        g.append(R(x1 - 9, ztop + 9, x2 + 9, ztop + 15, "#b9ae9a"))
        g.append(line(x1, 0, x1, ztop, "#8d8371", 1.4))
        g.append(line(x2, 0, x2, ztop, "#8d8371", 1.4))
    # shadow the piers cast on the wall either side of them
    g.append(R(XC0 - 10, 0, XC0, Z_PIER, "#4a4033", 'opacity=".10"'))
    g.append(R(XC1, 0, XC1 + 7, Z_PIER, "#4a4033", 'opacity=".06"'))
    g.append(R(XE0 - 9, 0, XE0, Z_EAVE + 30, "#4a4033", 'opacity=".10"'))

    # ---------- water tank on the left roof edge
    tx, tz = 4, 964
    g.append(f'<g filter="url(#{p}sh)">')
    # cantilevered platform + stand
    g.append(R(tx - 74, tz - 2, tx + 58, tz + 8, "#d7cdb9"))
    g.append(R(tx - 74, tz - 8, tx + 58, tz - 2, "#b9ae9a"))
    g.append(f'<rect x="{f(EX(tx-15))}" y="{f(EY(tz+8))}" width="{f(30*SE)}" height="{f(12*SE)}" fill="#b5aa96" stroke="#8e8271" stroke-width="1.2"/>')
    # tank body
    body_top, body_bot = tz + 20, tz + 126
    g.append(f'<rect x="{f(EX(tx-46))}" y="{f(EY(body_bot))}" width="{f(92*SE)}" height="{f((body_bot-body_top)*SE)}" fill="url(#{p}tankG)" stroke="#6f6555" stroke-width="1.8"/>')
    g.append(f'<path d="M{f(EX(tx-46))},{f(EY(body_bot))} A{f(46*SE)},{f(13*SE)} 0 0 0 {f(EX(tx+46))},{f(EY(body_bot))}" fill="#ddd6c6" stroke="#6f6555" stroke-width="1.8"/>')
    g.append(f'<ellipse cx="{f(EX(tx))}" cy="{f(EY(body_bot))}" rx="{f(46*SE)}" ry="{f(13*SE)}" fill="none" stroke="#6f6555" stroke-width="1.8"/>')
    g.append(f'<ellipse cx="{f(EX(tx))}" cy="{f(EY(body_top))}" rx="{f(46*SE)}" ry="{f(13*SE)}" fill="#f2eee4" stroke="#6f6555" stroke-width="1.8"/>')
    g.append(f'<ellipse cx="{f(EX(tx))}" cy="{f(EY(body_top))}" rx="{f(24*SE)}" ry="{f(7*SE)}" fill="#9a907d" opacity=".5"/>')
    g.append(f'<rect x="{f(EX(tx-43))}" y="{f(EY(body_bot))}" width="{f(9*SE)}" height="{f((body_bot-body_top)*SE)}" fill="#ffffff" opacity=".33"/>')
    g.append(f'<rect x="{f(EX(tx+26))}" y="{f(EY(body_bot))}" width="{f(14*SE)}" height="{f((body_bot-body_top)*SE)}" fill="#6b6252" opacity=".16"/>')
    # vent
    g.append(f'<rect x="{f(EX(tx-4))}" y="{f(EY(body_top+16))}" width="{f(8*SE)}" height="{f(16*SE)}" rx="2" fill="#8d8371"/>')
    g.append('</g>')
    g.append(f'<text x="{f(EX(tx))}" y="{f(EY(tz+80))}" font-family="{SERIF}" font-size="13.5" font-weight="700" fill="#4a4033" text-anchor="middle" letter-spacing="1">W.T</text>')

    # ---------- wall annotations
    def vlabel(x, z, s, size=9.4):
        return (f'<text transform="rotate(-90 {f(EX(x))} {f(EY(z))})" x="{f(EX(x))}" y="{f(EY(z))}" '
                f'font-family="{FONT}" font-size="{size}" font-weight="600" fill="#93856e" text-anchor="middle" letter-spacing="1.2">{esc(s)}</text>')
    g.append(vlabel(56, 168, "Quartz Painted H.C.B Wall"))
    g.append(vlabel(58, 520, "Quartz Painted H.C.B Wall"))
    g.append(vlabel(58, 812, "Quartz Painted H.C.B Wall"))
    g.append(f'<text x="{f(EX(214))}" y="{f(EY(62))}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#93856e" text-anchor="middle" letter-spacing="1.4">Quartz Painted H.C.B Wall</text>')

    # ---------- level markers
    def level(z, right_txt=None, left_txt=None):
        out = []
        py = EY(z)
        out.append(f'<line x1="{f(EX(0)-64)}" y1="{f(py)}" x2="{f(EX(0)+6)}" y2="{f(py)}" stroke="#5b6a78" stroke-width="1"/>')
        out.append(f'<line x1="{f(EX(1100)-6)}" y1="{f(py)}" x2="{f(EX(1100)+64)}" y2="{f(py)}" stroke="#5b6a78" stroke-width="1"/>')
        out.append(f'<polygon points="{f(EX(1100)+70)},{f(py)} {f(EX(1100)+82)},{f(py-4)} {f(EX(1100)+82)},{f(py+4)}" fill="#5b6a78"/>')
        if right_txt:
            out.append(f'<text x="{f(EX(1100)+88)}" y="{f(py+4.5)}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#2f3d4b">{esc(right_txt)}</text>')
        if left_txt:
            out.append(f'<text x="{f(EX(0)-70)}" y="{f(py+4)}" font-family="{FONT}" font-size="11" font-weight="600" fill="#54626f" text-anchor="end">{esc(left_txt)}</text>')
        return "".join(out)

    lv = []
    lv.append(level(0, "+0.00", "ground floor level"))
    lv.append(level(100, "+1.00"))
    lv.append(level(Z_1F, "+3.00", "1st floor level"))
    lv.append(level(400, "+4.00"))
    lv.append(level(Z_2F, "+6.00", "2nd floor level"))
    lv.append(level(700, "+7.00"))
    lv.append(level(Z_EAVE, "+9.00", "roof level"))
    lv.append(level(Z_PIER, "+9.70"))
    lv.append(level(Z_HIP, "+10.35"))
    lv.append(level(Z_RIDGE, "+12.00"))
    g.append("".join(lv))

    # ---------- overall width dimension
    g.append(f'<line x1="{f(EX(0))}" y1="{f(EY(0)+30)}" x2="{f(EX(1100))}" y2="{f(EY(0)+30)}" stroke="#3d4c5b" stroke-width="1"/>')
    for xx in (EX(0), EX(1100)):
        g.append(f'<line x1="{f(xx-5)}" y1="{f(EY(0)+35)}" x2="{f(xx+5)}" y2="{f(EY(0)+25)}" stroke="#26323f" stroke-width="2"/>')
        g.append(f'<line x1="{f(xx)}" y1="{f(EY(0)+12)}" x2="{f(xx)}" y2="{f(EY(0)+26)}" stroke="#3d4c5b" stroke-width=".8" opacity=".6"/>')
    g.append(f'<text x="{f(EX(550))}" y="{f(EY(0)+24)}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#2f3d4b" text-anchor="middle">11.00 m</text>')

    inner = frame_bg(p)
    inner += paper_overlay()
    inner += f'<text x="62" y="88" font-family="{SERIF}" font-size="27" font-weight="700" fill="#26333f" letter-spacing="1.4">FRONT ELEVATION</text>'
    inner += f'<text x="64" y="108" font-family="{FONT}" font-size="12" font-weight="600" fill="#7a8794" letter-spacing="2.4">PROPOSED THREE-STOREY RESIDENCE  ·  SCALE 1:100</text>'
    inner += "".join(g)
    inner += frame_info(p, [("stones", ("RUBBLE STONE", "Piers / cladding")),
                            ("wall", ("QUARTZ PAINTED", "H.C.B wall")),
                            ("tiles", ("ROOF TILE", "G-32 C.I.S roofing")),
                            ("glass", ("GLAZING", "Powder-coated Al."))])
    defs_extra = elev_defs(p) + (f'<linearGradient id="{p}tankG" x1="0" y1="0" x2="1" y2="0">'
                                 f'<stop offset="0" stop-color="#b3a893"/><stop offset=".28" stop-color="#efeade"/>'
                                 f'<stop offset=".6" stop-color="#ddd6c6"/><stop offset="1" stop-color="#9d9280"/></linearGradient>'
                                 f'<linearGradient id="{p}paper" x1="0" y1="0" x2="1" y2="1">'
                                 f'<stop offset="0" stop-color="#fbf7ef"/><stop offset=".55" stop-color="#f6f1e6"/>'
                                 f'<stop offset="1" stop-color="#efe8da"/></linearGradient>')
    body = inner.replace("__P__", p)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Front elevation of a three storey residence">'
            f'<defs>{defs_extra}</defs>{body}</svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    content = elevation()
    path = os.path.join(OUT, "front-elevation.svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("wrote", path, len(content))


if __name__ == "__main__":
    main()
