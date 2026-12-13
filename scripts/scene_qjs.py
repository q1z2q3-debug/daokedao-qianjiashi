#!/usr/bin/env python3
"""《千家诗》卷一 001–006 主图：分层代码作画（1328×1776）。

三定先行：每首诗定人、定地、定时；物候不混入。孩子只以背影或侧影入画，不画正脸。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "docs", "img")
W, H = sp.W, sp.H

DAY = [(0.0, (238, 234, 220)), (0.45, (220, 214, 190)), (0.62, (204, 198, 172)), (1.0, (192, 190, 166))]
DUSK = [(0.0, (24, 32, 54)), (0.42, (54, 56, 68)), (0.60, (84, 74, 66)), (1.0, (22, 26, 34))]
INK_D = (52, 44, 36)
INK_N = (236, 228, 206)


def ground(d, y0, c1, c2, wob=10, seed=5):
    random.seed(seed)
    pts = [(0, H), (0, y0)]
    x = 0
    while x <= W:
        pts.append((x, y0 + random.randint(-wob, wob)))
        x += 120
    pts += [(W, y0), (W, H)]
    d.polygon(pts, fill=c1 + (255,))
    d.polygon([(0, H), (0, y0 + 70), (W, y0 + 40), (W, H)], fill=c2 + (255,))


def blossom(d, cx, cy, r, n, cols, seed):
    random.seed(seed)
    for _ in range(n):
        a = random.uniform(0, 2 * math.pi)
        rr = random.uniform(0, r)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.7
        s = random.randint(5, 9)
        d.ellipse([x - s, y - s, x + s, y + s], fill=random.choice(cols) + (230,))


def figure(d, cx, cy, h=150, cloth=(58, 62, 74), skin=(206, 176, 142), child=False):
    """背影小人：头 + 肩身 + 下摆。不画面部。"""
    hh = h * (0.62 if child else 1.0)
    hr = hh * 0.11
    d.ellipse([cx - hr, cy - hh, cx + hr, cy - hh + 2 * hr], fill=(52, 44, 38, 255))
    d.polygon([(cx - hh * 0.17, cy), (cx - hh * 0.14, cy - hh + 2.1 * hr),
               (cx + hh * 0.14, cy - hh + 2.1 * hr), (cx + hh * 0.17, cy)], fill=cloth + (255,))
    d.polygon([(cx - hh * 0.17, cy), (cx - hh * 0.21, cy + hh * 0.06),
               (cx + hh * 0.21, cy + hh * 0.06), (cx + hh * 0.17, cy)], fill=(44, 46, 54, 255))


def willow(d, bx, by, scale=1.0, seed=7, col=(150, 168, 96)):
    random.seed(seed)
    d.line([(bx, by), (bx + 14 * scale, by - 300 * scale)], fill=(74, 60, 46, 255), width=int(18 * scale))
    for k in range(7):
        x0 = bx + 10 * scale + random.randint(-50, 50) * scale
        y0 = by - (120 + k * 36) * scale
        d.line([(bx + 10 * scale, y0 + 40), (x0, y0)], fill=(74, 60, 46, 255), width=int(5 * scale))
        for _ in range(9):
            sx = x0 + random.randint(-30, 30)
            ey = y0 + random.randint(140, 300)
            d.line([(x0, y0), (sx, ey)], fill=(96, 110, 66, 225), width=2)
            for t in range(4):
                ly = y0 + int((ey - y0) * (t / 3.0 + 0.12))
                sp.leaf(d, sx + random.randint(-10, 10), ly, random.randint(8, 13),
                        random.choice([col, (150, 164, 92), (122, 142, 80), (172, 176, 104)]))


def swing(d, cx, cy, w=230, h=250):
    d.ellipse([cx - w - 40, cy - 12, cx + w + 40, cy + 26], fill=(10, 12, 16, 120))
    for sx in (cx - w, cx + w):
        d.line([(sx, cy), (sx - 14, cy - h)], fill=(104, 80, 52, 255), width=9)
        d.line([(sx, cy), (sx + 14, cy - h)], fill=(84, 64, 42, 255), width=9)
        d.line([(sx - 14, cy - h / 3), (sx + 14, cy - h / 3)], fill=(96, 74, 48, 255), width=5)
    d.line([(cx - w - 4, cy - h), (cx + w + 4, cy - h)], fill=(96, 72, 46, 255), width=8)
    for sx in (cx - 52, cx + 52):
        d.line([(sx, cy - h + 6), (sx, cy - 84)], fill=(168, 148, 112, 255), width=3)
    d.rectangle([cx - 70, cy - 90, cx + 70, cy - 74], fill=(126, 96, 62, 255))
    d.polygon([(cx - 70, cy - 74), (cx + 70, cy - 74), (cx + 62, cy - 66), (cx - 62, cy - 66)], fill=(96, 72, 46, 255))


def gate(d, cx, y, col=(96, 80, 62)):
    d.rectangle([0, y - 150, W, y], fill=(128, 112, 88, 255))
    d.rectangle([0, y - 150, W, y - 138], fill=(150, 134, 108, 255))
    d.rectangle([cx - 240, y - 250, cx + 240, y], fill=col + (255,))
    d.rectangle([cx - 240, y - 250, cx + 240, y - 238], fill=(128, 108, 84, 255))
    d.rectangle([cx - 62, y - 210, cx + 62, y], fill=(52, 40, 32, 255))
    for gx in range(int(cx - 46), int(cx + 48), 28):
        for gy in (y - 180, y - 140, y - 100):
            d.ellipse([gx - 4, gy - 4, gx + 4, gy + 4], fill=(166, 146, 96, 255))


def rain(d, n=220, seed=11, col=(214, 218, 220)):
    random.seed(seed)
    for _ in range(n):
        x = random.randint(0, W); y = random.randint(150, H - 260)
        l = random.randint(24, 46)
        d.line([(x, y), (x - 10, y + l)], fill=col + (70,), width=2)


def scene1():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 900, [(210, 250), (268, 190)])
    sp.ridges(d, 980, [(940, (176, 182, 168), 40)])
    sp.water(d, 1010, deep=(150, 162, 148), band=(196, 208, 190, 14), ripple=(210, 220, 200, 40), seed=3)
    ground(d, 1290, (142, 152, 104), (122, 134, 92), seed=5)
    willow(d, 210, 1440, 1.0, seed=9)
    willow(d, 320, 1470, 0.8, seed=13, col=(160, 176, 106))
    sp.grass(d, 60, 1220, 1560, slope=-0.02, col=(120, 132, 76, 210))
    blossom(d, 1140, 1470, 120, 90, [(214, 120, 120), (226, 158, 120), (206, 190, 120)], seed=21)
    figure(d, 760, 1500, 150, cloth=(64, 68, 78))
    figure(d, 700, 1520, 96, cloth=(120, 104, 96), child=True)
    sp.caption(d, "春日偶成", "〔宋〕程颢", ["云淡风轻近午天，", "傍花随柳过前川。", "时人不识余心乐，", "将谓偷闲学少年。"],
               note="春 · 行吟", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson001.png"))


def scene2():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 640, [(196, 230)])
    sp.ridges(d, 900, [(870, (170, 178, 168), 44)])
    sp.water(d, 930, deep=(146, 166, 160), band=(200, 212, 198, 16), ripple=(214, 224, 208, 44), seed=4)
    ground(d, 1180, (136, 150, 100), (116, 132, 90), seed=8)
    for i, cx in enumerate([300, 520, 820, 1060]):
        blossom(d, cx, 1400 + (i % 2) * 60, 150, 120,
                [(196, 80, 84), (214, 96, 110), (226, 140, 96), (188, 70, 96), (232, 186, 120)], seed=31 + i)
    willow(d, 1180, 1500, 0.9, seed=17)
    figure(d, 690, 1440, 160, cloth=(70, 74, 84))
    sp.caption(d, "春日", "〔宋〕朱熹", ["胜日寻芳泗水滨，", "无边光景一时新。", "等闲识得东风面，", "万紫千红总是春。"],
               note="春 · 寻芳泗水", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson002.png"))


def scene3():
    img, d = sp.canvas(); sp.vgrad(img, d, DUSK)
    sp.stars(d, ymax=760, n=70, seed=41, avoid=(1040, 260, 170))
    sp.moon(d, 1040, 300, 96)
    sp.ridges(d, 1010, [(980, (30, 36, 48), 40)])
    ground(d, 1080, (40, 44, 44), (30, 34, 36), seed=12)
    sp.hut(d, 960, 980, lamp=True)
    swing(d, 430, 1420, 250, 330)
    blossom(d, 1220, 1500, 130, 60, [(150, 120, 130), (172, 130, 120)], seed=51)
    sp.glow(d, 960, 1020, 60, layers=6, a0=6, a_step=2, grow=30)
    figure(d, 820, 1520, 140, cloth=(30, 34, 46))
    sp.caption(d, "春宵", "〔宋〕苏轼", ["春宵一刻值千金，", "花有清香月有阴。", "歌管楼台声细细，", "秋千院落夜沉沉。"],
               note="春夜 · 楼台", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson003.png"))


def scene4():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 780, [(230, 270)])
    sp.ridges(d, 860, [(820, (176, 182, 168), 36)])
    ground(d, 980, (146, 152, 108), (126, 132, 96), seed=14)
    gate(d, 1000, 1120)
    willow(d, 300, 1440, 1.05, seed=19, col=(172, 176, 100))
    willow(d, 520, 1490, 0.85, seed=23, col=(150, 164, 92))
    sp.grass(d, 60, 1260, 1560, slope=-0.02, col=(126, 140, 82, 210))
    for i in range(9):
        figure(d, 640 + i * 46, 1600 + (i % 3) * 8, 70, cloth=(96, 92, 88))
    sp.caption(d, "城东早春", "〔唐〕杨巨源", ["诗家清景在新春，", "绿柳才黄半未匀。", "若待上林花似锦，", "出门俱是看花人。"],
               note="早春 · 柳色", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson004.png"))


def scene5():
    img, d = sp.canvas(); sp.vgrad(img, d, DUSK)
    sp.stars(d, ymax=700, n=50, seed=61, avoid=(920, 250, 150))
    sp.moon(d, 920, 250, 88)
    ground(d, 1060, (42, 44, 46), (32, 34, 38), seed=16)
    sp.fence(d, 60, 1150, 1290, 1440, col=(112, 90, 60), gap=46, rails=(1300, 1400))
    blossom(d, 250, 1150, 96, 46, [(150, 118, 126), (168, 128, 120)], seed=71)
    random.seed(77)
    for i in range(26):
        x = random.randint(110, 1100); y = random.randint(1302, 1396)
        d.ellipse([x - 20, y - 11, x + 20, y + 11], fill=(16, 18, 24, 150))
    for i in range(8):
        x = random.randint(1100, 1260); y = random.randint(1420, 1520)
        d.ellipse([x - 24, y - 12, x + 24, y + 12], fill=(16, 18, 24, 90))
    sp.lantern(d, 1180, 1200)
    sp.caption(d, "春夜", "〔宋〕王安石", ["金炉香烬漏声残，", "剪剪轻风阵阵寒。", "春色恼人眠不得，", "月移花影上栏杆。"],
               note="春夜 · 花影", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson005.png"))


def scene6():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (212, 214, 206)), (0.5, (198, 202, 194)), (1.0, (152, 158, 140))])
    sp.ridges(d, 900, [(880, (176, 182, 170), 26)])
    d.rectangle([0, 980, W, H], fill=(140, 136, 126, 255))
    for y in range(996, H, 60):
        d.line([(0, y), (W, y)], fill=(126, 122, 112, 255), width=2)
    d.rectangle([0, 980, W, 1010], fill=(158, 164, 128, 255))
    random.seed(88)
    for x in range(40, W, 26):
        d.line([(x, 984), (x - 4, 1004)], fill=(132, 150, 92, 210), width=3)
    rain(d, 520, seed=91)
    figure(d, 560, 1380, 160, cloth=(78, 84, 96))
    d.arc([452, 1140, 668, 1330], 195, 345, fill=(66, 68, 72, 255), width=7)
    d.line([(560, 1180), (560, 1330)], fill=(120, 100, 72, 255), width=5)
    sp.caption(d, "初春小雨", "〔唐〕韩愈", ["天街小雨润如酥，", "草色遥看近却无。", "最是一年春好处，", "绝胜烟柳满皇都。"],
               note="初春 · 小雨", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson006.png"))


def montage(paths, out):
    thumbs = [Image.open(p).resize((420, 561)) for p in paths]
    sheet = Image.new("RGB", (420 * 3 + 40, 561 * 2 + 30), (247, 244, 238))
    for i, t in enumerate(thumbs):
        sheet.paste(t, (10 + (i % 3) * 430, 10 + (i // 3) * 571))
    sheet.save(out)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ps = [f() for f in (scene1, scene2, scene3, scene4, scene5, scene6)]
    print("\n".join(ps))
    print("montage", montage(ps, os.path.join(os.path.dirname(HERE), ".chk", "qjs_figs.png")))
