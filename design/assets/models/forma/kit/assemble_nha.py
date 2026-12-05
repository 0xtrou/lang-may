"""Nhà ba gian lv1 (ASSET-001), D-025 (>= 500k source triangles, spent on visible shape): brick plinth with steps and tiled terrace, lime-plaster walls with
brick base course, 4 wooden pillars on stone feet, three double doors + two single doors, wooden eave beam and corbels, low ngói-ta roof of counted curved tiles
(rows of 16), half-round ridge cap, moss at tile and brick edges.
usage: python3 -I assemble_nha.py > nha.forma      (Z-up, 1 unit = 1 m; front faces -Y; footprint 1.60 x 1.00; pivot at the plinth centre)
The model is built unrotated; yaw to the concept view is applied to the GLB by yaw_glb.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_lib as K
from kit_lib import h, mat, lst

out = []
G = "base"
w = out.append

PZ = 0.095                  # plinth top
ZW = PZ + float(os.environ.get('NHA_WALL', '0.38'))   # wall top
TH = math.radians(float(os.environ.get('NHA_PITCH', '24')))     # roof pitch
ZE = ZW + 0.010             # eave z
FY, BY = -0.25, float(os.environ.get('NHA_BY', '0.62'))        # front / back wall outer planes (deeper house: the concept gable is ~17% of the object width)
PBK = BY + 0.05             # plinth back edge
YE = float(os.environ.get('NHA_YE', '-0.34'))   # front eave y (a short overhang keeps the facade out of the eave shadow)
YR = (YE + BY + 0.10) / 2   # ridge y (back eave 0.10 beyond the back wall)
ZR = ZE + (YR - YE) * math.tan(TH)
XW = 0.77                   # outer wall x
EBX, YF2 = 0.55, -0.34      # end bays (single doors) are enclosed rooms whose front wall sits on the porch column line (concept crop)

PLASTER = (0.90, 0.68, 0.28)        # concept lit plaster #F0B54A (probe: front chai #F9B84B median, gable shade #CB9145)
PLASTER_L = (0.96, 0.82, 0.50)      # soft pale-lime patches, only slightly lighter than the wall (concept patches are low contrast; #F4E4C4 is their brightest core)
PLASTER_D = (0.86, 0.62, 0.26)
BRICK = [(0.74, 0.43, 0.28), (0.715, 0.41, 0.265), (0.765, 0.455, 0.295)]   # concept plinth #CB794E median (probe)
MORTAR = (0.77, 0.54, 0.41)
TILE = [(0.60, 0.29, 0.155), (0.58, 0.28, 0.15), (0.62, 0.31, 0.165), (0.56, 0.27, 0.145)]   # concept roof #CF6234 median (probe); small tone spread
WOOD = (0.69, 0.38, 0.18)            # pillars: concept #B1612D (probe)
WOOD_D = (0.50, 0.32, 0.19)
DOOR = (0.70, 0.44, 0.26)           # door leaves: concept #6B3B22 median is lit wood; raised so the eave shadow does not turn them black
DOOR_D = (0.62, 0.38, 0.22)          # doors: concept #6B3B22 (probe)
STONE = (0.74, 0.70, 0.62)
FLOOR = [(0.75, 0.43, 0.27), (0.73, 0.415, 0.26)]        # concept floor tiles #CF744A (probe)


def bx(name, sx, sy, sz, x, y, z0, colour, rough=0.9, bev=0.003, grp=G, cname=None):
    w(f'{name} = box({sx:.4f}, {sy:.4f}, {sz:.4f}, z0={z0:.4f}, at=({x:.4f}, {y:.4f}, 0)) | bevel(all, {bev}, segs=2) | smooth(angle=70) | {mat(cname or name, colour, rough)} | group("{grp}")')


# ------------------------------------------------------------------ plinth: mortar core + 5 courses of bricks + steps
w(f'plcore = box(1.55, {PBK + 0.46:.3f}, {PZ}, z0=0, at=(0, {(PBK - 0.46) / 2:.4f}, 0)) | smooth(angle=70) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
bpos = [[], [], []]; brot = [[], [], []]; bsc = [[], [], []]
BL, BH, BD = 0.058, 0.0205, 0.025
NC = 5
n_ = 0


def brick(side_pos, rz, k, jit=0.0):
    v = int(h(k, 7) * 3) % 3
    side_pos = (side_pos[0] + (h(k, 13) - 0.5) * 0.0015, side_pos[1] + (h(k, 14) - 0.5) * 0.0015, side_pos[2] + (h(k, 15) - 0.5) * 0.0008)
    bpos[v].append(side_pos); brot[v].append((0, 0, rz + (h(k, 8) - 0.5) * 1.2)); bsc[v].append((0.97 + h(k, 9) * 0.06, 0.95 + 0.1 * h(k, 16), 0.96 + (h(k, 10)) * 0.06))


k = 0
for c in range(NC):
    z = (c + 0.5) * (PZ / NC)
    off = 0.5 * (BL + 0.004) * (c % 2)
    # front (y = -0.485) and back (y = +0.425): bricks along x
    for yy in (-0.485, PBK + 0.025):
        nx = int(1.60 / (BL + 0.004))
        for i in range(nx):
            x = -0.80 + 0.5 * BL + i * (BL + 0.004) + off
            if x > 0.80 - 0.5 * BL + 0.002: continue
            brick((x, yy, z), 0, k); k += 1
    for xx in (-0.8125, 0.8125):
        ny = int((PBK + 0.46) / (BL + 0.004))
        for i in range(ny):
            y = -0.46 + 0.5 * BL + i * (BL + 0.004) + off
            if y > PBK - 0.5 * BL: continue
            brick((xx, y, z), 90, k); k += 1
for v in range(3):
    w(f'_brk{v} = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat("brick%d" % v, BRICK[v], 0.9)}')
    w(f'brk{v} = inst(_brk{v}, at={lst(bpos[v])}, rot={lst(brot[v])}, scale={lst(bsc[v])}, group="{G}")')

# steps (two treads, centred on the front, width 0.52): brick cores + tile slabs
for si, (y0, y1, top) in enumerate(((-0.545, -0.485, 0.0735), (-0.605, -0.545, 0.0420))):
    bx(f"stepcore{si}", 0.52, y0 - y1 if False else (y1 - y0), top - 0.008, 0.0, (y0 + y1) / 2, 0.0, BRICK[si], 0.9, 0.003, cname=f"stepb{si}")
    nsl = 8
    for i in range(nsl):
        bx(f"steptile{si}_{i}", 0.52 / nsl - 0.004, (y1 - y0) - 0.004, 0.008, -0.26 + (i + 0.5) * 0.52 / nsl, (y0 + y1) / 2, top - 0.008, FLOOR[i % 2], 0.85, 0.0018, cname=f"floor{i % 2}")
# step front courses
sp, sr, ss = [], [], []
for si, (yf, top) in enumerate(((-0.605, 0.0420), (-0.545, 0.0735))):
    nco = 2 if si == 1 else 3
    for c in range(nco):
        for i in range(9):
            sp.append((-0.26 + 0.5 * BL + i * (BL + 0.004) + 0.5 * (BL + 0.004) * (c % 2) - (BL + 0.004) * (1 if c % 2 else 0) * 0, yf - 0.002, (c + 0.5) * (top - 0.008) / nco))
            sr.append((0, 0, (h(c * 9 + i + si * 40, 21) - 0.5) * 1.2)); ss.append((1.0, 0.8, (top - 0.008) / nco / BH * 0.96))
sp = [p for p in sp if abs(p[0]) < 0.26]
w(f'_brks = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat("brick0", BRICK[0], 0.9)}')
w(f'stfr = inst(_brks, at={lst(sp)}, rot={lst(sr[:len(sp)])}, scale={lst(ss[:len(sp)])}, group="{G}")')

# terrace floor tiles (square, glazed-clay orange) on the plinth top in front of the front wall
tp, tr, ts, tv = [[], []], [[], []], [[], []], 0
TL = 0.0575
nx = int(1.58 / (TL + 0.004)); ny = int((FY - (-0.485) - 0.004 + 0.0) / 1)  # placeholder
rows_y = [-0.46 + 0.5 * TL + j * (TL + 0.004) for j in range(4)]
for j, y in enumerate(rows_y):
    for i in range(nx):
        x = -0.79 + 0.5 * TL + i * (TL + 0.004)
        if abs(x) > 0.79: continue
        if abs(x) > EBX - 0.02 and y > YF2 - 0.03: continue      # under the end-bay rooms
        v = int(h(i + j * 50, 31) * 2) % 2
        tp[v].append((x, y, PZ + 0.002)); tr[v].append((0, 0, (h(i + j * 50, 32) - 0.5) * 1.0)); ts[v].append((1.0, 1.0, 1.0))
for v in range(2):
    w(f'_flt{v} = box({TL}, {TL}, 0.004) | bevel(all, 0.0012, segs=2) | smooth(angle=65) | {mat("floor%d" % v, FLOOR[v], 0.8)}')
    w(f'flt{v} = inst(_flt{v}, at={lst(tp[v])}, rot={lst(tr[v])}, scale={lst(ts[v])}, group="{G}")')

# ------------------------------------------------------------------ walls (lime plaster) with door recesses
DW, DH = float(os.environ.get('NHA_DW', '0.140')), 0.380     # concept: double door ~0.52 of the bay pitch, door height ~94% of the wall height
BAYX = (-0.3667, 0.0, 0.3667)
SDX = (-0.66, 0.66)
SDW = 0.100
for i, xc in enumerate(BAYX):
    w(f'_cutd{i} = box({DW}, 0.04, {DH}, z0={PZ + 0.012}, at=({xc}, {FY + 0.005}, 0))')
for i, xc in enumerate(SDX):
    w(f'_cuts{i} = box({SDW}, 0.04, {DH}, z0={PZ + 0.012}, at=({xc}, {YF2 + 0.005}, 0))')
w(f'wfront = box({2 * EBX}, 0.05, {ZW - PZ}, z0={PZ}, at=(0, {FY + 0.025}, 0)) | cut(_cutd0) | cut(_cutd1) | cut(_cutd2) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
for i, sgn in enumerate((-1, 1)):
    w(f'ebay{i} = box({XW - EBX}, {FY + 0.05 - YF2}, {ZW - PZ}, z0={PZ}, at=({sgn * (XW + EBX) / 2}, {(YF2 + FY + 0.05) / 2}, 0)) | cut(_cuts{i}) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
w(f'wback = box({2 * XW}, 0.05, {ZW - PZ}, z0={PZ}, at=(0, {BY - 0.025}, 0)) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
for sgn, nm in ((-1, "wl"), (1, "wr")):
    w(f'{nm} = box(0.05, {BY - YF2}, {ZW - PZ}, z0={PZ}, at=({sgn * (XW - 0.025)}, {(BY + YF2) / 2}, 0)) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')

# gables: triangle plaster between wall top and the roof surface
rfz = lambda y: ZE + (y - YE) * math.tan(TH) if y <= YR else ZR - (y - YR) * math.tan(TH)
gtop = lambda y, d: max(rfz(y) - d - PZ, ZW - PZ + 0.006)     # never below the wall top (a low pitch made the corner vertices cross)
poly = [(YF2, ZW - PZ), (BY, ZW - PZ), (BY, gtop(BY, 0.028)), (YR, ZR - 0.032 - PZ), (YF2, gtop(YF2, 0.028))]
ptxt = "[" + ",".join("(%.4f,%.4f)" % p for p in poly) + "]"
for sgn, nm in ((-1, "gl"), (1, "gr")):
    xa = sgn * (XW - 0.05) if sgn < 0 else XW - 0.05
    w(f'{nm} = extrude2d({ptxt}, 0, 0.05) | rot(90, 0, 0) | rot(0, 0, 90) | move({xa:.4f}, 0, {PZ}) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')

# brick base course (3 courses) on the wall feet: front wall (between doors), back, sides
wp = [[], [], []]; wr = [[], [], []]; wsc = [[], [], []]
BC = 3
BH2 = 0.022
kk = 900


def wbrick(p, rz):
    global kk
    v = int(h(kk, 11) * 3) % 3
    wp[v].append(p); wr[v].append((0, 0, rz + (h(kk, 12) - 0.5) * 1.0)); wsc[v].append((1.0, 0.9, BH2 / BH)); kk += 1


for c in range(BC):
    z = PZ + (c + 0.5) * BH2
    off = 0.5 * (BL + 0.004) * (c % 2)
    for yy0 in (FY - 0.0085, BY + 0.0085):
        for i in range(int(1.54 / (BL + 0.004))):
            x = -0.77 + 0.5 * BL + i * (BL + 0.004) + off
            if x > 0.77 - 0.5 * BL: continue
            yy = (YF2 - 0.0085 if abs(x) > EBX else yy0) if yy0 < 0 else yy0
            if yy < 0 and any(abs(x - xc) < DW / 2 + 0.01 for xc in BAYX): continue
            if yy < 0 and any(abs(x - xc) < SDW / 2 + 0.01 for xc in SDX): continue
            wbrick((x, yy, z), 0)
    for xx in (-XW - 0.0085, XW + 0.0085):
        for i in range(int((BY - YF2) / (BL + 0.004))):
            y = YF2 + 0.5 * BL + i * (BL + 0.004) + off
            if y > BY - 0.5 * BL: continue
            wbrick((xx, y, z), 90)
for v in range(3):
    w(f'_brkw{v} = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat("brick%d" % v, BRICK[v], 0.9)}')
    w(f'wbk{v} = inst(_brkw{v}, at={lst(wp[v])}, rot={lst(wr[v])}, scale={lst(wsc[v])}, group="{G}")')

# plaster blotches (lighter and darker lime patches, lobed outlines) on all wall faces
def blotch(seed, r):
    pts = []
    p1, p2, p3 = 6.28 * h(seed, 1), 6.28 * h(seed, 2), 6.28 * h(seed, 3)
    for i in range(36):
        a = 2 * math.pi * i / 36
        rr = r * (1 + 0.22 * math.sin(2 * a + p1) + 0.14 * math.sin(3 * a + p2) + 0.07 * math.sin(5 * a + p3))
        pts.append((rr * math.cos(a), rr * 0.8 * math.sin(a)))
    return "[" + ",".join("(%.4f,%.4f)" % p for p in pts) + "]"


zlo, zhi = PZ + BC * BH2 + 0.01, ZW - 0.02
for v, (col, nn) in enumerate(((PLASTER_L, 30), (PLASTER_L, 22))):
    soft = tuple(PLASTER[c] + 0.45 * (PLASTER_L[c] - PLASTER[c]) for c in range(3))      # soft edge: a wider, half-strength skirt under the pale core
    w(f'_blo{v} = extrude2d({blotch(40 + 17 * v, 0.032)}, 0, 0.0025) | smooth(angle=60) | {mat("blotsoft%d" % v, soft, 0.95)}')
    w(f'_bl{v} = extrude2d({blotch(90 + 17 * v, 0.020)}, 0, 0.0040) | smooth(angle=60) | {mat("blot%d" % v, col, 0.95)}')
    pp, rr, ss = [], [], []
    for i in range(nn):
        face = int(h(i + 7 * v, 51) * 10)
        t1, t2 = h(i + 13 * v, 52), h(i + 13 * v, 53)
        z = zlo + (zhi - zlo) * t2 ** 0.9
        sc = 0.8 + 1.4 * h(i + 3 * v, 54)
        if face < 5:        # front wall: avoid door recesses
            x = -0.74 + 1.48 * t1
            if any(abs(x - xc) < DW / 2 + 0.03 and z < PZ + 0.27 for xc in BAYX) or any(abs(x - xc) < SDW / 2 + 0.03 and z < PZ + 0.27 for xc in SDX):
                continue
            pp.append((x, (YF2 if abs(x) > EBX + 0.03 else FY) - 0.0018, z)); rr.append((90, 0, 0))
        elif face < 7:
            pp.append((XW + 0.0018, YF2 + (BY - YF2) * t1, z)); rr.append((90, 0, 90))
        elif face < 9:
            pp.append((-XW - 0.0018, YF2 + (BY - YF2) * t1, z)); rr.append((90, 0, -90))
        else:
            pp.append((-0.74 + 1.48 * t1, BY + 0.0018, z)); rr.append((90, 0, 180))
        ss.append((sc, sc, 1.0))
    w(f'blotsoft{v} = inst(_blo{v}, at={lst(pp)}, rot={lst(rr)}, scale={lst(ss)}, group="{G}")')
    w(f'blot{v} = inst(_bl{v}, at={lst(pp)}, rot={lst(rr)}, scale={lst([(a * 0.9, b * 0.9, c) for a, b, c in ss])}, group="{G}")')

# ------------------------------------------------------------------ doors: frame + two leaves with rails, stiles and 3 x 2 raised panels
def door(tag, xc, width, double, yf=FY):
    ym = yf + 0.0115
    hh = DH - 0.004
    z0 = PZ + 0.012
    bx(f"{tag}jl", 0.014, 0.034, DH + 0.012, xc - width / 2 - 0.004, yf - 0.002, z0 - 0.002, DOOR_D, 0.85, 0.002, cname="doorframe")
    bx(f"{tag}jr", 0.014, 0.034, DH + 0.012, xc + width / 2 + 0.004, yf - 0.002, z0 - 0.002, DOOR_D, 0.85, 0.002, cname="doorframe")
    bx(f"{tag}lt", width + 0.032, 0.034, 0.016, xc, yf - 0.002, z0 + DH - 0.004, DOOR_D, 0.85, 0.002, cname="doorframe")
    nl = 2 if double else 1
    lw = (width - 0.004) / nl
    for l in range(nl):
        lx = xc - width / 2 + (l + 0.5) * (width / nl)
        bx(f"{tag}L{l}", lw, 0.016, hh, lx, ym, z0, DOOR, 0.8, 0.0025, cname="door")
        # stiles / rails (proud)
        for sx in (-1, 1):
            bx(f"{tag}L{l}s{sx + 1}", 0.014, 0.0045, hh - 0.01, lx + sx * (lw / 2 - 0.009), ym - 0.0098, z0 + 0.005, DOOR_D, 0.8, 0.0015, cname="doorrail")
        for ri, rz in enumerate((0.006, 0.45, 0.88)):
            bx(f"{tag}L{l}r{ri}", lw - 0.012, 0.0045, 0.013, lx, ym - 0.0098, z0 + rz * hh - (0.0 if ri < 2 else 0.013), DOOR_D, 0.8, 0.0015, cname="doorrail")
        # panels: 2 columns x 3 rows
        for ci in range(2):
            for pi_, (pz0, ph) in enumerate(((0.045, 0.34), (0.48, 0.18), (0.69, 0.17))):
                if not double and False: pass
                bx(f"{tag}L{l}p{ci}{pi_}", (lw - 0.040) / 2 - 0.004 if double or True else 0.05, 0.0042, ph * hh, lx + (ci - 0.5) * ((lw - 0.04) / 2 + 0.004), ym - 0.0108, z0 + pz0 * hh, DOOR_D, 0.8, 0.0012, cname="doorpanel")
    # handle rings / bolts
    if double:
        for sx in (-1, 1):
            w(f'{tag}hd{sx + 1} = cyl(0.004, 0.0045, segs=10) | rot(90, 0, 0) | move({xc + sx * 0.012:.4f}, {ym - 0.0145:.4f}, {z0 + 0.5 * hh:.4f}) | {mat("metal", (0.34, 0.30, 0.26), 0.5)} | group("{G}")')


for i, xc in enumerate(BAYX):
    door(f"dd{i}", xc, DW, True)
for i, xc in enumerate(SDX):
    door(f"ds{i}", xc, SDW, False, YF2)

# ------------------------------------------------------------------ pillars on stone feet, eave beam, corbels
PX = (-0.53, -0.1833, 0.1833, 0.53)
PYF = -0.34
beam_z = ZW - 0.030
for i, px in enumerate(PX):
    thick = i in (1, 2)
    r0, r1 = (0.0265, 0.0235) if thick else (0.0195, 0.0175)
    sb, hb = (0.066, 0.034) if thick else (0.050, 0.028)
    w(f'pbase{i} = box({sb}, {sb}, {hb}, z0={PZ}, at=({px}, {PYF}, 0)) | bevel(all, 0.004, segs=3) | smooth(angle=65) | {mat("stone", STONE, 0.95)} | group("{G}")')
    z0 = PZ + hb
    prof = [(0, 0), (r0 * 1.05, 0), (r0 * 1.04, 0.004), (r0, 0.012), (r1 * 1.02, beam_z - z0 - 0.020), (r1 * 1.12, beam_z - z0 - 0.012), (r1 * 1.12, beam_z - z0 - 0.006), (0, beam_z - z0 - 0.006)]
    w(f'pil{i} = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=20) | smooth(angle=60) | move({px}, {PYF}, {z0}) | {mat("wood", WOOD, 0.8)} | group("{G}")')
# one thin porch beam directly under the eave (concept: a single dark line), and 6 small stepped corbels, symmetric about the centre line:
# two at the end-bay outer corners, two on the thin posts, two on the big pillars (concept probe: ~30 x 38 px of the 1536 px image = 0.021 x 0.027 of the object width)
bx("xa", 1.62, 0.030, 0.026, 0.0, PYF, beam_z - 0.004, (0.52, 0.30, 0.16), 0.85, 0.003, cname="woodbeam")
CORB_W, CORB_D, CORB_H = 0.050, 0.028, 0.062
cpoly = f"[(0,0),(-{CORB_D},0),(-{CORB_D},0.012),(-{CORB_D * 0.65:.4f},0.012),(-{CORB_D * 0.65:.4f},0.034),(-{CORB_D * 0.3:.4f},0.034),(-{CORB_D * 0.3:.4f},0.052),(0,{CORB_H})]"
CORBELS = [(-(XW - 0.045), YF2), ((XW - 0.045), YF2)] + [(sx * 0.53, PYF - 0.020) for sx in (-1, 1)] + [(sx * 0.1833, PYF - 0.025) for sx in (-1, 1)]
for i, (cx_, cy_) in enumerate(CORBELS):
    w(f'corb{i} = extrude2d({cpoly}, -{CORB_W / 2}, {CORB_W / 2}) | rot(90, 0, 0) | rot(0, 0, 90) | move({cx_:.4f}, {cy_:.4f}, {beam_z - 0.004 - CORB_H + 0.0:.4f}) | {mat("woodbeam", WOOD_D, 0.85)} | group("{G}")')

# ------------------------------------------------------------------ roof: deck, rafter ends, fascia, tiles (4 colours), ridge cap, moss
SL = (ZR - ZE) / math.sin(TH)        # slope length from the eave edge to the ridge
for sgn, nm in ((-1, "rf"), (1, "rb")):
    # deck plane: box in slope frame, thickness 0.014, tiles sit on its top
    yy0 = YE if sgn < 0 else (YR + (YR - YE))
    sl_y = (YE + YR) / 2 if sgn < 0 else YR + (YR - YE) / 2
    sl_z = (ZE + ZR) / 2
    w(f'{nm}deck = box(1.64, {SL + 0.02:.4f}, 0.014, z0=-0.014) | rot({math.degrees(TH) if sgn < 0 else -math.degrees(TH)}, 0, 0) | move(0, {sl_y:.4f}, {sl_z:.4f}) | {mat("deck", (0.60, 0.30, 0.17), 0.9)} | group("{G}")')

# tiles
WT = 0.070
CP = 0.074      # column pitch (concept: ~21 tiles across the slope, width : exposed length ~1.5 : 1)
n_arc = 32
top = [(-WT / 2 + WT * i / n_arc, 0.009 * (2 * i / n_arc - 1) ** 2) for i in range(n_arc + 1)]
bot = [(x, y - 0.0052) for x, y in reversed(top)]
prof = ",".join("(%.4f,%.4f)" % p for p in top + bot)
tile_path = "bezier([(0,0,0),(0,0.0015,0.024),(0,0.005,0.048),(0,0.010,0.072)], segs=20)"
PITCH_DEG = 90 - math.degrees(TH)
# rounded-end outline (x across, z along the slope; the free end z=0 faces the eave)
oc = []
for i in range(25):
    a = math.pi * i / 24
    oc.append((-0.0350 * math.cos(a), 0.030 - 0.032 * math.sin(a)))      # arc from left, through the bottom, to right: z from 0.034 down to -0.002
oc += [(0.0350, 0.085), (-0.0350, 0.085)]
otxt = "[" + ",".join("(%.4f,%.4f)" % p for p in oc) + "]"
w(f'_tprism = extrude2d({otxt}, -0.03, 0.03) | rot(90, 0, 0)')
for v in range(4):
    for side, rz in (("f", 0), ("b", 180)):
        w(f'_tile{side}{v} = sweep([{prof}], {tile_path}) | smooth(angle=70) | rot(0, 0, -90) | intersect(_tprism) | smooth(angle=70) | rot({-PITCH_DEG:.3f}, 0, 0) | rot(0, 0, {rz}) | {mat("ngoi%d" % v, TILE[v], 0.75)}')
tp = [[[] for _ in range(4)] for _ in range(2)]; tr = [[[] for _ in range(4)] for _ in range(2)]; ts = [[[] for _ in range(4)] for _ in range(2)]
NR, NCOL = 14, 22
ROWP = 0.050        # concept: exposed length ~0.75 of the tile width
mossc = []
mpad = []     # moss cushions on the tile lips of the low rows
for sgn in (-1, 1):
    for r in range(NR):
        for c in range(NCOL):
            if r % 2 == 0 and c >= 21: continue                                  # even rows: 21 tiles, centred; odd rows: 22 tiles, centred
            cx = (c - 10) * CP if r % 2 == 0 else (c - 10.5) * CP
            v_ = 0.012 + r * ROWP + (h(r * 40 + c, 5) - 0.5) * 0.002
            if v_ > SL - 0.040: continue
            if sgn < 0:
                y = YE + v_ * math.cos(TH); z = ZE + v_ * math.sin(TH)
            else:
                y = (YR + (YR - YE)) - v_ * math.cos(TH); z = ZE + v_ * math.sin(TH)
            kk_ = r * 31 + c + (0 if sgn < 0 else 777)
            ci = int(h(kk_, 61) * 4) % 4
            tilt = (h(kk_, 62) - 0.5) * 2.4
            si_ = 0 if sgn < 0 else 1
            tp[si_][ci].append((cx + (h(kk_, 63) - 0.5) * 0.003, y, z))
            tr[si_][ci].append((0, 0, (h(kk_, 62) - 0.5) * 1.5))
            ts[si_][ci].append((1.0 + (h(kk_, 64) - 0.5) * 0.02, 1.0, 1.0))
            if (r <= 1 and h(kk_, 65) > 0.45) or (r <= 4 and h(kk_, 65) > 0.80):
                mossc.append((cx, y - 0.003 * sgn, z + 0.004, 0.40))
            if sgn < 0 and r <= 1 and h(kk_, 66) > 0.35:       # front slope only
                sg_ = 1 if sgn < 0 else -1
                mpad.append((cx + (h(kk_, 67) - 0.5) * 0.030, y + sg_ * (-math.sin(TH) * 0.010 + math.cos(TH) * 0.014), z + math.cos(TH) * 0.010 + math.sin(TH) * 0.014, 0.6 + 0.9 * h(kk_, 68)))
# rolled lip (mũi hài): a thick rounded rim that follows the tile's rounded end (ring polygon extruded on the tile's top), one proto per colour and slope side
ring = []
for i in range(25):
    a = math.pi * i / 24
    ring.append((-0.0350 * math.cos(a), 0.030 - 0.032 * math.sin(a)))
for i in range(24, -1, -1):
    a = math.pi * i / 24
    ring.append((-0.0285 * math.cos(a), 0.030 - 0.026 * math.sin(a) + 0.002))
rtxt = "[" + ",".join("(%.4f,%.4f)" % p for p in ring) + "]"
for v in range(4):
    lc = tuple(min(1.0, c * 1.26) for c in TILE[v])
    for side, rz in (("f", 0), ("b", 180)):
        w(f'_rim{side}{v} = extrude2d({rtxt}, -0.013, 0.0) | rot(90, 0, 0) | smooth(angle=60) | rot({-PITCH_DEG:.3f}, 0, 0) | rot(0, 0, {rz}) | {mat("lip%d" % v, lc, 0.7)}')
for si_, side in enumerate(("f", "b")):
    for v in range(4):
        w(f'tile{side}{v} = inst(_tile{side}{v}, at={lst(tp[si_][v])}, rot={lst(tr[si_][v])}, scale={lst(ts[si_][v])}, group="{G}")')
        w(f'rim{side}{v} = inst(_rim{side}{v}, at={lst(tp[si_][v])}, rot={lst(tr[si_][v])}, scale={lst(ts[si_][v])}, group="{G}")')

# ridge cap: half-round tiles with a raised lip, along the ridge
w(f'_ridge = {K.hcyl(0.036, 0.120, "x", 0, 0, 0.0)} | intersect(box(0.2, 0.2, 0.05, z0=0, at=(0, 0, 0))) | smooth(angle=65) | {mat("ngoi4", TILE[1], 0.75)}')
rp = [((i - 6.5) * 0.1155, YR, ZR + 0.004) for i in range(14)]
w(f'ridge = inst(_ridge, at={lst(rp)}, rot={lst([(0, 0, 0)] * len(rp))}, scale={lst([(1.0, 1.0, 1.0)] * len(rp))}, group="{G}")')
w(f'_rlip = {K.hcyl(0.041, 0.012, "x", 0, 0, 0.0)} | intersect(box(0.2, 0.2, 0.06, z0=0, at=(0, 0, 0))) | smooth(angle=65) | {mat("ngoi5", TILE[2], 0.75)}')
lp = [((i - 7) * 0.1155, YR, ZR + 0.004) for i in range(15)]
w(f'rlip = inst(_rlip, at={lst(lp)}, rot={lst([(0, 0, 0)] * len(lp))}, scale={lst([(1.0, 1.0, 1.0)] * len(lp))}, group="{G}")')

# moss: tufts at the lower tile rows and on the brick feet
K.MOSS_TONES[:] = [(0.57, 0.45, 0.12), (0.52, 0.44, 0.16), (0.62, 0.55, 0.20), (0.45, 0.38, 0.12)]   # probe: roof moss #92721D, plinth moss #856B2D
bm = []
for i in range(130):
    sd = int(h(i, 71) * 4)
    t = h(i, 72)
    if sd == 0: bm.append((-0.80 + 1.60 * t, -0.492, 0.034 + 0.02 * h(i, 73), 0.5))
    elif sd == 1: bm.append((0.82, -0.46 + (PBK + 0.46) * t, 0.034 + 0.02 * h(i, 73), 0.5))
    elif sd == 2: bm.append((-0.82, -0.46 + (PBK + 0.46) * t, 0.034 + 0.02 * h(i, 73), 0.5))
    else: bm.append((-0.80 + 1.60 * t, PBK + 0.03, 0.034 + 0.02 * h(i, 73), 0.5))
for ln in K._tuft_leaves("mossb", G, bm, 11, n=3):
    w(ln)
for ln in K._tuft_leaves("mosst", G, mossc, 21, n=3):
    w(ln)
# moss cushions (flat olive lumps): on the low tile rows and on the brick feet
mbase = []
for i in range(70):
    sd = int(h(i, 81) * 4); t = h(i, 82); zz = 0.014 + 0.03 * h(i, 83) ** 2
    if sd == 0: mbase.append((-0.80 + 1.60 * t, -0.499, zz, 0.7 + 0.9 * h(i, 84)))
    elif sd == 1: mbase.append((0.825, -0.46 + (PBK + 0.46) * t, zz, 0.7 + 0.9 * h(i, 84)))
    elif sd == 2: mbase.append((-0.825, -0.46 + (PBK + 0.46) * t, zz, 0.7 + 0.9 * h(i, 84)))
    else: mbase.append((-0.80 + 1.60 * t, PBK + 0.04, zz, 0.7 + 0.9 * h(i, 84)))
MPAD = [(0.40, 0.36, 0.10), (0.36, 0.34, 0.12), (0.46, 0.42, 0.14)]   # darker than the probe median: the lit render brightens them (probe: roof #92721D, plinth #856B2D)
for ci in range(3):
    for nm_, lst_ in (("mpr", mpad), ("mpb", mbase)):
        sel = [p for k_, p in enumerate(lst_) if k_ % 3 == ci]
        if not sel: continue
        w(f'_{nm_}{ci} = revolve([(0,0),(0.9,0),(1.0,0.35),(0.7,0.8),(0,1.0)], segs=10) | smooth(angle=70) | {mat("mosspad%d" % ci, MPAD[ci], 0.95)}')      # one proto per inst set (instance sets are keyed by proto name)
        w(f'{nm_}{ci} = inst(_{nm_}{ci}, at={lst([(p[0], p[1], p[2]) for p in sel])}, scale={lst([(0.019 * p[3], 0.016 * p[3], 0.0075 * p[3]) for p in sel])}, group="{G}")')

print("\n".join(out))
