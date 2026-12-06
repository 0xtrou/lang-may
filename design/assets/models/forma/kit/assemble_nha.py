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

BS = float(os.environ.get('NHA_BS', '1.85'))          # size factor of the brick / floor-tile parts (concept: parts ~1.85x larger than r22: 3 plinth courses, ~12 floor tiles along the front)
BL, BH, BD = 0.058 * BS, 0.0205 * BS, 0.025
FS = float(os.environ.get('NHA_FS', '1.85'))          # size factor of the floor tiles and step slabs
NC = int(os.environ.get('NHA_NC', '3'))
PZ = NC * BH                # plinth top
ZW = PZ + float(os.environ.get('NHA_WALL', '0.55'))   # wall top
TH = math.radians(float(os.environ.get('NHA_PITCH', '26')))     # roof pitch
ZE = ZW + 0.010 + float(os.environ.get('NHA_ZEX', '0.15'))             # eave z
FY, BY = float(os.environ.get('NHA_FY', '-0.02')), float(os.environ.get('NHA_BY', '0.65'))        # front / back wall outer planes (deeper house: the concept gable is ~17% of the object width)
PBK = BY + 0.05             # plinth back edge
EXT = float(os.environ.get('NHA_EXT', '-0.10'))   # deeper terrace in front: the concept's floor + steps band below the doors is 0.40 of the object height (model r6: 0.28)
PF = 0.46 + EXT             # plinth front distance from y = 0
YE = float(os.environ.get('NHA_YE', '-0.40'))   # front eave y (a short overhang keeps the facade out of the eave shadow)
YR = (YE + BY + 0.10) / 2   # ridge y (back eave 0.10 beyond the back wall)
ZR = ZE + (YR - YE) * math.tan(TH)
TW, RC_ = 0.09, 0.045      # front wall thickness, door recess (leaf plane set back from the wall face)
SX = float(os.environ.get('NHA_SX', '1.5'))   # house length factor: the concept house is longer than the 1.0-scale plan; bays, walls, roof run in x at true length, parts keep their size (no global stretch)
XW = 0.77 * SX              # outer wall x
rfz = lambda y: ZE + (y - YE) * math.tan(TH) if y <= YR else ZR - (y - YR) * math.tan(TH)
EBX, YF2 = 0.55 * SX, -0.32      # end bays (single doors) are enclosed rooms whose front wall sits on the porch column line (concept crop)

PLASTER = (0.90, 0.68, 0.28)        # concept lit plaster #F0B54A (probe: front chai #F9B84B median, gable shade #CB9145)
PLASTER_L = (0.96, 0.82, 0.50)      # soft pale-lime patches, only slightly lighter than the wall (concept patches are low contrast; #F4E4C4 is their brightest core)
PLASTER_D = (0.86, 0.62, 0.26)
BRICK = [(0.68, 0.395, 0.258), (0.63, 0.355, 0.232), (0.74, 0.43, 0.285)]   # concept plinth #CB794E median (probe)
MORTAR = (0.50, 0.26, 0.16)       # joints: darker red-brown than the bricks (orchestrator r19: bright grout was the source of fine contrast)
TT = float(os.environ.get('NHA_TTONE', '0.05'))   # spread of the 4 per-tile tones (1.0 = -10..+12 %)
TILE = [tuple(min(1.0, c * f) for c in (0.60, 0.29, 0.155)) for f in (1.0 - 0.10 * TT, 1.0 - 0.03 * TT, 1.0 + 0.04 * TT, 1.0 + 0.12 * TT)]   # concept roof #CF6234 median (probe); small tone spread
WOOD = (0.62, 0.42, 0.24)            # pillars: concept #B1612D (probe)
WOOD_D = (0.50, 0.32, 0.19)
DOOR = (0.60, 0.47, 0.265)           # door leaves: concept #6B3B22 median is lit wood; raised so the eave shadow does not turn them black
DOOR_D = (0.52, 0.39, 0.225)          # doors: concept #6B3B22 (probe)
STONE = (0.58, 0.55, 0.48)
_FB = (0.73, 0.415, 0.26)
FLOOR = [tuple(min(1.0, c * f) for c in _FB) for f in (0.86, 0.96, 1.05, 1.14)]        # concept floor tiles #CF744A (probe)


def bx(name, sx, sy, sz, x, y, z0, colour, rough=0.9, bev=0.003, grp=G, cname=None):
    w(f'{name} = box({sx:.4f}, {sy:.4f}, {sz:.4f}, z0={z0:.4f}, at=({x:.4f}, {y:.4f}, 0)) | bevel(all, {bev}, segs=2) | smooth(angle=70) | {mat(cname or name, colour, rough)} | group("{grp}")')


PLX = XW                       # plinth outer half-width = wall outer face (concept: brick base flush with the plaster)
# ------------------------------------------------------------------ plinth: mortar core + 5 courses of bricks + steps
w(f'plcore = box({2 * (PLX - 0.025):.3f}, {PBK + PF + 0.025:.3f}, {PZ}, z0=0, at=(0, {(PBK - PF) / 2:.4f}, 0)) | smooth(angle=70) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
bpos = [[], [], [], []]; brot = [[], [], [], []]; bsc = [[], [], [], []]
n_ = 0


def brick(side_pos, rz, k, jit=0.0):
    smooth_ = 0.5 + 0.5 * math.sin(2.1 * side_pos[0] + 1.3 * math.sin(3.0 * side_pos[1] + 1.0) + 2.4 * side_pos[1])
    v = min(2, int((0.35 * h(k, 7) + 0.65 * smooth_) * 3))
    c0 = int(side_pos[2] / (PZ / NC))
    if c0 == 0: v = 1
    elif c0 == 1 and h(k, 18) > 0.30: v = 1
    if (c0 == 0 and h(k, 17) > 0.35) or (c0 == 1 and h(k, 17) > 0.65) or (c0 == 2 and h(k, 17) > 0.90): v = 3      # moss variant on the foot courses (texture 'brickm')
    bpos[v].append(side_pos); brot[v].append((0, 0, rz)); bsc[v].append((1.0, 1.0, 1.0))


k = 0
for c in range(NC):
    z = (c + 0.5) * (PZ / NC)
    off = 0.5 * (BL + 0.004) * (c % 2)
    # front (y = -0.485) and back (y = +0.425): bricks along x
    for yy in (-(PF + 0.025), PBK + 0.025):
        nx = int(2 * PLX / (BL + 0.004))
        for i in range(nx):
            x = -PLX + 0.5 * BL + i * (BL + 0.004) + off
            if x > PLX - 0.5 * BL + 0.002: continue
            brick((x, yy, z), 0, k); k += 1
    for xx in (-(PLX - 0.0125), PLX - 0.0125):
        ny = int((PBK + PF + 0.075) / (BL + 0.004))
        for i in range(ny):
            y = -(PF + 0.0375) + 0.5 * BL + i * (BL + 0.004) + off
            if y > PBK + 0.0375 - 0.5 * BL: continue
            brick((xx, y, z), 90, k); k += 1
# porch nosing: large terracotta slabs with a rounded front edge (concept), not brick strips
NOSE = 0.035
NSL_W = 0.074 * FS
for v in range(4):
    w(f'_brk{v} = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat("brick%d" % v if v < 3 else "brickm1", BRICK[min(v, 2) if v < 3 else 1], 0.9)}')
    w(f'brk{v} = inst(_brk{v}, at={lst(bpos[v])}, rot={lst(brot[v])}, scale={lst(bsc[v])}, group="{G}")')

# steps (two treads, centred on the front, half the plinth width as in the concept): brick cores + brick-top slabs + front courses
SW, SD = PLX, 0.065          # steps: half the plinth width (concept 0.50)
YF0 = -(PF + 0.0375)                                              # plinth front face
STEPS = ((YF0 - SD, YF0, 0.774 * PZ, 2), (YF0 - 2 * SD, YF0 - SD, 0.40 * PZ, 1))      # (y far, y near, top z, courses)
for si, (y0, y1, top, nco) in enumerate(STEPS):
    bx(f"stepcore{si}", SW, (y1 - y0), top - 0.003, 0.0, (y0 + y1) / 2, 0.0, MORTAR, 0.95, 0.001, cname="mortar")
    nsl = int(SW / (NSL_W + 0.004))
    for i in range(nsl):
        bx(f"steptile{si}_{i}", SW / nsl - 0.004, (y1 - y0) - 0.0015, 0.003, -SW / 2 + (i + 0.5) * SW / nsl, (y0 + y1) / 2, top - 0.003, FLOOR[i % 4], 0.85, 0.0003, cname=f"floor{i % 2}")
sp, sr, ss, sk = [], [], [], []
for si, (y0, y1, top, nco) in enumerate(STEPS):
    for c in range(nco):
        for i in range(int(SW / (BL + 0.0025)) + 1):
            x = -SW / 2 + 0.5 * BL + i * (BL + 0.0025) + 0.5 * (BL + 0.0025) * (c % 2)
            if abs(x) > SW / 2 - 0.5 * BL + 0.002: continue
            sp.append((x, y0 + 0.0115, (c + 0.5) * (top - 0.003) / nco)); sr.append((0, 0, 0)); ss.append((1.0, 1.0, (top - 0.003) / nco / BH * 0.985)); sk.append((si, c))
# step faces: the lowest course of each step is the dark damp / moss variant (concept: dark foot with moss), the rest normal
for nm_, mat_, sel_ in (('n', mat("brick0", BRICK[0], 0.9), [k_ for k_, (si_, c_) in enumerate(sk) if not (c_ == 0)]), ('d', mat("brickm1", BRICK[1], 0.9), [k_ for k_, (si_, c_) in enumerate(sk) if c_ == 0])):
    w(f'_brks{nm_} = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat_}')
    w(f'stfr{nm_} = inst(_brks{nm_}, at={lst([sp[k_] for k_ in sel_])}, rot={lst([sr[k_] for k_ in sel_])}, scale={lst([ss[k_] for k_ in sel_])}, group="{G}")')

# terrace floor: square tiles in 4 rows from the front wall to the nosing (no bare strip under the doors)
tp, tr, ts, tv = [[] for _ in range(4)], [[] for _ in range(4)], [[] for _ in range(4)], 0
NROW = int(os.environ.get('NHA_NROW', '3'))
PITCH_T = (PF + FY + 0.0025) / NROW
TLY = PITCH_T - 0.0030
TLX = 0.0725 * FS
FLX = PLX - 0.03
nx = int(2 * FLX / (TLX + 0.0030))
rows_y = [FY - 0.5 * PITCH_T - j * PITCH_T for j in range(NROW)]
for j, y in enumerate(rows_y):
    for i in range(nx):
        x = -FLX + 0.5 * TLX + i * (TLX + 0.0030)
        if abs(x) > FLX: continue
        if abs(x) > EBX - 0.02 and y > YF2 - 0.03: continue      # under the end-bay rooms
        smooth_ = 0.5 + 0.5 * math.sin(0.85 * i + 1.7 * math.sin(0.35 * j + 0.8) + 0.9 * j)      # tone clusters over 3-6 tiles (coarse variation)
        v = min(3, int((0.30 * h(i + j * 50, 31) + 0.70 * smooth_) * 4))
        tp[v].append((x, y, PZ + 0.0)); tr[v].append((0, 0, 0)); ts[v].append((1.0, 1.0, 1.0))
for i in range(int(2 * PLX / (NSL_W + 0.003))):
    x = -PLX + 0.5 * NSL_W + i * (NSL_W + 0.003)
    if x > PLX - 0.5 * NSL_W + 0.002: continue
    bx(f"nose{i}", NSL_W, NOSE, 0.003, x, -(PF + 0.0375) + 0.5 * NOSE, PZ, FLOOR[(i + 1) % 4], 0.85, 0.0003, cname=f"floor{(i + 1) % 4}")
for v in range(4):
    w(f'_flt{v} = box({TLX}, {TLY:.4f}, 0.0030) | smooth(angle=65) | {mat("floor%d" % v, FLOOR[v], 0.8)}')
    w(f'flt{v} = inst(_flt{v}, at={lst(tp[v])}, rot={lst(tr[v])}, scale={lst(ts[v])}, group="{G}")')

# ------------------------------------------------------------------ walls (lime plaster) with door recesses
DW, DH = float(os.environ.get('NHA_DW', '0.290')), float(os.environ.get('NHA_DH', str(round(float(os.environ.get('NHA_WALL', '0.55')) - 0.085, 3))))     # concept: double door ~0.52 of the bay pitch, door height ~94% of the wall height
BAYX = (-0.3667 * SX, 0.0, 0.3667 * SX)
SDX = (-0.66 * SX, 0.66 * SX)
SDW = 0.190
for i, xc in enumerate(BAYX):
    w(f'_cutd{i} = box({DW}, {RC_ + 0.03}, {DH + 0.018}, z0={PZ - 0.002}, at=({xc}, {FY - 0.01 + (RC_ + 0.03) / 2}, 0))')
for i, xc in enumerate(SDX):
    w(f'_cuts{i} = box({SDW}, {RC_ + 0.03}, {DH + 0.018}, z0={PZ - 0.002}, at=({xc}, {YF2 - 0.01 + (RC_ + 0.03) / 2}, 0))')
w(f'wfront = box({2 * EBX}, {TW}, {rfz(FY) - 0.016 - PZ:.4f}, z0={PZ}, at=(0, {FY + TW / 2}, 0)) | cut(_cutd0) | cut(_cutd1) | cut(_cutd2) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
for i, sgn in enumerate((-1, 1)):
    w(f'ebay{i} = box({XW - EBX}, {FY + TW - YF2}, {rfz(YF2) - 0.016 - PZ:.4f}, z0={PZ}, at=({sgn * (XW + EBX) / 2}, {(YF2 + FY + TW) / 2}, 0)) | cut(_cuts{i}) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
w(f'wback = box({2 * XW}, 0.05, {ZW - PZ}, z0={PZ}, at=(0, {BY - 0.025}, 0)) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')
for sgn, nm in ((-1, "wl"), (1, "wr")):
    w(f'{nm} = box(0.05, {BY - YF2}, {ZW - PZ}, z0={PZ}, at=({sgn * (XW - 0.025)}, {(BY + YF2) / 2}, 0)) | bevel(vertical, 0.004, segs=2) | smooth(angle=70) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')

# gables: triangle plaster between wall top and the roof surface
gtop = lambda y, d: max(rfz(y) - d - PZ, ZW - PZ + 0.006)     # never below the wall top (a low pitch made the corner vertices cross)
GOFF = -0.003      # gable plaster reaches 6 mm under the roof surface (deck bottom is 14 mm under it): no dark slot between gable and roof
poly = [(YF2, ZW - PZ), (BY, ZW - PZ), (BY, gtop(BY, GOFF)), (YR, ZR - 0.012 - PZ), (YF2, gtop(YF2, GOFF))]
ptxt = "[" + ",".join("(%.4f,%.4f)" % p for p in poly) + "]"
for sgn, nm in ((-1, "gl"), (1, "gr")):
    xa = -XW if sgn < 0 else XW - 0.05
    w(f'{nm} = extrude2d({ptxt}, 0, 0.05) | rot(90, 0, 0) | rot(0, 0, 90) | move({xa:.4f}, 0, {PZ}) | {mat("plaster", PLASTER, 0.95)} | group("{G}")')

# brick base course (3 courses) on the wall feet: front wall (between doors), back, sides
wp = [[], [], []]; wr = [[], [], []]; wsc = [[], [], []]
BC = 2 if BS > 1.5 else 3
BH2 = BH if BS > 1.5 else 0.022
kk = 900


def wbrick(p, rz):
    global kk
    v = int(h(kk, 11) * 3) % 3
    wp[v].append(p); wr[v].append((0, 0, rz)); wsc[v].append((1.0, 1.0, BH2 / BH)); kk += 1


for c in range(BC):
    z = PZ + (c + 0.5) * BH2
    off = 0.5 * (BL + 0.004) * (c % 2)
    for yy0 in (FY + 0.0085, BY - 0.0085):
        for i in range(int(2 * XW / (BL + 0.004))):
            x = -XW + 0.5 * BL + i * (BL + 0.004) + off
            if x > XW - 0.5 * BL: continue
            yy = (YF2 + 0.0085 if abs(x) > EBX else yy0) if yy0 < 0.2 else yy0
            if yy < 0 and any(abs(x - xc) < DW / 2 + 0.01 for xc in BAYX): continue
            if yy < 0 and any(abs(x - xc) < SDW / 2 + 0.01 for xc in SDX): continue
            wbrick((x, yy, z), 0)
    for xx in (-(XW - 0.0085), XW - 0.0085):
        for i in range(int((BY - YF2) / (BL + 0.004))):
            y = YF2 + 0.5 * BL + i * (BL + 0.004) + off
            if y > BY - 0.5 * BL: continue
            wbrick((xx, y, z), 90)
HB = BC * BH2
w(f'wmorl = box(0.004, {BY - FY - 0.02:.3f}, {HB:.4f}, z0={PZ}, at=({-XW - 0.001:.4f}, {(BY + FY) / 2:.4f}, 0)) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
w(f'wmorr = box(0.004, {BY - FY - 0.02:.3f}, {HB:.4f}, z0={PZ}, at=({XW + 0.001:.4f}, {(BY + FY) / 2:.4f}, 0)) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
w(f'wmorb = box({2 * XW - 0.02:.3f}, 0.004, {HB:.4f}, z0={PZ}, at=(0, {BY + 0.001:.4f}, 0)) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
for k_, (xa_, xb_, yy_) in enumerate(((-XW, -EBX, YF2), (EBX, XW, YF2), (-EBX, BAYX[0] - DW / 2, FY), (BAYX[0] + DW / 2, BAYX[1] - DW / 2, FY), (BAYX[1] + DW / 2, BAYX[2] - DW / 2, FY), (BAYX[2] + DW / 2, EBX, FY))):
    w(f'wmorf{k_} = box({xb_ - xa_ - 0.01:.3f}, 0.004, {HB:.4f}, z0={PZ}, at=({(xa_ + xb_) / 2:.4f}, {yy_ - 0.001:.4f}, 0)) | {mat("mortar", MORTAR, 0.95)} | group("{G}")')
for v in range(3):
    w(f'_brkw{v} = box({BL}, {BD}, {BH}) | bevel(all, 0.0010, segs=3) | smooth(angle=65) | {mat("brick%d" % v, BRICK[v], 0.9)}')
    w(f'wbk{v} = inst(_brkw{v}, at={lst(wp[v])}, rot={lst(wr[v])}, scale={lst(wsc[v])}, group="{G}")')

# plaster blotches: now part of the plaster texture (texture_glb.py), no geometry

# ------------------------------------------------------------------ doors: frame + two leaves with rails, stiles and 3 x 2 raised panels
def door(tag, xc, width, double, yf=FY):
    ym = yf + RC_ + 0.0115
    hh = DH - 0.004
    z0 = PZ + 0.004
    bx(f"{tag}jl", 0.018, RC_ + 0.024, DH + 0.020, xc - width / 2 - 0.006, yf + (RC_ + 0.024) / 2 - 0.004, z0 - 0.002, DOOR_D, 0.85, 0.002, cname="doorframe")
    bx(f"{tag}jr", 0.018, RC_ + 0.024, DH + 0.020, xc + width / 2 + 0.006, yf + (RC_ + 0.024) / 2 - 0.004, z0 - 0.002, DOOR_D, 0.85, 0.002, cname="doorframe")
    bx(f"{tag}lt", width + 0.040, RC_ + 0.024, 0.026, xc, yf + (RC_ + 0.024) / 2 - 0.004, z0 + DH - 0.006, DOOR_D, 0.85, 0.002, cname="doorframe")
    # no sill strip: the concept door leaves meet the floor directly
    nl = 2 if double else 1
    lw = (width - 0.004) / nl
    for l in range(nl):
        lx = xc - width / 2 + (l + 0.5) * (width / nl)
        bx(f"{tag}L{l}", lw, 0.016, hh, lx, ym, z0, DOOR, 0.8, 0.0025, cname="door")
        # stiles / rails (proud)
        for sx in (-1, 1):
            bx(f"{tag}L{l}s{sx + 1}", 0.014, 0.0060, hh - 0.01, lx + sx * (lw / 2 - 0.009), ym - 0.0106, z0 + 0.005, DOOR_D, 0.8, 0.0022, cname="doorrail")
        for ri, rz in enumerate((0.006, 0.45, 0.88)):
            bx(f"{tag}L{l}r{ri}", lw - 0.012, 0.0060, 0.013, lx, ym - 0.0106, z0 + rz * hh - (0.0 if ri < 2 else 0.013), DOOR_D, 0.8, 0.0022, cname="doorrail")
        # panels: 2 columns x 3 rows
        for ci in range(2):
            for pi_, (pz0, ph) in enumerate(((0.045, 0.34), (0.48, 0.18), (0.69, 0.17))):
                if not double and False: pass
                bx(f"{tag}L{l}p{ci}{pi_}", (lw - 0.040) / 2 - 0.004 if double or True else 0.05, 0.0065, ph * hh, lx + (ci - 0.5) * ((lw - 0.04) / 2 + 0.004), ym - 0.0121, z0 + pz0 * hh, DOOR_D, 0.8, 0.0028, cname="doorpanel")
                bx(f"{tag}L{l}g{ci}{pi_}", 0.0022, 0.0012, ph * hh * 0.90, lx + (ci - 0.5) * ((lw - 0.04) / 2 + 0.004), ym - 0.0121 - 0.00325 - 0.0003, z0 + (pz0 + ph * 0.05) * hh, (0.30, 0.18, 0.10), 0.9, 0.0003, cname="doorgroove")
    # handle rings / bolts
    if double:
        for sx in (-1, 1):
            w(f'{tag}hd{sx + 1} = cyl(0.004, 0.0045, segs=10) | rot(90, 0, 0) | move({xc + sx * 0.012:.4f}, {ym - 0.0145:.4f}, {z0 + 0.5 * hh:.4f}) | {mat("metal", (0.34, 0.30, 0.26), 0.5)} | group("{G}")')


for i, xc in enumerate(BAYX):
    door(f"dd{i}", xc, DW, True)
for i, xc in enumerate(SDX):
    door(f"ds{i}", xc, SDW, False, YF2)

# ------------------------------------------------------------------ pillars on stone feet, eave beam, corbels
PX = (-0.53 * SX, -0.1833 * SX, 0.1833 * SX, 0.53 * SX)
PYF = -0.32
beam_z = ZE - 0.089          # beam top = ZE-0.069: visible under the eave edge at el 30 (0.08 behind it)
for i, px in enumerate(PX):
    thick = i in (1, 2)
    r0, r1 = (0.0415, 0.0370) if thick else (0.0195, 0.0175)
    sb, hb = (0.150, 0.120) if thick else (0.074, 0.060)
    hb1, hb2 = hb * 0.58, hb * 0.42
    w(f'pbase{i} = box({sb}, {sb}, {hb1:.4f}, z0={PZ}, at=({px}, {PYF}, 0)) | bevel(all, 0.003, segs=2) | smooth(angle=65) | {mat("stone0", STONE, 0.95)} | group("{G}")')
    w(f'pbcap{i} = box({sb * 0.80:.4f}, {sb * 0.80:.4f}, {hb2:.4f}, z0={PZ + hb1:.4f}, at=({px}, {PYF}, 0)) | bevel(all, 0.007, segs=2) | smooth(angle=65) | {mat("stone0", STONE, 0.95)} | group("{G}")')
    # moss at the foot of the stone base (concept: olive-green band along the lower edge and up the corners)
    MOSS = (0.40, 0.42, 0.14)
    # patchy moss at the foot (concept: irregular olive patches along the lower edge and corners, not a solid band)
    MOSS = (0.40, 0.42, 0.14)
    pn = 0
    for face in range(4):
        for k_ in range(3):
            if h(i * 101 + face * 13 + k_, 71) < 0.35: continue
            wdt = (0.14 + 0.22 * h(i * 101 + face * 13 + k_, 72)) * sb
            hgt = (0.10 + 0.45 * h(i * 101 + face * 13 + k_, 73)) * hb1
            off = (h(i * 101 + face * 13 + k_, 74) - 0.5) * 0.7 * sb
            ax = 0.0 if face < 2 else 1.0
            sgn_ = -1.0 if face % 2 == 0 else 1.0
            bxs, bys = (wdt, 0.006) if ax == 0.0 else (0.006, wdt)
            cx_ = px + (off if ax == 0.0 else sgn_ * (sb / 2 + 0.0005))
            cy_ = PYF + (sgn_ * (sb / 2 + 0.0005) if ax == 0.0 else off)
            w(f'pbm{i}_{pn} = box({bxs:.4f}, {bys:.4f}, {hgt:.4f}, z0={PZ}, at=({cx_:.4f}, {cy_:.4f}, 0)) | bevel(all, 0.002, segs=2) | smooth(angle=65) | {mat("moss", MOSS, 0.95)} | group("{G}")')
            pn += 1
    z0 = PZ + hb
    prof = [(0, 0), (r0 * 1.05, 0), (r0 * 1.04, 0.004), (r0, 0.012), (r1 * 1.02, beam_z - z0 - 0.020), (r1 * 1.12, beam_z - z0 - 0.012), (r1 * 1.12, beam_z - z0 - 0.006), (0, beam_z - z0 - 0.006)]
    w(f'pil{i} = revolve([{",".join("(%.4f,%.4f)" % p for p in prof)}], segs=20) | smooth(angle=60) | move({px}, {PYF}, {z0}) | {mat("wood", WOOD, 0.8)} | group("{G}")')
# one thin porch beam directly under the eave (concept: a single dark line), and 6 small stepped corbels, symmetric about the centre line:
# two at the end-bay outer corners, two on the thin posts, two on the big pillars (concept probe: ~30 x 38 px of the 1536 px image = 0.021 x 0.027 of the object width)
bx("xa", 2 * XW + 0.02, 0.030, 0.040, 0.0, PYF, beam_z - 0.004, (0.40, 0.23, 0.12), 0.85, 0.003, cname="woodbeam")
CORB_W, CORB_D, CORB_H = 0.050, 0.028, 0.062
cpoly = f"[(0,0),(-{CORB_D},0),(-{CORB_D},0.012),(-{CORB_D * 0.65:.4f},0.012),(-{CORB_D * 0.65:.4f},0.034),(-{CORB_D * 0.3:.4f},0.034),(-{CORB_D * 0.3:.4f},0.052),(0,{CORB_H})]"
CORBELS = [(-(XW - 0.045), YF2), ((XW - 0.045), YF2)] + [(sx * 0.53 * SX, PYF - 0.020) for sx in (-1, 1)] + [(sx * 0.1833 * SX, PYF - 0.025) for sx in (-1, 1)]
for i, (cx_, cy_) in enumerate(CORBELS):
    w(f'corb{i} = extrude2d({cpoly}, -{CORB_W / 2}, {CORB_W / 2}) | rot(90, 0, 0) | rot(0, 0, 90) | move({cx_:.4f}, {cy_:.4f}, {beam_z - 0.004 - CORB_H + 0.0:.4f}) | {mat("woodbeam", WOOD_D, 0.85)} | group("{G}")')

# ------------------------------------------------------------------ wall foot: damp band, ragged worn-plaster edge (brick chips) and hanging moss (concept: dark damp band + olive streaks above the plinth)
FOOT_DAMP, FOOT_MOSS = (0.50, 0.36, 0.14), (0.40, 0.41, 0.11)
ZFOOT = PZ + BC * BH2 - 0.004                                 # top of the 3-course brick base on the wall feet
FOOT_T = os.environ.get('NHA_FOOTTEST')
if FOOT_T: FOOT_DAMP, FOOT_MOSS = (1.0, 0.0, 0.0), (0.0, 0.0, 1.0)


def foot_run(tag, axis, fixed, a0, a1, face):
    """boxes along a wall foot: axis 'y' for a side wall at x = fixed, axis 'x' for a front wall at y = fixed; face = outward normal sign"""
    n = max(2, int((a1 - a0) / 0.045))
    for i in range(n):
        a = a0 + (i + 0.5) * (a1 - a0) / n
        wd = (a1 - a0) / n
        hd = 0.030 + 0.016 * h(i + 31, 81)                       # damp band height, ragged
        hm = 0.008 + 0.022 * h(i + 31, 82) ** 1.5                # moss streak, mostly short, a few long
        hc = 0.006 + 0.026 * h(i + 31, 83)                       # brick chip showing through the worn plaster
        for nm, hh, depth, col, cn in ((f"{tag}d{i}", hd, (0.03 if FOOT_T else 0.0035), FOOT_DAMP, "footdamp"), (f"{tag}m{i}", hm, (0.04 if FOOT_T else 0.0050), FOOT_MOSS, "footmoss")):
            if axis == 'y':
                bx(nm, depth, wd * 0.96, hh, fixed + face * depth / 2, a, ZFOOT, col, 0.95, 0.0008, cname=cn)
            else:
                bx(nm, wd * 0.96, depth, hh, a, fixed + face * depth / 2, ZFOOT, col, 0.95, 0.0008, cname=cn)
        if h(i + 31, 84) > 0.65:
            cw = wd * (0.35 + 0.4 * h(i + 31, 85))
            if axis == 'y':
                bx(f"{tag}c{i}", 0.0200, cw, hc, fixed + face * 0.0100, a + (h(i + 31, 86) - 0.5) * wd * 0.4, ZFOOT - 0.002, BRICK[i % 3], 0.9, 0.0008, cname=f"brick{i % 3}")
            else:
                bx(f"{tag}c{i}", cw, 0.0200, hc, a + (h(i + 31, 86) - 0.5) * wd * 0.4, fixed + face * 0.0100, ZFOOT - 0.002, BRICK[i % 3], 0.9, 0.0008, cname=f"brick{i % 3}")


if os.environ.get('NHA_FOOTBOX') == '1': foot_run("fl", 'y', -XW, FY + 0.01, BY - 0.01, -1)         # left gable wall
if os.environ.get('NHA_FOOTBOX') == '1': foot_run("fr", 'y', XW, FY + 0.01, BY - 0.01, 1)           # right gable wall
for k, (xa, xb) in enumerate(((-EBX, BAYX[0] - DW / 2), (BAYX[0] + DW / 2, BAYX[1] - DW / 2), (BAYX[1] + DW / 2, BAYX[2] - DW / 2), (BAYX[2] + DW / 2, EBX))):
    if os.environ.get('NHA_FOOTBOX') == '1': foot_run(f"ff{k}", 'x', FY, xa + 0.01, xb - 0.01, -1)       # piers between the doors
for i, px in enumerate(PX):                                    # moss collar on the stone column bases
    thick = i in (1, 2)
    sb_ = 0.098 if thick else 0.074
    bx(f"pmoss{i}", sb_ + 0.004, sb_ + 0.004, 0.012, px, PYF, PZ, FOOT_MOSS, 0.95, 0.002, cname="footmoss")

# ------------------------------------------------------------------ roof: deck, rafter ends, fascia, tiles (4 colours), ridge cap, moss
SL = (ZR - ZE) / math.sin(TH)        # slope length from the eave edge to the ridge
for sgn, nm in ((-1, "rf"), (1, "rb")):
    # deck plane: box in slope frame, thickness 0.014, tiles sit on its top
    yy0 = YE if sgn < 0 else (YR + (YR - YE))
    sl_y = (YE + YR) / 2 if sgn < 0 else YR + (YR - YE) / 2
    sl_z = (ZE + ZR) / 2
    w(f'{nm}deck = box({2 * (XW + 0.11):.3f}, {SL + 0.02:.4f}, 0.014, z0=-0.014) | rot({math.degrees(TH) if sgn < 0 else -math.degrees(TH)}, 0, 0) | move(0, {sl_y:.4f}, {sl_z:.4f}) | {mat("deck", tuple(min(1.0, c * float(os.environ.get("NHA_DECK", "0.95"))) for c in (0.60, 0.30, 0.17)), 0.9)} | group("{G}")')

# tiles: ONE proto from tile_lib (convex bulged body, rounded lower end, rolled lip as a tube), instanced for every tile
import tile_lib as TL
WT = TL.WT
CP = 0.0700 * TL.SW      # column pitch: neighbours touch (concept: gap ~0.04 W, rows staggered by half a tile)
PITCH_DEG = 90 - math.degrees(TH)
w(TL.prism_stmt())
for v in range(4):
    for side, rz in (("f", 0), ("b", 180)):
        for ch_ in (0, 1):
            w(TL.body_stmt(f"_tilec{ch_}{side}{v}", mat("ngoi%d" % v, TILE[v], 0.75), PITCH_DEG, rz, chips=ch_))
        w(TL.body_stmt(f"_tilem{side}{v}", mat("ngoim%d" % v, TILE[v], 0.75), PITCH_DEG, rz))
        w(TL.body_stmt(f"_tile{side}{v}", mat("ngoi%d" % v, TILE[v], 0.75), PITCH_DEG, rz))
tp = [[[] for _ in range(4)] for _ in range(2)]; tr = [[[] for _ in range(4)] for _ in range(2)]; ts = [[[] for _ in range(4)] for _ in range(2)]
tpm = [[[] for _ in range(4)] for _ in range(2)]; trm = [[[] for _ in range(4)] for _ in range(2)]; tsm = [[[] for _ in range(4)] for _ in range(2)]      # moss tiles (texture 'ngoim')
tpc = [[[[] for _ in range(4)] for _ in range(2)] for _ in range(2)]; trc = [[[[] for _ in range(4)] for _ in range(2)] for _ in range(2)]; tsc = [[[[] for _ in range(4)] for _ in range(2)] for _ in range(2)]
tpn = [[[] for _ in range(4)] for _ in range(2)]; trn = [[[] for _ in range(4)] for _ in range(2)]; tsn = [[[] for _ in range(4)] for _ in range(2)]
ROWP = float(os.environ.get("NHA_ROWF", "0.0525")) * TL.S        # concept: exposure along the slope = 0.75 of the column pitch (screen row 43 px vs tile 74 px = 0.58 at el 24.5 deg and pitch 26: 0.58/0.772)
NR, NCOL = int(SL / ROWP) + 2, int(2 * (XW + 0.11) / CP) + 2
mossc = []
for sgn in (-1, 1):
    for r in range(NR):
        for c in range(NCOL):
            if r % 2 == 0 and c >= NCOL - 1: continue                                  # even rows: 21 tiles, centred; odd rows: 22 tiles, centred
            cx = (c - (NCOL - 2) / 2) * CP if r % 2 == 0 else (c - (NCOL - 1) / 2) * CP
            if abs(cx) > XW + 0.10: continue
            v_ = float(os.environ.get("NHA_V0", str(-0.012 * TL.S))) + r * ROWP + (h(r * 40 + c, 5) - 0.5) * 0.002
            if v_ > SL - float(os.environ.get("NHA_VMAX", str(0.030 * TL.S))): continue
            if sgn < 0:
                y = YE + v_ * math.cos(TH); z = ZE + v_ * math.sin(TH)
            else:
                y = (YR + (YR - YE)) - v_ * math.cos(TH); z = ZE + v_ * math.sin(TH)
            kk_ = r * 31 + c + (0 if sgn < 0 else 777)
            ci = int(h(kk_, 61) * 4) % 4
            tilt = (h(kk_, 62) - 0.5) * 2.4
            si_ = 0 if sgn < 0 else 1
            pos_ = (cx + (h(kk_, 63) - 0.5) * 0.003, y, z); rot_ = (0, 0, (h(kk_, 62) - 0.5) * 1.5); sc_ = (1.0 + (h(kk_, 64) - 0.5) * 0.02, 1.0, 1.0)
            tp[si_][ci].append(pos_); tr[si_][ci].append(rot_); ts[si_][ci].append(sc_)            # every tile has a rim
            mflag = r <= NR // 2 and h(kk_, 69) > (0.60 + 0.035 * r)                                   # moss texture on the lowest three rows, mostly the front slope
            chip_ = (not mflag) and h(kk_, 66) < 0.30
            if chip_:
                c_ = 1 if h(kk_, 67) > 0.5 else 0
                tpc[c_][si_][ci].append(pos_); trc[c_][si_][ci].append(rot_); tsc[c_][si_][ci].append(sc_)
            else:
                (tpm if mflag else tpn)[si_][ci].append(pos_); (trm if mflag else trn)[si_][ci].append(rot_); (tsm if mflag else tsn)[si_][ci].append(sc_)
            if (r <= 1 and h(kk_, 65) > 0.45) or (r <= 4 and h(kk_, 65) > 0.80):
                mossc.append((cx, y - 0.003 * sgn, z + 0.004, 0.40))
# rolled lip: tube along the rounded lower edge (tile_lib), one proto per colour and slope side
for v in range(4):
    lc = tuple(min(1.0, c * 1.26) for c in TILE[v])
    for side, rz in (("f", 0), ("b", 180)):
        if os.environ.get('NHA_RIM', '0') == '1': w(TL.lip_stmt(f"_rim{side}{v}", mat("lip%d" % v, lc, 0.7), PITCH_DEG, rz))
for si_, side in enumerate(("f", "b")):
    for v in range(4):
        if tpn[si_][v]: w(f'tile{side}{v} = inst(_tile{side}{v}, at={lst(tpn[si_][v])}, rot={lst(trn[si_][v])}, scale={lst(tsn[si_][v])}, group="{G}")')
        for c_ in (0, 1):
            if tpc[c_][si_][v]: w(f'tilec{c_}{side}{v} = inst(_tilec{c_}{side}{v}, at={lst(tpc[c_][si_][v])}, rot={lst(trc[c_][si_][v])}, scale={lst(tsc[c_][si_][v])}, group="{G}")')
        if tpm[si_][v]: w(f'tilem{side}{v} = inst(_tilem{side}{v}, at={lst(tpm[si_][v])}, rot={lst(trm[si_][v])}, scale={lst(tsm[si_][v])}, group="{G}")')
        if os.environ.get('NHA_RIM', '0') == '1': w(f'rim{side}{v} = inst(_rim{side}{v}, at={lst(tp[si_][v])}, rot={lst(tr[si_][v])}, scale={lst(ts[si_][v])}, group="{G}")')

# ridge cap: half-round tiles with a raised lip, along the ridge
RS = float(os.environ.get("NHA_RS", "2.30"))      # ridge cap piece length / pitch factor: the concept ridge shows about 13 collars (pieces of about 90 px) along the eave
w(f'_ridge = {K.hcyl(0.032 * TL.S, 0.084 * RS, "x", 0, 0, 0.0)} | intersect(box(0.2, 0.2, 0.05, z0=0, at=(0, 0, 0))) | smooth(angle=65) | {mat("ridge4", TILE[1], 0.75)}')
for sgn_, side_ in ((-1, 'f'), (1, 'b')):
    ang = math.degrees(TH) if sgn_ < 0 else -math.degrees(TH)
    w(f'_rake{side_} = {K.hcyl(0.029 * TL.S, 0.084 * TL.S, "y", 0, 0, 0.0)} | intersect(box(0.2, 0.2, 0.05, z0=0, at=(0, 0, 0))) | smooth(angle=65) | rot({ang:.3f}, 0, 0) | {mat("ridge4", TILE[1], 0.75)}')
    nseg = int(math.ceil(SL / (0.0745 * TL.S)))
    pos_r = []
    for sx_ in (-1, 1):
        for i_ in range(nseg):
            v_ = 0.042 * TL.S + i_ * 0.0745 * TL.S
            if v_ > SL - 0.035 * TL.S: continue                      # the top rake piece stops under the ridge end
            yy_ = (YE + v_ * math.cos(TH)) if sgn_ < 0 else ((YR + (YR - YE)) - v_ * math.cos(TH))
            pos_r.append((sx_ * (XW + 0.04 * TL.S), yy_, ZE + v_ * math.sin(TH) + 0.004 * TL.S))
    w(f'rake{side_} = inst(_rake{side_}, at={lst(pos_r)}, rot={lst([(0, 0, 0)] * len(pos_r))}, scale={lst([(1.0, 1.0, 1.0)] * len(pos_r))}, group="{G}")')
NRP = int(2 * (XW + 0.02 * TL.S) / (0.0745 * RS)) + 1      # ridge ends flush with the rake rolls (no protruding domes at the corners)
rp = [((i - (NRP - 1) / 2) * 0.0745 * RS, YR, ZR + 0.004 * TL.S) for i in range(NRP)]
w(f'ridge = inst(_ridge, at={lst(rp)}, rot={lst([(0, 0, 0)] * len(rp))}, scale={lst([(1.0, 1.0, 1.0)] * len(rp))}, group="{G}")')
if False: w(f'_rlip = {K.hcyl(0.0385, 0.012, "x", 0, 0, 0.0)} | intersect(box(0.2, 0.2, 0.06, z0=0, at=(0, 0, 0))) | smooth(angle=65) | {mat("ridge5", TILE[2], 0.75)}')
lp = []
if False: w(f'rlip = inst(_rlip, at={lst(lp)}, rot={lst([(0, 0, 0)] * len(lp))}, scale={lst([(1.0, 1.0, 1.0)] * len(lp))}, group="{G}")')

# moss: tufts at the lower tile rows and on the brick feet
K.MOSS_TONES[:] = [(0.57, 0.45, 0.12), (0.52, 0.44, 0.16), (0.62, 0.55, 0.20), (0.45, 0.38, 0.12)]   # probe: roof moss #92721D, plinth moss #856B2D
bm = []
for i in range(130):
    sd = int(h(i, 71) * 4)
    t = h(i, 72)
    if sd == 0: bm.append((-PLX + 2 * PLX * t, -(PF + 0.040), 0.034 + 0.02 * h(i, 73), 0.5))
    elif sd == 1: bm.append((PLX + 0.002, -PF + (PBK + PF) * t, 0.034 + 0.02 * h(i, 73), 0.5))
    elif sd == 2: bm.append((-PLX - 0.002, -PF + (PBK + PF) * t, 0.034 + 0.02 * h(i, 73), 0.5))
    else: bm.append((-PLX + 2 * PLX * t, PBK + 0.03, 0.034 + 0.02 * h(i, 73), 0.5))
for ln in K._tuft_leaves("mossb", G, bm, 11, n=3):
    w(ln)
for ln in K._tuft_leaves("mosst", G, mossc, 21, n=3):
    w(ln)
print("\n".join(out))
