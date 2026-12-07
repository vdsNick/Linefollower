#!/usr/bin/env python3
"""Line follower - draagprint (plan A). Genereert netlijst, autoroute, Gerbers, drill en preview.
Alle maten in mm, oorsprong linksboven, y naar beneden. 2 lagen, through-hole."""
import math, heapq, json, sys
import numpy as np
from scipy.ndimage import binary_dilation

BW, BH = 60.0, 104.0
G = 0.254                       # rasterstap
NX, NY = int(BW / G) + 1, int(BH / G) + 1
CLEAR = 0.38
PAD_D, PAD_DRILL = 1.8, 1.0
VIA_D, VIA_DRILL = 0.9, 0.4
HOLE_D, HOLE_PAD = 3.2, 6.0

# ---------------- onderdelen ----------------
parts = []      # (ref, [(pinname, x, y, net)], silk-rect (x0,y0,x1,y1) of None, label)
def snap(v): return round(v / G) * G
def part(ref, pads, rect=None, label=None):
    pads = [(a, snap(x), snap(y), n) for (a, x, y, n) in pads]
    parts.append(dict(ref=ref, pads=pads, rect=rect, label=label or ref))

P = 2.54
# ESP32 DevKit V1 (30 pins, antenne boven, USB onder)
ESP_LX, ESP_RX, ESP_Y1 = 18.542, 18.542 + 22.86, 64.4
left = ["EN", "VP", "VN", "D34", "D35", "D32", "D33", "D25", "D26", "D27", "D14", "D12", "D13", "GND", "VIN"]
right = ["D23", "D22", "TX0", "RX0", "D21", "D19", "D18", "D5", "TX2", "RX2", "D4", "D2", "D15", "GND", "3V3"]
lnet = {"D33": "BIN2", "D25": "BIN1", "D26": "AIN1", "D27": "AIN2", "GND": "GND", "VIN": "5V"}
rnet = {"TX2": "UART_TX", "RX2": "UART_RX"}       # rechter GND blijft vrij (zoals in het schema)
pads = []
for k, n in enumerate(left):
    pads.append((f"L{k+1}:{n}", ESP_LX, ESP_Y1 + k * P, lnet.get(n)))
for k, n in enumerate(right):
    pads.append((f"R{k+1}:{n}", ESP_RX, ESP_Y1 + k * P, rnet.get(n)))
part("U1", pads, (ESP_LX - 1.27 - 0.2, ESP_Y1 - 4.0, ESP_RX + 1.27 + 0.2, ESP_Y1 + 14 * P + 4.5), "ESP32 DevKit V1 (30 pins)")

# MT3608-modules: 4 pads op een 2,54-raster. LEN / WID = aanname, zie readme
LEN, WID = 33.02, 12.70
def mt(ref, x0, y0, label, vout):
    pads = [("IN+", x0, y0, "VBAT"), ("IN-", x0, y0 + WID, "GND"),
            ("OUT+", x0 + LEN, y0, vout), ("OUT-", x0 + LEN, y0 + WID, "GND")]
    part(ref, pads, (x0 - 2, y0 - 2, x0 + LEN + 2, y0 + WID + 2), label)
mt("U6", 9.0, 6.0, "step-up B 6,0 V (H-brug)", "V6")
mt("U4", 9.0, 25.0, "step-up A 5,0 V (ESP + sensor)", "5V")

# DRV8833-module: 2 rijen van 6 (aanname: rij-afstand 15,24 mm; volgorde zie readme)
DY1, DY2, DXR = 42.5, 57.74, 21.7
pw = ["VCC", "GND", "OUT1", "OUT2", "OUT3", "OUT4"]
pc = ["EEP", "IN1", "IN2", "IN3", "IN4", "ULT"]
pwn = {"VCC": "V6", "GND": "GND", "OUT1": "M1A", "OUT2": "M1B", "OUT3": "M2A", "OUT4": "M2B"}
pcn = {"IN1": "AIN1", "IN2": "AIN2", "IN3": "BIN1", "IN4": "BIN2"}
pads = []
for i, n in enumerate(pw): pads.append((n, DXR - i * P, DY1, pwn[n]))
for i, n in enumerate(pc): pads.append((n, DXR - i * P, DY2, pcn.get(n)))
part("U2", pads, (DXR - 5 * P - 3, DY1 - 2.5, DXR + 3, DY2 + 2.5), "DRV8833 module")

def hdr(ref, x, y, names, nets, label, horiz=False):
    pads = [(n, x + (i * P if horiz else 0), y + (0 if horiz else i * P), nets[i]) for i, n in enumerate(names)]
    xs = [p[1] for p in pads]; ys = [p[2] for p in pads]
    part(ref, pads, (min(xs) - 1.5, min(ys) - 1.5, max(xs) + 1.5, max(ys) + 1.5), label)
hdr("J1", 7.0, 84.0, ["BAT+", "BAT-"], ["BATP", "GND"], "accu 21700")
hdr("SW1", 7.0, 74.0, ["1", "2"], ["BATP", "VBAT"], "schakelaar SW1")
hdr("M1", 28.0, 44.0, ["M1-A", "M1-B"], ["M1A", "M1B"], "motor links")
hdr("M2", 34.0, 44.0, ["M2-A", "M2-B"], ["M2A", "M2B"], "motor rechts")
hdr("J2", 52.0, 80.0, ["RX", "TX", "5V", "GND"], ["UART_TX", "UART_RX", "5V", "GND"], "sensor Yahboom")
part("C1", [("+", 27.5, 53.5, "V6"), ("-", 31.05, 53.5, "GND")], (25.0, 50.5, 33.5, 56.5), "C1 470 uF")

holes = [(3.5, 3.5), (BW - 3.5, 3.5), (3.5, BH - 3.5), (BW - 3.5, BH - 3.5)]

# ---------------- netlijst ----------------
nets = {}
for p in parts:
    for (pn, x, y, n) in p["pads"]:
        if n: nets.setdefault(n, []).append((p["ref"] + "." + pn, x, y))
width = {"GND": 0.8, "VBAT": 1.2, "BATP": 1.2, "5V": 0.8, "V6": 1.0, "M1A": 0.8, "M1B": 0.8, "M2A": 0.8, "M2B": 0.8}
def wof(n): return width.get(n, 0.4)

# ---------------- raster / router ----------------
def ci(x): return int(round(x / G))
OWN = [np.full((NX, NY), -1, dtype=np.int16) for _ in range(2)]
netid = {n: i for i, n in enumerate(nets)}
def disk(cx, cy, r):
    R = int(math.ceil(r / G)) + 1
    for i in range(max(0, cx - R), min(NX, cx + R + 1)):
        for j in range(max(0, cy - R), min(NY, cy + R + 1)):
            if (i - cx) ** 2 + (j - cy) ** 2 <= (r / G) ** 2: yield i, j
def stamp(layer, x, y, r, nid):
    for i, j in disk(ci(x), ci(y), r): OWN[layer][i, j] = nid
# padkoper (beide lagen), montagegaten als obstakel (id 999)
for p in parts:
    for (pn, x, y, n) in p["pads"]:
        for L in (0, 1): stamp(L, x, y, PAD_D / 2, netid[n] if n else 998)
for (x, y) in holes:
    for L in (0, 1): stamp(L, x, y, HOLE_PAD / 2 + 0.2, 999)
# rand
edge = np.zeros((NX, NY), bool)
m = ci(0.5)
edge[:m, :] = edge[-m:, :] = True; edge[:, :m] = edge[:, -m:] = True

def struct(r):
    R = int(math.ceil(r / G))
    yy, xx = np.ogrid[-R:R + 1, -R:R + 1]
    return (xx * xx + yy * yy) <= (r / G) ** 2

tracks, vias = [], []     # (net, layer, x1,y1,x2,y2,w) ; (net,x,y)

def route_net(n):
    pts = nets[n]; nid = netid[n]; w = wof(n)
    if len(pts) < 2: return True
    rt = w / 2 + CLEAR
    blk = []
    for L in (0, 1):
        f = (OWN[L] != -1) & (OWN[L] != nid)
        b = binary_dilation(f, structure=struct(rt)) | binary_dilation(edge, structure=struct(rt - 0.0))
        blk.append(b)
    fv = [(OWN[L] != -1) & (OWN[L] != nid) for L in (0, 1)]
    vblk = binary_dilation(fv[0] | fv[1], structure=struct(VIA_D / 2 + CLEAR)) | binary_dilation(edge, structure=struct(VIA_D / 2 + CLEAR))
    tree = {(0, ci(pts[0][1]), ci(pts[0][2])), (1, ci(pts[0][1]), ci(pts[0][2]))}
    remaining = list(pts[1:])
    while remaining:
        # dichtstbijzijnde pad bij boom
        def dist(p):
            return min(abs(c[1] - ci(p[1])) + abs(c[2] - ci(p[2])) for c in tree)
        remaining.sort(key=dist); tgt = remaining.pop(0)
        tx, ty = ci(tgt[1]), ci(tgt[2])
        ok = False
        dist_ = {}; prev = {}
        pq = []
        for c in tree:
            dist_[c] = 0; heapq.heappush(pq, (math.hypot(c[1] - tx, c[2] - ty), 0.0, c))
        goal = None
        while pq:
            _, d, c = heapq.heappop(pq)
            if d > dist_.get(c, 1e18): continue
            L, i, j = c
            if i == tx and j == ty: goal = c; break
            for di, dj, cost in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
                ni, nj = i + di, j + dj
                if not (0 <= ni < NX and 0 <= nj < NY): continue
                if blk[L][ni, nj]: continue
                if di and dj and (blk[L][i + di, j] or blk[L][i, j + dj]): continue
                nc = (L, ni, nj); nd = d + cost + (0.15 if (di, dj) != prev.get(c, (None,))[0:2] and c in prev else 0)
                if nd < dist_.get(nc, 1e18):
                    dist_[nc] = nd; prev[nc] = (di, dj, c)
                    heapq.heappush(pq, (nd + math.hypot(ni - tx, nj - ty), nd, nc))
            # via
            if not vblk[i, j]:
                nc = (1 - L, i, j); nd = d + 12
                if not blk[1 - L][i, j] and nd < dist_.get(nc, 1e18):
                    dist_[nc] = nd; prev[nc] = (0, 0, c)
                    heapq.heappush(pq, (nd + math.hypot(i - tx, j - ty), nd, nc))
        if goal is None:
            print("ROUTE FAIL", n, tgt[0]); return False
        # pad terug naar boom
        path = [goal]
        while path[-1] in prev: path.append(prev[path[-1]][2])
        path.reverse()
        for a, b in zip(path, path[1:]):
            if a[0] != b[0]:
                vias.append((n, a[1] * G, a[2] * G));
                for L in (0, 1): stamp(L, a[1] * G, a[2] * G, VIA_D / 2, nid)
            else:
                tracks.append((n, a[0], a[1] * G, a[2] * G, b[1] * G, b[2] * G, w))
                for t in np.linspace(0, 1, 4):
                    stamp(a[0], (a[1] + (b[1] - a[1]) * t) * G, (a[2] + (b[2] - a[2]) * t) * G, w / 2, nid)
        # laag-onafhankelijk: pad is doorverbonden
        for c in path: tree.add(c)
        tree.add((0, tx, ty)); tree.add((1, tx, ty))
        # boomcellen die al via-verbonden zijn niet nodig
    return True

order = ["UART_TX", "UART_RX", "AIN1", "AIN2", "BIN1", "BIN2", "M1A", "M1B", "M2A", "M2B", "V6", "5V", "VBAT", "BATP", "GND"]
ok = True
for n in order:
    if n in nets and not route_net(n): ok = False

# samenvoegen collineaire segmenten
def merge(tr):
    out = []
    for t in tr:
        if out:
            p = out[-1]
            if p[0] == t[0] and p[1] == t[1] and abs(p[4] - t[2]) < 1e-6 and abs(p[5] - t[3]) < 1e-6 and p[6] == t[6]:
                d1 = (p[4] - p[2], p[5] - p[3]); d2 = (t[4] - t[2], t[5] - t[3])
                if abs(d1[0] * d2[1] - d1[1] * d2[0]) < 1e-9 and d1[0] * d2[0] + d1[1] * d2[1] > 0:
                    out[-1] = (p[0], p[1], p[2], p[3], t[4], t[5], p[6]); continue
        out.append(t)
    return out
tracks = merge(tracks)

json.dump(dict(ok=ok, nets={n: [p[0] for p in v] for n, v in nets.items()}, tracks=len(tracks), vias=len(vias)), open("result.json", "w"), indent=1)
import pickle
pickle.dump(dict(parts=parts, tracks=tracks, vias=vias, holes=holes, nets=nets, ok=ok), open("design.pkl", "wb"))
print("ok", ok, "tracks", len(tracks), "vias", len(vias))
