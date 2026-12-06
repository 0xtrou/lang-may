"""Roof tile proto for the nhà roof (one part, instanced everywhere), shared by assemble_nha.py and tile_proto.py.

Frame of a tile before any roof pitch: x across the tile, z along the slope (z = 0 is the free lower end that faces the eave),
y = normal, pointing away from the deck.  All sizes in metres, taken from the concept eave crop:
  width W 0.072; convex across the width (arch height 0.12 W); thickness 0.09 W; lower corners rounded with radius 0.17 W;
  a rolled lip along the lower edge made as a tube (round section, 0.12 W tall in view).
"""
import math, os
S = float(os.environ.get('NHA_TS', '1.85'))        # length / thickness size factor of the tile part
SW = float(os.environ.get('NHA_TW', '1.40'))       # width size factor: concept eave row pitch 42-45 px = about 25 tiles per row (r23 count of 19 was wrong; r28 recount)
        # uniform size factor of the tile part (concept: ~19 tiles per row, ~7-8 rows on the front slope; r22 had ~36 x 14)

WT = 0.072 * SW * float(os.environ.get('NHA_WSHR', '0.925'))   # tile width (the column pitch is set by the assembler, so a smaller width leaves a joint between neighbours)                 # tile width
ARCH = float(os.environ.get('NHA_ARCH', '0.003')) * SW              # arch height across the width (0.12 W)
THICK = 0.0085 * S             # shell thickness (0.09 W)
RC = float(os.environ.get('NHA_RC', '0.020')) * SW                # lower corner radius (0.17 W)
LIP_R = 0.0066 * SW             # radius of the rolled lip (diameter 0.12 W)
LEN = 0.105 * S                # tile length along the slope
N_ARC = 32
SIGN = -1.0                # profile y flips under rot(0,0,-90): -1 gives a convex (bulged) visible top, +1 gave a trough


def rpath(sx, rc, zb, zt, n=8):
    """polyline down the left side, round the lower-left corner, along the flat free end, round the lower-right corner, up the right side"""
    pts = [(-sx, zt), (-sx, zb + rc)]
    for i in range(1, n):
        th = math.pi + (math.pi / 2) * i / n
        pts.append((-sx + rc + rc * math.cos(th), zb + rc + rc * math.sin(th)))
    pts.append((-sx + rc, zb))
    pts.append((sx - rc, zb))
    for i in range(1, n):
        th = 1.5 * math.pi + (math.pi / 2) * i / n
        pts.append((sx - rc + rc * math.cos(th), zb + rc + rc * math.sin(th)))
    pts += [(sx, zb + rc), (sx, zt)]
    return pts


def _txt(pts):
    return "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"


def profile_txt():
    top = [(-WT / 2 + WT * i / N_ARC, -SIGN * ARCH * (2 * i / N_ARC - 1) ** 2) for i in range(N_ARC + 1)]
    bot = [(x, y - THICK) for x, y in reversed(top)]
    return ",".join("(%.4f,%.4f)" % p for p in top + bot)


TILE_PATH = "bezier([(0,0,0),(%.4f,0,%.4f),(%.4f,0,%.4f),(%.4f,0,%.4f)], segs=20)" % (-0.0008 * S, 0.037 * S, -0.0030 * S, 0.074 * S, -0.0060 * S, 0.110 * S)      # x of the path becomes -y after rot(0,0,-90): a gentle lengthwise camber (0.006 over the tile); a straight path collapses to 2 sections


def prism_stmt(name="_tprism"):
    # the outline is 0.4 mm wider than the body: no coplanar side faces (the intersect was numerically fragile for some widths)
    """extruded rounded outline that trims the swept body to its rounded lower end"""
    return f"{name} = extrude2d({_txt(rpath(WT / 2 + 0.0004, RC, -0.002 * S, LEN))}, -0.09, 0.09) | rot(90, 0, 0)"


CHIPS = [[(-0.021 * SW, 0.011 * SW, 0.006 * S), (0.016 * SW, 0.007 * SW, 0.005 * S)], [(0.024 * SW, 0.012 * SW, 0.005 * S), (-0.012 * SW, 0.008 * SW, 0.004 * S), None]]   # (x across, width, depth along the slope) of the notches in the free end


def body_stmt(name, mat_str, pitch_deg, rz, prism="_tprism", chips=None):
    cut = ""
    if chips is not None:
        for c in CHIPS[chips]:
            if c is None: continue
            x, wd, dp = c
            cut += f" | cut(box({wd}, 0.15, {dp * 2}, z0={-0.004 * S:.4f}, at=({x}, 0, 0)))"
    return (f"{name} = sweep([{profile_txt()}], {TILE_PATH}) | smooth(angle=70) | rot(0, 0, -90) | intersect({prism}) | smooth(angle=70){cut}"
            f" | rot({-pitch_deg:.3f}, 0, 0) | rot(0, 0, {rz}) | {mat_str}")


def lip_stmt(name, mat_str, pitch_deg, rz):
    """rolled lip: a round tube (stays manifold, unlike a bevelled ring) along the lower edge and a short way up both sides"""
    pts = rpath(WT / 2 - LIP_R * 0.4, RC, 0.0, RC + 0.004 * S, n=8)[5:-5]      # along the rounded lower edge only, ending part-way round the corners: no upturned ends
    def surf(x):
        return THICK - ARCH * (2 * x / WT) ** 2                 # visible top surface height after the flip
    path = "[" + ",".join("(%.4f,%.4f,%.4f)" % (x, surf(x) + LIP_R * 0.05, z) for x, z in pts) + "]"
    return f"{name} = tube({path}, r={LIP_R}) | smooth(angle=60) | rot({-pitch_deg:.3f}, 0, 0) | rot(0, 0, {rz}) | {mat_str}"
