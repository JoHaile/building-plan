"""Shared SVG drawing helpers for the realistic building-plan set."""
import math, random

# ---------------------------------------------------------------- canvas / scale
S = 1.25          # px per cm
OX, OY = 190, 170
W, H = 1740, 1400
FONT = "'Segoe UI', 'Trebuchet MS', Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def X(v):
    return OX + v * S


def Y(v):
    return OY + v * S


def f(v):
    return f"{v:.1f}".rstrip('0').rstrip('.')


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


# ---------------------------------------------------------------- defs
def base_defs(prefix):
    return f'''<defs>
  <linearGradient id="{prefix}glass" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#d9f0fa"/><stop offset=".45" stop-color="#9ccbe4"/>
    <stop offset="1" stop-color="#5f9cbd"/>
  </linearGradient>
  <linearGradient id="{prefix}wallG" x1="0" y1="255" x2="0" y2="310">
    <stop offset="0" stop-color="#e9e2d3"/><stop offset="1" stop-color="#fffdf7"/>
  </linearGradient>
  <linearGradient id="{prefix}doorG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#c99562"/><stop offset="1" stop-color="#8a5a32"/>
  </linearGradient>
  <radialGradient id="{prefix}lampG" cx=".4" cy=".35" r=".7">
    <stop offset="0" stop-color="#fff7dc"/><stop offset=".5" stop-color="#f3d189"/><stop offset="1" stop-color="#c79a4e"/>
  </radialGradient>
  <linearGradient id="{prefix}bedSheet" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e9e2d4"/>
  </linearGradient>
  <linearGradient id="{prefix}tableG" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#b98455"/><stop offset="1" stop-color="#8f5f36"/>
  </linearGradient>
  <filter id="{prefix}ws" x="-20%" y="-20%" width="140%" height="150%">
    <feDropShadow dx="1.6" dy="2.4" stdDeviation="1.7" flood-color="#1b2733" flood-opacity=".38"/>
  </filter>
  <filter id="{prefix}fs" x="-30%" y="-30%" width="170%" height="170%">
    <feDropShadow dx="1.2" dy="2.2" stdDeviation="1.9" flood-color="#2a2118" flood-opacity=".32"/>
  </filter>
  <filter id="{prefix}soft" x="-20%" y="-20%" width="140%" height="140%">
    <feGaussianBlur stdDeviation="2.2"/>
  </filter>

  <!-- floor finishes -->
  <pattern id="{prefix}wood" width="88" height="34" patternUnits="userSpaceOnUse">
    <rect width="88" height="34" fill="#dfc298"/>
    <rect y="0" width="88" height="11" fill="#d7b789"/><rect y="11" width="88" height="11" fill="#e4caa2"/><rect y="22" width="88" height="12" fill="#d3b183"/>
    <path d="M0 11.5H88M0 22.5H88M30 0V11M74 11V22M18 22V34M62 22V34" stroke="#b28d60" stroke-width="1" opacity=".75"/>
    <path d="M8 5h22M50 16h26M8 28h30M48 5h8" stroke="#c5a276" stroke-width=".8" opacity=".8"/>
  </pattern>
  <pattern id="{prefix}tile" width="56" height="56" patternUnits="userSpaceOnUse">
    <rect width="56" height="56" fill="#f3eee4"/>
    <rect x="1" y="1" width="54" height="54" fill="none" stroke="#d8d0c2" stroke-width="1.2"/>
    <path d="M10 14c10-5 22-3 30 3M8 40c14 5 28 3 38-5" stroke="#e7e0d3" stroke-width="2" fill="none" opacity=".9"/>
  </pattern>
  <pattern id="{prefix}kitchen" width="44" height="44" patternUnits="userSpaceOnUse">
    <rect width="44" height="44" fill="#eadfcc"/>
    <rect width="22" height="22" fill="#ddcdb4"/><rect x="22" y="22" width="22" height="22" fill="#ddcdb4"/>
    <path d="M0 0H44M0 0V44" stroke="#c9b696" stroke-width="1"/>
  </pattern>
  <pattern id="{prefix}bath" width="24" height="24" patternUnits="userSpaceOnUse">
    <rect width="24" height="24" fill="#dcebee"/>
    <rect x="1" y="1" width="10" height="10" fill="#cfe2e7"/><rect x="13" y="13" width="10" height="10" fill="#cfe2e7"/>
    <path d="M0 0H24M0 0V24" stroke="#b4cdd4" stroke-width="1"/>
  </pattern>
  <pattern id="{prefix}stone" width="26" height="26" patternUnits="userSpaceOnUse">
    <rect width="26" height="26" fill="#ebe4d6"/>
    <circle cx="6" cy="7" r="1" fill="#d9cfbd"/><circle cx="19" cy="16" r="1.2" fill="#d9cfbd"/><circle cx="11" cy="21" r=".8" fill="#d9cfbd"/>
  </pattern>
  <pattern id="{prefix}rug" width="28" height="28" patternUnits="userSpaceOnUse">
    <rect width="28" height="28" fill="#dcd3c1"/>
    <path d="M14 3l11 11-11 11L3 14z" fill="none" stroke="#c1b59e" stroke-width="1.4"/>
    <circle cx="14" cy="14" r="2.2" fill="#c1b59e"/>
  </pattern>
  <pattern id="{prefix}hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="8" stroke="#9aa7b4" stroke-width="1"/>
  </pattern>
</defs>'''


# ---------------------------------------------------------------- floors & walls
def floor(prefix, x1, y1, x2, y2, kind="tile", op=1.0):
    return (f'<rect x="{f(X(x1))}" y="{f(Y(y1))}" width="{f((x2-x1)*S)}" height="{f((y2-y1)*S)}" '
            f'fill="url(#{prefix}{kind})" opacity="{op}"/>')


def block(x1, y1, x2, y2, fill, extra=""):
    return f'<rect x="{f(X(x1))}" y="{f(Y(y1))}" width="{f((x2-x1)*S)}" height="{f((y2-y1)*S)}" fill="{fill}" {extra}/>'


def wall_rect(x1, y1, x2, y2, color="#3a4553"):
    return (f'<rect x="{f(X(x1))}" y="{f(Y(y1))}" width="{f(max((x2-x1)*S,2.5))}" height="{f(max((y2-y1)*S,2.5))}" '
            f'fill="{color}" filter="url(#__P__ws)"/>')


def hwall(x1, x2, y, t=20, gaps=None, color="#3a4553"):
    """Horizontal wall band y..y+t from x1..x2 with gaps [(a,b),...]."""
    gaps = sorted(gaps or [])
    out, cur = [], x1
    for a, b in gaps:
        if a > cur:
            out.append(wall_rect(cur, y, a, y + t, color))
        cur = max(cur, b)
    if cur < x2:
        out.append(wall_rect(cur, y, x2, y + t, color))
    return "".join(out)


def vwall(y1, y2, x, t=20, gaps=None, color="#3a4553"):
    gaps = sorted(gaps or [])
    out, cur = [], y1
    for a, b in gaps:
        if a > cur:
            out.append(wall_rect(x, cur, x + t, a, color))
        cur = max(cur, b)
    if cur < y2:
        out.append(wall_rect(x, cur, x + t, y2, color))
    return "".join(out)


def column(x, y, size=26, color="#1d2530"):
    return (f'<rect x="{f(X(x)-size*S/2)}" y="{f(Y(y)-size*S/2)}" width="{f(size*S)}" height="{f(size*S)}" '
            f'fill="{color}" stroke="#4c5a68" stroke-width="1" filter="url(#__P__ws)"/>'
            f'<rect x="{f(X(x)-size*S/2+3)}" y="{f(Y(y)-size*S/2+3)}" width="{f(size*S-6)}" height="{f(size*S-6)}" fill="none" stroke="#647486" stroke-width=".8" opacity=".7"/>')


# ---------------------------------------------------------------- doors & windows
def door(prefix, hx, hy, r, a_open, a_closed, leaf_color=None, arc_color="#5e7183"):
    """Hinge at (hx,hy) cm, radius r cm, angles in degrees (0=right,90=down)."""
    Hx, Hy = X(hx), Y(hy)
    rp = r * S
    ao, ac = math.radians(a_open), math.radians(a_closed)
    p1 = (Hx + rp * math.cos(ao), Hy + rp * math.sin(ao))
    p2 = (Hx + rp * math.cos(ac), Hy + rp * math.sin(ac))
    # always sweep the short way from the open leaf to the closed position
    delta = ((a_closed - a_open + 180) % 360) - 180
    sweep = 1 if delta > 0 else 0
    large = 0
    lc = leaf_color or f"url(#{prefix}doorG)"
    pts1 = f"{f(p1[0])},{f(p1[1])}"
    pts2 = f"{f(p2[0])},{f(p2[1])}"
    return (f'<path d="M{f(Hx)},{f(Hy)} L{pts1} A{f(rp)},{f(rp)} 0 {large} {sweep} {pts2} Z" fill="#fff6e8" opacity=".42"/>'
            f'<path d="M{pts1} A{f(rp)},{f(rp)} 0 {large} {sweep} {pts2}" fill="none" stroke="{arc_color}" stroke-width="1.5" stroke-dasharray="5 3.5"/>'
            f'<line x1="{f(Hx)}" y1="{f(Hy)}" x2="{f(p1[0])}" y2="{f(p1[1])}" stroke="#5a3c22" stroke-width="6.4" stroke-linecap="round"/>'
            f'<line x1="{f(Hx)}" y1="{f(Hy)}" x2="{f(p1[0])}" y2="{f(p1[1])}" stroke="{lc}" stroke-width="4.2" stroke-linecap="round"/>'
            f'<line x1="{f(Hx + (p1[0]-Hx)*.18)}" y1="{f(Hy + (p1[1]-Hy)*.18)}" x2="{f(Hx + (p1[0]-Hx)*.82)}" y2="{f(Hy + (p1[1]-Hy)*.82)}" stroke="#e9c79f" stroke-width="1" opacity=".8"/>'
            f'<circle cx="{f(Hx)}" cy="{f(Hy)}" r="3.2" fill="#4a3220"/>')


def _glass_pane(prefix, x, y, w, h, cols=1, rows=1, frame="#4c4842"):
    """Glazed panel in px with mullions + reflection streak (used in plans)."""
    out = [f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="url(#{prefix}glass)"/>']
    # diagonal reflections
    cid = f"gc{int(x)}_{int(y)}"
    out.append(f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/></clipPath>')
    out.append(f'<g clip-path="url(#{cid})" opacity=".55"><polygon points="{f(x+w*.08)},{f(y)} {f(x+w*.28)},{f(y)} {f(x+w*.62)},{f(y+h)} {f(x+w*.42)},{f(y+h)}" fill="#ffffff"/>'
               f'<polygon points="{f(x+w*.68)},{f(y)} {f(x+w*.74)},{f(y)} {f(x+w*.46)},{f(y+h)} {f(x+w*.40)},{f(y+h)}" fill="#ffffff" opacity=".7"/></g>')
    # mullions
    for c in range(1, cols):
        xx = x + w * c / cols
        out.append(f'<line x1="{f(xx)}" y1="{f(y)}" x2="{f(xx)}" y2="{f(y+h)}" stroke="{frame}" stroke-width="2.6"/>')
    for r_ in range(1, rows):
        yy = y + h * r_ / rows
        out.append(f'<line x1="{f(x)}" y1="{f(yy)}" x2="{f(x+w)}" y2="{f(yy)}" stroke="{frame}" stroke-width="2.6"/>')
    out.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="{frame}" stroke-width="3.2"/>')
    return "".join(out)


def win_h(prefix, x1, x2, y, t=20, cols=1, frame="#55504a"):
    """Window in a horizontal wall band y..y+t (cm)."""
    ax, bx = X(x1), X(x2)
    top, bot = Y(y), Y(y + t)
    pad = 2.2
    out = [f'<rect x="{f(ax-2)}" y="{f(top-3)}" width="{f(bx-ax+4)}" height="{f(bot-top+6)}" fill="#fbf8f2"/>']
    out.append(_glass_pane(prefix, ax, top + pad, bx - ax, (bot - top) - 2 * pad, cols=cols, rows=1, frame=frame))
    # wall reveal lines / sill
    out.append(f'<line x1="{f(ax-4)}" y1="{f(top)}" x2="{f(ax-4)}" y2="{f(bot)}" stroke="#2c3743" stroke-width="2"/>')
    out.append(f'<line x1="{f(bx+4)}" y1="{f(top)}" x2="{f(bx+4)}" y2="{f(bot)}" stroke="#2c3743" stroke-width="2"/>')
    return "".join(out)


def win_v(prefix, x, y1, y2, t=20, cols=1, frame="#55504a"):
    """Window in a vertical wall band x..x+t (cm); cols along y."""
    ax, bx = X(x), X(x + t)
    top, bot = Y(y1), Y(y2)
    pad = 2.2
    out = [f'<rect x="{f(ax-3)}" y="{f(top-2)}" width="{f(bx-ax+6)}" height="{f(bot-top+4)}" fill="#fbf8f2"/>']
    out.append(_glass_pane(prefix, ax + pad, top, (bx - ax) - 2 * pad, bot - top, cols=1, rows=max(cols, 1), frame=frame))
    out.append(f'<line x1="{f(ax)}" y1="{f(top-4)}" x2="{f(bx)}" y2="{f(top-4)}" stroke="#2c3743" stroke-width="2"/>')
    out.append(f'<line x1="{f(ax)}" y1="{f(bot+4)}" x2="{f(bx)}" y2="{f(bot+4)}" stroke="#2c3743" stroke-width="2"/>')
    return "".join(out)


# ---------------------------------------------------------------- furniture
def duvet_colors(kind="teal"):
    return {
        "teal": ("#7ea6a8", "#5f878a", "#e9dcc3"),
        "blue": ("#7e97b8", "#5c7698", "#efe3cc"),
        "clay": ("#c58f73", "#a56f55", "#efe2c9"),
        "sage": ("#9aa98a", "#7b8c6c", "#f0e5cf"),
        "grey": ("#9aa4b0", "#7c8794", "#ece4d4"),
    }[kind]


def bed(prefix, cx, cy, w, l, orient="N", duvet="teal"):
    """Realistic top-view double bed. orient = side of headboard."""
    d1, d2, acc = duvet_colors(duvet)
    rot = {"N": 0, "E": 90, "S": 180, "W": 270}[orient]
    cxp, cyp = X(cx), Y(cy)
    wp, lp = w * S, l * S
    out = [f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">']
    # headboard
    out.append(f'<rect x="{f(-wp/2-7)}" y="{f(-lp/2-9)}" width="{f(wp+14)}" height="{f(11)}" rx="2.5" fill="#6c4a2f"/>')
    out.append(f'<rect x="{f(-wp/2-7)}" y="{f(-lp/2-9)}" width="{f(wp+14)}" height="{f(3.2)}" rx="1.5" fill="#8d6543"/>')
    # mattress
    out.append(f'<rect x="{f(-wp/2)}" y="{f(-lp/2)}" width="{f(wp)}" height="{f(lp)}" rx="5" fill="url(#{prefix}bedSheet)" stroke="#b9b1a3" stroke-width="1.2"/>')
    # duvet
    dy0 = -lp / 2 + lp * 0.27
    out.append(f'<rect x="{f(-wp/2+2)}" y="{f(dy0)}" width="{f(wp-4)}" height="{f(lp/2 - dy0 - 2)}" rx="4.5" fill="{d1}" stroke="{d2}" stroke-width="1.2"/>')
    out.append(f'<rect x="{f(-wp/2+2)}" y="{f(dy0)}" width="{f(wp-4)}" height="{f(12)}" rx="3" fill="{d2}" opacity=".85"/>')
    out.append(f'<path d="M{f(-wp/2+10)},{f(dy0+22)} Q0,{f(dy0+34)} {f(wp/2-10)},{f(dy0+24)}" fill="none" stroke="#ffffff" stroke-width="1.3" opacity=".45"/>')
    out.append(f'<line x1="{f(-wp/2+4)}" y1="{f(lp/2-14)}" x2="{f(wp/2-4)}" y2="{f(lp/2-14)}" stroke="{d2}" stroke-width="1" opacity=".6"/>')
    # pillows
    pw = wp * 0.40
    for sgn in (-1, 1):
        px = sgn * (wp * 0.235) - pw / 2
        out.append(f'<rect x="{f(px+1.4)}" y="{f(-lp/2+15)}" width="{f(pw)}" height="{f(31)}" rx="7" fill="#bdb3a1" opacity=".45"/>')
        out.append(f'<rect x="{f(px)}" y="{f(-lp/2+13)}" width="{f(pw)}" height="{f(31)}" rx="7" fill="#fdfbf4" stroke="#bdb2a0" stroke-width="1.3"/>')
        out.append(f'<rect x="{f(px+5)}" y="{f(-lp/2+19)}" width="{f(pw-10)}" height="{f(19)}" rx="5" fill="none" stroke="#d8cebc" stroke-width="1"/>')
    # accent cushion
    out.append(f'<rect x="{f(-16)}" y="{f(-lp/2+39)}" width="{f(32)}" height="{f(20)}" rx="5" fill="{acc}" stroke="#c9b590" stroke-width="1"/>')
    # fold
    out.append(f'<line x1="{f(-wp/2+3)}" y1="{f(dy0+3)}" x2="{f(wp/2-3)}" y2="{f(dy0+3)}" stroke="#ffffff" stroke-width="1.4" opacity=".6"/>')
    out.append('</g>')
    # nightstands + lamps at head corners
    return "".join(out)


def nightstand(prefix, cx, cy, size=34):
    cxp, cyp = X(cx), Y(cy)
    sp = size * S
    return (f'<g filter="url(#{prefix}fs)">'
            f'<rect x="{f(cxp-sp/2)}" y="{f(cyp-sp/2)}" width="{f(sp)}" height="{f(sp)}" rx="3" fill="#8a5f3c" stroke="#6b472a" stroke-width="1.2"/>'
            f'<rect x="{f(cxp-sp/2+4)}" y="{f(cyp-sp/2+4)}" width="{f(sp-8)}" height="{f(sp-8)}" rx="2" fill="#a57650" opacity=".7"/>'
            f'<circle cx="{f(cxp)}" cy="{f(cyp)}" r="{f(sp*0.27)}" fill="url(#{prefix}lampG)" stroke="#b08a4c" stroke-width="1"/>'
            f'<circle cx="{f(cxp)}" cy="{f(cyp)}" r="{f(sp*0.10)}" fill="#fff9e8"/></g>')


def add_bed(prefix, cx, cy, w, l, orient, duvet="teal", lamps=True):
    out = [bed(prefix, cx, cy, w, l, orient, duvet)]
    if lamps:
        # nightstands sit just outside head corners of the bed
        offw = w / 2 + 24
        offl = l / 2 - 18
        if orient == "N":
            pos = [(cx - offw, cy - offl), (cx + offw, cy - offl)]
        elif orient == "S":
            pos = [(cx - offw, cy + offl), (cx + offw, cy + offl)]
        elif orient == "E":
            pos = [(cx + offl, cy - offw), (cx + offl, cy + offw)]
        else:
            pos = [(cx - offl, cy - offw), (cx - offl, cy + offw)]
        for (a, b) in pos:
            out.append(nightstand(prefix, a, b))
    return "".join(out)


def rug(prefix, x1, y1, x2, y2, kind="rug", color="#c9d6d8", rx=6, op=.85):
    return (f'<rect x="{f(X(x1))}" y="{f(Y(y1))}" width="{f((x2-x1)*S)}" height="{f((y2-y1)*S)}" rx="{rx}" '
            f'fill="url(#{prefix}{kind})" stroke="#9fb0b6" stroke-width="1.4" opacity="{op}"/>')


def chair(prefix, cx, cy, w=40, d=42, rot=0, color="#7d5b3e", seat="#a67c54"):
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    return (f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">'
            f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="5" fill="{seat}" stroke="{color}" stroke-width="1.3"/>'
            f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp*0.26)}" rx="4" fill="{color}"/>'
            f'<rect x="{f(-wp/2+4)}" y="{f(-dp/2+dp*0.34)}" width="{f(wp-8)}" height="{f(dp*0.52)}" rx="3" fill="#ffffff" opacity=".14"/>'
            f'</g>')


def dining_set(prefix, cx, cy, length=185, width=96, rot=0, chairs=8):
    """Long capsule dining table; rot=0 means long axis vertical (chairs left/right)."""
    cxp, cyp = X(cx), Y(cy)
    lp, wp = length * S, width * S
    out = [f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})">']
    # shadow
    out.append(f'<rect x="{f(-wp/2)}" y="{f(-lp/2)}" width="{f(wp)}" height="{f(lp)}" rx="{f(wp/2)}" fill="url(#{prefix}tableG)" filter="url(#{prefix}fs)"/>')
    out.append(f'<rect x="{f(-wp/2+6)}" y="{f(-lp/2+6)}" width="{f(wp-12)}" height="{f(lp-12)}" rx="{f(wp/2-6)}" fill="none" stroke="#e4c095" stroke-width="1.5" opacity=".55"/>')
    # centre runner / glass decor
    out.append(f'<rect x="{f(-7)}" y="{f(-lp/2+26)}" width="{f(14)}" height="{f(lp-52)}" rx="7" fill="#e9e2d2" stroke="#cbbd9f" stroke-width="1" opacity=".9"/>')
    out.append(f'<rect x="{f(-2.5)}" y="{f(-lp/2+38)}" width="{f(5)}" height="{f(lp-76)}" rx="2.5" fill="#9fc4cf" opacity=".85"/>')
    out.append('</g>')
    # chairs (3 each long side + 1 each end)
    for i in range(3):
        yy = cy + (i - 1) * (length * 0.27)
        out.append(chair(prefix, cx - width / 2 - 17, yy, 40, 40, 270 if rot == 0 else 180))
        out.append(chair(prefix, cx + width / 2 + 17, yy, 40, 40, 90 if rot == 0 else 0))
    out.append(chair(prefix, cx, cy - length / 2 - 16, 40, 40, 0 if rot == 0 else 90))
    out.append(chair(prefix, cx, cy + length / 2 + 16, 40, 40, 180 if rot == 0 else 270))
    return "".join(out)


def sofa(prefix, x, y, w, d, rot=0, seats=3, color="#7f8fa0", cushion="#96a6b6"):
    """Sofa drawn in local coords with back at top; (x,y) = top-left cm before rotation about centre."""
    cx, cy = x + w / 2, y + d / 2
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    out = [f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">']
    out.append(f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="7" fill="{color}"/>')
    out.append(f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp*0.34)}" rx="7" fill="{color}" stroke="#5f6e7d" stroke-width="1.2"/>')
    # arm rests
    out.append(f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp*0.085)}" height="{f(dp)}" rx="5" fill="{color}" stroke="#5f6e7d" stroke-width="1.2"/>')
    out.append(f'<rect x="{f(wp/2-wp*0.085)}" y="{f(-dp/2)}" width="{f(wp*0.085)}" height="{f(dp)}" rx="5" fill="{color}" stroke="#5f6e7d" stroke-width="1.2"/>')
    sw = (wp * 0.83) / seats
    for i in range(seats):
        sx = -wp * 0.415 + i * sw
        out.append(f'<rect x="{f(sx+3)}" y="{f(-dp/2+dp*0.26)}" width="{f(sw-6)}" height="{f(dp*0.66)}" rx="5" fill="{cushion}" stroke="#61707f" stroke-width="1"/>')
        out.append(f'<line x1="{f(sx+5)}" y1="{f(-dp/2+dp*0.34)}" x2="{f(sx+sw-5)}" y2="{f(-dp/2+dp*0.34)}" stroke="#ffffff" stroke-width="1" opacity=".28"/>')
    out.append('</g>')
    return "".join(out)


def armchair(prefix, x, y, w=66, d=64, rot=0, color="#8796a6", cushion="#a2b1c0"):
    return sofa(prefix, x, y, w, d, rot=rot, seats=1, color=color, cushion=cushion)


def coffee_table(prefix, cx, cy, w=100, d=52, rot=0):
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    return (f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">'
            f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="8" fill="#8a5f3a"/>'
            f'<rect x="{f(-wp/2+6)}" y="{f(-dp/2+6)}" width="{f(wp-12)}" height="{f(dp-12)}" rx="5" fill="#cfe6ee" stroke="#a9c4ce" stroke-width="1.4"/>'
            f'<polygon points="{f(-wp/2+14)},{f(-dp/2+8)} {f(-wp/2+34)},{f(-dp/2+8)} {f(-wp/2+10)},{f(dp/2-10)} {f(-wp/2-2)},{f(dp/2-10)}" fill="#ffffff" opacity=".35"/>'
            f'<rect x="{f(-16)}" y="{f(-8)}" width="{f(32)}" height="{f(16)}" rx="3" fill="#b98b5e" opacity=".85"/>'
            f'</g>')


def side_table(prefix, cx, cy, size=38):
    return nightstand(prefix, cx, cy, size=size)


def wc(prefix, cx, cy, rot=0):
    cxp, cyp = X(cx), Y(cy)
    return (f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">'
            f'<rect x="-21" y="-30" width="42" height="17" rx="4" fill="#f8fafb" stroke="#8fa1ad" stroke-width="1.4"/>'
            f'<path d="M-15,-11 C-18,10 -12,28 0,32 C12,28 18,10 15,-11 Z" fill="#ffffff" stroke="#8fa1ad" stroke-width="1.5"/>'
            f'<ellipse cx="0" cy="4" rx="9" ry="15" fill="#d9e9f1" stroke="#9db4c2" stroke-width="1.2"/>'
            f'<circle cx="0" cy="31" r="2.4" fill="#7f95a5"/>'
            f'</g>')


def basin(prefix, cx, cy, w=52, d=38, counter=True):
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    out = []
    if counter:
        out.append(f'<rect x="{f(cxp-wp/2-7)}" y="{f(cyp-dp/2-5)}" width="{f(wp+14)}" height="{f(dp+10)}" rx="3" fill="#c9b79a" stroke="#9e8b6d" stroke-width="1.2" filter="url(#{prefix}fs)"/>')
    out.append(f'<rect x="{f(cxp-wp/2)}" y="{f(cyp-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="7" fill="#ffffff" stroke="#8fa1ad" stroke-width="1.5"/>')
    out.append(f'<rect x="{f(cxp-wp/2+6)}" y="{f(cyp-dp/2+5)}" width="{f(wp-12)}" height="{f(dp-10)}" rx="5" fill="#dcecf3" stroke="#a7bcc8" stroke-width="1"/>')
    out.append(f'<circle cx="{f(cxp)}" cy="{f(cyp+dp*0.12)}" r="3.4" fill="#6f8494"/>')
    out.append(f'<path d="M{f(cxp)},{f(cyp-dp/2-2)} l0,-8" stroke="#7e8f9e" stroke-width="3" stroke-linecap="round"/>')
    return "".join(out)


def shower(prefix, x, y, size=66):
    xp, yp, sp = X(x), Y(y), size * S
    return (f'<g>'
            f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(sp)}" height="{f(sp)}" rx="3" fill="#e8f3f6" stroke="#7f98a6" stroke-width="2.4" filter="url(#{prefix}fs)"/>'
            f'<rect x="{f(xp+5)}" y="{f(yp+5)}" width="{f(sp-10)}" height="{f(sp-10)}" rx="2" fill="none" stroke="#a9c3ce" stroke-width="1.2"/>'
            f'<line x1="{f(xp+6)}" y1="{f(yp+6)}" x2="{f(xp+sp-6)}" y2="{f(yp+sp-6)}" stroke="#8fa9b6" stroke-width="2"/>'
            f'<line x1="{f(xp+sp-6)}" y1="{f(yp+6)}" x2="{f(xp+6)}" y2="{f(yp+sp-6)}" stroke="#8fa9b6" stroke-width="2"/>'
            f'<circle cx="{f(xp+sp/2)}" cy="{f(yp+sp/2)}" r="5" fill="#ffffff" stroke="#7f98a6" stroke-width="1.6"/>'
            f'<circle cx="{f(xp+sp*0.28)}" cy="{f(yp+sp*0.28)}" r="2.2" fill="#8fa9b6"/>'
            f'</g>')


def bathtub(prefix, x1, y1, x2, y2):
    xp, yp = X(x1), Y(y1)
    wp, hp = (x2 - x1) * S, (y2 - y1) * S
    return (f'<g filter="url(#{prefix}fs)">'
            f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" rx="10" fill="#f6fbfc" stroke="#8297a4" stroke-width="2.6"/>'
            f'<rect x="{f(xp+9)}" y="{f(yp+9)}" width="{f(wp-18)}" height="{f(hp-18)}" rx="28" fill="#d6e9f0" stroke="#9bb5c2" stroke-width="1.6"/>'
            f'<path d="M{f(xp+28)},{f(yp+hp*0.36)} C{f(xp+wp*0.2)},{f(yp+hp*0.2)} {f(xp+wp*0.8)},{f(yp+hp*0.24)} {f(xp+wp-24)},{f(yp+hp*0.38)}" fill="none" stroke="#ffffff" stroke-width="2.4" opacity=".7"/>'
            f'<circle cx="{f(xp+wp/2)}" cy="{f(yp+hp/2)}" r="4.5" fill="#7e95a3"/>'
            f'<path d="M{f(xp+wp*0.28)},{f(yp+hp*0.18)} l0,7 M{f(xp+wp*0.28-5)},{f(yp+hp*0.18-2)} l10,0" stroke="#7e8f9e" stroke-width="3.2" stroke-linecap="round"/>'
            f'</g>')


def kitchen_counter(prefix, x1, y1, x2, y2, vertical=True):
    """Base cabinet run with worktop."""
    xp, yp = X(x1), Y(y1)
    wp, hp = (x2 - x1) * S, (y2 - y1) * S
    out = [f'<g filter="url(#{prefix}fs)">']
    out.append(f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" rx="3" fill="#d9cbb4" stroke="#a4927a" stroke-width="1.6"/>')
    if vertical:
        n = max(1, int((y2 - y1) // 60))
        for i in range(1, n):
            yy = yp + hp * i / n
            out.append(f'<line x1="{f(xp+3)}" y1="{f(yy)}" x2="{f(xp+wp-3)}" y2="{f(yy)}" stroke="#b5a288" stroke-width="1.2"/>')
        out.append(f'<rect x="{f(xp+3)}" y="{f(yp+3)}" width="{f(wp*0.3)}" height="{f(hp-6)}" fill="#e7dcc9" opacity=".65"/>')
    else:
        n = max(1, int((x2 - x1) // 60))
        for i in range(1, n):
            xx = xp + wp * i / n
            out.append(f'<line x1="{f(xx)}" y1="{f(yp+3)}" x2="{f(xx)}" y2="{f(yp+hp-3)}" stroke="#b5a288" stroke-width="1.2"/>')
        out.append(f'<rect x="{f(xp+3)}" y="{f(yp+3)}" width="{f(wp-6)}" height="{f(hp*0.3)}" fill="#e7dcc9" opacity=".65"/>')
    out.append(f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" rx="3" fill="none" stroke="#8e7d66" stroke-width="2"/>')
    out.append('</g>')
    return "".join(out)


def sink_double(prefix, cx, cy, w=70, d=44, rot=0):
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    return (f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">'
            f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="4" fill="#b9c6cd" stroke="#7f909c" stroke-width="1.6"/>'
            f'<rect x="{f(-wp/2+5)}" y="{f(-dp/2+5)}" width="{f(wp*0.44)}" height="{f(dp-10)}" rx="4" fill="#eef5f8" stroke="#8fa1ad" stroke-width="1.3"/>'
            f'<rect x="{f(wp/2-5-wp*0.44)}" y="{f(-dp/2+5)}" width="{f(wp*0.44)}" height="{f(dp-10)}" rx="4" fill="#eef5f8" stroke="#8fa1ad" stroke-width="1.3"/>'
            f'<circle cx="{f(-wp*0.22)}" cy="0" r="3.4" fill="#7e909c"/><circle cx="{f(wp*0.22)}" cy="0" r="3.4" fill="#7e909c"/>'
            f'<path d="M0,{f(-dp/2-6)} l0,10 M-7,{f(-dp/2-6)} l14,0" stroke="#66798a" stroke-width="3" stroke-linecap="round"/>'
            f'</g>')


def hob(prefix, cx, cy, w=56, d=76, rot=0):
    cxp, cyp = X(cx), Y(cy)
    wp, dp = w * S, d * S
    out = [f'<g transform="translate({f(cxp)},{f(cyp)}) rotate({rot})" filter="url(#{prefix}fs)">',
           f'<rect x="{f(-wp/2)}" y="{f(-dp/2)}" width="{f(wp)}" height="{f(dp)}" rx="4" fill="#2f3338" stroke="#15181b" stroke-width="2"/>']
    for ix in (-1, 1):
        for iy in (-1, 1):
            out.append(f'<circle cx="{f(ix*wp*0.24)}" cy="{f(iy*dp*0.24)}" r="{f(min(wp,dp)*0.17)}" fill="none" stroke="#aab3ba" stroke-width="2.2"/>')
            out.append(f'<circle cx="{f(ix*wp*0.24)}" cy="{f(iy*dp*0.24)}" r="{f(min(wp,dp)*0.06)}" fill="#8d969d"/>')
    out.append('</g>')
    return "".join(out)


def fridge_x(prefix, x1, y1, x2, y2, label=""):
    xp, yp = X(x1), Y(y1)
    wp, hp = (x2 - x1) * S, (y2 - y1) * S
    s = (f'<g filter="url(#{prefix}fs)"><rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" rx="4" fill="#e7e2d8" stroke="#8f8574" stroke-width="2"/>'
         f'<line x1="{f(xp+6)}" y1="{f(yp+6)}" x2="{f(xp+wp-6)}" y2="{f(yp+hp-6)}" stroke="#a89d8b" stroke-width="1.6"/>'
         f'<line x1="{f(xp+wp-6)}" y1="{f(yp+6)}" x2="{f(xp+6)}" y2="{f(yp+hp-6)}" stroke="#a89d8b" stroke-width="1.6"/></g>')
    if label:
        s += f'<text x="{f(xp+wp/2)}" y="{f(yp+hp/2+4)}" font-size="11" font-family="{FONT}" font-weight="700" fill="#6b5f4f" text-anchor="middle">{label}</text>'
    return s


def tv_console(prefix, x1, y1, x2, y2, decor=True):
    xp, yp = X(x1), Y(y1)
    wp, hp = (x2 - x1) * S, (y2 - y1) * S
    s = (f'<g filter="url(#{prefix}fs)"><rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" rx="4" fill="#8a6242" stroke="#5f4229" stroke-width="1.4"/>'
         f'<rect x="{f(xp+5)}" y="{f(yp+4)}" width="{f(wp-10)}" height="{f(hp-8)}" rx="2" fill="#a97c57" opacity=".7"/></g>')
    # slim TV screen on wall side
    s += f'<rect x="{f(xp+wp*0.18)}" y="{f(yp+hp*0.34)}" width="{f(wp*0.64)}" height="{f(hp*0.3)}" rx="2" fill="#1c232b"/>'
    return s


def plant(prefix, cx, cy, r=26, pot="#b07a55", leaf="#5f8f68"):
    cxp, cyp = X(cx), Y(cy)
    out = [f'<g filter="url(#{prefix}fs)">']
    out.append(f'<circle cx="{f(cxp)}" cy="{f(cyp)}" r="{f(r)}" fill="#cdbca0" stroke="#a79272" stroke-width="1.3"/>')
    random.seed(int(cx * 7 + cy))
    for i in range(7):
        a = i * math.tau / 7 + random.random() * .5
        rr = r * (0.42 + random.random() * 0.22)
        lx, ly = cxp + math.cos(a) * rr, cyp + math.sin(a) * rr
        out.append(f'<ellipse cx="{f(lx)}" cy="{f(ly)}" rx="{f(r*0.34)}" ry="{f(r*0.2)}" transform="rotate({int(math.degrees(a))} {f(lx)} {f(ly)})" fill="{leaf}" stroke="#456b4e" stroke-width="1" opacity=".92"/>')
    out.append(f'<circle cx="{f(cxp)}" cy="{f(cyp)}" r="{f(r*0.16)}" fill="#3f6448"/>')
    out.append('</g>')
    return "".join(out)


# ---------------------------------------------------------------- stairs
def stairs_u(prefix, x, y, w, h, tread=28, arrow="down"):
    """U-shaped dog-leg stair with winders at top, curved centre well."""
    xp, yp, wp, hp = X(x), Y(y), w * S, h * S
    out = [f'<g>']
    # stair floor
    out.append(f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" fill="#eae5da"/>')
    out.append(f'<rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" fill="url(#{prefix}stone)"/>')
    gap = 0.17 * w  # centre well width in cm
    fw = (w - gap - 12) / 2  # flight width cm
    lx = x + 4
    rx = x + 4 + fw + gap
    y0 = y + h * 0.30            # start of straight flight
    ytop = y + h * 0.10          # winder hub y
    # tread lines
    yy = y + h - 6
    while yy > y0:
        out.append(f'<line x1="{f(X(lx))}" y1="{f(Y(yy))}" x2="{f(X(lx+fw))}" y2="{f(Y(yy))}" stroke="#59636e" stroke-width="1.5"/>')
        out.append(f'<line x1="{f(X(rx))}" y1="{f(Y(yy))}" x2="{f(X(rx+fw))}" y2="{f(Y(yy))}" stroke="#59636e" stroke-width="1.5"/>')
        yy -= tread
    # winders: hub centre top-ish
    hub = (x + w / 2, y + h * 0.27)
    out.append(f'<line x1="{f(X(lx))}" y1="{f(Y(ytop))}" x2="{f(X(hub[0]))}" y2="{f(Y(hub[1]))}" stroke="#59636e" stroke-width="1.5"/>')
    pts_left = [(x + 4, y + 4), (x + 4 + fw * 0.55, y + 4), (x + 4 + fw * 0.55 + gap * .0, y + h * 0.06 + 30)]
    # radiating winder lines on both sides
    out.append(f'<line x1="{f(X(lx))}" y1="{f(Y(ytop+14))}" x2="{f(X(hub[0]))}" y2="{f(Y(hub[1]))}" stroke="#59636e" stroke-width="1.4"/>')
    for fx1_, fy1_ in [(lx, y + 5), (lx + fw, y + 5)]:
        out.append(f'<line x1="{f(X(hub[0]))}" y1="{f(Y(hub[1]))}" x2="{f(X(fx1_))}" y2="{f(Y(fy1_))}" stroke="#59636e" stroke-width="1.4"/>')
    for fx1_, fy1_ in [(rx + fw, y + 5), (rx, y + 5)]:
        out.append(f'<line x1="{f(X(hub[0]))}" y1="{f(Y(hub[1]))}" x2="{f(X(fx1_))}" y2="{f(Y(fy1_))}" stroke="#59636e" stroke-width="1.4"/>')
    out.append(f'<line x1="{f(X(rx))}" y1="{f(Y(ytop))}" x2="{f(X(hub[0]))}" y2="{f(Y(hub[1]))}" stroke="#59636e" stroke-width="1.5"/>')
    # centre well (curved-top capsule)
    cx1, cx2 = x + 4 + fw, x + 4 + fw + gap
    out.append(f'<path d="M{f(X(cx1))},{f(Y(y + h - 6))} L{f(X(cx1))},{f(Y(y + h*0.26))} Q{f(X(cx1))},{f(Y(y + h*0.16))} {f(X((cx1+cx2)/2))},{f(Y(y + h*0.16))} Q{f(X(cx2))},{f(Y(y + h*0.16))} {f(X(cx2))},{f(Y(y + h*0.26))} L{f(X(cx2))},{f(Y(y + h - 6))} Z" fill="#dfd8ca" stroke="#34404c" stroke-width="5"/>')
    out.append(f'<path d="M{f(X(cx1))},{f(Y(y + h - 6))} L{f(X(cx1))},{f(Y(y + h*0.26))} Q{f(X(cx1))},{f(Y(y + h*0.16))} {f(X((cx1+cx2)/2))},{f(Y(y + h*0.16))} Q{f(X(cx2))},{f(Y(y + h*0.16))} {f(X(cx2))},{f(Y(y + h*0.26))} L{f(X(cx2))},{f(Y(y + h - 6))}" fill="none" stroke="#f6f2e9" stroke-width="1.6"/>')
    # arrow on right flight
    ax_ = X(rx + fw / 2)
    out.append(f'<line x1="{f(ax_)}" y1="{f(Y(y0+14))}" x2="{f(ax_)}" y2="{f(Y(y + h - 26))}" stroke="#2f3a45" stroke-width="2.4"/>')
    out.append(f'<polygon points="{f(ax_-8)},{f(Y(y+h-38))} {f(ax_+8)},{f(Y(y+h-38))} {f(ax_)},{f(Y(y+h-20))}" fill="#2f3a45"/>')
    out.append(f'<text x="{f(X(x + w/2))}" y="{f(Y(y + h + 9))}" font-size="13" font-family="{FONT}" font-weight="700" fill="#3c4a58" text-anchor="middle" letter-spacing="1">UP</text>')
    out.append('</g>')
    return "".join(out)


def stair_void(prefix, x1, y1, x2, y2, label="STAIR WELL"):
    xp, yp, wp, hp = X(x1), Y(y1), (x2 - x1) * S, (y2 - y1) * S
    return (f'<g><rect x="{f(xp)}" y="{f(yp)}" width="{f(wp)}" height="{f(hp)}" fill="#e9e4d8" stroke="#3a4553" stroke-width="5"/>'
            f'<line x1="{f(xp+4)}" y1="{f(yp+4)}" x2="{f(xp+wp-4)}" y2="{f(yp+hp-4)}" stroke="#6d7b89" stroke-width="2"/>'
            f'<line x1="{f(xp+wp-4)}" y1="{f(yp+4)}" x2="{f(xp+4)}" y2="{f(yp+hp-4)}" stroke="#6d7b89" stroke-width="2"/>'
            f'<rect x="{f(xp+wp*0.12)}" y="{f(yp+hp*0.5-12)}" width="{f(wp*0.76)}" height="24" rx="5" fill="#fffdf7" opacity=".85"/>'
            f'<text x="{f(xp+wp/2)}" y="{f(yp+hp*0.5+4)}" font-size="12" font-family="{FONT}" font-weight="700" fill="#3c4a58" text-anchor="middle" letter-spacing="1.2">{label}</text></g>')


# ---------------------------------------------------------------- bay window
def bay_window_left(prefix, x_wall, y1, y2, depth=24, inset=10):
    """3-facet bow window protruding to the left of the wall face at x_wall (cm)."""
    ys = y1 + (y2 - y1) * 0.26
    ye = y2 - (y2 - y1) * 0.26
    p = [(x_wall + 6, y1), (x_wall - depth + 8, ys), (x_wall - depth + 8, ye), (x_wall + 6, y2)]
    poly = " ".join(f"{f(X(a))},{f(Y(b))}" for a, b in p)
    pts_px = [(X(a), Y(b)) for a, b in p]
    out = [f'<polygon points="{poly}" fill="#e9e4d8" stroke="#3a4553" stroke-width="5" filter="url(#{prefix}ws)"/>']
    # glazing lines along the 3 facets
    facets = [(p[0], p[1]), (p[1], p[2]), (p[2], p[3])]
    for i, ((ax, ay), (bx, by)) in enumerate(facets):
        # inset facet
        vx, vy = bx - ax, by - ay
        L = math.hypot(vx, vy)
        ux, uy = vx / L, vy / L
        nx, ny = -uy, ux
        if i == 0:
            nx, ny = -nx, -ny
        # draw glass line inside
        ox, oy = ax + nx * 5, ay + ny * 5
        if i == 1:
            ox, oy = ax + 5 * (1 if True else 0), ay
        gx1, gy1 = X(ox + ux * L * 0.12), Y(oy + uy * L * 0.12)
        gx2, gy2 = X(ox + ux * L * 0.88), Y(oy + uy * L * 0.88)
        out.append(f'<line x1="{f(gx1)}" y1="{f(gy1)}" x2="{f(gx2)}" y2="{f(gy2)}" stroke="url(#{prefix}glass)" stroke-width="7" stroke-linecap="round"/>')
        out.append(f'<line x1="{f(gx1)}" y1="{f(gy1)}" x2="{f(gx2)}" y2="{f(gy2)}" stroke="#f7f4ec" stroke-width="2" stroke-linecap="round"/>')
        mx, my = (gx1 + gx2) / 2, (gy1 + gy2) / 2
        out.append(f'<line x1="{f(gx1)}" y1="{f(gy1)}" x2="{f(mx)}" y2="{f(my)}" stroke="#55504a" stroke-width="2.6"/>')
    return "".join(out)


# ---------------------------------------------------------------- labels & dimensions
def label(prefix, cmx, cmy, lines, size=16, color="#26323f", rot=0, weight=700, spacing=1.6, sub=False):
    xp, yp = X(cmx), Y(cmy)
    out = [f'<g class="tog-labels" transform="translate({f(xp)},{f(yp)}) rotate({rot})">']
    n = len(lines)
    lh = size * 1.25
    for i, ln in enumerate(lines):
        if i == 0:
            fs, fw, col, ls = size, weight, color, spacing
        else:
            fs, fw, col, ls = max(10, size * 0.68), 600, "#55636f", 1.0
        yy = (i - (n - 1) / 2) * lh + fs * 0.34
        out.append(f'<text x="0" y="{f(yy)}" font-family="{FONT}" font-size="{fs}" font-weight="{fw}" fill="{col}" text-anchor="middle" letter-spacing="{ls}" paint-order="stroke" stroke="#fffdf8" stroke-width="2.6" stroke-opacity=".72">{esc(ln)}</text>')
    out.append('</g>')
    return "".join(out)


def dim_h(prefix, x1, x2, y_cm, text, ext_from=None, text_dy=-6, size=12.5, color="#3d4c5b"):
    ax, bx, yy = X(x1), X(x2), Y(y_cm)
    out = []
    if ext_from is not None:
        ey = Y(ext_from)
        s = 1 if yy > ey else -1
        out.append(f'<line x1="{f(ax)}" y1="{f(ey)}" x2="{f(ax)}" y2="{f(yy+s*8)}" stroke="{color}" stroke-width=".8" opacity=".7"/>')
        out.append(f'<line x1="{f(bx)}" y1="{f(ey)}" x2="{f(bx)}" y2="{f(yy+s*8)}" stroke="{color}" stroke-width=".8" opacity=".7"/>')
    out.append(f'<line x1="{f(ax-5)}" y1="{f(yy)}" x2="{f(bx+5)}" y2="{f(yy)}" stroke="{color}" stroke-width="1"/>')
    for xx in (ax, bx):
        out.append(f'<line x1="{f(xx-4)}" y1="{f(yy+4)}" x2="{f(xx+4)}" y2="{f(yy-4)}" stroke="#26323f" stroke-width="2"/>')
    out.append(f'<text x="{f((ax+bx)/2)}" y="{f(yy+text_dy)}" font-family="{FONT}" font-size="{size}" font-weight="600" fill="#2f3d4b" text-anchor="middle">{esc(text)}</text>')
    return "".join(out)


def dim_v(prefix, y1, y2, x_cm, text, ext_from=None, size=12.5, color="#3d4c5b"):
    ax, bx, xx = Y(y1), Y(y2), X(x_cm)
    out = []
    if ext_from is not None:
        ex = X(ext_from)
        s = 1 if xx > ex else -1
        out.append(f'<line x1="{f(ex)}" y1="{f(ax)}" x2="{f(xx+s*8)}" y2="{f(ax)}" stroke="{color}" stroke-width=".8" opacity=".7"/>')
        out.append(f'<line x1="{f(ex)}" y1="{f(bx)}" x2="{f(xx+s*8)}" y2="{f(bx)}" stroke="{color}" stroke-width=".8" opacity=".7"/>')
    out.append(f'<line x1="{f(xx)}" y1="{f(ax-5)}" x2="{f(xx)}" y2="{f(bx+5)}" stroke="{color}" stroke-width="1"/>')
    for yy in (ax, bx):
        out.append(f'<line x1="{f(xx-4)}" y1="{f(yy+4)}" x2="{f(xx+4)}" y2="{f(yy-4)}" stroke="#26323f" stroke-width="2"/>')
    out.append(f'<text x="{f(xx-7)}" y="{f((ax+bx)/2)}" transform="rotate(-90 {f(xx-7)} {f((ax+bx)/2)})" font-family="{FONT}" font-size="{size}" font-weight="600" fill="#2f3d4b" text-anchor="middle">{esc(text)}</text>')
    return "".join(out)


def sheet_frame(prefix, title, subtitle, number, floors_note, legend):
    """Paper background, border, title block, north arrow, scale bar."""
    out = []
    out.append(f'<rect width="{W}" height="{H}" fill="#f4efe4"/>')
    out.append(f'<rect x="18" y="18" width="{W-36}" height="{H-36}" fill="url(#{prefix}paperG)" stroke="#b9ad97" stroke-width="1.6"/>')
    out.append(f'<rect x="28" y="28" width="{W-56}" height="{H-56}" fill="none" stroke="#cfc4b1" stroke-width="1"/>')
    # corner ticks
    for (cx_, cy_, dx, dy) in [(28, 28, 1, 1), (W-28, 28, -1, 1), (28, H-28, 1, -1), (W-28, H-28, -1, -1)]:
        out.append(f'<path d="M{cx_} {cy_+dy*26} V{cy_} H{cx_+dx*26}" fill="none" stroke="#7f8c99" stroke-width="2.4"/>')
    # North arrow top-right
    nx, ny = W - 108, 108
    out.append(f'<g transform="translate({nx},{ny})"><circle r="38" fill="#fffdf8" stroke="#7f8c99" stroke-width="1.6"/>'
               f'<circle r="31" fill="none" stroke="#c5bcaa" stroke-width="1" stroke-dasharray="2 4"/>'
               f'<polygon points="0,-30 9,8 0,1 -9,8" fill="#2e3b48"/><polygon points="0,-30 9,8 0,1" fill="#5c6e7f"/>'
               f'<text x="0" y="-44" font-family="{SERIF}" font-size="17" font-weight="700" fill="#2e3b48" text-anchor="middle">N</text></g>')
    # title block bottom-left
    tx, ty, tw, th = 62, H - 148, 780, 104
    out.append(f'<g><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#fffdf7" stroke="#b9ad97" stroke-width="1.4"/>'
               f'<rect x="{tx}" y="{ty}" width="8" height="{th}" fill="#3f5d6b"/>'
               f'<text x="{tx+26}" y="{ty+36}" font-family="{SERIF}" font-size="26" font-weight="700" fill="#24313d" letter-spacing="1.2">{esc(title)}</text>'
               f'<text x="{tx+26}" y="{ty+60}" font-family="{FONT}" font-size="13.5" font-weight="600" fill="#54626f" letter-spacing="1.4">{esc(subtitle)}</text>'
               f'<line x1="{tx+26}" y1="{ty+72}" x2="{tx+tw-24}" y2="{ty+72}" stroke="#d3c9b7" stroke-width="1"/>'
               f'<text x="{tx+26}" y="{ty+92}" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#5d6b78">{esc(floors_note)}</text>'
               f'<text x="{tx+tw-24}" y="{ty+92}" font-family="{FONT}" font-size="13" font-weight="700" fill="#2f3d4b" text-anchor="end" letter-spacing="1.4">SC 1:100</text>'
               f'<text x="{tx+tw-24}" y="{ty+34}" font-family="{SERIF}" font-size="19" font-weight="700" fill="#3f5d6b" text-anchor="end">No. {esc(number)}</text></g>')
    # legend bottom-right
    lx, ly = W - 650, H - 136
    out.append(f'<g><rect x="{lx}" y="{ly}" width="588" height="86" rx="4" fill="#fffdf7" stroke="#c9bfad" stroke-width="1.2"/>')
    out.append(f'<text x="{lx+16}" y="{ly+22}" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#6a7784" letter-spacing="1.6">FINISH LEGEND</text>')
    for i, (kind, name) in enumerate(legend):
        cx_ = lx + 20 + i * 143
        cy_ = ly + 48
        out.append(f'<rect x="{cx_}" y="{cy_}" width="24" height="24" rx="2" fill="url(#{prefix}{kind})" stroke="#9a8f7d" stroke-width="1"/>')
        out.append(f'<text x="{cx_+31}" y="{cy_+11}" font-family="{FONT}" font-size="11" font-weight="700" fill="#33414e">{esc(name[0])}</text>')
        out.append(f'<text x="{cx_+31}" y="{cy_+24}" font-family="{FONT}" font-size="9.5" font-weight="500" fill="#77838f">{esc(name[1])}</text>')
    out.append('</g>')
    return "".join(out)


def paper_defs(prefix):
    return (f'<linearGradient id="{prefix}paperG" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#fbf7ef"/><stop offset=".55" stop-color="#f6f1e6"/><stop offset="1" stop-color="#efe8da"/></linearGradient>'
            f'<filter id="{prefix}pnoise" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="7" result="n"/>'
            f'<feColorMatrix in="n" type="matrix" values="0 0 0 0 .55  0 0 0 0 .5  0 0 0 0 .42  0 0 0 .05 0"/></filter>')


def wrap_svg(prefix, inner, defs_extra=""):
    body = inner.replace("__P__", prefix)
    defs_extra = defs_extra.replace("__P__", prefix)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Realistic architectural floor plan">'
            f'<defs>{defs_extra}</defs>{base_defs(prefix)}{paper_defs(prefix)}{body}</svg>')


def paper_overlay():
    return f'<rect x="30" y="30" width="{W-60}" height="{H-60}" filter="url(#__P__pnoise)" opacity=".55" pointer-events="none"/>'
