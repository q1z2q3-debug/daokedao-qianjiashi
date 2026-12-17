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




def door_pair(d, cx, cy, w=440, h=580, red=(146, 50, 42), gold=(196, 162, 90)):
    """朱门两扇：门框、门钉、新桃符。"""
    d.rectangle([cx - w / 2 - 26, cy - h - 26, cx + w / 2 + 26, cy + 10], fill=(96, 72, 52, 255))
    for k in (-1, 1):
        x0 = cx + (k * w / 2) - (w / 2 if k < 0 else 0)
        d.rectangle([x0, cy - h, x0 + w / 2 - 6, cy], fill=red + (255,))
        for gx in range(int(x0 + 28), int(x0 + w / 2 - 20), 46):
            for gy in (cy - h + 60, cy - h + 150, cy - h + 240, cy - h + 330):
                d.ellipse([gx - 7, gy - 7, gx + 7, gy + 7], fill=gold + (255,))
    d.rectangle([cx - 6, cy - h, cx + 6, cy], fill=(96, 72, 52, 255))
    for k in (-1, 1):
        bx = cx + k * (w / 4) - 44
        d.rectangle([bx, cy - h + 70, bx + 88, cy - h + 300], fill=(172, 66, 50, 255))
        d.rectangle([bx + 6, cy - h + 76, bx + 82, cy - h + 294], fill=(196, 92, 66, 255))
        d.line([(bx + 44, cy - h + 110), (bx + 44, cy - h + 262)], fill=gold + (200,), width=3)
    d.rectangle([cx - w / 2 - 40, cy, cx + w / 2 + 40, cy + 26], fill=(84, 66, 48, 255))


def lantern_row(d, ys, xs, warm=(255, 206, 110)):
    for x in xs:
        for y in ys:
            d.line([(x, y - 90), (x, y - 26)], fill=(88, 66, 44, 255), width=2)
            sp.lantern(d, x, y)


def hall(d, cx, cy, w=700, h=430, wall=(96, 54, 46), roof=(64, 48, 40)):
    """殿：重檐、柱、门。"""
    d.polygon([(cx - w / 2 - 60, cy - h), (cx + w / 2 + 60, cy - h),
               (cx + w / 2 + 10, cy - h - 54), (cx - w / 2 - 10, cy - h - 54)], fill=roof + (255,))
    d.polygon([(cx - w / 2 - 30, cy - h + 64), (cx + w / 2 + 30, cy - h + 64),
               (cx + w / 2, cy - h + 18), (cx - w / 2, cy - h + 18)], fill=roof + (255,))
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=wall + (255,))
    for px in range(int(cx - w / 2 + 40), int(cx + w / 2 - 20), 110):
        d.rectangle([px, cy - h + 70, px + 18, cy], fill=(132, 46, 40, 255))
    d.rectangle([cx - 90, cy - h + 120, cx + 90, cy], fill=(58, 38, 32, 255))


def steps(d, y0, y1, n=5, col=(122, 86, 74)):
    hh = (y1 - y0) / n
    for i in range(n):
        wpad = i * 26
        d.rectangle([W / 2 - 300 - wpad, y0 + i * hh, W / 2 + 300 + wpad, y0 + (i + 1) * hh], fill=col + (255,))


def xunlong(d, cx, cy, w=150, h=180, col=(150, 128, 92)):
    """薰笼：竹笼圆顶 + 覆巾 + 一缕烟。"""
    d.polygon([(cx - w / 2 - 8, cy + h / 2), (cx - w / 2 - 8, cy),
               (cx - 18, cy - h), (cx + 18, cy - h), (cx + w / 2 + 8, cy),
               (cx + w / 2 + 8, cy + h / 2)], fill=(96, 80, 58, 255))
    d.polygon([(cx - w / 2 + 6, cy + h / 2 - 6), (cx - w / 2 + 6, cy + 6),
               (cx - 14, cy - h + 14), (cx + 14, cy - h + 14), (cx + w / 2 - 6, cy + 6),
               (cx + w / 2 - 6, cy + h / 2 - 6)], fill=col + (255,))
    for i in range(1, 6):
        yy = cy - h + 30 + i * 46
        d.line([(cx - w / 2 + 4 + i * 5, yy), (cx + w / 2 - 4 - i * 5, yy)], fill=(120, 100, 70, 255), width=2)
    for k in (-1, 1):
        d.line([(cx + k * (w / 2 - 4), cy + 6), (cx + k * (14), cy - h + 16)], fill=(120, 100, 70, 255), width=2)
    d.ellipse([cx - 70, cy - h - 6, cx + 70, cy - h + 34], fill=(196, 186, 168, 255))
    d.line([(cx - w / 2, cy), (cx + w / 2, cy)], fill=(112, 92, 66, 255), width=5)
    random.seed(97)
    for i in range(6):
        x = cx + random.randint(-36, 36); y = cy - h - 20 - i * 26
        d.line([(x, y), (x + random.randint(-10, 14), y - 24)], fill=(210, 206, 196, 60), width=3)



def scene7():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 210, 182)), (0.5, (226, 194, 160)), (1.0, (176, 150, 118))])
    sp.clouds(d, 950, [(190, 230)])
    sp.ridges(d, 900, [(880, (168, 146, 124), 26)])
    ground(d, 1010, (150, 132, 100), (128, 110, 84), seed=101)
    door_pair(d, 700, 1400, 470, 610)
    random.seed(103)
    for i in range(60):
        x = random.randint(300, 1100); y = random.randint(1440, 1700)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=random.choice([(170, 60, 48), (196, 128, 70), (150, 52, 44)]) + (220,))
    figure(d, 300, 1520, 170, cloth=(72, 60, 52))
    figure(d, 356, 1546, 104, cloth=(120, 92, 76), child=True)
    sp.caption(d, "元日", "〔宋〕王安石", ["爆竹声中一岁除，", "春风送暖入屠苏。", "千门万户曈曈日，", "总把新桃换旧符。"],
               note="元日 · 换符", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson007.png"))


def scene8():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 30, 52)), (0.5, (58, 52, 66)), (1.0, (20, 20, 26))])
    sp.stars(d, ymax=820, n=56, seed=111)
    sp.moon(d, 300, 300, 62)
    hall(d, 760, 1170, 720, 420, wall=(112, 62, 52), roof=(62, 44, 38))
    for i in range(7):
        figure(d, 470 + i * 84, 1340, 150, cloth=(66, 44, 46))
    for x in (520, 640, 880, 1000):
        d.line([(x, 748), (x, 774)], fill=(88, 66, 44, 255), width=2)
        d.rectangle([x - 10, 774, x + 10, 800], fill=(72, 50, 36, 255))
        d.ellipse([x - 8, 776, x + 8, 796], fill=(255, 208, 116, 255))
        sp.glow(d, x, 786, 12, layers=3, a0=6, a_step=4, grow=10)
    sp.glow(d, 760, 690, 30, layers=4, a0=5, a_step=2, grow=18, color=(255, 170, 130))
    sp.caption(d, "上元侍宴", "〔宋〕苏轼", ["淡月疏星绕建章，", "仙风吹下御炉香。", "侍臣鹄立通明殿，", "一朵红云捧玉皇。"],
               note="上元 · 宫宴", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson008.png"))


def scene9():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 222, 214)), (0.5, (198, 206, 194)), (1.0, (150, 162, 136))])
    sp.ridges(d, 880, [(850, (170, 180, 170), 34)])
    ground(d, 1000, (140, 152, 106), (118, 132, 90), seed=121)
    random.seed(123)
    for i in range(26):
        x = random.randint(60, 1200); y = random.randint(1040, 1660)
        d.ellipse([x - 26, y - 10, x + 26, y + 10], fill=(226, 230, 220, 120))
    sp.grass(d, 60, 1240, 1580, slope=-0.01, col=(112, 136, 76, 220))
    willow(d, 1080, 1480, 0.9, seed=125, col=(146, 166, 92))
    figure(d, 700, 1520, 120, cloth=(96, 88, 78), child=True)
    sp.caption(d, "立春偶成", "〔宋〕张栻", ["律回岁晚冰霜少，", "春到人间草木知。", "便觉眼前生意满，", "东风吹水绿参差。"],
               note="立春 · 草木知", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson009.png"))


def scene10():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 700, [(230, 280)])
    sp.ridges(d, 880, [(850, (176, 182, 168), 30)])
    ground(d, 980, (150, 140, 116), (128, 118, 96), seed=131)
    d.rectangle([0, 980, W, 1010], fill=(160, 148, 122, 255))
    hall(d, 760, 980, 720, 380)
    # 门已开：左右两扇向外
    d.rectangle([560, 820, 640, 1010], fill=(150, 52, 44, 255))
    d.rectangle([880, 820, 960, 1010], fill=(150, 52, 44, 255))
    # 球与球杖
    d.ellipse([660, 1400, 780, 1520], fill=(222, 212, 194, 255))
    d.ellipse([672, 1412, 768, 1508], fill=(188, 168, 132, 255))
    d.ellipse([700, 1440, 740, 1480], fill=(160, 138, 104, 255))
    d.line([(860, 1330), (700, 1540)], fill=(112, 84, 52, 255), width=12)
    d.arc([640, 1490, 780, 1560], 190, 30, fill=(112, 84, 52, 255), width=12)
    sp.caption(d, "打球图", "〔宋〕晁说之", ["阊阖千门万户开，", "三郎沉醉打球回。", "九龄已老韩休死，", "无复明朝谏疏来。"],
               note="题画 · 打球", ink=INK_D, sub=(96, 84, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson010.png"))


def scene11():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (34, 34, 44)), (0.6, (46, 42, 46)), (1.0, (28, 26, 28))])
    # 格窗：冷光
    d.rectangle([880, 300, 1200, 720], fill=(58, 66, 74, 255))
    for gx in range(880, 1201, 80):
        d.line([(gx, 300), (gx, 720)], fill=(32, 30, 32, 255), width=6)
    for gy in range(300, 721, 84):
        d.line([(880, gy), (1200, gy)], fill=(32, 30, 32, 255), width=6)
    sp.moon(d, 1040, 430, 40)
    # 前殿的乐声：远处一抹暖光

    d.rectangle([0, 1330, W, H], fill=(24, 22, 24, 255))
    d.rectangle([0, 1290, 760, 1340], fill=(54, 44, 40, 255))
    d.ellipse([360, 1330, 900, 1396], fill=(86, 60, 54, 255))
    xunlong(d, 520, 1250, 200, 250)
    figure(d, 880, 1372, 260, cloth=(74, 66, 66))
    d.ellipse([862, 1372 - 264, 900, 1372 - 236], fill=(40, 34, 34, 255))
    d.polygon([(850, 1372), (910, 1372), (940, 1420), (820, 1420)], fill=(78, 70, 68, 255))
    d.ellipse([930, 1330, 1050, 1372], fill=(196, 190, 176, 130))
    sp.glow(d, 240, 820, 90, layers=6, a0=4, a_step=2, grow=26, color=(255, 186, 120))
    sp.caption(d, "宫词", "〔唐〕王建", ["泪尽罗巾梦不成，", "夜深前殿按歌声。", "红颜未老恩先断，", "斜倚薰笼坐到明。"],
               note="宫词 · 一夜", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson011.png"))


def scene12():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 190, 168)), (0.5, (188, 162, 138)), (1.0, (128, 96, 82))])
    # 殿内：丹墀
    d.rectangle([0, 0, W, 560], fill=(96, 62, 52, 255))
    steps(d, 560, 900, 5, col=(120, 84, 70))
    # 衮衣（龙袍）悬于御座
    d.rectangle([560, 300, 780, 560], fill=(150, 46, 40, 255))
    for i in range(3):
        d.ellipse([630 + i * 26, 360 + i * 54, 700 + i * 26, 430 + i * 54], fill=(208, 172, 96, 255))
    # 案与砚：砚中旗影
    d.rectangle([300, 980, 1020, 1030], fill=(112, 78, 58, 255))
    d.rectangle([300, 1030, 520, 1180], fill=(96, 66, 48, 255))
    d.ellipse([600, 940, 720, 1010], fill=(60, 56, 54, 255))
    d.ellipse([612, 948, 708, 1002], fill=(36, 34, 36, 255))
    for i in range(3):
        d.line([(632 + i * 24, 972), (652 + i * 24, 952)], fill=(190, 70, 60, 255), width=4)
        d.line([(652 + i * 24, 952), (668 + i * 24, 978)], fill=(190, 70, 60, 255), width=4)
    figure(d, 860, 1180, 190, cloth=(70, 66, 72))
    d.line([(940, 1180), (980, 1010)], fill=(150, 128, 96, 255), width=4)
    sp.caption(d, "廷试", "〔宋〕夏竦", ["殿上衮衣明日月，", "砚中旗影动龙蛇。", "纵横礼乐三千字，", "独对丹墀日未斜。"],
               note="廷试 · 丹墀", ink=INK_N, sub=(214, 200, 176), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson012.png"))




def tower(d, cx, cy, w=170, h=240, wall=(112, 68, 54), roof=(58, 44, 38)):
    """高阁：三级檐、直身、窗。"""
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=wall + (255,))
    for i in range(3):
        yy = cy - h + i * 52
        ww = w / 2 + 44 - i * 8
        d.polygon([(cx - ww, yy + 26), (cx + ww, yy + 26), (cx + ww - 26, yy - 8), (cx - ww + 26, yy - 8)], fill=roof + (255,))
    d.polygon([(cx - w / 2 - 46, cy - h - 30), (cx + w / 2 + 46, cy - h - 30),
               (cx + w / 2 + 10, cy - h - 76), (cx - w / 2 - 10, cy - h - 76)], fill=roof + (255,))
    for wy in range(int(cy - h + 24), int(cy - 40), 54):
        d.rectangle([cx - 18, wy, cx + 18, wy + 26], fill=(40, 32, 30, 255))


def swallow(d, cx, cy, s=1.0, col=(210, 204, 186)):
    """飞燕剪影：两翼上扬、短身、剪刀尾。"""
    d.ellipse([cx - 8 * s, cy - 6 * s, cx + 14 * s, cy + 7 * s], fill=col + (255,))
    for k in (-1, 1):
        d.polygon([(cx + 2 * s, cy - 2 * s), (cx + k * 30 * s, cy - 26 * s),
                   (cx + k * 22 * s, cy - 4 * s), (cx + 4 * s, cy + 4 * s)], fill=col + (255,))
    d.polygon([(cx - 6 * s, cy + 2 * s), (cx - 26 * s, cy + 14 * s), (cx - 22 * s, cy + 3 * s)], fill=col + (255,))
    d.polygon([(cx - 6 * s, cy + 4 * s), (cx - 24 * s, cy + 20 * s), (cx - 26 * s, cy + 10 * s)], fill=col + (255,))
    d.ellipse([cx + 10 * s, cy - 5 * s, cx + 16 * s, cy - 1 * s], fill=(40, 38, 34, 255))


def candle(d, cx, cy, h=90, wax=(206, 176, 118), flame=(255, 190, 110)):
    d.line([(cx - 4, cy), (cx - 12, cy + 34)], fill=(96, 74, 48, 255), width=5)
    d.line([(cx + 4, cy), (cx + 12, cy + 34)], fill=(96, 74, 48, 255), width=5)
    d.ellipse([cx - 14, cy + 30, cx + 14, cy + 40], fill=(96, 74, 48, 255))
    d.rectangle([cx - 9, cy - h, cx + 9, cy], fill=wax + (255,))
    d.ellipse([cx - 6, cy - h - 22, cx + 6, cy - h + 4], fill=flame + (255,))
    sp.glow(d, cx, cy - h - 8, 20, layers=5, a0=6, a_step=3, grow=16, color=flame)


def bird(d, cx, cy, col, s=1.0, up=True):
    d.ellipse([cx - 16 * s, cy - 9 * s, cx + 16 * s, cy + 9 * s], fill=col + (255,))
    d.ellipse([cx + 10 * s, cy - 7 * s, cx + 20 * s, cy + 2 * s], fill=col + (255,))
    d.polygon([(cx + 18 * s, cy - 2 * s), (cx + 28 * s, cy + 1 * s), (cx + 18 * s, cy + 4 * s)], fill=(196, 132, 60, 255))
    if up:
        d.polygon([(cx - 4 * s, cy - 4 * s), (cx + 10 * s, cy - 30 * s), (cx + 16 * s, cy - 4 * s)], fill=col + (255,))
    else:
        d.polygon([(cx - 4 * s, cy), (cx + 12 * s, cy + 24 * s), (cx + 18 * s, cy + 2 * s)], fill=col + (255,))
    d.line([(cx - 2 * s, cy + 6 * s), (cx - 10 * s, cy + 22 * s)], fill=(90, 70, 50, 255), width=2)


def egret(d, cx, cy, s=1.0):
    d.ellipse([cx - 20 * s, cy - 8 * s, cx + 20 * s, cy + 10 * s], fill=(246, 244, 238, 255))
    d.line([(cx + 16 * s, cy - 4 * s), (cx + 30 * s, cy - 30 * s)], fill=(246, 244, 238, 255), width=4)
    d.ellipse([cx + 26 * s, cy - 36 * s, cx + 38 * s, cy - 24 * s], fill=(246, 244, 238, 255))
    d.line([(cx + 38 * s, cy - 30 * s), (cx + 50 * s, cy - 28 * s)], fill=(210, 160, 80, 255), width=3)
    d.polygon([(cx - 6 * s, cy - 2 * s), (cx + 8 * s, cy - 40 * s), (cx + 22 * s, cy - 4 * s)], fill=(238, 236, 228, 255))
    d.line([(cx - 18 * s, cy + 6 * s), (cx - 40 * s, cy + 18 * s)], fill=(238, 236, 228, 255), width=3)



def scene13():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (208, 214, 214)), (0.45, (222, 218, 200)), (0.7, (206, 196, 174)), (1.0, (150, 148, 132))])
    sp.clouds(d, 760, [(180, 240)])
    sp.moon(d, 1080, 470, 44, halo=5)
    sp.ridges(d, 1010, [(980, (150, 152, 146), 30), (930, (120, 124, 120), 22)])
    sp.water(d, 1080, deep=(120, 128, 124), band=(170, 176, 168, 10), ripple=(186, 190, 180, 26))
    ground(d, 1500, (128, 124, 106), (104, 100, 84), seed=141)
    tower(d, 900, 1090, 210, 300)
    d.rectangle([740, 1080, 1120, 1100], fill=(96, 88, 72, 255))
    sp.boat(d, 240, 1300)
    random.seed(143)
    for i in range(70):
        x = random.randint(0, W); y = random.randint(560, 1660)
        d.line([(x, y), (x - 26, y + 44)], fill=(176, 184, 182, 46), width=2)
    sp.caption(d, "咏华清宫", "〔宋〕杜常", ["行尽江南数十程，", "晓风残月入华清。", "朝元阁上西风急，", "都入长杨作雨声。"],
               note="华清 · 雨声", ink=INK_D, sub=(98, 88, 70), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson013.png"))


def scene14():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 202, 190)), (0.5, (208, 186, 176)), (1.0, (128, 108, 100))])
    sp.clouds(d, 800, [(150, 260)])
    sp.moon(d, 1060, 380, 58, halo=6)
    # 栏杆
    d.rectangle([0, 1140, W, 1170], fill=(112, 84, 62, 255))
    d.rectangle([0, 1360, W, 1390], fill=(112, 84, 62, 255))
    for x in range(40, W, 96):
        d.rectangle([x, 1160, x + 16, 1360], fill=(126, 94, 68, 255))
    # 花丛与露
    for i, (cx, cy, r, seed) in enumerate([(300, 1030, 150, 151), (640, 990, 180, 153), (980, 1030, 160, 155)]):
        d.line([(cx - 60, cy + 140), (cx - 20, cy + 20), (cx + 40, cy - 60)], fill=(92, 106, 70, 255), width=6)
        for k in range(4):
            d.ellipse([cx - 30 + k * 34, cy + 40 - k * 18, cx + 6 + k * 34, cy + 74 - k * 18], fill=(104, 120, 76, 235))
        blossom(d, cx, cy, r, 46, [(198, 74, 96), (214, 112, 122), (232, 168, 170)], seed)
    random.seed(157)
    for i in range(40):
        x = random.randint(120, 1200); y = random.randint(1000, 1380)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(236, 232, 218, 190))
    ground(d, 1390, (150, 136, 112), (120, 108, 88), seed=159)
    sp.caption(d, "清平调词", "〔唐〕李白", ["云想衣裳花想容，", "春风拂槛露华浓。", "若非群玉山头见，", "会向瑶台月下逢。"],
               note="清平 · 花容", ink=INK_D, sub=(98, 88, 70), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson014.png"))


def scene15():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (40, 42, 44)), (0.6, (54, 50, 44)), (1.0, (30, 28, 26))])
    # 重门
    for k, (x0, x1) in enumerate([(80, 420), (420, 760)]):
        d.rectangle([x0, 520, x1, 1400], fill=(46, 62, 50, 255))
        d.rectangle([x0 + 14, 534, x1 - 14, 1400], fill=(58, 76, 60, 255))
        for gy in range(620, 1380, 120):
            d.line([(x0 + 20, gy), (x1 - 20, gy)], fill=(40, 54, 44, 255), width=3)
    # 荼蘼：白花藤
    random.seed(161)
    d.line([(980, 1450), (1010, 900), (1180, 600)], fill=(86, 94, 60, 255), width=7)
    for i in range(28):
        x = 1000 + random.randint(-90, 170); y = 600 + random.randint(0, 820)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(238, 234, 216, 236))
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(196, 186, 120, 255))
    swallow(d, 640, 420, 1.4, col=(216, 210, 192))
    # 案：红烛与断钗
    d.rectangle([620, 1400, 1080, 1440], fill=(96, 66, 48, 255))
    d.rectangle([660, 1440, 700, 1660], fill=(84, 58, 42, 255))
    d.rectangle([1000, 1440, 1040, 1660], fill=(84, 58, 42, 255))
    candle(d, 820, 1400, 96, wax=(176, 66, 58))
    d.line([(900, 1380), (940, 1330)], fill=(206, 206, 190, 255), width=4)
    d.line([(930, 1332), (956, 1370)], fill=(206, 206, 190, 255), width=4)
    ground(d, 1430, (46, 40, 34), (36, 32, 28), seed=163)
    sp.caption(d, "题邸间壁", "〔宋〕郑会", ["荼蘼香梦怯春寒，", "翠掩重门燕子闲。", "敲断玉钗红烛冷，", "计程应说到常山。"],
               note="邸壁 · 计程", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson015.png"))


def scene16():
    img, d = sp.canvas((222, 226, 224))
    # 窗外：天、雪山、江
    sp.vgrad(img, d, [(0.0, (198, 214, 224)), (0.35, (214, 222, 220)), (0.62, (188, 198, 184)), (1.0, (150, 164, 148))])
    # 雪山
    d.polygon([(760, 900), (980, 560), (1200, 900)], fill=(236, 238, 236, 255))
    d.polygon([(980, 560), (1080, 760), (1120, 900), (900, 900)], fill=(214, 220, 220, 255))
    d.polygon([(900, 900), (1080, 610), (1240, 900)], fill=(226, 230, 228, 255))
    sp.ridges(d, 940, [(900, (150, 160, 150), 28)])
    sp.water(d, 1100, deep=(120, 138, 142), band=(160, 176, 172, 12), ripple=(190, 200, 194, 30))
    # 柳与黄鹂
    willow(d, 300, 1360, 1.05, seed=165, col=(132, 158, 86))
    bird(d, 250, 1130, (230, 186, 60), 1.6, up=True)
    bird(d, 380, 1210, (230, 186, 60), 1.4, up=False)
    egret(d, 720, 620, 1.5)
    egret(d, 860, 540, 1.2)
    # 船
    sp.boat(d, 1020, 1300)
    # 窗框（覆盖四周）
    for box in [(0, 0, W, 78), (0, H - 78, W, H), (0, 0, 78, H), (W - 78, 0, W, H)]:
        d.rectangle(box, fill=(58, 44, 34, 255))
    d.rectangle([78, 78, W - 78, H - 78], outline=(74, 56, 42, 255), width=10)
    d.line([(W / 2, 78), (W / 2, H - 78)], fill=(74, 56, 42, 255), width=12)
    d.line([(78, 1060), (W - 78, 1060)], fill=(74, 56, 42, 255), width=14)
    sp.caption(d, "绝句", "〔唐〕杜甫", ["两个黄鹂鸣翠柳，", "一行白鹭上青天。", "窗含西岭千秋雪，", "门泊东吴万里船。"],
               note="绝句 · 窗中", ink=INK_D, sub=(98, 88, 70), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson016.png"))


def scene17():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 34, 48)), (0.45, (50, 50, 58)), (1.0, (34, 30, 32))])
    sp.moon(d, 980, 340, 52)
    # 廊：柱与梁
    d.rectangle([0, 200, W, 250], fill=(70, 54, 44, 255))
    for x in (120, 1180):
        d.rectangle([x, 250, x + 46, 1560], fill=(78, 60, 46, 255))
    d.rectangle([0, 1520, W, 1580], fill=(64, 50, 40, 255))
    # 香雾
    sp.clouds(d, 900, [(300, 360), (420, 480)])
    # 海棠：红簇
    for cx, cy, r, seed in [(320, 900, 120, 171), (520, 820, 100, 173), (700, 940, 90, 175)]:
        d.line([(140, 900), (300, 870), (420, 820), (cx, cy)], fill=(60, 44, 38, 255), width=5)
        for k in range(3):
            d.line([(cx, cy), (cx + k * 30 - 30, cy - 90 - k * 10)], fill=(60, 44, 38, 255), width=3)
        blossom(d, cx, cy, r, 34, [(190, 58, 66), (212, 88, 92), (232, 138, 136)], seed)
    # 高烛
    d.rectangle([1080, 1120, 1112, 1560], fill=(96, 72, 48, 255))
    d.ellipse([1050, 1552, 1140, 1580], fill=(96, 72, 48, 255))
    candle(d, 1096, 1120, 130, wax=(200, 168, 108))
    sp.caption(d, "海棠", "〔宋〕苏轼", ["东风袅袅泛崇光，", "香雾空蒙月转廊。", "只恐夜深花睡去，", "故烧高烛照红妆。"],
               note="海棠 · 烧烛", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson017.png"))


def scene18():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (156, 164, 160)), (0.5, (168, 172, 164)), (1.0, (112, 112, 100))])
    sp.ridges(d, 980, [(950, (132, 138, 132), 26)])
    ground(d, 1240, (108, 116, 96), (84, 92, 78), seed=181)
    # 路
    d.polygon([(300, H), (520, H), (700, 1240), (620, 1240)], fill=(126, 120, 98, 255))
    # 杏花村
    sp.hut(d, 1000, 1240, roof=(96, 76, 60), wall=(112, 104, 88), lamp=(255, 196, 110))
    d.line([(1060, 1160), (1060, 900)], fill=(90, 70, 50, 255), width=4)
    d.polygon([(1060, 900), (1180, 930), (1060, 990)], fill=(180, 74, 62, 255))
    for cx, cy, r, seed in [(980, 1180, 70, 183), (1120, 1220, 80, 185)]:
        blossom(d, cx, cy, r, 22, [(226, 158, 166), (238, 190, 192), (212, 120, 132)], seed)
    # 牧童与牛
    # 牛
    d.ellipse([470, 1440, 800, 1560], fill=(92, 80, 66, 255))
    for lx in (520, 590, 700, 770):
        d.rectangle([lx, 1540, lx + 16, 1660], fill=(84, 72, 60, 255))
    d.ellipse([430, 1380, 530, 1470], fill=(98, 86, 70, 255))
    d.line([(452, 1390), (424, 1364)], fill=(226, 216, 190, 255), width=5)
    d.line([(510, 1390), (538, 1362)], fill=(226, 216, 190, 255), width=5)
    d.line([(796, 1460), (850, 1510)], fill=(84, 72, 60, 255), width=4)
    # 牧童坐牛背，抬手指远
    figure(d, 640, 1450, 120, cloth=(156, 146, 124), child=True)
    d.line([(652, 1420), (860, 1330)], fill=(156, 146, 124, 255), width=8)
    d.line([(860, 1330), (892, 1318)], fill=(206, 178, 140, 255), width=6)
    # 行人（背影，撑伞）
    figure(d, 380, 1600, 210, cloth=(58, 56, 60))
    d.arc([296, 1340, 470, 1484], 180, 360, fill=(96, 76, 58, 255), width=8)
    d.line([(382, 1408), (382, 1600)], fill=(96, 76, 58, 255), width=4)
    rain(d, 240, seed=187, col=(198, 204, 202))
    sp.caption(d, "清明", "〔唐〕杜牧", ["清明时节雨纷纷，", "路上行人欲断魂。", "借问酒家何处有，", "牧童遥指杏花村。"],
               note="清明 · 杏花村", ink=(44, 48, 46), sub=(78, 84, 80), rule=(120, 132, 120))
    return sp.save(img, os.path.join(OUT, "lesson018.png"))



def wall(d, y0, h, x0=0, x1=W, body=(150, 138, 116), cap=(96, 84, 68)):
    d.rectangle([x0, y0 - h, x1, y0], fill=body + (255,))
    d.rectangle([x0, y0 - h, x1, y0 - h + 26], fill=cap + (255,))
    for by in range(int(y0 - h + 40), int(y0), 44):
        d.line([(x0, by), (x1, by)], fill=(136, 124, 104, 255), width=2)


def wine_flag(d, x, y, col=(178, 70, 58)):
    d.line([(x, y), (x, y - 220)], fill=(88, 66, 46, 255), width=5)
    d.polygon([(x + 4, y - 210), (x + 96, y - 196), (x + 90, y - 120), (x + 4, y - 134)], fill=col + (255,))
    d.line([(x + 20, y - 176), (x + 76, y - 166)], fill=(232, 218, 190, 255), width=3)


def pagoda(d, cx, cy, tiers=3, w=150, h=220, wall_c=(148, 132, 112), roof_c=(72, 62, 54)):
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=wall_c + (255,))
    for i in range(tiers):
        yy = cy - h + i * (h / tiers)
        ww = w * 0.72
        d.polygon([(cx - ww, yy + 26), (cx + ww, yy + 26),
                   (cx + ww - 20, yy - 6), (cx - ww + 20, yy - 6)], fill=roof_c + (255,))
    d.polygon([(cx - w / 2 - 30, cy - h - 8), (cx + w / 2 + 30, cy - h - 8),
               (cx + w / 2 + 6, cy - h - 44), (cx - w / 2 - 6, cy - h - 44)], fill=roof_c + (255,))
    d.line([(cx, cy - h - 44), (cx, cy - h - 74)], fill=roof_c + (255,), width=5)


def wine_table(d, x0, x1, y, top=(104, 68, 48)):
    d.rectangle([x0, y, x1, y + 34], fill=top + (255,))
    d.rectangle([x0 + 24, y + 34, x0 + 54, y + 260], fill=(86, 56, 40, 255))
    d.rectangle([x1 - 54, y + 34, x1 - 24, y + 260], fill=(86, 56, 40, 255))


def jade_bowl(d, cx, cy, r=54, amber=(214, 152, 72)):
    d.polygon([(cx - r, cy - r * 0.4), (cx + r, cy - r * 0.4),
               (cx + r * 0.7, cy + r * 0.5), (cx - r * 0.7, cy + r * 0.5)], fill=(206, 214, 196, 235))
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy - r * 0.18], fill=(178, 190, 172, 255))
    d.ellipse([cx - r * 0.82, cy - r * 0.56, cx + r * 0.82, cy - r * 0.24], fill=amber + (255,))
    sp.glow(d, cx, cy - r * 0.4, 30, layers=5, a0=6, a_step=3, grow=16, color=amber)


def pig_pen(d, cx, cy, w=150, h=90):
    d.rectangle([cx - w / 2, cy, cx + w / 2, cy + h], fill=(120, 106, 88, 255))
    d.line([(cx - w / 2, cy + 10), (cx + w / 2, cy + 10)], fill=(96, 84, 68, 255), width=4)
    d.ellipse([cx - 46, cy + 26, cx + 4, cy + 60], fill=(200, 172, 158, 255))
    d.ellipse([cx + 8, cy + 30, cx + 56, cy + 64], fill=(184, 156, 144, 255))



def scene19():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 208, 156)), (0.4, (230, 186, 130)), (0.7, (206, 162, 112)), (1.0, (118, 92, 66))])
    sp.glow(d, 300, 560, 90, layers=7, a0=5, a_step=2, grow=26, color=(255, 190, 120))
    sp.ridges(d, 900, [(860, (150, 132, 112), 40), (820, (120, 104, 88), 30)])
    ground(d, 1080, (150, 140, 92), (124, 116, 78), seed=191)
    # 稻田
    for i in range(5):
        d.arc([80 + i * 210, 1090, 420 + i * 210, 1200], 200, 340, fill=(176, 168, 96, 220), width=6)
    sp.hut(d, 700, 1120, roof=(96, 70, 46), wall=(108, 94, 76), lamp=(255, 196, 120))
    sp.hut(d, 980, 1150, roof=(88, 64, 42), wall=(100, 88, 70))
    pig_pen(d, 420, 1310)
    random.seed(193)
    for i in range(6):
        d.ellipse([560 + i * 26, 1330 + (i % 2) * 8, 586 + i * 26, 1352 + (i % 2) * 8], fill=(236, 224, 196, 255))
        d.polygon([(578 + i * 26, 1330 + (i % 2) * 8), (588 + i * 26, 1320 + (i % 2) * 8), (582 + i * 26, 1336 + (i % 2) * 8)], fill=(200, 150, 70, 255))
    # 桑柘与斜影
    d.line([(1120, 1650), (1136, 1120)], fill=(74, 58, 44, 255), width=18)
    for k in range(4):
        d.line([(1130, 1220 + k * 34), (1230 - k * 20, 1160 + k * 30)], fill=(74, 58, 44, 255), width=6)
        d.ellipse([1230 - k * 30, 1130 + k * 30, 1290 - k * 30, 1190 + k * 30], fill=(124, 132, 78, 220))
    d.polygon([(1130, 1650), (1290, 1660), (1180, 1776), (1120, 1776)], fill=(78, 66, 52, 90))
    # 扶醉人归：两人一醉
    figure(d, 300, 1600, 210, cloth=(96, 82, 70))
    figure(d, 452, 1600, 210, cloth=(58, 56, 66))
    # 醉者：身歪、头低，靠向两侧
    d.polygon([(368, 1600), (382, 1390), (432, 1382), (446, 1600)], fill=(124, 104, 84, 255))
    d.ellipse([396, 1360, 424, 1390], fill=(56, 46, 40, 255))
    d.line([(318, 1470), (392, 1440)], fill=(96, 82, 70, 255), width=8)
    d.line([(444, 1470), (424, 1440)], fill=(58, 56, 66, 255), width=8)
    # 鸡：冠与身
    for i in range(4):
        x = 596 + i * 34
        d.ellipse([x, 1352, x + 26, 1372], fill=(236, 224, 196, 255))
        d.polygon([(x + 8, 1352), (x + 13, 1344), (x + 18, 1352)], fill=(198, 86, 62, 255))
    sp.caption(d, "社日", "〔唐〕王驾", ["鹅湖山下稻粱肥，", "豚栅鸡栖半掩扉。", "桑柘影斜春社散，", "家家扶得醉人归。"],
               note="社日 · 醉归", ink=(58, 44, 34), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson019.png"))


def scene20():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 220, 198)), (0.45, (228, 202, 178)), (0.7, (192, 164, 146)), (1.0, (96, 76, 70))])
    sp.clouds(d, 900, [(180, 260)])
    sp.ridges(d, 980, [(940, (170, 156, 146), 26)])
    # 城：瓦顶连排
    for i in range(9):
        x = -20 + i * 160
        d.polygon([(x, 1120), (x + 150, 1120), (x + 170, 1060), (x - 20, 1060)], fill=(78, 66, 60, 255))
        d.rectangle([x, 1120, x + 150, 1230], fill=(150, 134, 116, 255))
        d.line([(x + 20, 1140), (x + 130, 1140)], fill=(120, 106, 92, 255), width=3)
    # 御柳
    willow(d, 1080, 1240, 1.15, seed=201, col=(132, 156, 96))
    # 飞花
    random.seed(203)
    for i in range(46):
        x = random.randint(40, 1240); y = random.randint(380, 1200)
        r = random.randint(3, 7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=random.choice([(238, 206, 206), (244, 224, 210), (226, 186, 188)]) + (230,))
    ground(d, 1230, (118, 100, 82), (94, 80, 68), seed=205)
    # 汉宫烛光与烟
    d.rectangle([620, 1080, 780, 1240], fill=(92, 66, 52, 255))
    candle(d, 700, 1240, 90, wax=(200, 168, 108))
    random.seed(207)
    for i in range(5):
        x0 = 720 + i * 6
        pts = [(x0, 1150)]
        for k in range(5):
            pts.append((x0 + 40 + k * 60 + random.randint(-8, 8), 1120 - k * 52))
        d.line(pts, fill=(226, 222, 210, 60), width=4)
    sp.caption(d, "寒食", "〔唐〕韩翃", ["春城无处不飞花，", "寒食东风御柳斜。", "日暮汉宫传蜡烛，", "轻烟散入五侯家。"],
               note="寒食 · 传烛", ink=(54, 42, 34), sub=(92, 72, 60), rule=(150, 116, 80))
    return sp.save(img, os.path.join(OUT, "lesson020.png"))


def scene21():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (204, 214, 208)), (0.45, (196, 204, 192)), (0.7, (176, 184, 170)), (1.0, (120, 130, 118))])
    sp.ridges(d, 960, [(920, (150, 158, 148), 40), (870, (128, 138, 128), 28)])
    sp.water(d, 1060, deep=(120, 136, 128), band=(160, 172, 160, 12), ripple=(190, 200, 188, 26))
    ground(d, 1230, (124, 132, 104), (100, 110, 86), seed=211)
    for i, x in enumerate((220, 560, 900)):
        sp.hut(d, x, 1218 + i * 26, roof=(88, 70, 54), wall=(104, 96, 82))
    wine_flag(d, 460, 1320)
    pagoda(d, 1050, 1390, 3, 150, 230, wall_c=(158, 148, 126), roof_c=(70, 62, 56))
    pagoda(d, 1200, 1450, 2, 96, 150, wall_c=(150, 142, 122), roof_c=(70, 62, 56))
    # 红绿
    for cx, cy, r, seed in [(700, 1420, 76, 213), (1180, 1540, 60, 215)]:
        blossom(d, cx, cy, r, 20, [(206, 96, 100), (222, 130, 128)], seed)
    # 莺
    bird(d, 420, 760, (232, 196, 70), 0.7, up=True)
    bird(d, 500, 700, (232, 196, 70), 0.6, up=False)
    # 烟雨
    random.seed(217)
    for i in range(10):
        y = 400 + i * 90
        d.rectangle([0, y, W, y + 40], fill=(226, 232, 226, 26))
    rain(d, 160, seed=219, col=(210, 218, 212))
    sp.caption(d, "江南春", "〔唐〕杜牧", ["千里莺啼绿映红，", "水村山郭酒旗风。", "南朝四百八十寺，", "多少楼台烟雨中。"],
               note="江南 · 烟雨", ink=INK_D, sub=(92, 82, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson021.png"))


def scene22():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 214, 196)), (0.45, (216, 202, 176)), (0.75, (160, 150, 136)), (1.0, (78, 84, 90))])
    sp.glow(d, 1080, 330, 120, layers=8, a0=5, a_step=2, grow=34, color=(255, 214, 140))
    sp.moon(d, 1080, 330, 82, halo=8, warm=(250, 226, 170))
    # 天上碧桃：高处枝条
    d.line([(120, 700), (420, 520), (760, 420)], fill=(78, 64, 50, 255), width=10)
    for cx, cy, r, seed in [(420, 500, 80, 221), (700, 420, 90, 223)]:
        blossom(d, cx, cy, r, 24, [(206, 178, 170), (226, 202, 192)], seed)
    # 日边红杏
    d.line([(900, 560), (1040, 470)], fill=(78, 64, 50, 255), width=8)
    blossom(d, 1010, 470, 76, 22, [(200, 74, 78), (222, 108, 108)], 225)
    # 秋江芙蓉
    sp.water(d, 1380, deep=(62, 74, 82), band=(96, 110, 116, 12), ripple=(120, 136, 140, 26))
    for i, (cx, cy) in enumerate([(300, 1500), (520, 1560), (760, 1520)]):
        d.line([(cx, cy), (cx, 1600)], fill=(66, 88, 62, 255), width=5)
        for k in range(4):
            a = k * 1.2 + i
            d.ellipse([cx - 40 * math.cos(a) - 16, cy - 18, cx - 40 * math.cos(a) + 16, cy + 18], fill=(120, 144, 104, 240))
        d.ellipse([cx - 18, cy - 60, cx + 18, cy - 24], fill=(232, 160, 172, 255))
        d.ellipse([cx - 8, cy - 52, cx + 8, cy - 34], fill=(236, 204, 120, 255))
    ground(d, 1470, (90, 96, 88), (70, 76, 70), seed=227)
    sp.caption(d, "上高侍郎", "〔唐〕高蟾", ["天上碧桃和露种，", "日边红杏倚云栽。", "芙蓉生在秋江上，", "不向东风怨未开。"],
               note="秋江 · 芙蓉", ink=(50, 46, 38), sub=(88, 80, 66), rule=(150, 126, 84))
    return sp.save(img, os.path.join(OUT, "lesson022.png"))


def scene23():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 212, 200)), (0.5, (196, 200, 184)), (1.0, (128, 128, 112))])
    sp.ridges(d, 900, [(860, (158, 164, 150), 24)])
    ground(d, 1080, (124, 132, 104), (100, 110, 86), seed=231)
    wall(d, 1400, 420, 0, W)
    # 柴扉（关）
    d.rectangle([700, 1000, 940, 1400], fill=(96, 74, 54, 255))
    for by in range(1020, 1400, 52):
        d.line([(706, by), (934, by)], fill=(78, 58, 42, 255), width=3)
    d.line([(820, 1020), (820, 1400)], fill=(72, 54, 40, 255), width=4)
    # 青苔与屐印
    random.seed(233)
    for i in range(12):
        x = random.randint(200, 660); y = random.randint(1410, 1600)
        d.ellipse([x - 30, y - 10, x + 30, y + 12], fill=(104, 126, 82, 200))
    for i in range(4):
        x = 480 + i * 44
        d.ellipse([x - 8, 1560, x - 2, 1574], fill=(78, 90, 66, 220))
        d.ellipse([x + 6, 1560, x + 12, 1574], fill=(78, 90, 66, 220))
    # 红杏出墙
    d.line([(1060, 1000), (1140, 830), (1220, 760)], fill=(84, 66, 50, 255), width=9)
    for cx, cy, r, seed in [(1150, 790, 90, 235), (1240, 720, 70, 237)]:
        blossom(d, cx, cy, r, 26, [(204, 78, 84), (224, 112, 112), (238, 158, 156)], seed)
    # 孩子背影，仰头
    figure(d, 590, 1640, 260, cloth=(88, 90, 104), child=True)
    sp.caption(d, "游园不值", "〔宋〕叶绍翁", ["应怜屐齿印苍苔，", "十扣柴扉九不开。", "春色满园关不住，", "一枝红杏出墙来。"],
               note="游园 · 红杏", ink=(48, 44, 36), sub=(88, 82, 68), rule=(146, 124, 84))
    return sp.save(img, os.path.join(OUT, "lesson023.png"))


def scene24():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (36, 32, 40)), (0.5, (52, 42, 42)), (1.0, (28, 24, 24))])
    sp.stars(d, ymax=520, n=40, seed=241)
    # 窗：夜色
    d.rectangle([860, 220, 1220, 740], fill=(46, 54, 62, 255))
    for gx in range(860, 1221, 90):
        d.line([(gx, 220), (gx, 740)], fill=(30, 26, 28, 255), width=6)
    for gy in range(220, 741, 96):
        d.line([(860, gy), (1220, gy)], fill=(30, 26, 28, 255), width=6)
    sp.moon(d, 1070, 400, 44)
    # 主客先画，案后遮住下身
    figure(d, 300, 1334, 300, cloth=(74, 62, 60))
    figure(d, 980, 1334, 280, cloth=(96, 86, 84))
    # 案与酒器
    wine_table(d, 220, 1080, 1300)
    jade_bowl(d, 520, 1270, 64)
    # 酒坛
    d.ellipse([700, 1150, 830, 1320], fill=(108, 78, 56, 255))
    d.rectangle([746, 1110, 784, 1160], fill=(120, 88, 62, 255))
    d.ellipse([744, 1096, 786, 1120], fill=(150, 116, 82, 255))
    # 郁金香草（香草）
    for k in range(3):
        d.line([(900 + k * 26, 1300), (920 + k * 26, 1180)], fill=(96, 110, 66, 255), width=4)
        d.ellipse([908 + k * 26, 1150, 936 + k * 26, 1186], fill=(196, 168, 84, 240))
    # 主客背影
    # 灯
    d.line([(120, 1450), (120, 1000)], fill=(66, 52, 42, 255), width=5)
    sp.lantern(d, 120, 1010)
    ground(d, 1560, (44, 36, 32), (34, 28, 26), seed=243)
    sp.caption(d, "客中行", "〔唐〕李白", ["兰陵美酒郁金香，", "玉碗盛来琥珀光。", "但使主人能醉客，", "不知何处是他乡。"],
               note="客中 · 琥珀", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson024.png"))



def peach(d, bx, by, h=300, r=110, seed=1, cols=((206, 108, 118), (228, 146, 150), (240, 186, 186))):
    """桃树：主干、三枝、花簇。"""
    d.line([(bx, by), (bx + 8, by - h * 0.62)], fill=(84, 62, 48, 255), width=14)
    for k in (-1, 0, 1):
        d.line([(bx + 8, by - h * 0.55), (bx + k * 78, by - h)], fill=(84, 62, 48, 255), width=7)
    for k in (-1, 0, 1):
        blossom(d, bx + k * 66, by - h - 10, r * (0.8 if k else 1.0), 30, list(cols), seed + k)


def reeds(d, x1, x2, ybase, n=16, col=(150, 148, 92), seed=3):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2)
        h = random.randint(70, 150)
        d.line([(x, ybase), (x + random.randint(-14, 10), ybase - h)], fill=col + (225,), width=3)
        d.ellipse([x - 4, ybase - h - 12, x + 6, ybase - h + 2], fill=(176, 170, 110, 230))


def moss(d, x1, x2, y1, y2, n=18, seed=5):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2); y = random.randint(y1, y2)
        d.ellipse([x - 34, y - 10, x + 34, y + 12], fill=(104, 126, 82, 190))


def rapeseed(d, x1, x2, ybase, n=40, seed=7):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2)
        h = random.randint(40, 80)
        d.line([(x, ybase), (x, ybase - h)], fill=(112, 128, 66, 230), width=2)
        for k in range(3):
            d.ellipse([x - 8, ybase - h + k * 12 - 8, x + 8, ybase - h + k * 12 + 4], fill=(226, 206, 88, 240))



def scene25():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 860, [(200, 260)])
    sp.ridges(d, 940, [(900, (162, 172, 158), 30)])
    ground(d, 1120, (138, 146, 108), (114, 124, 92), seed=251)
    # 屋檐横梁（题屏之「屏」：梁间）
    d.rectangle([0, 0, W, 120], fill=(88, 68, 50, 255))
    d.rectangle([0, 120, W, 150], fill=(70, 54, 40, 255))
    d.rectangle([0, 150, 150, 1500], fill=(96, 76, 56, 255))
    d.rectangle([W - 150, 150, W, 1500], fill=(96, 76, 56, 255))
    # 燕巢与双燕
    d.polygon([(760, 150), (880, 150), (860, 210), (780, 210)], fill=(92, 74, 54, 255))
    swallow(d, 700, 230, 1.1, col=(70, 62, 52))
    swallow(d, 930, 250, 1.0, col=(70, 62, 52))
    # 芝山与拄杖人
    d.polygon([(760, 1130), (980, 700), (1200, 1130)], fill=(126, 142, 112, 255))
    d.polygon([(900, 1130), (1040, 840), (1200, 1130)], fill=(112, 130, 100, 255))
    d.polygon([(700, 1130), (1200, 1130), (1180, 1170), (720, 1170)], fill=(104, 118, 92, 255))
    figure(d, 560, 1430, 230, cloth=(70, 66, 60))
    d.line([(590, 1360), (630, 1600)], fill=(112, 86, 58, 255), width=6)
    d.ellipse([500, 1330, 540, 1372], fill=(150, 116, 70, 255))
    sp.caption(d, "题屏", "〔宋〕刘季孙", ["呢喃燕子语梁间，", "底事来惊梦里闲。", "说与旁人浑不解，", "杖藜携酒看芝山。"],
               note="题屏 · 芝山", title_xy=(200, 180), ink=(52, 44, 34), sub=(92, 78, 60), rule=(150, 118, 78))
    return sp.save(img, os.path.join(OUT, "lesson025.png"))


def scene26():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 218, 206)), (0.45, (206, 206, 188)), (0.7, (180, 176, 156)), (1.0, (108, 112, 96))])
    sp.ridges(d, 980, [(940, (152, 158, 146), 30)])
    sp.water(d, 1080, deep=(118, 130, 124), band=(160, 170, 160, 12), ripple=(186, 196, 184, 26))
    ground(d, 1380, (126, 132, 100), (102, 110, 84), seed=261)
    # 芳洲
    d.ellipse([240, 1330, 820, 1460], fill=(134, 140, 104, 255))
    reeds(d, 260, 800, 1400, 22, seed=263)
    # 柳与柳絮
    willow(d, 1080, 1500, 1.0, seed=265, col=(146, 160, 92))
    random.seed(267)
    for i in range(70):
        x = random.randint(40, 1240); y = random.randint(600, 1500)
        r = random.randint(2, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(238, 236, 216, 190))
    # 桃花逐水
    for i in range(26):
        x = random.randint(60, 1260); y = random.randint(1090, 1260)
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=random.choice([(216, 128, 134), (232, 158, 158)]) + (230,))
    figure(d, 520, 1430, 210, cloth=(66, 62, 58))
    d.line([(548, 1370), (580, 1600)], fill=(112, 86, 58, 255), width=6)
    sp.caption(d, "绝句漫兴", "〔唐〕杜甫", ["肠断春江欲尽头，", "杖藜徐步立芳洲。", "颠狂柳絮随风舞，", "轻薄桃花逐水流。"],
               note="漫兴 · 芳洲", ink=(50, 46, 38), sub=(90, 82, 66), rule=(148, 122, 80))
    return sp.save(img, os.path.join(OUT, "lesson026.png"))


def scene27():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 218, 202)), (0.45, (224, 200, 184)), (0.75, (196, 172, 156)), (1.0, (118, 108, 96))])
    sp.ridges(d, 940, [(900, (150, 132, 118), 60), (860, (124, 110, 100), 40)])
    ground(d, 1120, (150, 138, 108), (122, 114, 88), seed=271)
    # 桃林
    for i, (bx, by, h, r, seed) in enumerate([(220, 1240, 330, 120, 273), (560, 1180, 380, 140, 275), (900, 1260, 320, 110, 277), (1180, 1200, 350, 120, 279)]):
        peach(d, bx, by, h, r, seed)
    # 溪：自山中出
    d.polygon([(560, 1120), (700, 1120), (900, H), (420, H)], fill=(116, 134, 128, 255))
    random.seed(281)
    for i in range(20):
        x = random.randint(460, 860); y = random.randint(1250, 1700)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(226, 144, 148, 230))
    # 渔郎小舟
    sp.boat(d, 620, 1520, (70, 52, 40), (92, 66, 46), (52, 50, 46), person=(700, 1520))
    sp.caption(d, "庆全庵桃花", "〔宋〕谢枋得", ["寻得桃源好避秦，", "桃红又是一年春。", "花飞莫遣随流水，", "怕有渔郎来问津。"],
               note="桃源 · 问津", ink=(52, 44, 36), sub=(94, 80, 64), rule=(150, 120, 80))
    return sp.save(img, os.path.join(OUT, "lesson027.png"))


def scene28():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (228, 208, 186)), (0.5, (222, 194, 172)), (1.0, (150, 118, 96))])
    # 红尘
    d.rectangle([0, 1180, W, 1520], fill=(196, 158, 126, 240))
    random.seed(283)
    for i in range(30):
        x = random.randint(0, W); y = random.randint(1180, 1500)
        d.ellipse([x - 40, y - 14, x + 40, y + 14], fill=(206, 170, 136, 90))
    # 观墙与门
    wall(d, 1080, 360, 0, W, body=(168, 146, 124), cap=(88, 74, 62))
    d.rectangle([620, 760, 800, 1080], fill=(96, 72, 56, 255))
    d.rectangle([636, 776, 784, 1080], fill=(120, 90, 68, 255))
    # 桃千树
    for i in range(6):
        x = 80 + i * 220
        peach(d, x, 1120, 260, 96, 285 + i)
    # 看花人（背影）
    for i in range(4):
        figure(d, 260 + i * 190, 1500, 190, cloth=(80, 66, 62))
    sp.caption(d, "玄都观桃花", "〔唐〕刘禹锡", ["紫陌红尘拂面来，", "无人不道看花回。", "玄都观里桃千树，", "尽是刘郎去后栽。"],
               note="玄都 · 刘郎", ink=(58, 42, 32), sub=(96, 76, 60), rule=(160, 118, 74))
    return sp.save(img, os.path.join(OUT, "lesson028.png"))


def scene29():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 220, 200)), (0.5, (210, 206, 184)), (1.0, (140, 138, 118))])
    sp.ridges(d, 900, [(860, (156, 158, 140), 26)])
    ground(d, 1100, (128, 136, 104), (104, 112, 84), seed=291)
    # 院墙（低）
    wall(d, 980, 220, 0, W, body=(158, 146, 124), cap=(92, 80, 66))
    # 百亩庭：苔与菜花
    moss(d, 60, 1240, 1140, 1520, 30, seed=293)
    rapeseed(d, 120, 1180, 1500, 54, seed=295)
    # 空台（种桃处）
    d.polygon([(760, 1120), (1000, 1120), (1030, 1220), (730, 1220)], fill=(146, 134, 112, 255))
    d.rectangle([730, 1220, 1030, 1240], fill=(124, 112, 94, 255))
    # 刘郎独立
    figure(d, 880, 1460, 240, cloth=(62, 58, 58))
    sp.caption(d, "再游玄都观", "〔唐〕刘禹锡", ["百亩庭中半是苔，", "桃花净尽菜花开。", "种桃道士归何处，", "前度刘郎今又来。"],
               note="再游 · 菜花", ink=(50, 46, 38), sub=(90, 84, 68), rule=(146, 124, 82))
    return sp.save(img, os.path.join(OUT, "lesson029.png"))


def scene30():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (198, 206, 204)), (0.45, (186, 194, 188)), (0.7, (150, 160, 154)), (1.0, (74, 84, 82))])
    sp.ridges(d, 900, [(860, (128, 138, 132), 46), (820, (104, 116, 112), 34)])
    ground(d, 1120, (108, 122, 96), (86, 100, 82), seed=301)
    # 涧：两侧岸，中间水
    d.polygon([(0, 1120), (470, 1120), (620, H), (0, H)], fill=(96, 108, 88, 255))
    d.polygon([(860, 1120), (W, 1120), (W, H), (700, H)], fill=(96, 108, 88, 255))
    d.polygon([(470, 1120), (860, 1120), (700, H), (620, H)], fill=(112, 130, 126, 255))
    random.seed(303)
    for i in range(26):
        x = random.randint(620, 700); y = random.randint(1180, 1750)
        d.line([(x, y), (x, y - 26)], fill=(190, 204, 196, 90), width=3)
    # 幽草
    sp.grass(d, 60, 480, 1560, slope=-0.04, col=(104, 128, 76, 230))
    sp.grass(d, 880, 1260, 1560, slope=0.04, col=(104, 128, 76, 230))
    # 深树黄鹂
    d.line([(1080, 1560), (1100, 900)], fill=(64, 56, 48, 255), width=16)
    for k in range(4):
        d.ellipse([1000 + k * 40, 760 - k * 26, 1200 + k * 30, 940 - k * 30], fill=(70, 88, 62, 220))
    bird(d, 1040, 860, (228, 194, 72), 1.1, up=True)
    # 野渡空舟自横
    sp.boat(d, 760, 1480, (58, 46, 38), (82, 62, 44), (40, 44, 42))
    rain(d, 200, seed=305, col=(206, 214, 210))
    sp.caption(d, "滁州西涧", "〔唐〕韦应物", ["独怜幽草涧边生，", "上有黄鹂深树鸣。", "春潮带雨晚来急，", "野渡无人舟自横。"],
               note="西涧 · 野渡", ink=(44, 48, 44), sub=(82, 88, 82), rule=(126, 134, 116))
    return sp.save(img, os.path.join(OUT, "lesson030.png"))



def terrace(d, cx, cy, w=520, h=180, col=(150, 138, 118), cap=(112, 100, 84)):
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=col + (255,))
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy - h + 22], fill=cap + (255,))
    for i in range(3):
        d.rectangle([cx - w / 2 - i * 0, cy - h + 34 + i * 44, cx + w / 2, cy - h + 36 + i * 44], fill=(138, 126, 108, 255))


def frog(d, x, y, s=1.0, col=(96, 128, 76)):
    d.ellipse([x - 18 * s, y - 12 * s, x + 18 * s, y + 10 * s], fill=col + (255,))
    d.ellipse([x - 8 * s, y - 24 * s, x - 2 * s, y - 16 * s], fill=(238, 236, 210, 255))
    d.ellipse([x + 2 * s, y - 24 * s, x + 8 * s, y - 16 * s], fill=(238, 236, 210, 255))
    d.line([(x - 14 * s, y + 8 * s), (x - 26 * s, y + 16 * s)], fill=col + (255,), width=3)
    d.line([(x + 14 * s, y + 8 * s), (x + 26 * s, y + 16 * s)], fill=col + (255,), width=3)


def butterfly(d, x, y, s=1.0, col=(214, 150, 72)):
    for k in (-1, 1):
        d.ellipse([x + k * 8 * s - 10 * s, y - 18 * s, x + k * 8 * s + 10 * s, y], fill=col + (240,))
        d.ellipse([x + k * 6 * s - 7 * s, y, x + k * 6 * s + 7 * s, y + 14 * s], fill=col + (220,))
    d.line([(x, y - 16 * s), (x, y + 12 * s)], fill=(70, 56, 44, 255), width=3)
    d.line([(x, y - 16 * s), (x - 8 * s, y - 26 * s)], fill=(70, 56, 44, 255), width=2)
    d.line([(x, y - 16 * s), (x + 8 * s, y - 26 * s)], fill=(70, 56, 44, 255), width=2)



def scene31():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (52, 62, 86)), (0.42, (96, 92, 96)), (0.66, (120, 100, 90)), (1.0, (40, 36, 40))])
    sp.stars(d, ymax=620, n=40, seed=311)
    sp.moon(d, 1080, 300, 54)
    ground(d, 1150, (96, 94, 82), (72, 72, 66), seed=313)
    terrace(d, 760, 1240, 620, 200)
    for i in range(3):
        d.rectangle([760 - 300 - i * 26, 1240 + i * 22, 760 + 300 + i * 26, 1262 + i * 22], fill=(128, 116, 100, 255))
    # 花影：层叠片影
    random.seed(315)
    for i in range(12):
        w = 160 + i * 46
        d.ellipse([760 - w / 2, 1180 - i * 16, 760 + w / 2, 1210 - i * 16], fill=(36, 34, 40, 26))
    # 花枝
    d.line([(400, 1260), (420, 1000), (500, 900)], fill=(66, 54, 46, 255), width=8)
    blossom(d, 470, 930, 90, 26, [(196, 120, 128), (214, 150, 152)], 317)
    # 扫影的童
    figure(d, 920, 1460, 260, cloth=(126, 114, 100), child=True)
    d.line([(940, 1400), (1040, 1580)], fill=(156, 130, 92, 255), width=6)
    d.polygon([(1028, 1566), (1080, 1600), (1054, 1622), (1012, 1588)], fill=(186, 158, 112, 255))
    # 月光在地上留影
    sp.caption(d, "花影", "〔宋〕苏轼", ["重重叠叠上瑶台，", "几度呼童扫不开。", "刚被太阳收拾去，", "却教明月送将来。"],
               note="花影 · 瑶台", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson031.png"))


def scene32():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 218, 206)), (0.5, (200, 204, 186)), (1.0, (128, 134, 112))])
    # 北山：绿色的坡倾下来
    d.polygon([(0, 1080), (320, 620), (700, 560), (1000, 800), (1120, 1080)], fill=(108, 126, 88, 255))
    d.polygon([(0, 1080), (300, 760), (700, 720), (1100, 1080)], fill=(124, 142, 98, 255))
    d.line([(320, 620), (420, 900), (520, 1080)], fill=(96, 114, 80, 255), width=6)
    d.line([(700, 560), (780, 860), (840, 1080)], fill=(96, 114, 80, 255), width=6)
    d.line([(140, 1080), (420, 820)], fill=(112, 130, 92, 255), width=5)
    ground(d, 1120, (132, 140, 104), (108, 116, 84), seed=321)
    # 横陂与直堑、回塘
    d.ellipse([232, 1142, 908, 1338], fill=(138, 146, 118, 255))
    d.ellipse([248, 1156, 892, 1324], fill=(96, 116, 112, 255))
    d.polygon([(900, 1170), (980, 1170), (1010, 1420), (930, 1420)], fill=(104, 122, 118, 255))
    d.polygon([(640, 1350), (1080, 1330), (1140, 1500), (600, 1500)], fill=(110, 128, 122, 255))
    random.seed(323)
    for i in range(26):
        x = random.randint(280, 880); y = random.randint(1170, 1316)
        d.ellipse([x - 14, y - 5, x + 14, y + 5], fill=(166, 182, 176, 70))
    # 落花
    for i in range(18):
        x = random.randint(180, 900); y = random.randint(1140, 1460)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(214, 156, 150, 220))
    sp.grass(d, 60, 1160, 1500, slope=0.02, col=(112, 134, 82, 220))
    figure(d, 420, 1520, 210, cloth=(70, 66, 62))
    sp.caption(d, "北山", "〔宋〕王安石", ["北山输绿涨横陂，", "直堑回塘滟滟时。", "细数落花因坐久，", "缓寻芳草得归迟。"],
               note="北山 · 坐久", ink=(50, 48, 38), sub=(88, 86, 66), rule=(146, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson032.png"))


def scene33():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 208, 160)), (0.4, (238, 190, 140)), (0.68, (200, 146, 112)), (1.0, (92, 74, 68))])
    sp.glow(d, 320, 760, 110, layers=8, a0=5, a_step=2, grow=30, color=(255, 196, 120))
    sp.moon(d, 320, 760, 66, halo=7, warm=(250, 220, 160))
    sp.ridges(d, 1000, [(960, (170, 140, 120), 30)])
    sp.water(d, 1080, deep=(120, 120, 112), band=(180, 164, 140, 12), ripple=(206, 188, 160, 26))
    ground(d, 1450, (128, 126, 96), (104, 104, 80), seed=331)
    # 红树
    for bx, by, h, r, seed in [(700, 1500, 320, 120, 333), (980, 1540, 280, 100, 335)]:
        d.line([(bx, by), (bx + 10, by - h)], fill=(80, 60, 46, 255), width=12)
        blossom(d, bx + 10, by - h - 10, r, 34, [(196, 82, 92), (214, 108, 108), (232, 146, 146)], seed)
    # 白鹭
    for x, y in [(420, 980), (520, 930), (600, 1010)]:
        egret(d, x, y, 0.9)
    # 莺
    bird(d, 880, 900, (228, 190, 70), 0.9, up=True)
    # 归船与箫鼓
    sp.boat(d, 300, 1360, (56, 44, 36), (80, 60, 44), (44, 46, 44), person=(380, 1360))
    sp.boat(d, 620, 1420, (56, 44, 36), (80, 60, 44), (44, 46, 44))
    sp.caption(d, "湖上", "〔宋〕徐元杰", ["花开红树乱莺啼，", "草长平湖白鹭飞。", "风日晴和人意好，", "夕阳箫鼓几船归。"],
               note="湖上 · 箫鼓", ink=(58, 42, 32), sub=(96, 74, 58), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson033.png"))


def scene34():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 222, 206)), (0.5, (206, 210, 190)), (1.0, (140, 144, 118))])
    sp.ridges(d, 900, [(860, (160, 168, 148), 24)])
    ground(d, 1120, (136, 142, 108), (112, 118, 88), seed=341)
    # 小路铺白毡
    d.polygon([(120, H), (420, H), (520, 1120), (300, 1120)], fill=(196, 194, 174, 255))
    random.seed(343)
    for i in range(90):
        x = random.randint(300, 540); y = random.randint(1140, 1750)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(244, 242, 228, 210))
    # 溪与荷叶
    d.polygon([(760, 1120), (980, 1120), (1060, H), (700, H)], fill=(112, 130, 124, 255))
    for i in range(9):
        x = 790 + (i % 3) * 78; y = 1250 + i * 52
        d.ellipse([x - 46, y - 16, x + 46, y + 16], fill=(104, 140, 92, 240))
        d.line([(x, y), (x, y - 6)], fill=(72, 100, 64, 255), width=2)
        d.ellipse([x - 6, y - 10, x + 6, y + 4], fill=(78, 108, 68, 255))
    # 笋与草
    for x in (620, 660):
        d.polygon([(x, 1400), (x + 18, 1330), (x + 36, 1400)], fill=(176, 168, 110, 255))
    sp.grass(d, 60, 660, 1560, slope=0.02, col=(112, 134, 84, 220))
    # 沙与凫雏
    d.ellipse([960, 1480, 1320, 1620], fill=(198, 188, 162, 255))
    # 母凫
    d.ellipse([1030, 1450, 1140, 1508], fill=(190, 182, 160, 255))
    d.ellipse([1120, 1446, 1150, 1476], fill=(200, 192, 168, 255))
    d.ellipse([1126, 1448, 1136, 1456], fill=(84, 70, 56, 255))
    d.ellipse([1024, 1462, 1054, 1490], fill=(184, 176, 156, 255))
    # 雏凫傍母
    for i in range(3):
        d.ellipse([1148 + i * 34, 1498, 1176 + i * 34, 1520], fill=(204, 196, 176, 255))
        d.ellipse([1170 + i * 34, 1492, 1180 + i * 34, 1502], fill=(214, 206, 186, 255))
    sp.caption(d, "漫兴", "〔唐〕杜甫", ["糁径杨花铺白毡，", "点溪荷叶叠青钱。", "笋根稚子无人见，", "沙上凫雏傍母眠。"],
               note="漫兴 · 凫雏", ink=(48, 48, 38), sub=(86, 86, 68), rule=(144, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson034.png"))


def scene35():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (220, 226, 214)), (0.5, (210, 214, 196)), (1.0, (142, 146, 122))])
    sp.ridges(d, 880, [(840, (164, 172, 152), 24)])
    ground(d, 1060, (130, 140, 104), (106, 116, 84), seed=351)
    wall(d, 1300, 420, 0, W, body=(160, 148, 126), cap=(94, 82, 68))
    # 墙内：残花与叶
    d.line([(300, 1000), (320, 800), (380, 720)], fill=(78, 62, 48, 255), width=9)
    for i in range(5):
        d.ellipse([330 + i * 40, 760 + (i % 2) * 34, 390 + i * 40, 810 + (i % 2) * 34], fill=(112, 136, 84, 230))
    for i in range(3):
        d.ellipse([860 + i * 46, 820 + (i % 2) * 40, 892 + i * 46, 848 + (i % 2) * 40], fill=(198, 128, 128, 220))
    # 蜂蝶过墙
    butterfly(d, 700, 700, 1.2, (206, 150, 74))
    butterfly(d, 800, 640, 1.0, (222, 180, 90))
    butterfly(d, 900, 720, 0.9, (196, 140, 90))
    # 孩子仰头
    figure(d, 560, 1560, 230, cloth=(92, 94, 108), child=True)
    sp.caption(d, "春晴", "〔唐〕王驾", ["雨前初见花间蕊，", "雨后全无叶底花。", "蜂蝶纷纷过墙去，", "却疑春色在邻家。"],
               note="春晴 · 邻家", ink=(48, 46, 38), sub=(86, 84, 68), rule=(144, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson035.png"))


def scene36():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 206, 190)), (0.45, (180, 190, 172)), (0.7, (150, 162, 140), ), (1.0, (74, 84, 74))])
    sp.ridges(d, 940, [(900, (132, 144, 128), 30)])
    ground(d, 1120, (108, 122, 94), (86, 100, 78), seed=361)
    # 绿阴：大树
    d.line([(1040, 1560), (1060, 980)], fill=(58, 52, 44, 255), width=20)
    for cx, cy, r in [(1000, 900, 150), (1120, 850, 120), (950, 1010, 110), (1070, 1010, 100)]:
        d.line([(1055, 1000), (cx, cy)], fill=(58, 52, 44, 255), width=7)
        blossom(d, cx, cy, r, 40, [(74, 96, 66), (86, 110, 74), (64, 86, 60)], 365 + cx % 7)
    # 池塘
    d.ellipse([300, 1300, 1000, 1560], fill=(104, 124, 118, 255))
    d.ellipse([320, 1316, 980, 1544], fill=(86, 108, 104, 255))
    sp.grass(d, 60, 300, 1520, slope=-0.02, col=(104, 130, 76, 225))
    sp.grass(d, 980, 1260, 1520, slope=0.02, col=(104, 130, 76, 225))
    # 青蛙
    for x, y in [(430, 1380), (620, 1420), (820, 1360), (900, 1450)]:
        frog(d, x, y, 1.8)
    # 落花
    random.seed(363)
    for i in range(16):
        x = random.randint(200, 1100); y = random.randint(1200, 1500)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(214, 168, 158, 210))
    sp.caption(d, "春暮", "〔宋〕曹豳", ["门外无人问落花，", "绿阴冉冉遍天涯。", "林莺啼到无声处，", "青草池塘独听蛙。"],
               note="春暮 · 听蛙", ink=(46, 48, 40), sub=(84, 86, 70), rule=(140, 130, 82))
    return sp.save(img, os.path.join(OUT, "lesson036.png"))

def scene37():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 222, 204)), (0.45, (202, 208, 184)), (0.72, (154, 168, 132)), (1.0, (84, 96, 70))])
    sp.ridges(d, 1030, [(1000, (148, 160, 128), 26)])
    ground(d, 1150, (120, 138, 96), (96, 112, 78), seed=371)
    # 青苔斑
    moss(d, 80, 1250, 1180, 1600, n=40, seed=372)
    # 连理枝：两干并生而合
    d.line([(520, 1620), (560, 1150)], fill=(70, 56, 44, 255), width=18)
    d.line([(700, 1620), (660, 1160)], fill=(70, 56, 44, 255), width=18)
    d.line([(556, 1230), (664, 1210)], fill=(70, 56, 44, 255), width=9)
    d.line([(560, 1150), (500, 940), (470, 860)], fill=(70, 56, 44, 255), width=9)
    d.line([(660, 1160), (740, 930), (790, 850)], fill=(70, 56, 44, 255), width=9)
    for bx, by, cx, cy, r in [(470, 860, 400, 780, 88), (470, 860, 520, 760, 80),
                              (790, 850, 720, 770, 84), (790, 850, 850, 790, 78)]:
        d.line([(bx, by), (cx, cy)], fill=(70, 56, 44, 255), width=6)
        blossom(d, cx, cy, r, 34, [(198, 96, 106), (220, 132, 132), (236, 172, 168)], 373 + cx % 11)
    # 妒花风雨：斜线
    random.seed(375)
    for i in range(150):
        x = random.randint(-200, 1328); y = random.randint(120, 900); L = random.randint(30, 70)
        d.line([(x, y), (x - 22, y + L)], fill=(226, 232, 228, 44), width=3)
    # 落花点苔
    random.seed(376)
    for i in range(46):
        x = random.randint(140, 1240); y = random.randint(1230, 1640)
        d.ellipse([x - 6, y - 4, x + 6, y + 5], fill=(220, 156, 152, 230))
    sp.caption(d, "落花", "〔宋〕朱淑真", ["连理枝头花正开，", "妒花风雨便相催。", "愿教青帝常为主，", "莫遣纷纷点翠苔。"],
               note="落花 · 妒花", ink=(48, 46, 36), sub=(84, 82, 64), rule=(146, 126, 80))
    return sp.save(img, os.path.join(OUT, "lesson037.png"))


def scene38():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 214, 198)), (0.45, (212, 200, 178)), (0.72, (186, 172, 146)), (1.0, (104, 96, 78))])
    ground(d, 1210, (138, 124, 96), (112, 100, 78), seed=381)
    # 莓墙：砖墙带苔痕
    wall(d, 1210, 260, 200, 1328, body=(156, 138, 112), cap=(86, 72, 56))
    for y in range(1060, 1210, 46):
        d.line([(200, y), (1328, y)], fill=(132, 116, 94, 160), width=3)
    random.seed(382)
    for i in range(34):
        x = random.randint(280, 1310); y = random.randint(1150, 1396)
        d.ellipse([x - 8, y - 3, x + 8, y + 3], fill=(96, 112, 72, 90))
    # 海棠：新红
    d.line([(420, 1620), (440, 1230)], fill=(74, 56, 44, 255), width=16)
    for ex, ey in [(330, 1090), (520, 1050), (430, 980)]:
        d.line([(436, 1260), (ex, ey)], fill=(74, 56, 44, 255), width=7)
    blossom(d, 330, 1080, 96, 26, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 383)
    blossom(d, 520, 1040, 88, 24, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 384)
    blossom(d, 430, 970, 80, 22, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 385)
    # 荼蘼架：白花成串
    d.line([(800, 1620), (830, 1180)], fill=(82, 66, 48, 255), width=10)
    d.line([(1100, 1620), (1120, 1180)], fill=(82, 66, 48, 255), width=10)
    d.line([(815, 1210), (1110, 1200)], fill=(82, 66, 48, 255), width=8)
    random.seed(386)
    for i in range(34):
        x = random.randint(812, 1112); y = random.randint(1030, 1215)
        d.ellipse([x - 12, y - 7, x + 12, y + 7], fill=(88, 106, 66, 235))
    for i in range(12):
        cx = random.randint(840, 1090); cy = random.randint(1040, 1200)
        blossom(d, cx, cy, 44, 14, [(226, 226, 210), (238, 236, 222)], 386 + i)
    # 梅粉残妆：远处一株残梅
    d.line([(180, 1620), (176, 1300)], fill=(84, 70, 56, 255), width=10)
    blossom(d, 176, 1280, 70, 14, [(214, 196, 190), (228, 216, 208)], 387)
    # 天棘：细藤爬墙出墙头
    random.seed(388)
    for k, x0 in enumerate((1180, 1240, 1290)):
        pts = [(x0, 1600), (x0 + 20, 1450), (x0 - 10, 1330), (x0 + 24, 1210), (x0 + 8, 1120), (x0 - 6, 1040)]
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=(118, 124, 78, 255), width=4)
        for i in range(len(pts) - 1):
            d.ellipse([pts[i + 1][0] - 8, pts[i + 1][1] - 4, pts[i + 1][0] + 8, pts[i + 1][1] + 4], fill=(132, 140, 88, 255))
    sp.caption(d, "春暮游小园", "〔宋〕王淇", ["一从梅粉褪残妆，", "涂抹新红上海棠。", "开到荼蘼花事了，", "丝丝天棘出莓墙。"],
               note="春暮游小园", ink=(50, 44, 34), sub=(88, 78, 60), rule=(146, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson038.png"))


def scene39():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (226, 232, 218)), (0.45, (214, 222, 200)), (0.72, (178, 190, 158)), (1.0, (96, 108, 82))])
    sp.ridges(d, 1010, [(980, (146, 160, 128), 28)])
    ground(d, 1100, (116, 140, 92), (92, 114, 74), seed=391)
    # 花如锦：地上层层花毯
    random.seed(392)
    for i in range(140):
        x = random.randint(60, 1300); y = random.randint(1120, 1660)
        c = random.choice([(206, 108, 118), (228, 162, 92), (196, 190, 120), (180, 132, 190)])
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=c)
    # 柳
    d.line([(280, 1640), (300, 1120), (330, 980)], fill=(74, 60, 46, 255), width=16)
    willow(d, 330, 1020, 1.3, 393)
    # 乔木
    d.line([(900, 1620), (920, 1080)], fill=(72, 58, 44, 255), width=16)
    for ex, ey, r in [(760, 940, 100), (1060, 900, 110), (920, 830, 96)]:
        d.line([(916, 1090), (ex, ey)], fill=(72, 58, 44, 255), width=8)
        blossom(d, ex, ey, r, 30, [(86, 108, 74), (100, 124, 84)], 394 + ex % 5)
    # 莺：掷柳迁乔，一只在飞、两只在枝
    bird(d, 560, 1010, (226, 190, 76), 1.0, up=True)
    bird(d, 660, 900, (226, 190, 76), 0.9, up=True)
    bird(d, 840, 960, (214, 176, 66), 0.8, up=False)
    sp.caption(d, "莺梭", "〔宋〕刘克庄", ["掷柳迁乔太有情，", "交交时作弄机声。", "洛阳三月花如锦，", "多少功夫织得成。"],
               note="莺梭 · 织锦", ink=(46, 52, 36), sub=(80, 88, 62), rule=(138, 128, 78))
    return sp.save(img, os.path.join(OUT, "lesson039.png"))


def scene40():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (150, 140, 120)), (0.55, (168, 154, 130)), (1.0, (112, 100, 84))])
    # 小窗：右侧开窗见光
    d.rectangle([880, 300, 1260, 860], fill=(214, 208, 186, 255))
    d.rectangle([900, 320, 1240, 840], fill=(230, 226, 204, 255))
    d.line([(1070, 320), (1070, 840)], fill=(120, 106, 88, 255), width=12)
    d.line([(900, 580), (1240, 580)], fill=(120, 106, 88, 255), width=12)
    d.rectangle([870, 290, 1270, 302], fill=(104, 88, 68, 255))
    d.rectangle([870, 858, 1270, 870], fill=(104, 88, 68, 255))
    # 读书人：背影，坐案后
    figure(d, 1040, 1010, 320, cloth=(88, 80, 66))
    # 书案
    d.rectangle([120, 900, 1220, 960], fill=(126, 92, 64, 255))
    d.rectangle([120, 960, 1220, 1000], fill=(100, 72, 50, 255))
    d.rectangle([200, 1000, 232, 1560], fill=(104, 76, 52, 255))
    d.rectangle([1110, 1000, 1142, 1560], fill=(104, 76, 52, 255))
    # 摊开的书
    d.polygon([(380, 890), (700, 890), (700, 940), (380, 940)], fill=(232, 226, 204, 255))
    d.line([(540, 890), (540, 940)], fill=(180, 168, 140, 255), width=4)
    random.seed(401)
    for i in range(9):
        y = 900 + i * 4
        d.line([(400, y), (520, y)], fill=(150, 146, 128, 130), width=2)
        d.line([(560, y), (680, y)], fill=(150, 146, 128, 130), width=2)
    # 砚池
    d.ellipse([726, 880, 836, 940], fill=(56, 56, 56, 255))
    d.ellipse([744, 892, 818, 928], fill=(32, 34, 36, 255))
    # 瓦雀两只
    bird(d, 300, 870, (128, 100, 74), 0.9, up=False)
    bird(d, 340, 872, (118, 92, 68), 0.8, up=False)
    # 杨花点点入砚
    random.seed(402)
    for i in range(40):
        x = random.randint(600, 1000); y = random.randint(700, 940)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(238, 236, 220, 200))
    for i in range(6):
        x = random.randint(755, 805); y = random.randint(898, 922)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(244, 242, 228, 235))
    sp.caption(d, "暮春即事", "〔宋〕叶采", ["双双瓦雀行书案，", "点点杨花入砚池。", "闲坐小窗读周易，", "不知春去几多时。"],
               note="暮春 · 读易", ink=(58, 48, 36), sub=(96, 84, 66), rule=(150, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson040.png"))


def scene41():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 56)), (0.42, (56, 58, 72)), (0.64, (86, 78, 66)), (1.0, (26, 28, 34))])
    sp.stars(d, ymax=700, n=44, seed=411)
    sp.moon(d, 1000, 320, 58)
    ground(d, 1180, (44, 48, 50), (32, 36, 38), seed=412)
    # 蚕房：左，暖灯
    d.rectangle([80, 620, 520, 1180], fill=(66, 54, 46, 255))
    d.rectangle([100, 640, 330, 1160], fill=(126, 96, 66, 255))
    d.rectangle([96, 600, 340, 630], fill=(48, 40, 34, 255))
    sp.glow(d, 215, 900, 90, layers=7, a0=6, a_step=2, grow=26, color=(255, 186, 104))
    # 蚕箔四层
    for i in range(4):
        y = 760 + i * 74
        d.rectangle([130, y, 300, y + 16], fill=(160, 136, 96, 255))
        random.seed(413 + i)
        for k in range(10):
            x = random.randint(140, 290)
            d.ellipse([x - 7, y - 10, x + 7, y + 2], fill=(212, 206, 178, 210))
    # 蚕妇：起视
    figure(d, 420, 1200, 300, cloth=(112, 96, 84))
    # 楼头：右远，灯火歌舞
    tower(d, 1080, 1180, 200, 300, wall=(84, 64, 56), roof=(44, 36, 32))
    lantern_row(d, [980], [1010, 1150], warm=(255, 196, 104))
    sp.glow(d, 1010, 980, 40, layers=5, a0=5, a_step=2, grow=14, color=(255, 190, 100))
    sp.glow(d, 1150, 980, 40, layers=5, a0=5, a_step=2, grow=14, color=(255, 190, 100))
    # 杨柳月：窗外柳
    willow(d, 620, 1200, 1.0, 414)
    random.seed(415)
    for i in range(26):
        x = random.randint(380, 1180); y = random.randint(1080, 1500)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(60, 66, 62, 180))
    sp.caption(d, "蚕妇吟", "〔宋〕谢枋得", ["子规啼彻四更时，", "起视蚕稠怕叶稀。", "不信楼头杨柳月，", "玉人歌舞未曾归。"],
               note="蚕妇 · 四更", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson041.png"))


def scene42():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 50)), (0.5, (40, 44, 56)), (1.0, (28, 28, 32))])
    # 窗外：月与梅
    d.rectangle([760, 260, 1240, 900], fill=(30, 38, 56, 255))
    sp.moon(d, 1080, 420, 62)
    d.line([(700, 900), (660, 640), (620, 470)], fill=(52, 44, 38, 255), width=12)
    for ex, ey in [(560, 520), (700, 500), (640, 400), (750, 430)]:
        d.line([(662, 560), (ex, ey)], fill=(52, 44, 38, 255), width=5)
        blossom(d, ex, ey, 46, 10, [(214, 208, 196), (232, 226, 212)], 421 + ex % 9)
    d.line([(760, 260), (760, 900)], fill=(72, 60, 48, 255), width=14)
    d.line([(760, 560), (1240, 560)], fill=(72, 60, 48, 255), width=12)
    d.rectangle([744, 248, 1256, 260], fill=(72, 60, 48, 255))
    # 屋内：竹炉与火
    d.rectangle([160, 1180, 520, 1560], fill=(58, 52, 44, 255))
    d.ellipse([200, 1140, 480, 1250], fill=(96, 100, 78, 255))
    sp.glow(d, 340, 1210, 120, layers=8, a0=8, a_step=2, grow=30, color=(255, 152, 92))
    d.ellipse([300, 1170, 380, 1230], fill=(244, 146, 82, 255))
    d.ellipse([322, 1186, 358, 1216], fill=(255, 206, 130, 255))
    # 汤沸：壶
    d.ellipse([250, 1070, 430, 1160], fill=(120, 120, 112, 255))
    d.line([(340, 1070), (340, 1020)], fill=(120, 120, 112, 255), width=10)
    d.line([(430, 1110), (500, 1090)], fill=(120, 120, 112, 255), width=8)
    random.seed(422)
    for i in range(14):
        x = random.randint(300, 390); y = random.randint(960, 1040)
        d.ellipse([x - 6, y - 5, x + 6, y + 5], fill=(224, 228, 222, 60))
    # 茶盏两只
    for cx in (600, 690):
        d.ellipse([cx - 46, 1180, cx + 46, 1218], fill=(210, 204, 180, 255))
        d.ellipse([cx - 30, 1170, cx + 30, 1192], fill=(146, 128, 92, 210))
    # 客与主
    figure(d, 860, 1500, 250, cloth=(66, 70, 84))
    figure(d, 1060, 1500, 250, cloth=(78, 64, 54))
    sp.caption(d, "寒夜", "〔宋〕杜耒", ["寒夜客来茶当酒，", "竹炉汤沸火初红。", "寻常一样窗前月，", "才有梅花便不同。"],
               note="寒夜 · 梅月", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson042.png"))


def scene43():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (208, 216, 200)), (0.45, (192, 202, 182)), (0.72, (148, 162, 132)), (1.0, (78, 92, 72))])
    d.polygon([(0, 1240), (240, 900), (620, 740), (1000, 860), (1328, 1120), (1328, 1780), (0, 1780)], fill=(96, 116, 88, 255))
    d.polygon([(0, 1400), (360, 1150), (760, 1080), (1120, 1220), (1328, 1360), (1328, 1780), (0, 1780)], fill=(110, 130, 96, 255))
    # 竹（在院墙之后）
    for bx in (740, 800, 1000, 1050):
        d.line([(bx, 1060), (bx + 6, 700)], fill=(104, 128, 78, 255), width=8)
        for k in range(5):
            y = 740 + k * 58
            d.line([(bx + 4, y), (bx - 26, y - 24)], fill=(118, 142, 86, 255), width=4)
            d.line([(bx + 4, y), (bx + 32, y - 22)], fill=(118, 142, 86, 255), width=4)
    # 竹院：短墙与门
    d.rectangle([700, 960, 1090, 1050], fill=(138, 120, 96, 255))
    d.rectangle([700, 938, 1090, 962], fill=(96, 82, 64, 255))
    d.rectangle([848, 918, 948, 1050], fill=(72, 60, 46, 255))
    d.line([(700, 1000), (1090, 1000)], fill=(126, 108, 86, 160), width=3)
    # 山径曲折
    for i in range(7):
        x0 = 200 + i * 96
        y0 = 1700 - i * 96
        d.line([(x0, y0), (x0 + 96, y0 - 60)], fill=(186, 170, 134, 255), width=14)
        d.line([(x0 + 96, y0 - 60), (x0 + 96, y0 - 96)], fill=(186, 170, 134, 255), width=14)
    # 僧与客
    figure(d, 890, 1140, 250, cloth=(150, 138, 116))
    figure(d, 975, 1160, 270, cloth=(84, 80, 74))
    sp.grass(d, 120, 900, 1660, slope=0.01, col=(104, 128, 80, 210))
    sp.caption(d, "登山", "〔唐〕李涉", ["终日昏昏醉梦间，", "忽闻春尽强登山。", "因过竹院逢僧话，", "偷得浮生半日闲。"],
               note="登山 · 竹院", ink=(46, 52, 38), sub=(84, 90, 66), rule=(140, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson043.png"))


def scene44():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (226, 218, 202)), (0.45, (216, 206, 184)), (0.72, (176, 168, 140)), (1.0, (96, 92, 76))])
    ground(d, 1280, (124, 128, 96), (100, 104, 78), seed=441)
    # 争芳菲：几种花树，红紫各斗
    trees = [(260, (196, 84, 96), 300, 110, 442), (600, (176, 106, 176), 340, 120, 443),
             (950, (214, 132, 96), 280, 100, 444), (1220, (150, 96, 168), 240, 90, 445)]
    for bx, col, h, r, sd in trees:
        d.line([(bx, 1600), (bx + 8, 1600 - h)], fill=(76, 60, 46, 255), width=13)
        for k in range(3):
            ex = bx + (k - 1) * 90; ey = 1600 - h - 40 + k * 30
            d.line([(bx + 8, 1600 - h + 20), (ex, ey)], fill=(76, 60, 46, 255), width=6)
            blossom(d, ex, ey, r * 0.7, 26, [col, tuple(min(255, c + 26) for c in col)], sd + k)
    # 杨花榆荚：漫天作雪
    random.seed(446)
    for i in range(240):
        x = random.randint(0, 1328); y = random.randint(120, 1660)
        s = random.randint(3, 7)
        d.ellipse([x - s, y - s + 2, x + s, y + s - 2], fill=(242, 240, 228, random.randint(90, 190)))
    for i in range(60):
        x = random.randint(60, 1280); y = random.randint(1300, 1700)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(238, 236, 222, 210))
    sp.caption(d, "晚春", "〔唐〕韩愈", ["草树知春不久归，", "百般红紫斗芳菲。", "杨花榆荚无才思，", "惟解漫天作雪飞。"],
               note="晚春 · 雪飞", ink=(48, 42, 34), sub=(86, 78, 62), rule=(148, 124, 80))
    return sp.save(img, os.path.join(OUT, "lesson044.png"))


def scene45():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (176, 166, 146)), (0.5, (156, 146, 126)), (1.0, (92, 86, 72))])
    # 窗：园中花开，人却不看
    d.rectangle([380, 320, 1120, 980], fill=(206, 200, 178, 255))
    d.rectangle([400, 340, 1100, 960], fill=(216, 218, 200, 255))
    sp.ridges(d, 760, [(740, (150, 168, 142), 22)])
    d.rectangle([400, 780, 1100, 960], fill=(140, 158, 112, 255))
    d.line([(400, 780), (1100, 780)], fill=(126, 146, 100, 255), width=6)
    for bx in (500, 760, 1000):
        d.line([(bx, 960), (bx + 4, 800)], fill=(94, 76, 56, 255), width=8)
        blossom(d, bx + 4, 790, 60, 22, [(206, 120, 122), (226, 160, 148)], 452 + bx % 9)
    random.seed(453)
    for i in range(22):
        x = random.randint(430, 1080); y = random.randint(790, 950)
        c = random.choice([(210, 132, 128), (226, 168, 120), (198, 148, 180)])
        d.ellipse([x - 8, y - 6, x + 8, y + 6], fill=c)
    d.line([(740, 340), (740, 960)], fill=(120, 106, 86, 255), width=10)
    d.line([(400, 650), (1100, 650)], fill=(120, 106, 86, 255), width=10)
    d.rectangle([364, 306, 1136, 322], fill=(104, 90, 72, 255))
    # 空椅
    d.rectangle([170, 1040, 380, 1072], fill=(126, 96, 68, 255))
    d.rectangle([180, 1072, 206, 1360], fill=(112, 86, 62, 255))
    d.rectangle([344, 1072, 370, 1360], fill=(112, 86, 62, 255))
    d.rectangle([170, 900, 194, 1040], fill=(126, 96, 68, 255))
    d.rectangle([170, 900, 380, 926], fill=(136, 104, 74, 255))
    d.rectangle([172, 926, 378, 1000], fill=(118, 90, 64, 255))
    # 人：低头，不看花
    figure(d, 600, 1620, 330, cloth=(96, 88, 76))
    random.seed(454)
    for i in range(16):
        x = random.randint(480, 760); y = random.randint(1540, 1680)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(212, 150, 146, 210))
    sp.caption(d, "伤春", "〔宋〕杨万里", ["准拟今春乐事浓，", "依然枉却一东风。", "年年不带看花眼，", "不是愁中即病中。"],
               note="伤春 · 无眼", ink=(56, 48, 38), sub=(94, 84, 66), rule=(150, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson045.png"))


def scene46():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (28, 36, 58)), (0.4, (58, 62, 74)), (0.62, (88, 80, 68)), (1.0, (28, 30, 34))])
    sp.stars(d, ymax=660, n=40, seed=461)
    sp.moon(d, 300, 320, 54)
    ground(d, 1180, (46, 50, 50), (34, 38, 38), seed=462)
    # 小檐：屋角
    d.polygon([(700, 700), (1328, 640), (1328, 760), (700, 800)], fill=(54, 44, 38, 255))
    d.polygon([(700, 800), (1328, 760), (1328, 980), (700, 1010)], fill=(70, 56, 46, 255))
    d.rectangle([760, 1010, 1328, 1180], fill=(62, 50, 42, 255))
    # 檐下燕两只
    swallow(d, 900, 860, 1.0, col=(212, 206, 190))
    swallow(d, 1060, 830, 0.9, col=(204, 198, 182))
    # 残花：落了又开
    d.line([(420, 1620), (400, 1200)], fill=(56, 48, 42, 255), width=14)
    for ex, ey in [(300, 1120), (500, 1100), (400, 1020)]:
        d.line([(404, 1210), (ex, ey)], fill=(56, 48, 42, 255), width=6)
        blossom(d, ex, ey, 70, 22, [(198, 96, 106), (216, 130, 128)], 463 + ex % 7)
    # 子规：栖枝啼
    bird(d, 620, 1080, (150, 146, 160), 0.8, up=False)
    random.seed(464)
    for i in range(20):
        x = random.randint(160, 760); y = random.randint(1300, 1620)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(206, 148, 144, 180))
    sp.caption(d, "送春", "〔宋〕王令", ["三月残花落更开，", "小檐日日燕飞来。", "子规夜半犹啼血，", "不信东风唤不回。"],
               note="送春 · 啼血", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson046.png"))


def scene47():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (24, 30, 50)), (0.5, (44, 44, 52)), (1.0, (26, 26, 30))])
    # 窗外晓钟楼与残月
    d.rectangle([820, 260, 1240, 900], fill=(32, 40, 58, 255))
    sp.moon(d, 1130, 380, 52)
    tower(d, 930, 900, 150, 260, wall=(70, 58, 50), roof=(40, 34, 30))
    d.line([(820, 260), (820, 900)], fill=(68, 56, 44, 255), width=12)
    d.line([(820, 260), (1240, 260)], fill=(68, 56, 44, 255), width=12)
    # 案与烛
    d.rectangle([160, 1080, 760, 1130], fill=(104, 76, 52, 255))
    d.rectangle([200, 1130, 232, 1500], fill=(92, 68, 48, 255))
    d.rectangle([690, 1130, 722, 1500], fill=(92, 68, 48, 255))
    candle(d, 300, 1080, 110, wax=(200, 172, 116), flame=(255, 196, 116))
    sp.glow(d, 300, 1010, 90, layers=7, a0=6, a_step=2, grow=28, color=(255, 186, 110))
    # 共君不须睡：两人对坐
    figure(d, 500, 1180, 280, cloth=(72, 74, 86))
    figure(d, 620, 1190, 260, cloth=(88, 76, 62))
    # 残花一盆
    d.rectangle([400, 1040, 470, 1080], fill=(122, 96, 68, 255))
    blossom(d, 434, 1010, 40, 12, [(198, 104, 110), (214, 138, 134)], 471)
    sp.caption(d, "三月晦日送春", "〔唐〕贾岛", ["三月正当三十日，", "风光别我苦吟身。", "共君今夜不须睡，", "未到晓钟犹是春。"],
               note="晦日 · 守春", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson047.png"))


def scene48():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (200, 214, 220)), (0.4, (206, 214, 208)), (0.7, (170, 184, 170)), (1.0, (94, 106, 90))])
    sp.glow(d, 1210, 300, 96, layers=8, a0=5, a_step=2, grow=28, color=(255, 216, 152))
    d.polygon([(0, 1120), (200, 860), (560, 760), (880, 820), (1120, 900), (1328, 1020), (1328, 1780), (0, 1780)], fill=(104, 128, 108, 255))
    d.polygon([(0, 1180), (300, 1020), (700, 960), (1050, 1010), (1328, 1100), (1328, 1780), (0, 1780)], fill=(122, 146, 116, 255))
    ground(d, 1200, (136, 152, 106), (112, 128, 88), seed=481)
    # 残雨初歇
    random.seed(482)
    for i in range(16):
        x = random.randint(120, 1300); y = random.randint(320, 900)
        d.line([(x, y), (x - 4, y + 16)], fill=(222, 232, 232, 80), width=2)
    for bx in (520, 720, 920, 1120):
        d.line([(bx, 1680), (bx + 8, 1360)], fill=(104, 124, 72, 255), width=12)
        d.line([(bx + 8, 1490), (bx - 34, 1460)], fill=(112, 132, 78, 255), width=5)
        d.line([(bx + 8, 1440), (bx + 52, 1412)], fill=(112, 132, 78, 255), width=5)
        cx, cy = bx + 40, 1310
        for k in range(12):
            a = k * 30
            px = cx + int(52 * math.cos(math.radians(a)))
            py = cy + int(52 * math.sin(math.radians(a)))
            d.ellipse([px - 14, py - 9, px + 14, py + 9], fill=(214, 178, 66, 255))
        d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(150, 108, 56, 255))
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(118, 84, 46, 255))
    sp.caption(d, "客中初夏", "〔宋〕司马光", ["四月清和雨乍晴，", "南山当户转分明。", "更无柳絮因风起，", "惟有葵花向日倾。"],
               note="初夏 · 葵花", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson048.png"))

def scene49():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 54)), (0.4, (54, 58, 70)), (0.62, (78, 72, 64)), (1.0, (24, 26, 32))])
    sp.stars(d, ymax=520, n=24, seed=491)
    ground(d, 1240, (40, 46, 46), (30, 34, 34), seed=492)
    # 池与蛙
    d.ellipse([640, 1200, 1328, 1420], fill=(52, 62, 60, 255))
    d.ellipse([660, 1212, 1316, 1404], fill=(40, 52, 52, 255))
    for x, y in [(760, 1300), (900, 1330), (1080, 1290), (1220, 1350)]:
        frog(d, x, y, 1.6, col=(88, 116, 72))
    sp.grass(d, 620, 1328, 1440, slope=0.01, col=(76, 96, 62, 220))
    # 室外雨：黄梅雨
    random.seed(493)
    for i in range(220):
        x = random.randint(-100, 1328); y = random.randint(80, 1000); L = random.randint(40, 90)
        d.line([(x, y), (x - 14, y + L)], fill=(206, 214, 214, 46), width=3)
    # 屋内：窗、案、灯、棋
    d.rectangle([60, 640, 560, 1180], fill=(54, 48, 42, 255))
    d.rectangle([90, 664, 530, 1156], fill=(92, 84, 70, 255))
    d.rectangle([86, 628, 540, 646], fill=(40, 36, 32, 255))
    d.line([(310, 664), (310, 1156)], fill=(66, 58, 50, 255), width=10)
    d.line([(90, 910), (530, 910)], fill=(66, 58, 50, 255), width=10)
    # 案
    d.rectangle([60, 1180, 560, 1220], fill=(96, 70, 50, 255))
    d.rectangle([90, 1220, 118, 1560], fill=(84, 62, 44, 255))
    d.rectangle([500, 1220, 528, 1560], fill=(84, 62, 44, 255))
    # 棋盘与棋子
    d.polygon([(176, 1116), (466, 1108), (466, 1176), (176, 1180)], fill=(196, 178, 138, 255))
    random.seed(494)
    for i in range(14):
        x = random.randint(200, 450); y = random.randint(1124, 1166)
        d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(48, 48, 52, 255) if i % 2 else (238, 232, 214, 255))
    # 灯与灯花
    candle(d, 320, 1104, 120, wax=(198, 172, 120), flame=(255, 198, 120))
    sp.glow(d, 320, 990, 110, layers=8, a0=7, a_step=2, grow=30, color=(255, 190, 110))
    random.seed(495)
    for i in range(7):
        x = random.randint(250, 400); y = random.randint(1040, 1130)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(206, 120, 76, 180))
    sp.caption(d, "有约", "〔宋〕赵师秀", ["黄梅时节家家雨，", "青草池塘处处蛙。", "有约不来过夜半，", "闲敲棋子落灯花。"],
               note="有约 · 灯花", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson049.png"))


def scene50():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 226, 208)), (0.45, (214, 216, 194)), (0.72, (176, 186, 152)), (1.0, (96, 108, 84))])
    # 窗与芭蕉：分绿与窗纱
    d.rectangle([720, 300, 1240, 1120], fill=(224, 222, 202, 255))
    d.rectangle([742, 322, 1218, 1098], fill=(232, 232, 212, 255))
    d.line([(980, 322), (980, 1098)], fill=(150, 136, 110, 255), width=12)
    d.line([(742, 710), (1218, 710)], fill=(150, 136, 110, 255), width=12)
    d.rectangle([706, 286, 1254, 302], fill=(126, 110, 86, 255))
    # 芭蕉叶：宽叶一角压窗
    for ex, ey, w, h in [(1120, 300, 190, 340), (1240, 470, 170, 330)]:
        d.line([(1238, 300), (ex, ey - h * 0.30)], fill=(96, 120, 78, 255), width=10)
        d.polygon([(ex - w, ey + 40), (ex - 60, ey - h * 0.30), (ex + 20, ey - h * 0.34), (ex + w, ey + 60), (ex, ey + h * 0.26)], fill=(92, 126, 76, 255))
        d.line([(ex, ey + h * 0.26), (ex + 4, ey - h * 0.30)], fill=(118, 152, 92, 255), width=5)
        for k in range(6):
            d.line([(ex + 4, ey - h * 0.30 + k * 46), (ex + 4 + 58, ey - h * 0.30 + k * 46 + 20)], fill=(112, 146, 86, 255), width=3)
            d.line([(ex + 4, ey - h * 0.30 + k * 46), (ex + 4 - 58, ey - h * 0.30 + k * 46 + 20)], fill=(112, 146, 86, 255), width=3)
    # 地面
    ground(d, 1240, (120, 140, 96), (98, 116, 80), seed=501)
    # 梅子一盘
    d.ellipse([150, 1290, 400, 1354], fill=(190, 172, 134, 255))
    for x in (210, 260, 310, 355):
        d.ellipse([x - 26, 1232, x + 26, 1286], fill=(226, 200, 106, 255))
        d.ellipse([x - 10, 1238, x - 2, 1248], fill=(244, 226, 150, 160))
    # 儿童捉柳花（背影）
    figure(d, 520, 1560, 320, cloth=(150, 100, 90), child=True)
    d.line([(566, 1330), (660, 1210)], fill=(160, 130, 96, 255), width=8)
    d.ellipse([628, 1176, 700, 1232], fill=(198, 188, 162, 110))
    # 柳与飘絮
    willow(d, 120, 1620, 1.1, 502, col=(156, 174, 100))
    random.seed(503)
    for i in range(46):
        x = random.randint(60, 1300); y = random.randint(1100, 1660)
        d.ellipse([x - 6, y - 5, x + 6, y + 5], fill=(244, 242, 232, 170))
    sp.caption(d, "闲居初夏午睡起", "〔宋〕杨万里", ["梅子留酸软齿牙，", "芭蕉分绿与窗纱。", "日长睡起无情思，", "闲看儿童捉柳花。"],
               note="初夏 · 捉柳花", ink=(48, 56, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson050.png"))


def scene51():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 226, 222)), (0.42, (210, 220, 210)), (0.68, (176, 190, 168)), (1.0, (96, 112, 88))])
    sp.ridges(d, 1020, [(980, (140, 158, 132), 26), (900, (124, 144, 122), 22)])
    ground(d, 1130, (110, 134, 88), (88, 112, 74), seed=511)
    # 小溪
    d.polygon([(0, 1440), (420, 1320), (760, 1400), (760, 1700), (0, 1700)], fill=(96, 118, 118, 255))
    d.polygon([(0, 1460), (410, 1350), (740, 1420), (740, 1660), (0, 1660)], fill=(72, 96, 100, 255))
    random.seed(512)
    for i in range(18):
        x = random.randint(40, 700); y = random.randint(1400, 1620)
        d.ellipse([x - 16, y - 4, x + 16, y + 4], fill=(150, 172, 172, 60))
    # 小舟到溪尽头
    sp.boat(d, 560, 1430, (64, 50, 40), (92, 70, 50), (44, 46, 44))
    # 山路入绿阴
    d.polygon([(760, 1780), (900, 1500), (1150, 1180), (1328, 1080), (1328, 1780)], fill=(126, 140, 96, 255))
    d.line([(760, 1740), (920, 1480), (1160, 1180), (1320, 1100)], fill=(196, 180, 140, 255), width=20)
    # 绿阴：高树
    for bx, by, h, r, sd in [(940, 1620, 340, 130, 513), (1180, 1660, 300, 118, 514)]:
        d.line([(bx, by), (bx + 6, by - h)], fill=(66, 54, 40, 255), width=14)
        blossom(d, bx + 6, by - h - 10, r, 34, [(84, 112, 74), (98, 130, 84)], sd)
    # 黄鹂四五声
    for x, y in [(980, 1140), (1090, 1220), (1230, 1180)]:
        bird(d, x, y, (222, 190, 72), 0.9, up=True)
    sp.caption(d, "三衢道中", "〔宋〕曾几", ["梅子黄时日日晴，", "小溪泛尽却山行。", "绿阴不减来时路，", "添得黄鹂四五声。"],
               note="三衢 · 黄鹂", ink=(46, 54, 40), sub=(82, 92, 68), rule=(136, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson051.png"))


def scene52():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 214, 174)), (0.38, (238, 196, 158)), (0.66, (206, 156, 126)), (1.0, (92, 74, 66))])
    sp.glow(d, 1080, 700, 120, layers=8, a0=5, a_step=2, grow=34, color=(255, 190, 120))
    sp.ridges(d, 1080, [(1040, (170, 138, 120), 24)])
    ground(d, 1240, (126, 120, 92), (102, 98, 76), seed=521)
    # 竹摇清影罩幽窗
    d.rectangle([120, 520, 780, 1320], fill=(150, 138, 116, 255))
    d.rectangle([144, 544, 756, 1296], fill=(214, 208, 188, 255))
    d.line([(450, 544), (450, 1296)], fill=(140, 126, 104, 255), width=12)
    d.line([(144, 920), (756, 920)], fill=(140, 126, 104, 255), width=12)
    d.rectangle([108, 506, 792, 522], fill=(120, 106, 86, 255))
    random.seed(522)
    for i in range(28):
        x = random.randint(150, 740); y = random.randint(550, 1280)
        d.line([(x, y), (x + 90, y + 46)], fill=(88, 108, 82, 26), width=16)
        d.line([(x + 70, y), (x + 150, y + 40)], fill=(88, 108, 82, 20), width=10)
    for bx in (1080, 1140, 1210):
        d.line([(bx, 1400), (bx + 6, 820)], fill=(92, 110, 84, 255), width=8)
        for k in range(5):
            y = 880 + k * 92
            d.line([(bx + 6, y), (bx + 46, y + 26)], fill=(106, 126, 92, 255), width=4)
            d.line([(bx + 6, y - 40), (bx - 40, y - 12)], fill=(106, 126, 92, 255), width=4)
    # 两两时禽噪夕阳
    for x, y in [(900, 620), (960, 640), (1010, 700), (1070, 710)]:
        bird(d, x, y, (86, 70, 60), 0.85, up=False)
    # 海棠谢、柳絮尽
    d.line([(840, 1620), (850, 1320)], fill=(80, 62, 46, 255), width=12)
    blossom(d, 852, 1300, 90, 10, [(196, 148, 140), (212, 172, 162)], 523)
    random.seed(524)
    for i in range(28):
        x = random.randint(760, 1300); y = random.randint(1280, 1680)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(208, 154, 148, 180))
    sp.caption(d, "即景", "〔宋〕朱淑真", ["竹摇清影罩幽窗，", "两两时禽噪夕阳。", "谢却海棠飞尽絮，", "困人天气日初长。"],
               note="即景 · 日长", ink=(58, 44, 34), sub=(96, 76, 58), rule=(158, 120, 76))
    return sp.save(img, os.path.join(OUT, "lesson052.png"))


def scene53():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 216, 208)), (0.42, (200, 208, 194)), (0.68, (170, 182, 156)), (1.0, (94, 108, 86))])
    ground(d, 1180, (124, 146, 98), (100, 122, 82), seed=531)
    # 池塘：水浅深
    d.ellipse([120, 1200, 1000, 1560], fill=(136, 150, 118, 255))
    d.ellipse([140, 1214, 980, 1544], fill=(92, 114, 110, 255))
    d.ellipse([420, 1280, 900, 1500], fill=(74, 98, 98, 255))
    # 乳鸭
    for x, y, sc in [(300, 1330, 1.0), (400, 1400, 0.8), (560, 1300, 0.9)]:
        d.ellipse([x - int(34 * sc), y - int(24 * sc), x + int(34 * sc), y + int(24 * sc)], fill=(234, 228, 206, 255))
        d.ellipse([x + int(20 * sc), y - int(46 * sc), x + int(46 * sc), y - int(18 * sc)], fill=(238, 232, 210, 255))
        d.line([(x + int(44 * sc), y - int(34 * sc)), (x + int(58 * sc), y - int(30 * sc))], fill=(214, 160, 84, 255), width=4)
    # 枇杷一树金
    d.line([(1160, 1620), (1170, 1060)], fill=(72, 56, 42, 255), width=14)
    for ex, ey in [(1060, 980), (1270, 1000), (1160, 900)]:
        d.line([(1170, 1080), (ex, ey)], fill=(72, 56, 42, 255), width=7)
        blossom(d, ex, ey, 108, 40, [(86, 116, 74), (100, 132, 82)], 532 + ex % 7)
    random.seed(535)
    for i in range(34):
        x = random.randint(980, 1310); y = random.randint(880, 1140)
        d.ellipse([x - 13, y - 11, x + 13, y + 11], fill=(234, 186, 66, 255))
        d.ellipse([x - 4, y - 5, x + 2, y - 1], fill=(252, 224, 150, 190))
    # 东园载酒
    d.line([(520, 1560), (520, 1490)], fill=(150, 130, 96, 255), width=8)
    d.ellipse([470, 1420, 570, 1500], fill=(120, 118, 108, 255))
    d.line([(570, 1440), (610, 1420)], fill=(120, 118, 108, 255), width=7)
    figure(d, 660, 1600, 260, cloth=(88, 84, 72))
    sp.caption(d, "初夏游张园", "〔宋〕戴复古", ["乳鸭池塘水浅深，", "熟梅天气半晴阴。", "东园载酒西园醉，", "摘尽枇杷一树金。"],
               note="张园 · 枇杷", ink=(46, 54, 38), sub=(84, 92, 66), rule=(138, 130, 78))
    return sp.save(img, os.path.join(OUT, "lesson053.png"))


def scene54():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 44, 62)), (0.36, (52, 68, 82)), (0.6, (92, 108, 106)), (1.0, (30, 40, 42))])
    sp.stars(d, ymax=520, n=36, seed=541)
    sp.moon(d, 320, 340, 62)
    # 十里水光
    sp.water(d, 980, deep=(48, 74, 84), band=(150, 176, 168, 10), ripple=(180, 204, 190, 22))
    sp.ridges(d, 990, [(960, (44, 62, 66), 26)])
    # 芰荷：十里
    random.seed(542)
    for i in range(60):
        x = random.randint(60, 1300); y = random.randint(1030, 1240)
        d.ellipse([x - 30, y - 9, x + 30, y + 9], fill=(62, 88, 70, 210))
    for i in range(14):
        x = random.randint(100, 1260); y = random.randint(1010, 1200)
        d.ellipse([x - 9, y - 20, x + 9, y - 2], fill=(214, 178, 190, 235))
    # 南楼：楼台与栏
    d.rectangle([120, 760, 620, 1180], fill=(56, 48, 44, 255))
    d.polygon([(80, 780), (660, 780), (620, 700), (140, 700)], fill=(38, 34, 32, 255))
    d.rectangle([120, 760, 620, 790], fill=(78, 64, 54, 255))
    for i in range(6):
        x = 150 + i * 80
        d.rectangle([x, 790, x + 12, 1180], fill=(46, 40, 38, 255))
    d.rectangle([120, 1080, 620, 1100], fill=(96, 78, 60, 255))
    # 窗内暖光
    d.rectangle([220, 860, 400, 1030], fill=(150, 124, 84, 255))
    sp.glow(d, 310, 940, 70, layers=6, a0=5, a_step=2, grow=22, color=(255, 200, 130))
    # 凭栏人：背影
    figure(d, 560, 1084, 290, cloth=(72, 74, 84))
    sp.caption(d, "鄂州南楼书事", "〔宋〕黄庭坚", ["四顾山光接水光，", "凭栏十里芰荷香。", "清风明月无人管，", "并作南楼一味凉。"],
               note="南楼 · 一味凉", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson054.png"))


def cow(d, cx, cy, s=1.0, col=(154, 138, 120), horn=(212, 196, 158)):
    """平涂水牛（朝左）：身、四腿、颈、头、角、尾。cy 为蹄底。"""
    bw, bh = 240 * s, 118 * s
    # 身
    d.ellipse([cx - bw / 2, cy - bh - 96 * s, cx + bw / 2, cy - 96 * s + bh * 0.6], fill=col + (255,))
    d.rectangle([cx - bw / 2 + 18 * s, cy - 118 * s, cx + bw / 2 - 18 * s, cy - 50 * s], fill=col + (255,))
    # 四腿
    for lx in (cx - bw / 2 + 34 * s, cx - bw / 2 + 86 * s, cx + bw / 2 - 86 * s, cx + bw / 2 - 34 * s):
        d.rectangle([lx - 13 * s, cy - 110 * s, lx + 13 * s, cy], fill=(col[0] - 24, col[1] - 24, col[2] - 22, 255))
        d.rectangle([lx - 13 * s, cy - 8 * s, lx + 13 * s, cy], fill=(64, 58, 52, 255))
    # 颈：从肩斜上
    d.polygon([(cx - bw / 2 + 40 * s, cy - 190 * s), (cx - bw / 2 - 90 * s, cy - 210 * s),
               (cx - bw / 2 - 96 * s, cy - 150 * s), (cx - bw / 2 + 46 * s, cy - 120 * s)], fill=col + (255,))
    # 头
    d.ellipse([cx - bw / 2 - 168 * s, cy - 226 * s, cx - bw / 2 - 56 * s, cy - 140 * s], fill=col + (255,))
    # 口鼻
    d.ellipse([cx - bw / 2 - 176 * s, cy - 182 * s, cx - bw / 2 - 128 * s, cy - 148 * s], fill=(178, 156, 136, 255))
    d.ellipse([cx - bw / 2 - 166 * s, cy - 176 * s, cx - bw / 2 - 154 * s, cy - 164 * s], fill=(60, 54, 48, 255))
    # 角
    d.line([(cx - bw / 2 - 150 * s, cy - 222 * s), (cx - bw / 2 - 194 * s, cy - 246 * s)], fill=horn + (255,), width=int(8 * s))
    d.line([(cx - bw / 2 - 78 * s, cy - 224 * s), (cx - bw / 2 - 52 * s, cy - 258 * s)], fill=horn + (255,), width=int(8 * s))
    # 耳
    d.ellipse([cx - bw / 2 - 118 * s, cy - 236 * s, cx - bw / 2 - 86 * s, cy - 208 * s], fill=(col[0] - 10, col[1] - 10, col[2] - 12, 255))
    # 眼
    d.ellipse([cx - bw / 2 - 116 * s, cy - 204 * s, cx - bw / 2 - 100 * s, cy - 188 * s], fill=(48, 42, 36, 255))
    # 尾
    d.line([(cx + bw / 2 - 4 * s, cy - 170 * s), (cx + bw / 2 + 26 * s, cy - 70 * s)], fill=(col[0] - 24, col[1] - 24, col[2] - 22, 255), width=int(6 * s))
    d.ellipse([cx + bw / 2 + 18 * s, cy - 78 * s, cx + bw / 2 + 38 * s, cy - 48 * s], fill=(92, 84, 72, 255))


def scene55():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (212, 222, 206)), (0.42, (200, 212, 194)), (0.66, (162, 176, 152)), (1.0, (88, 104, 82))])
    ground(d, 1080, (118, 140, 96), (96, 118, 82), seed=551)
    # 池塘：楼台倒影
    d.ellipse([180, 1180, 1180, 1600], fill=(136, 152, 118, 255))
    d.ellipse([204, 1196, 1156, 1582], fill=(88, 112, 106, 255))
    # 倒影：楼台
    # 倒影：影入池塘，比水暗
    d.polygon([(470, 1186), (850, 1186), (800, 1252), (520, 1252)], fill=(30, 40, 44, 200))
    d.rectangle([500, 1192, 820, 1300], fill=(58, 70, 66, 190))
    for x in (546, 670, 786):
        d.rectangle([x, 1192, x + 22, 1300], fill=(44, 54, 52, 200))
    d.rectangle([606, 1150, 714, 1188], fill=(70, 80, 74, 120))
    # 楼台
    d.rectangle([430, 860, 890, 1180], fill=(154, 138, 112, 255))
    d.polygon([(400, 880), (920, 880), (860, 800), (460, 800)], fill=(90, 78, 64, 255))
    d.rectangle([430, 860, 890, 890], fill=(112, 98, 80, 255))
    for x in (500, 640, 780):
        d.rectangle([x, 890, x + 26, 1180], fill=(132, 118, 96, 255))
    # 水精帘：亭前垂帘
    d.rectangle([560, 890, 760, 1000], fill=(212, 222, 214, 90))
    for i in range(26):
        x = 566 + i * 7
        d.line([(x, 892), (x + 3, 998)], fill=(228, 236, 226, 150), width=3)
    # 满架蔷薇
    # 蔷薇架：两柱三横
    for bx in (96, 380):
        d.line([(bx, 1560), (bx, 1000)], fill=(96, 78, 58, 255), width=9)
    for y in (1040, 1160, 1280, 1400):
        d.line([(96, y), (380, y)], fill=(108, 88, 64, 255), width=7)
    for i in range(6):
        x = 120 + i * 48
        d.line([(x, 1560), (x + 8, 1420)], fill=(104, 124, 82, 255), width=4)
    for cx, cy, r in [(140, 1080, 66), (250, 1150, 62), (330, 1240, 58), (170, 1330, 54), (280, 1390, 50)]:
        blossom(d, cx, cy, r, 18, [(198, 120, 140), (216, 152, 164), (232, 186, 196)], 552 + cx % 9)
    # 绿树阴浓
    d.line([(1120, 1640), (1140, 960)], fill=(64, 52, 40, 255), width=18)
    for ex, ey in [(1000, 900), (1240, 860)]:
        d.line([(1136, 1000), (ex, ey)], fill=(64, 52, 40, 255), width=8)
        blossom(d, ex, ey, 120, 36, [(82, 110, 72), (96, 128, 84)], 553 + ex % 7)
    sp.caption(d, "山亭夏日", "〔唐〕高骈", ["绿树阴浓夏日长，", "楼台倒影入池塘。", "水精帘动微风起，", "满架蔷薇一院香。"],
               note="山亭 · 蔷薇", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson055.png"))


def scene56():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 222, 200)), (0.44, (204, 214, 188)), (0.68, (166, 180, 150)), (1.0, (92, 106, 84))])
    # 远处田垄与耘者
    d.polygon([(0, 1180), (1328, 1100), (1328, 1320), (0, 1400)], fill=(126, 146, 100, 255))
    for i in range(9):
        d.line([(0, 1200 + i * 22), (1328, 1120 + i * 22)], fill=(108, 128, 86, 255), width=5)
    figure(d, 1020, 1180, 150, cloth=(82, 78, 70))
    figure(d, 1120, 1170, 140, cloth=(96, 84, 72))
    ground(d, 1370, (116, 138, 96), (96, 116, 80), seed=561)
    # 桑树阴
    d.line([(420, 1700), (440, 1000)], fill=(70, 56, 42, 255), width=22)
    for ex, ey, r in [(280, 860, 130), (600, 840, 140), (440, 740, 120)]:
        d.line([(436, 1040), (ex, ey)], fill=(70, 56, 42, 255), width=9)
        blossom(d, ex, ey, r, 38, [(84, 112, 72), (98, 132, 84), (72, 98, 66)], 562 + ex % 7)
    # 童孙学种瓜
    figure(d, 760, 1560, 260, cloth=(146, 102, 92), child=True)
    figure(d, 860, 1570, 250, cloth=(120, 132, 104), child=True)
    d.line([(790, 1420), (830, 1560)], fill=(150, 122, 88, 255), width=6)
    d.polygon([(806, 1556), (846, 1578), (826, 1592), (794, 1572)], fill=(176, 148, 106, 255))
    random.seed(563)
    for i in range(6):
        x = random.randint(720, 940); y = random.randint(1590, 1680)
        d.ellipse([x - 10, y - 6, x + 10, y + 6], fill=(120, 148, 88, 220))
    sp.caption(d, "田家", "〔宋〕范成大", ["昼出耘田夜绩麻，", "村庄儿女各当家。", "童孙未解供耕织，", "也傍桑阴学种瓜。"],
               note="田家 · 学种瓜", ink=(46, 54, 38), sub=(84, 92, 66), rule=(138, 130, 78))
    return sp.save(img, os.path.join(OUT, "lesson056.png"))


def scene57():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (198, 208, 196)), (0.4, (196, 206, 190)), (0.66, (168, 182, 160)), (1.0, (96, 110, 92))])
    sp.ridges(d, 980, [(940, (128, 146, 124), 30), (880, (112, 132, 114), 24)])
    # 白满川：水田
    d.polygon([(0, 1180), (1328, 1100), (1328, 1560), (0, 1620)], fill=(146, 158, 138, 255))
    for i in range(5):
        d.polygon([(0, 1220 + i * 80), (1328, 1140 + i * 80), (1328, 1170 + i * 80), (0, 1250 + i * 80)], fill=(196, 204, 186, 255))
    # 禾苗点点
    random.seed(571)
    for i in range(150):
        x = random.randint(20, 1300); y = random.randint(1240, 1540)
        d.line([(x, y), (x + 4, y - 14)], fill=(104, 132, 84, 220), width=3)
    # 插田人
    figure(d, 400, 1440, 190, cloth=(84, 80, 72))
    figure(d, 720, 1470, 180, cloth=(96, 88, 74))
    # 烟雨
    random.seed(572)
    for i in range(160):
        x = random.randint(-120, 1328); y = random.randint(140, 1000)
        d.ellipse([x, y, x + 90, y + 10], fill=(232, 236, 228, 22))
    for i in range(80):
        x = random.randint(0, 1328); y = random.randint(200, 900)
        d.line([(x, y), (x - 6, y + 24)], fill=(230, 234, 228, 40), width=2)
    # 子规
    d.line([(1120, 1240), (1100, 900)], fill=(74, 60, 44, 255), width=10)
    bird(d, 1146, 880, (150, 148, 160), 0.9, up=False)
    sp.caption(d, "村居即事", "〔宋〕翁卷", ["绿遍山原白满川，", "子规声里雨如烟。", "乡村四月闲人少，", "才了蚕桑又插田。"],
               note="村居 · 四月", ink=(44, 52, 40), sub=(80, 90, 68), rule=(134, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson057.png"))


def scene58():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 208, 188)), (0.45, (198, 198, 176)), (0.7, (156, 160, 134)), (1.0, (88, 94, 76))])
    ground(d, 1160, (128, 138, 100), (104, 114, 82), seed=581)
    # 苍苔：地上绿斑
    moss(d, 120, 1200, 1150, 1700, n=44, seed=582)
    # 无车马：空径
    d.polygon([(0, 1660), (1328, 1560), (1328, 1700), (0, 1780)], fill=(170, 160, 130, 255))
    for i in range(5):
        d.line([(0, 1580 + i * 26), (1328, 1500 + i * 26)], fill=(152, 142, 114, 255), width=4)
    # 榴树
    d.line([(760, 1700), (780, 1020)], fill=(78, 62, 46, 255), width=18)
    for ex, ey, r in [(620, 900, 120), (900, 880, 130), (760, 800, 110), (1000, 980, 100)]:
        d.line([(776, 1060), (ex, ey)], fill=(78, 62, 46, 255), width=8)
        blossom(d, ex, ey, r, 30, [(196, 74, 70), (214, 100, 92), (230, 132, 118)], 583 + ex % 5)
        # 子初成：小果
        random.seed(584 + ex)
        for k in range(4):
            x = ex + random.randint(-70, 70); y = ey + random.randint(20, 70)
            d.ellipse([x - 13, y - 14, x + 13, y + 14], fill=(176, 122, 74, 255))
            d.ellipse([x - 4, y - 6, x + 4, y - 1], fill=(204, 158, 104, 190))
    # 落绛英
    random.seed(586)
    for i in range(40):
        x = random.randint(300, 1100); y = random.randint(1200, 1660)
        d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(198, 82, 78, 235))
    sp.caption(d, "题榴花", "〔唐〕韩愈", ["五月榴花照眼明，", "枝间时见子初成。", "可怜此地无车马，", "颠倒苍苔落绛英。"],
               note="榴花 · 苍苔", ink=(48, 44, 36), sub=(86, 80, 64), rule=(146, 124, 82))
    return sp.save(img, os.path.join(OUT, "lesson058.png"))


def scene59():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 206, 160)), (0.36, (238, 190, 140)), (0.62, (206, 148, 112)), (1.0, (84, 72, 66))])
    sp.glow(d, 980, 840, 130, layers=8, a0=5, a_step=2, grow=36, color=(255, 186, 110))
    sp.moon(d, 980, 840, 74, halo=7, warm=(252, 214, 152))
    # 山衔落日
    d.polygon([(0, 1180), (360, 940), (760, 900), (1120, 960), (1328, 1060), (1328, 1780), (0, 1780)], fill=(98, 116, 94, 255))
    d.polygon([(0, 1260), (420, 1060), (900, 1020), (1250, 1100), (1328, 1160), (1328, 1780), (0, 1780)], fill=(112, 132, 100, 255))
    # 池塘草满水满
    d.ellipse([180, 1300, 1160, 1660], fill=(132, 148, 112, 255))
    d.ellipse([206, 1316, 1136, 1644], fill=(150, 160, 122, 255))
    sp.grass(d, 220, 1120, 1420, slope=-0.005, col=(104, 132, 76, 230))
    sp.grass(d, 220, 1120, 1620, slope=0.005, col=(96, 124, 70, 230))
    # 牧童横牛背
    cow(d, 700, 1460, 1.25)
    figure(d, 690, 1310, 240, cloth=(146, 110, 90), child=True)
    d.line([(700, 1210), (820, 1120)], fill=(150, 130, 96, 255), width=6)
    d.ellipse([812, 1104, 840, 1132], fill=(196, 168, 118, 255))
    sp.caption(d, "村晚", "〔宋〕雷震", ["草满池塘水满陂，", "山衔落日浸寒漪。", "牧童归去横牛背，", "短笛无腔信口吹。"],
               note="村晚 · 横牛", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson059.png"))


def scene60():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (212, 222, 208)), (0.42, (200, 212, 192)), (0.66, (160, 176, 148)), (1.0, (88, 104, 80))])
    # 两山排闼：左右如山门
    d.polygon([(0, 1780), (0, 620), (300, 760), (420, 1180), (300, 1780)], fill=(96, 120, 90, 255))
    d.polygon([(1328, 1780), (1328, 580), (1010, 740), (900, 1180), (1010, 1780)], fill=(96, 120, 90, 255))
    d.polygon([(0, 1780), (0, 760), (250, 900), (330, 1240), (240, 1780)], fill=(110, 134, 98, 255))
    d.polygon([(1328, 1780), (1328, 720), (1080, 880), (1000, 1240), (1090, 1780)], fill=(110, 134, 98, 255))
    # 一水护田
    d.polygon([(300, 1400), (1000, 1360), (1060, 1500), (260, 1540)], fill=(104, 124, 118, 255))
    d.polygon([(300, 1560), (1010, 1520), (1050, 1620), (270, 1660)], fill=(96, 116, 112, 255))
    d.polygon([(330, 1430), (560, 1420), (560, 1640), (300, 1640)], fill=(150, 158, 116, 255))
    for i in range(5):
        d.line([(350, 1470 + i * 34), (540, 1460 + i * 34)], fill=(126, 146, 96, 255), width=6)
    # 茅檐
    d.rectangle([520, 1080, 880, 1360], fill=(180, 158, 122, 255))
    d.polygon([(490, 1090), (910, 1090), (860, 1000), (540, 1000)], fill=(146, 124, 94, 255))
    for i in range(14):
        d.line([(500 + i * 30, 1004), (520 + i * 30, 1088)], fill=(160, 140, 106, 255), width=3)
    d.rectangle([600, 1180, 700, 1360], fill=(120, 98, 74, 255))
    # 花木成畦
    for i in range(4):
        y = 1420 + i * 60
        d.rectangle([540, y, 900, y + 10], fill=(122, 140, 94, 255))
        for k in range(6):
            x = 560 + k * 56
            d.ellipse([x - 12, y - 26, x + 12, y + 4], fill=(196, 128, 132, 255) if i % 2 else (150, 170, 100, 255))
    sp.caption(d, "书湖阴先生壁", "〔宋〕王安石", ["茅檐长扫净无苔，", "花木成畦手自栽。", "一水护田将绿绕，", "两山排闼送青来。"],
               note="湖阴 · 送青", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson060.png"))


def scene61():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 214, 178)), (0.4, (236, 198, 158)), (0.66, (200, 152, 122)), (1.0, (92, 74, 66))])
    sp.glow(d, 1080, 840, 120, layers=7, a0=5, a_step=2, grow=32, color=(255, 190, 120))
    sp.moon(d, 1080, 840, 58, halo=6, warm=(250, 208, 150))
    sp.ridges(d, 1040, [(1000, (168, 138, 118), 24)])
    ground(d, 1180, (128, 116, 88), (104, 94, 72), seed=611)
    # 秦淮水
    d.polygon([(0, 1330), (1328, 1330), (1328, 1780), (0, 1780)], fill=(120, 138, 134, 255))
    for ry in (1400, 1470, 1540, 1620, 1700):
        d.line([(36, ry), (1290, ry - 8)], fill=(148, 164, 158, 255), width=4)
    # 朱雀桥：石拱桥横跨水上
    for ax in (330, 880):
        d.chord([ax, 1322, ax + 260, 1470], 160, 20, fill=(156, 146, 122, 255))
        d.chord([ax + 28, 1328, ax + 232, 1462], 160, 20, fill=(74, 92, 92, 255))
    d.rectangle([0, 1288, 1328, 1336], fill=(176, 166, 142, 255))
    d.rectangle([0, 1282, 1328, 1294], fill=(150, 140, 116, 255))
    for x in range(24, 1330, 72):
        d.rectangle([x, 1250, x + 10, 1290], fill=(146, 136, 112, 255))
    d.line([(0, 1248), (1328, 1248)], fill=(152, 142, 118, 255), width=8)
    # 桥边野草花：桥头草地
    random.seed(612)
    for i in range(26):
        x = random.randint(150, 1180); y = random.randint(1232, 1300)
        d.ellipse([x - 8, y - 6, x + 8, y + 6], fill=random.choice([(198, 168, 96), (206, 148, 168), (222, 214, 178)]))
    # 乌衣巷：老墙与巷口
    d.rectangle([40, 800, 320, 1250], fill=(140, 126, 104, 255))
    d.rectangle([40, 782, 330, 806], fill=(92, 80, 62, 255))
    d.rectangle([40, 1010, 560, 1250], fill=(128, 114, 94, 255))
    d.rectangle([40, 992, 570, 1016], fill=(88, 76, 60, 255))
    # 寻常百姓家：小屋顶
    d.rectangle([780, 1060, 1160, 1250], fill=(168, 152, 124, 255))
    d.polygon([(740, 1068), (1200, 1068), (1140, 970), (800, 970)], fill=(120, 102, 82, 255))
    d.rectangle([910, 1120, 990, 1250], fill=(94, 78, 60, 255))
    # 旧时王谢堂前燕，飞入寻常百姓家
    for x, y, sc2 in [(600, 1010, 0.9), (700, 940, 0.8), (830, 1060, 0.75), (920, 1130, 0.7)]:
        swallow(d, x, y, sc2, col=(70, 62, 58))
    sp.caption(d, "乌衣巷", "〔唐〕刘禹锡", ["朱雀桥边野草花，", "乌衣巷口夕阳斜。", "旧时王谢堂前燕，", "飞入寻常百姓家。"],
               note="乌衣巷 · 燕", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson061.png"))


def scene62():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 208, 206)), (0.4, (200, 212, 202)), (0.68, (176, 190, 162)), (1.0, (98, 110, 84))])
    # 远关：阳关之外
    d.polygon([(1100, 1180), (1328, 1080), (1328, 1180)], fill=(146, 138, 112, 255))
    ground(d, 1180, (132, 148, 100), (108, 124, 84), seed=621)
    d.rectangle([1060, 1120, 1200, 1180], fill=(150, 138, 112, 255))
    d.rectangle([1080, 1100, 1180, 1120], fill=(132, 120, 96, 255))
    # 客舍
    d.rectangle([420, 900, 860, 1260], fill=(180, 164, 132, 255))
    d.polygon([(380, 910), (900, 910), (840, 810), (440, 810)], fill=(126, 108, 84, 255))
    d.rectangle([560, 1060, 690, 1260], fill=(108, 90, 68, 255))
    # 朝雨：细雨斜线
    random.seed(622)
    for i in range(120):
        x = random.randint(-60, 1328); y = random.randint(120, 900); L = random.randint(30, 64)
        d.line([(x, y), (x - 14, y + L)], fill=(214, 222, 216, 52), width=3)
    # 柳色新
    d.line([(260, 1660), (280, 1080)], fill=(80, 66, 50, 255), width=14)
    for ex, ey in [(180, 1000), (380, 990)]:
        d.line([(278, 1120), (ex, ey)], fill=(80, 66, 50, 255), width=7)
    willow(d, 280, 1180, 1.0, 623, col=(172, 190, 110))
    # 客舍对饮
    d.rectangle([420, 1420, 720, 1450], fill=(126, 96, 68, 255))
    d.rectangle([440, 1450, 470, 1660], fill=(112, 86, 62, 255))
    d.rectangle([670, 1450, 700, 1660], fill=(112, 86, 62, 255))
    figure(d, 420, 1430, 300, cloth=(88, 90, 100))
    figure(d, 700, 1430, 300, cloth=(120, 100, 78))
    for cx in (540, 610):
        d.ellipse([cx - 30, 1380, cx + 30, 1412], fill=(214, 208, 186, 255))
    sp.caption(d, "送元二使安西", "〔唐〕王维", ["渭城朝雨浥轻尘，", "客舍青青柳色新。", "劝君更尽一杯酒，", "西出阳关无故人。"],
               note="渭城 · 劝酒", ink=(46, 54, 44), sub=(82, 90, 66), rule=(136, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson062.png"))


def scene63():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 216, 180)), (0.36, (238, 196, 156)), (0.62, (208, 156, 128)), (1.0, (86, 72, 66))])
    sp.glow(d, 300, 780, 110, layers=7, a0=5, a_step=2, grow=30, color=(255, 196, 130))
    sp.water(d, 1100, deep=(126, 126, 112), band=(196, 174, 146, 10), ripple=(214, 194, 160, 22))
    sp.ridges(d, 1040, [(1000, (172, 140, 122), 26)])
    ground(d, 1400, (128, 118, 92), (104, 96, 76), seed=631)
    # 黄鹤楼
    d.rectangle([700, 860, 1040, 1400], fill=(152, 128, 104, 255))
    for i, y in enumerate((860, 1000, 1140)):
        d.polygon([(660 + i * 10, y), (1080 - i * 10, y), (1030 - i * 4, y - 70), (710 + i * 4, y - 70)], fill=(94, 70, 56, 255))
        d.rectangle([660 + i * 10, y - 12, 1080 - i * 10, y + 6], fill=(120, 92, 70, 255))
    for x in (760, 880, 990):
        d.rectangle([x, 1160, x + 22, 1400], fill=(132, 108, 86, 255))
    # 楼中人吹笛
    figure(d, 860, 1160, 220, cloth=(84, 80, 78))
    d.line([(900, 1030), (980, 990)], fill=(196, 176, 132, 255), width=6)
    # 江城五月落梅花：笛声化作落梅
    random.seed(632)
    for i in range(70):
        x = random.randint(560, 1320); y = random.randint(620, 1180)
        s = random.randint(6, 11)
        for k in range(5):
            a = k * 72
            d.ellipse([x + int(s * math.cos(math.radians(a))) - 6,
                       y + int(s * math.sin(math.radians(a))) - 6,
                       x + int(s * math.cos(math.radians(a))) + 6,
                       y + int(s * math.sin(math.radians(a))) + 6], fill=(236, 226, 214, 210))
    sp.caption(d, "题北榭碑", "〔唐〕李白", ["一为迁客去长沙，", "西望长安不见家。", "黄鹤楼中吹玉笛，", "江城五月落梅花。"],
               note="北榭 · 落梅", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson063.png"))


def scene64():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (208, 214, 208)), (0.4, (200, 208, 202)), (0.68, (166, 180, 168)), (1.0, (92, 104, 94))])
    # 楚江秋：水
    sp.water(d, 900, deep=(112, 130, 128), band=(184, 196, 186, 10), ripple=(206, 216, 202, 20))
    # 白苹：水边浮草
    random.seed(641)
    for i in range(60):
        x = random.randint(60, 1300); y = random.randint(880, 1080)
        d.ellipse([x - 22, y - 7, x + 22, y + 7], fill=(210, 216, 202, 210))
    ground(d, 1240, (122, 138, 104), (98, 114, 86), seed=642)
    # 晚山相对
    d.polygon([(0, 1500), (120, 1040), (420, 980), (560, 1180), (520, 1500), (0, 1500)], fill=(96, 116, 96, 255))
    d.polygon([(1328, 1500), (1220, 1020), (940, 960), (800, 1180), (840, 1500), (1328, 1500)], fill=(96, 116, 96, 255))
    d.polygon([(0, 1560), (160, 1160), (420, 1100), (540, 1280), (500, 1600), (0, 1600)], fill=(110, 132, 104, 255))
    d.polygon([(1328, 1560), (1180, 1120), (940, 1080), (830, 1280), (860, 1620), (1328, 1620)], fill=(110, 132, 104, 255))
    # 道人
    figure(d, 660, 1480, 320, cloth=(140, 132, 112))
    sp.caption(d, "题淮南寺", "〔宋〕程颢", ["南去北来休便休，", "白苹吹尽楚江秋。", "道人不是悲秋客，", "一任晚山相对愁。"],
               note="淮南 · 晚山", ink=(46, 54, 46), sub=(82, 92, 70), rule=(136, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson064.png"))


def scene65():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 224, 222)), (0.4, (206, 216, 210)), (0.66, (176, 190, 174)), (1.0, (96, 112, 92))])
    # 碧山头
    d.polygon([(0, 1160), (300, 860), (700, 800), (1000, 880), (1328, 1020), (1328, 1780), (0, 1780)], fill=(96, 124, 96, 255))
    d.polygon([(0, 1240), (340, 1000), (760, 960), (1100, 1040), (1328, 1120), (1328, 1780), (0, 1780)], fill=(114, 142, 106, 255))
    # 清溪流过
    pts = [(560 + int(46 * math.sin(t / 9.0)), 940 + i * 26) for i, t in enumerate(range(0, 34))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(152, 176, 178, 255), width=44)
        d.line([pts[i], pts[i + 1]], fill=(190, 208, 202, 255), width=20)
    d.ellipse([pts[0][0] - 60, 910, pts[0][0] + 60, 976], fill=(176, 198, 194, 255))
    ground(d, 1380, (130, 148, 108), (106, 124, 90), seed=651)
    # 白云
    random.seed(652)
    for i in range(3):
        cx = random.randint(700, 1100); cy = random.randint(680, 820)
        for k in range(7):
            x = cx + k * 58 - 180; y = cy + random.randint(-18, 18)
            d.ellipse([x, y, x + 150, y + 60], fill=(240, 242, 236, 120))
    # 红叶
    d.line([(980, 1600), (1000, 1160)], fill=(78, 62, 46, 255), width=14)
    for ex, ey in [(900, 1100), (1100, 1080), (1000, 1000)]:
        d.line([(996, 1180), (ex, ey)], fill=(78, 62, 46, 255), width=6)
        blossom(d, ex, ey, 100, 30, [(196, 100, 72), (216, 130, 92), (230, 160, 120)], 653 + ex % 7)
    sp.caption(d, "秋月", "〔宋〕朱熹", ["清溪流过碧山头，", "空水澄鲜一色秋。", "隔断红尘三十里，", "白云红叶两悠悠。"],
               note="秋月 · 红叶", ink=(46, 56, 46), sub=(82, 94, 70), rule=(136, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson065.png"))


def scene66():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 52)), (0.42, (38, 44, 64)), (0.68, (66, 62, 72)), (1.0, (24, 26, 32))])
    sp.stars(d, ymax=900, n=70, seed=661)
    # 银河
    random.seed(664)
    for i in range(260):
        t = random.uniform(0, 1)
        x = 60 + int(1220 * t)
        y = 300 + int(90 * math.sin(t * 6.0)) + random.randint(-46, 46)
        r = random.randint(2, 5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(228, 232, 242, random.randint(40, 120)))
    # 牵牛织女二星
    for x, y, c in [(380, 300, (238, 232, 214)), (1000, 300, (232, 226, 236))]:
        sp.glow(d, x, y, 40, layers=6, a0=6, a_step=2, grow=16, color=c)
    sp.moon(d, 700, 150, 34, halo=5)
    # 云上与织女弄金梭
    for k in range(9):
        x = 820 + k * 50; y = 660 + (k % 3) * 14
        d.ellipse([x, y, x + 180, y + 64], fill=(150, 158, 176, 46))
    figure(d, 1020, 760, 220, cloth=(206, 190, 210))
    d.line([(1060, 640), (1160, 600)], fill=(214, 186, 104, 255), width=6)
    d.polygon([(1140, 586), (1180, 606), (1150, 626)], fill=(226, 196, 112, 255))
    # 牵牛：牛与篮
    cow(d, 340, 940, 0.75, col=(60, 58, 62), horn=(180, 176, 170))
    d.ellipse([420, 880, 480, 910], fill=(120, 116, 108, 255))
    # 星河下人间灯
    ground(d, 1180, (36, 40, 42), (26, 30, 32), seed=662)
    random.seed(663)
    for i in range(10):
        x = random.randint(80, 1260); y = random.randint(1150, 1500)
        sp.glow(d, x, y, 20, layers=4, a0=4, a_step=2, grow=10, color=(255, 196, 120))
    sp.caption(d, "七夕", "〔宋〕杨朴", ["未会牵牛意若何，", "须邀织女弄金梭。", "年年乞与人间巧，", "不道人间巧已多。"],
               note="七夕 · 乞巧", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson066.png"))


def softglow(d, cx, cy, r, color=(240, 240, 230), alpha=110, n=70, grow=5.0):
    for k in range(n):
        rr = r + k * grow
        a = int(alpha * (1 - k / n) ** 2)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=color + (a,))


def leafshape(d, cx, cy, rx=26, ry=12, ang=0, col=(160, 140, 78), rib=(104, 88, 52)):
    pl = []
    for k in range(28):
        a = 2 * math.pi * k / 28
        x = rx * math.cos(a); y = ry * math.sin(a)
        ca, sa = math.cos(ang), math.sin(ang)
        pl.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    d.polygon(pl, fill=col)
    d.line([(cx - rx * math.cos(ang), cy - rx * math.sin(ang)),
            (cx + rx * math.cos(ang), cy + rx * math.sin(ang))], fill=rib, width=2)


def screen(d, x0, y0, x1, y1, body=(238, 236, 228), frame=(96, 78, 60), paint=None):
    d.rectangle([x0, y0, x1, y1], fill=body)
    d.rectangle([x0, y0, x1, y1], outline=frame, width=8)
    d.rectangle([x0 - 14, y1 - 10, x1 + 14, y1 + 16], fill=frame)
    for lx in (x0 + 12, x1 - 30):
        d.rectangle([lx, y1 + 14, lx + 18, y1 + 74], fill=frame)
        d.rectangle([lx - 26, y1 + 66, lx + 46, y1 + 80], fill=frame)
    if paint:
        for i in range(3):
            d.line([(x0 + 30, y0 + 60 + i * 70), (x1 - 30, y0 + 60 + i * 70)], fill=paint, width=3)


def fan(d, cx, cy, r=44, col=(228, 214, 176), rib=(150, 130, 96), ang=0):
    a0 = ang - 52
    d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a0 + 104, fill=col)
    for k in range(5):
        aa = math.radians(a0 + 20 + k * 16)
        d.line([(cx, cy), (cx + r * math.cos(aa), cy + r * math.sin(aa))], fill=rib, width=3)
    d.line([(cx, cy), (cx, cy + 26)], fill=rib, width=6)


def leaf_wt(d, cx, cy, r=26, ang=0, col=(150, 132, 74)):
    for k in range(5):
        a = ang + k * 72
        dx, dy = int(r * math.cos(math.radians(a))), int(r * math.sin(math.radians(a)))
        d.ellipse([cx + dx - 14, cy + dy - 8, cx + dx + 14, cy + dy + 8], fill=col)


def wutong(d, bx, by, h=520, seed=9, bark=(84, 68, 50), leaf=(148, 132, 76)):
    d.line([(bx, by), (bx, by - h)], fill=bark, width=18)
    random.seed(seed)
    for i in range(4):
        up = by - h + i * 70
        dx = (-1) ** i * random.randint(120, 200)
        d.line([(bx, up), (bx + dx, up - 90)], fill=bark, width=9)
    for i in range(46):
        x = bx + random.randint(-230, 230); y = by - h + random.randint(-30, 190)
        leaf_wt(d, x, y, random.randint(16, 26), random.uniform(0, 1), leaf if i % 3 else (176, 158, 96))


def lotus_bed(d, y0, y1, c_leaf=(74, 126, 82), c_dark=(56, 104, 70), n=60, seed=5, flower=None):
    random.seed(seed)
    for i in range(n):
        cx = random.randint(-20, 1348); cy = y0 + random.randint(0, y1 - y0)
        rw = random.randint(44, 78); rh = random.randint(16, 24)
        d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=c_dark if i % 4 == 0 else c_leaf)
        d.arc([cx - rw, cy - rh, cx + rw, cy + rh], 200, 340, fill=(96, 148, 96))
    if flower:
        random.seed(seed + 1)
        for i in range(flowers_n(seed)):
            cx = random.randint(60, 1270); cy = y0 + random.randint(10, max(20, y1 - y0 - 10))
            for k in range(6):
                a = k * 60
                px, py = cx + int(26 * math.cos(math.radians(a))), cy - 10 + int(20 * math.sin(math.radians(a)))
                d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=flower)
            d.ellipse([cx - 12, cy - 26, cx + 12, cy - 2], fill=(232, 196, 96, 220))


def flowers_n(seed):
    random.seed(seed * 7 + 3)
    return random.randint(9, 14)


def scene67():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 52)), (0.3, (44, 50, 62)), (0.62, (86, 84, 82)), (1.0, (30, 34, 38))])
    sp.stars(d, ymax=760, n=46, seed=671)
    sp.moon(d, 1010, 300, 52, halo=6)
    # 梧树与大叶
    wutong(d, 1120, 1360, 900, 672)
    ground(d, 1200, (74, 78, 70), (58, 62, 58), seed=673)
    # 玉屏风
    screen(d, 250, 560, 700, 1130, body=(226, 226, 218), frame=(70, 64, 54))
    # 一枕新凉
    d.rectangle([770, 1102, 1078, 1194], fill=(190, 174, 148, 255))
    d.rounded_rectangle([800, 1058, 1040, 1160], radius=30, fill=(228, 218, 196, 255))
    d.arc([800, 1040, 1040, 1110], 190, 350, fill=(206, 194, 172, 255))
    # 一扇风：扇在枕边，扇面朝上
    fan(d, 730, 1150, 56, col=(230, 218, 190), ang=-64)
    # 阶与梧叶
    steps(d, 1240, 1420, 4, (86, 88, 80))
    random.seed(674)
    for i in range(26):
        x = random.randint(120, 1260); y = random.randint(1250, 1450)
        leafshape(d, x, y, random.randint(20, 30), random.randint(9, 13),
                  random.uniform(-0.5, 0.5), (176, 154, 86) if i % 2 else (146, 128, 74))
    # 乳鸦散
    for x, y, sc2 in [(184, 640, 0.6), (168, 720, 0.5)]:
        bird(d, x, y, (58, 54, 50), sc2)
    sp.caption(d, "立秋", "〔宋〕刘翰", ["乳鸦啼散玉屏空，", "一枕新凉一扇风。", "睡起秋声无觅处，", "满阶梧叶月明中。"],
               note="立秋 · 梧叶", ink=INK_N, sub=(210, 200, 176), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson067.png"))


def scene68():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (24, 30, 48)), (0.34, (40, 46, 62)), (0.66, (72, 70, 74)), (1.0, (28, 30, 34))])
    sp.stars(d, ymax=820, n=40, seed=681)
    ground(d, 1150, (66, 68, 64), (50, 52, 50), seed=682)
    # 画屏：屏上有小山水画
    screen(d, 700, 520, 1140, 1120, body=(226, 222, 210), frame=(66, 58, 48))
    d.polygon([(740, 900), (860, 730), (980, 900)], fill=(120, 140, 132, 255))
    d.polygon([(940, 920), (1060, 790), (1110, 920)], fill=(98, 122, 116, 255))
    d.line([(750, 950), (1110, 950)], fill=(150, 160, 150, 255), width=4)
    # 银烛
    candle(d, 400, 1000, 120, wax=(212, 210, 200))
    sp.glow(d, 400, 980, 36, layers=5, a0=4, a_step=2, grow=14, color=(255, 214, 150))
    # 轻罗小扇扑流萤
    figure(d, 620, 1090, 300, cloth=(206, 200, 196))
    fan(d, 690, 860, 54, col=(236, 228, 206), ang=-46)
    random.seed(683)
    for i in range(16):
        x = random.randint(420, 1240); y = random.randint(700, 1150)
        sp.glow(d, x, y, 12, layers=4, a0=5, a_step=2, grow=7, color=(212, 226, 130))
    # 天阶
    steps(d, 1170, 1400, 5, (96, 98, 92))
    # 牵牛织女
    for x, y in [(320, 260), (520, 220)]:
        sp.glow(d, x, y, 26, layers=5, a0=5, a_step=2, grow=11, color=(238, 234, 220))
    sp.caption(d, "秋夕", "〔唐〕杜牧", ["银烛秋光冷画屏，", "轻罗小扇扑流萤。", "天阶夜色凉如水，", "卧看牵牛织女星。"],
               note="秋夕 · 流萤", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson068.png"))


def scene69():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (18, 26, 44)), (0.36, (34, 42, 60)), (0.66, (76, 78, 84)), (1.0, (26, 28, 32))])
    sp.stars(d, ymax=700, n=52, seed=691)
    # 银汉无声
    random.seed(692)
    for i in range(150):
        t = random.uniform(0, 1)
        x = 80 + int(1160 * t); y = 380 + int(40 * math.sin(t * 5.0)) + random.randint(-30, 30)
        r = random.randint(2, 4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(226, 230, 240, random.randint(40, 110)))
    # 玉盘：一轮满月
    softglow(d, 760, 470, 150, color=(226, 232, 236), alpha=52, n=46, grow=5.0)
    sp.moon(d, 760, 470, 150, halo=3, warm=(248, 244, 228))
    # 暮云收尽：天边余两三缕
    for k in range(3):
        x = 180 + k * 420; y = 700 + k * 24
        d.ellipse([x, y, x + 300, y + 48], fill=(150, 156, 170, 30))
    ground(d, 1150, (66, 68, 62), (52, 54, 50), seed=693)
    # 庭中一人独看
    figure(d, 560, 1290, 300, cloth=(120, 116, 104))
    sp.caption(d, "中秋月", "〔宋〕苏轼", ["暮云收尽溢清寒，", "银汉无声转玉盘。", "此生此夜不长好，", "明月明年何处看。"],
               note="中秋 · 玉盘", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson069.png"))


def scene70():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 48)), (0.34, (40, 46, 62)), (0.64, (72, 78, 82)), (1.0, (26, 30, 34))])
    sp.moon(d, 980, 320, 62, halo=6)
    # 江：月光如水
    sp.water(d, 1120, deep=(58, 74, 92), band=(150, 170, 188, 12), ripple=(190, 200, 214, 18))
    softglow(d, 980, 320, 62, color=(230, 234, 240), alpha=40, n=26, grow=5.0)
    # 江楼
    d.rectangle([330, 700, 760, 1120], fill=(96, 84, 70, 255))
    for y in (700, 820, 940):
        d.polygon([(300, y), (790, y), (740, y - 84), (350, y - 84)], fill=(58, 50, 44, 255))
        d.rectangle([300, y - 10, 790, y + 6], fill=(74, 62, 52, 255))
    for x in (380, 520, 660):
        d.rectangle([x, 960, x + 20, 1120], fill=(84, 72, 60, 255))
    # 楼影入水（深色镜像，不作浅色台阶）
    for k, ry in enumerate(range(1132, 1280, 16)):
        half = 190 - k * 12
        d.line([(560 - half, ry), (560 + half, ry)], fill=(26, 36, 46, 120 - k * 8), width=9)
    # 独上：楼头人影
    figure(d, 560, 962, 190, cloth=(62, 60, 70))
    sp.caption(d, "江楼有感", "〔唐〕赵嘏", ["独上江楼思悄然，", "月光如水水如天。", "同来玩月人何在，", "风景依稀似去年。"],
               note="江楼 · 玩月", ink=INK_N, sub=(206, 200, 184), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson070.png"))


def scene71():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 34, 52)), (0.32, (58, 54, 70)), (0.6, (120, 96, 92)), (1.0, (28, 30, 36))])
    # 山外青山
    d.polygon([(0, 900), (300, 700), (640, 660), (1000, 730), (1328, 880), (1328, 1150), (0, 1150)], fill=(44, 56, 60, 255))
    d.polygon([(0, 1010), (360, 840), (760, 800), (1120, 870), (1328, 990), (1328, 1200), (0, 1200)], fill=(52, 68, 68, 255))
    # 楼外楼：三层楼阁剪影，层层灯火
    for i, (cx, base, wdt, hgt) in enumerate([(280, 1180, 380, 260), (700, 1130, 420, 340), (1100, 1180, 400, 300)]):
        d.rectangle([cx - wdt // 2, base - hgt, cx + wdt // 2, base], fill=(38, 36, 40, 255))
        d.polygon([(cx - wdt // 2 - 30, base - hgt), (cx + wdt // 2 + 30, base - hgt),
                   (cx + wdt // 2 - 20, base - hgt - 78), (cx - wdt // 2 + 20, base - hgt - 78)], fill=(26, 26, 30, 255))
        for x in range(cx - wdt // 2 + 40, cx + wdt // 2 - 60, 86):
            d.rectangle([x, base - hgt + 46, x + 46, base - hgt + 92], fill=(246, 196, 112, 235))
    # 西湖
    sp.water(d, 1180, deep=(40, 56, 66), band=(150, 160, 168, 10), ripple=(190, 190, 196, 14))
    # 画舫与歌舞
    d.polygon([(160, 1300), (620, 1300), (670, 1360), (110, 1360)], fill=(54, 44, 44, 255))
    d.rectangle([230, 1230, 560, 1300], fill=(72, 56, 52, 255))
    for x in (270, 390, 500):
        d.rectangle([x, 1252, x + 34, 1282], fill=(246, 196, 112, 230))
    figure(d, 300, 1232, 108, cloth=(196, 150, 150))
    figure(d, 380, 1232, 108, cloth=(156, 170, 190))
    d.line([(300, 1200), (340, 1180)], fill=(206, 172, 160, 200), width=6)
    # 岸：湖堤
    d.rectangle([0, 1490, 1328, 1780], fill=(34, 36, 40, 255))
    d.rectangle([0, 1484, 1328, 1504], fill=(52, 54, 58, 255))
    for x in range(40, 1328, 120):
        sp.glow(d, x, 1512, 16, layers=4, a0=4, a_step=2, grow=9, color=(240, 190, 120))
    # 暖风游人
    for i, x in enumerate((300, 400, 980, 1080, 1180)):
        figure(d, x, 1500 + (i % 2) * 30, 150, cloth=(88, 84, 92) if i % 2 else (128, 112, 96))
    sp.caption(d, "题临安邸", "〔宋〕林升", ["山外青山楼外楼，", "西湖歌舞几时休。", "暖风熏得游人醉，", "直把杭州作汴州。"],
               note="临安 · 歌舞", ink=INK_N, sub=(212, 200, 180), rule=(210, 168, 96))
    return sp.save(img, os.path.join(OUT, "lesson071.png"))


def scene72():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (246, 232, 200)), (0.3, (244, 224, 190)), (0.55, (216, 214, 186)), (1.0, (150, 172, 150))])
    sp.glow(d, 1120, 560, 150, layers=7, a0=5, a_step=2, grow=34, color=(255, 228, 170))
    sp.moon(d, 1120, 560, 70, halo=6, warm=(252, 238, 200))
    # 净慈寺塔与寺
    pagoda(d, 420, 940, 4, 160, 400, wall_c=(160, 148, 122), roof_c=(78, 68, 56))
    d.rectangle([180, 900, 660, 1180], fill=(178, 164, 138, 255))
    d.polygon([(150, 906), (690, 906), (640, 840), (200, 840)], fill=(86, 74, 60, 255))
    # 六月西湖：莲叶无穷碧、荷花别样红
    sp.water(d, 1000, deep=(96, 138, 120), band=(160, 186, 160, 10), ripple=(190, 208, 180, 16))
    lotus_bed(d, 1010, 1320, c_leaf=(78, 132, 84), c_dark=(60, 110, 74), n=70, seed=721,
              flower=(214, 72, 82))
    lotus_bed(d, 1320, 1780, c_leaf=(66, 118, 76), c_dark=(52, 98, 68), n=60, seed=722,
              flower=(226, 88, 96))
    # 送人：岸上两人
    d.rectangle([60, 1420, 340, 1780], fill=(126, 142, 96, 255))
    figure(d, 170, 1440, 250, cloth=(92, 96, 112))
    figure(d, 280, 1450, 240, cloth=(150, 128, 104))
    sp.caption(d, "晓出净慈寺送林子方", "〔宋〕杨万里", ["毕竟西湖六月中，", "风光不与四时同。", "接天莲叶无穷碧，", "映日荷花别样红。"],
               note="西湖 · 荷", ink=(46, 54, 44), sub=(86, 96, 72), rule=(150, 138, 88))
    return sp.save(img, os.path.join(OUT, "lesson072.png"))


def crescent(d, cx, cy, r=58, col=(246, 240, 216), thick=0.86, tilt=-34):
    pl = []
    for k in range(61):
        a = math.radians(-96 + 192 * k / 60 + tilt)
        pl.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    r2 = r * thick
    cx2 = cx + r * 0.52 * math.cos(math.radians(tilt))
    cy2 = cy + r * 0.52 * math.sin(math.radians(tilt))
    for k in range(61):
        a = math.radians(96 - 192 * k / 60 + tilt)
        pl.append((cx2 + r2 * math.cos(a), cy2 + r2 * math.sin(a)))
    d.polygon(pl, fill=col + (238,))


def crape(d, x, y, r=90, n=26, seed=3, col=((198, 120, 168), (218, 150, 190), (232, 184, 214))):
    random.seed(seed)
    for i in range(n):
        ax = x + random.randint(-r, r); ay = y + random.randint(-r // 2, r // 2)
        rr = random.randint(10, 20)
        d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], fill=random.choice(col))


def bamboo_hut(d, cx, base, w=380, h=300, col=(150, 140, 96), roof=(96, 108, 74)):
    d.rectangle([cx - w // 2, base - h, cx + w // 2, base], fill=col)
    for x in range(cx - w // 2 + 18, cx + w // 2, 34):
        d.line([(x, base - h + 6), (x, base - 4)], fill=(126, 118, 80, 210), width=6)
    d.polygon([(cx - w // 2 - 40, base - h), (cx + w // 2 + 40, base - h),
               (cx + w // 2 - 20, base - h - 96), (cx - w // 2 + 20, base - h - 96)], fill=roof)
    d.rectangle([cx - w // 2 - 14, base - 34, cx + w // 2 + 14, base - 6], fill=(120, 112, 78, 255))


def clepsydra(d, cx, cy, s=1.0, col=(120, 116, 104)):
    d.ellipse([cx - 46 * s, cy - 30 * s, cx + 46 * s, cy + 30 * s], fill=col)
    d.rectangle([cx - 44 * s, cy - 70 * s, cx + 44 * s, cy - 18 * s], fill=col)
    d.ellipse([cx - 44 * s, cy - 78 * s, cx + 44 * s, cy - 58 * s], fill=(146, 142, 128))
    d.rectangle([cx - 6 * s, cy - 8 * s, cx + 6 * s, cy + 40 * s], fill=(104, 100, 90))
    d.ellipse([cx - 30 * s, cy + 36 * s, cx + 30 * s, cy + 62 * s], fill=(110, 106, 96))


def scene73():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 32, 50)), (0.34, (44, 52, 68)), (0.66, (86, 90, 88)), (1.0, (30, 34, 36))])
    sp.stars(d, ymax=700, n=34, seed=731)
    crescent(d, 1100, 300, 70)
    sp.stars(d, ymax=340, n=8, seed=732)
    ground(d, 1180, (78, 88, 74), (62, 70, 60), seed=733)
    # 宫墙
    d.rectangle([0, 760, 1328, 880], fill=(96, 84, 76, 255))
    d.rectangle([0, 740, 1328, 766], fill=(62, 54, 48, 255))
    # 绿槐夹道：两列树
    for x in (140, 340, 540, 760, 980, 1180):
        d.line([(x, 1240), (x, 900)], fill=(78, 66, 50, 255), width=16)
        for i in range(3):
            cx = x + (-1) ** i * 60; cy = 880 - i * 40
            blossom(d, cx, cy, 96, 26, [(78, 108, 66), (96, 126, 76), (116, 142, 82)], 734 + x % 9)
    # 集昏鸦
    random.seed(735)
    for i in range(12):
        bird(d, random.randint(120, 1220), random.randint(840, 940), (38, 36, 34), 0.55)
    # 玉堂与紫薇
    d.rectangle([860, 940, 1220, 1240], fill=(120, 104, 86, 255))
    d.polygon([(830, 946), (1250, 946), (1190, 866), (890, 866)], fill=(70, 58, 48, 255))
    d.rectangle([1000, 1050, 1090, 1240], fill=(196, 176, 130, 235))
    crape(d, 700, 1120, 110, 30, 736)
    d.line([(700, 1240), (700, 1100)], fill=(76, 64, 48, 255), width=10)
    # 赐坐赐茶：案与盏
    d.rectangle([200, 1330, 460, 1362], fill=(96, 70, 50, 255))
    d.ellipse([290, 1300, 350, 1334], fill=(214, 206, 184, 255))
    figure(d, 200, 1360, 240, cloth=(88, 92, 108))
    sp.caption(d, "入直", "〔宋〕周必大", ["绿槐夹道集昏鸦，", "敕使传宣坐赐茶。", "归到玉堂清不寐，", "月钩初上紫薇花。"],
               note="入直 · 紫薇", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson073.png"))


def scene74():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (228, 228, 216)), (0.34, (226, 220, 198)), (0.64, (198, 200, 176)), (1.0, (120, 138, 112))])
    sp.ridges(d, 1020, [(980, (150, 160, 142), 30)])
    sp.water(d, 1120, deep=(120, 146, 132), band=(186, 202, 186, 12), ripple=(206, 216, 200, 20))
    ground(d, 1240, (140, 156, 108), (116, 132, 92), seed=741)
    # 亭
    d.rectangle([420, 860, 1000, 1120], fill=(176, 164, 132, 255))
    d.polygon([(380, 866), (1040, 866), (960, 760), (460, 760)], fill=(104, 90, 70, 255))
    for x in (470, 950):
        d.rectangle([x, 990, x + 26, 1240], fill=(120, 104, 82, 255))
    # 纸屏石枕竹方床
    d.rectangle([540, 1030, 800, 1046], fill=(150, 134, 106, 255))
    screen(d, 580, 900, 780, 1030, body=(236, 232, 218), frame=(128, 112, 86))
    d.rectangle([560, 1060, 830, 1120], fill=(214, 200, 172, 255))
    d.ellipse([600, 1024, 700, 1072], fill=(198, 192, 178, 255))
    # 卧者：头在石枕，身横在竹床
    d.ellipse([626, 1030, 706, 1102], fill=(206, 176, 146, 255))
    d.rounded_rectangle([676, 1056, 886, 1120], radius=26, fill=(198, 188, 170, 255))
    d.line([(878, 1106), (936, 1124)], fill=(176, 166, 148, 255), width=10)
    # 抛书：书在床沿地上
    d.rectangle([300, 1272, 400, 1310], fill=(236, 230, 214, 255))
    d.line([(374, 1278), (396, 1304)], fill=(198, 190, 172, 255), width=5)
    # 渔舟吹笛
    sp.boat(d, 1120, 1300, hull=(96, 74, 52), canopy=(70, 66, 54), shadow=True)
    figure(d, 1120, 1290, 120, cloth=(88, 84, 76))
    d.line([(1128, 1200), (1170, 1178)], fill=(210, 196, 160, 255), width=5)
    for i in range(3):
        d.arc([1150 + i * 30, 1160 - i * 16, 1230 + i * 30, 1200 - i * 16], 200, 340, fill=(210, 210, 190, 120))
    sp.caption(d, "夏日登车盖亭", "〔宋〕蔡确", ["纸屏石枕竹方床，", "手倦抛书午梦长。", "睡起莞然成独笑，", "数声渔笛在沧浪。"],
               note="车盖亭 · 午梦", ink=(48, 52, 44), sub=(84, 90, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson074.png"))


def scene75():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 28, 46)), (0.32, (38, 44, 62)), (0.62, (70, 74, 80)), (1.0, (26, 30, 34))])
    sp.stars(d, ymax=760, n=40, seed=751)
    ground(d, 1160, (68, 72, 66), (52, 56, 52), seed=752)
    # 禁门深锁
    d.rectangle([60, 700, 520, 1160], fill=(74, 62, 56, 255))
    d.rectangle([60, 680, 530, 706], fill=(50, 42, 38, 255))
    d.rectangle([150, 860, 300, 1160], fill=(46, 40, 38, 255))
    d.rectangle([320, 900, 440, 1160], fill=(46, 40, 38, 255))
    for x in (170, 250, 350, 410):
        d.ellipse([x, 1000, x + 16, 1046], fill=(198, 172, 96, 235))
    # 案上浓墨与麻纸
    d.rectangle([620, 1080, 1000, 1112], fill=(88, 66, 50, 255))
    d.rectangle([650, 1030, 780, 1080], fill=(230, 224, 206, 255))
    d.rectangle([800, 1036, 900, 1080], fill=(232, 226, 208, 255))
    d.ellipse([820, 1016, 870, 1040], fill=(30, 30, 32, 255))
    d.rectangle([930, 1000, 946, 1060], fill=(120, 104, 80, 255))  # 笔
    figure(d, 700, 1110, 210, cloth=(86, 88, 100))
    # 一墀月浸紫薇花：殿前台阶承月
    for i in range(4):
        d.rectangle([560, 1226 + i * 26, 1310, 1250 + i * 26], fill=(120 - i * 6, 118 - i * 6, 104 - i * 6, 255))
        d.line([(560, 1226 + i * 26), (1310, 1226 + i * 26)], fill=(158, 156, 138, 255), width=3)
    softglow(d, 930, 1250, 30, color=(226, 232, 226), alpha=48, n=24, grow=4.0)
    crape(d, 1180, 1200, 100, 26, 753, col=((186, 118, 166), (206, 144, 184), (224, 178, 208)))
    d.line([(1180, 1330), (1180, 1200)], fill=(70, 60, 46, 255), width=9)
    sp.caption(d, "直玉堂作", "〔宋〕洪咨夔", ["禁门深锁寂无哗，", "浓墨淋漓两相麻。", "唱彻五更天未晓，", "一池月浸紫薇花。"],
               note="玉堂 · 夜值", ink=INK_N, sub=(206, 198, 180), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson075.png"))


def scene76():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 226, 220)), (0.36, (212, 222, 212)), (0.66, (176, 192, 170)), (1.0, (108, 128, 106))])
    sp.water(d, 1080, deep=(112, 138, 128), band=(180, 196, 178, 12), ripple=(200, 210, 194, 20))
    ground(d, 1240, (128, 148, 104), (106, 124, 88), seed=761)
    # 西江取竹起高楼
    bamboo_hut(d, 420, 1240, 460, 420)
    for i in range(4):
        d.rectangle([420 - 230 + i * 8, 1100 + i * 30, 420 - 210 + i * 8, 1240], fill=(140, 150, 96, 255))
    # 纱帽闲眠
    d.ellipse([560, 1010, 700, 1060], fill=(58, 58, 60, 255))
    d.rectangle([600, 1060, 660, 1100], fill=(70, 70, 72, 255))
    figure(d, 700, 1120, 240, cloth=(190, 184, 168))  # 闲眠者伏案
    # 水鸥
    for x, y, sc2 in [(1000, 1000, 1.0), (1120, 960, 0.85)]:
        egret(d, x, y, sc2)
    # 蒲葵扇搁着
    d.ellipse([520, 1160, 640, 1206], fill=(206, 186, 128, 255))
    for k in range(4):
        d.line([(520 + k * 30, 1204), (560 + k * 30, 1164)], fill=(170, 150, 100, 255), width=4)
    sp.caption(d, "竹楼", "〔唐〕李嘉祐", ["傲吏身闲笑五侯，", "西江取竹起高楼。", "南风不用蒲葵扇，", "纱帽闲眠对水鸥。"],
               note="竹楼 · 水鸥", ink=(46, 54, 44), sub=(84, 94, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson076.png"))


def scene77():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 206, 172)), (0.32, (226, 184, 148)), (0.6, (176, 144, 118)), (1.0, (74, 68, 62))])
    ground(d, 1180, (120, 110, 88), (100, 90, 72), seed=771)
    # 丝纶阁（中书省）
    d.rectangle([200, 820, 900, 1180], fill=(146, 128, 104, 255))
    d.polygon([(160, 826), (940, 826), (880, 740), (220, 740)], fill=(86, 72, 58, 255))
    d.rectangle([300, 940, 470, 1180], fill=(196, 176, 132, 235))
    d.rectangle([620, 940, 790, 1180], fill=(196, 176, 132, 235))
    # 钟鼓楼
    tower(d, 1080, 1180, 190, 300, wall=(130, 112, 92), roof=(70, 58, 50))
    # 刻漏
    clepsydra(d, 520, 1080, 1.1)
    # 独坐之人
    figure(d, 700, 1120, 260, cloth=(92, 88, 82))
    # 紫薇花对紫微郎
    crape(d, 950, 1080, 120, 30, 772)
    d.line([(950, 1180), (950, 1060)], fill=(74, 62, 46, 255), width=10)
    sp.caption(d, "直中书省", "〔唐〕白居易", ["丝纶阁下文章静，", "钟鼓楼中刻漏长。", "独坐黄昏谁是伴，", "紫薇花对紫微郎。"],
               note="中书省 · 紫薇", ink=(52, 42, 34), sub=(92, 78, 62), rule=(150, 124, 84))
    return sp.save(img, os.path.join(OUT, "lesson077.png"))


def scene78():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 232, 228)), (0.34, (214, 226, 220)), (0.6, (186, 204, 190)), (1.0, (110, 128, 106))])
    ground(d, 1000, (150, 162, 118), (128, 142, 100), seed=781)
    # 半亩方塘
    d.ellipse([180, 1120, 1180, 1640], fill=(126, 146, 138, 255))
    d.ellipse([210, 1136, 1150, 1618], fill=(150, 172, 162, 255))
    # 天光云影共徘徊
    random.seed(782)
    for i in range(4):
        cx = random.randint(340, 980); cy = random.randint(1220, 1500)
        for k in range(5):
            d.ellipse([cx + k * 44 - 110, cy, cx + k * 44 + 30, cy + 44], fill=(238, 240, 232, 110))
    softglow(d, 760, 1260, 40, color=(255, 252, 224), alpha=70, n=26, grow=3.0)
    # 源头活水
    d.polygon([(1180, 1300), (1328, 1250), (1328, 1330), (1180, 1370)], fill=(158, 184, 172, 255))
    d.arc([1080, 1280, 1240, 1400], 200, 340, fill=(200, 214, 200, 200))
    for i in range(3):
        d.arc([1140 + i * 26, 1264 + i * 20, 1220 + i * 26, 1300 + i * 20], 210, 330, fill=(206, 218, 204, 150))
    # 塘沿石
    for x in range(220, 1160, 84):
        d.ellipse([x, 1600, x + 92, 1640], fill=(168, 172, 148, 210))
    sp.caption(d, "观书有感", "〔宋〕朱熹", ["半亩方塘一鉴开，", "天光云影共徘徊。", "问渠那得清如许，", "为有源头活水来。"],
               note="方塘 · 源头", ink=(46, 54, 44), sub=(84, 94, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson078.png"))


def scene79():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 226, 224)), (0.34, (206, 220, 216)), (0.6, (176, 196, 184)), (1.0, (96, 118, 108))])
    sp.ridges(d, 940, [(900, (150, 170, 160), 26)])
    sp.water(d, 1000, deep=(110, 140, 146), band=(184, 202, 200, 12), ripple=(206, 218, 210, 18))
    d.polygon([(0, 1160), (250, 1130), (330, 1240), (300, 1780), (0, 1780)], fill=(128, 144, 108, 255))
    d.polygon([(1328, 1160), (1120, 1140), (1080, 1780), (1328, 1780)], fill=(120, 136, 102, 255))
    # 昨夜春水生：岸边水痕
    d.line([(0, 1030), (1328, 1016)], fill=(178, 194, 178, 120), width=3)
    # 蒙冲巨舰：大船在中流
    d.polygon([(440, 1220), (960, 1220), (1020, 1300), (380, 1300)], fill=(96, 78, 58, 255))
    d.polygon([(440, 1220), (960, 1220), (970, 1240), (430, 1240)], fill=(140, 112, 80, 255))
    for x in (560, 700, 840):
        d.line([(x, 1220), (x, 940)], fill=(88, 70, 52, 255), width=10)
    d.polygon([(556, 880), (706, 880), (690, 960), (570, 960)], fill=(224, 214, 190, 140))
    d.line([(1000, 1010), (1000, 1220)], fill=(88, 70, 52, 255), width=8)
    d.polygon([(1000, 1050), (1090, 1120), (1000, 1190)], fill=(214, 202, 178, 150))
    # 一毛轻：水线贴着船腹
    d.line([(380, 1300), (1020, 1300)], fill=(206, 216, 206, 150), width=4)
    # 岸边人（向来枉费推移力的地方）
    figure(d, 180, 1180, 250, cloth=(96, 100, 112))
    sp.caption(d, "泛舟", "〔宋〕朱熹", ["昨夜江边春水生，", "蒙冲巨舰一毛轻。", "向来枉费推移力，", "此日中流自在行。"],
               note="江上 · 中流", ink=(46, 54, 46), sub=(84, 94, 72), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson079.png"))


def scene80():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 218, 216)), (0.34, (198, 212, 204)), (0.62, (168, 186, 168)), (1.0, (96, 112, 96))])
    # 山
    d.polygon([(0, 1080), (300, 760), (720, 700), (1080, 800), (1328, 980), (1328, 1180), (0, 1180)], fill=(110, 134, 102, 255))
    d.polygon([(0, 1160), (360, 900), (800, 860), (1150, 980), (1328, 1100), (1328, 1300), (0, 1300)], fill=(128, 150, 112, 255))
    # 冷泉：山间泉眼与溪流
    for k in range(7):
        d.ellipse([430 + k * 26, 1006 + (k % 3) * 12, 470 + k * 26, 1036 + (k % 3) * 12], fill=(126, 124, 108, 235))
    d.ellipse([470, 1016, 620, 1064], fill=(150, 176, 172, 255))
    d.ellipse([488, 1024, 602, 1054], fill=(192, 210, 202, 255))
    pts = [(548 + int(34 * math.sin(t / 6.0)), 1050 + i * 24) for i, t in enumerate(range(0, 27))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(160, 184, 180, 255), width=34)
        d.line([pts[i], pts[i + 1]], fill=(196, 212, 204, 255), width=16)
    ground(d, 1260, (122, 138, 100), (100, 114, 84), seed=801)
    # 冷泉亭
    d.rectangle([640, 940, 940, 1240], fill=(178, 166, 138, 255))
    d.polygon([(610, 946), (970, 946), (900, 860), (680, 860)], fill=(96, 82, 64, 255))
    for x in (660, 900):
        d.rectangle([x, 1020, x + 22, 1240], fill=(120, 104, 82, 255))
    d.rectangle([740, 1040, 850, 1240], fill=(92, 78, 60, 255))
    d.rectangle([742, 1042, 848, 1240], outline=(140, 124, 96), width=4)
    # 流出西湖载歌舞：远处城与湖
    d.rectangle([1060, 980, 1300, 1080], fill=(150, 136, 112, 255))
    d.rectangle([1090, 940, 1270, 980], fill=(132, 118, 96, 255))
    d.polygon([(1330, 1120), (1330, 1020), (1180, 1120)], fill=(130, 154, 152, 255))
    sp.caption(d, "冷泉亭", "〔宋〕林稹", ["一泓清可沁诗脾，", "冷暖年来只自知。", "流出西湖载歌舞，", "回头不似在山时。"],
               note="冷泉 · 在山", ink=(46, 54, 46), sub=(84, 94, 72), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson080.png"))


def scene81():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 208, 214)), (0.34, (192, 202, 208)), (0.62, (172, 182, 180)), (1.0, (104, 112, 104))])
    ground(d, 1120, (120, 128, 106), (100, 108, 88), seed=811)
    # 荷尽：残荷塘
    d.ellipse([90, 1260, 700, 1460], fill=(110, 126, 120, 255))
    d.ellipse([120, 1276, 670, 1444], fill=(126, 142, 132, 255))
    random.seed(812)
    for i in range(9):
        x = random.randint(180, 640); y = random.randint(1300, 1410)
        d.line([(x, y), (x + random.randint(-20, 20), y - random.randint(110, 170))], fill=(92, 84, 56, 255), width=6)
        d.line([(x, y - 110), (x + random.randint(30, 60), y - 70)], fill=(92, 84, 56, 255), width=5)
        d.arc([x - 40, y - 150, x + 60, y - 84], 200, 24, fill=(84, 76, 52, 255))
    # 菊残犹有傲霜枝
    d.line([(1010, 1440), (1000, 1180)], fill=(96, 92, 66, 255), width=8)
    for i in range(4):
        d.line([(1004, 1300 + i * 30), (940 - i * 10, 1260 + i * 20)], fill=(96, 92, 66, 255), width=5)
        blossom(d, 934 - i * 10, 1256 + i * 20, 26, 9, [(182, 152, 76), (196, 170, 92), (160, 132, 62)], 813 + i)
    # 橙黄橘绿
    d.line([(860, 1620), (880, 1180)], fill=(86, 70, 50, 255), width=13)
    for ex, ey in [(720, 1140), (1010, 1110)]:
        d.line([(876, 1250), (ex, ey)], fill=(86, 70, 50, 255), width=7)
    for cx, cy in [(700, 1090), (800, 1050), (1030, 1080), (1070, 1140)]:
        blossom(d, cx, cy, 60, 18, [(108, 138, 80), (132, 158, 92), (150, 172, 104)], 814 + cx % 7)
    random.seed(815)
    for i in range(7):
        cx = random.randint(690, 1090); cy = random.randint(1090, 1180)
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(232, 156, 60) if i % 2 else (146, 176, 96))
    sp.caption(d, "冬景", "〔宋〕苏轼", ["荷尽已无擎雨盖，", "菊残犹有傲霜枝。", "一年好景君须记，", "最是橙黄橘绿时。"],
               note="冬景 · 橙橘", ink=(46, 52, 48), sub=(84, 90, 74), rule=(140, 130, 88))
    return sp.save(img, os.path.join(OUT, "lesson081.png"))


def scene82():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 28, 44)), (0.3, (36, 42, 58)), (0.58, (72, 74, 80)), (1.0, (24, 28, 32))])
    # 月落
    softglow(d, 320, 640, 46, color=(236, 232, 214), alpha=70, n=30, grow=4.0)
    d.ellipse([280, 600, 360, 680], fill=(240, 236, 220, 235))
    # 霜满天：疏白点
    random.seed(821)
    for i in range(90):
        x = random.randint(0, 1328); y = random.randint(120, 900); r = random.randint(1, 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(226, 232, 236, random.randint(30, 90)))
    # 乌啼
    for x, y, s2 in [(520, 600, 0.6), (560, 540, 0.5)]:
        bird(d, x, y, (26, 26, 30), s2)
    sp.water(d, 1040, deep=(30, 44, 54), band=(120, 140, 150, 10), ripple=(170, 184, 190, 18))
    ground(d, 1240, (46, 50, 48), (34, 38, 38), seed=822)
    # 江枫
    for x in (180, 340):
        d.line([(x, 1240), (x, 900)], fill=(40, 34, 30, 255), width=12)
        blossom(d, x + 20, 860, 130, 34, [(96, 70, 62), (120, 86, 72), (76, 56, 52)], 823 + x % 7)
    # 渔火与客船
    sp.boat(d, 900, 1160, hull=(52, 40, 34), canopy=(34, 36, 38), shadow=True)
    for x in (860, 960):
        sp.glow(d, x, 1120, 18, layers=4, a0=4, a_step=2, grow=10, color=(255, 186, 110))
    # 寒山寺与钟声
    pagoda(d, 1180, 1140, 3, 130, 250, wall_c=(70, 66, 60), roof_c=(38, 36, 34))
    for i in range(4):
        d.arc([1000 + i * 12, 880 + i * 30, 1300 + i * 12, 1140 + i * 30], 210, 330, fill=(210, 214, 208, 40))
    sp.caption(d, "枫桥夜泊", "〔唐〕张继", ["月落乌啼霜满天，", "江枫渔火对愁眠。", "姑苏城外寒山寺，", "夜半钟声到客船。"],
               note="枫桥 · 夜钟", ink=INK_N, sub=(206, 198, 180), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson082.png"))


def scene83():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (16, 22, 40)), (0.3, (30, 38, 56)), (0.58, (62, 68, 78)), (1.0, (20, 24, 30))])
    # 月中霜里斗婵娟：双月轮相叠
    softglow(d, 780, 420, 130, color=(226, 230, 238), alpha=70, n=50, grow=5.0)
    d.ellipse([680, 320, 880, 520], fill=(240, 242, 246, 240))
    random.seed(831)
    for i in range(40):
        x = random.randint(700, 860); y = random.randint(344, 496)
        d.ellipse([x - 8, y - 4, x + 14, y + 6], fill=(248, 250, 250, 60))
    # 百尺楼台
    tower(d, 300, 1180, 240, 330, wall=(62, 66, 74), roof=(28, 32, 38))
    for x in (240, 340):
        d.rectangle([x, 1080, x + 24, 1180], fill=(48, 52, 60, 255))
    for i in range(3):
        d.rectangle([250, 900 + i * 70, 360, 930 + i * 70], fill=(86, 90, 100, 235))
    # 水接天
    sp.water(d, 1180, deep=(28, 42, 56), band=(110, 130, 146, 10), ripple=(160, 174, 188, 16))
    # 征雁
    for x, y, s2 in [(1000, 700, 0.7), (1080, 660, 0.6), (1150, 630, 0.5)]:
        bird(d, x, y, (206, 206, 198), s2)
    # 霜华
    random.seed(832)
    for i in range(60):
        x = random.randint(0, 1328); y = random.randint(130, 1000); r = random.randint(1, 2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 236, 240, random.randint(24, 70)))
    sp.caption(d, "霜夜", "〔唐〕李商隐", ["初闻征雁已无蝉，", "百尺楼台水接天。", "青女素娥俱耐冷，", "月中霜里斗婵娟。"],
               note="霜夜 · 婵娟", ink=INK_N, sub=(208, 202, 186), rule=(208, 172, 100))
    return sp.save(img, os.path.join(OUT, "lesson083.png"))


def scene84():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 238, 236)), (0.34, (226, 234, 230)), (0.62, (200, 212, 204)), (1.0, (124, 140, 124))])
    ground(d, 1120, (186, 192, 176), (168, 176, 160), seed=841)  # 霜白
    # 溪桥
    d.rectangle([80, 1240, 620, 1268], fill=(150, 140, 120, 255))
    for x in range(100, 620, 60):
        d.rectangle([x, 1216, x + 10, 1246], fill=(132, 122, 104, 255))
    d.line([(90, 1214), (610, 1218)], fill=(158, 148, 126, 255), width=6)
    # 溪
    d.ellipse([0, 1300, 760, 1480], fill=(170, 190, 186, 255))
    d.ellipse([30, 1312, 730, 1468], fill=(196, 212, 206, 255))
    # 一树寒梅：枝白如雪
    d.line([(900, 1400), (880, 1000)], fill=(92, 78, 62, 255), width=16)
    for ex, ey in [(740, 940), (1040, 920), (920, 860)]:
        d.line([(886, 1080), (ex, ey)], fill=(92, 78, 62, 255), width=8)
    random.seed(842)
    for bx, by, r in [(740, 940, 120), (1040, 920, 130), (920, 860, 110), (880, 1000, 140)]:
        for i in range(26):
            x = bx + random.randint(-r, r); y = by + random.randint(-r // 2, r // 2)
            rr = random.randint(9, 17)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(248, 248, 244, 240))
    # 村路与人家
    d.rectangle([140, 1000, 420, 1120], fill=(176, 168, 148, 255))
    d.polygon([(110, 1006), (450, 1006), (400, 930), (160, 930)], fill=(112, 100, 82, 255))
    sp.caption(d, "早梅", "〔唐〕张谓", ["一树寒梅白玉条，", "迥临村路傍溪桥。", "不知近水花先发，", "疑是经冬雪未销。"],
               note="早梅 · 溪桥", ink=(46, 54, 46), sub=(86, 94, 74), rule=(142, 134, 90))
    return sp.save(img, os.path.join(OUT, "lesson084.png"))




def cu_column(d, x, y, h=300, dish=70, col=(126, 118, 96)):
    d.rectangle([x - 12, y - h, x + 12, y], fill=col + (255,))
    d.rectangle([x - 34, y - 26, x + 34, y], fill=(104, 96, 78, 255))
    d.ellipse([x - dish, y - h - 22, x + dish, y - h + 26], fill=(150, 142, 118, 255))
    d.ellipse([x - dish + 10, y - h - 12, x + dish - 10, y - h + 16], fill=(190, 182, 156, 255))


def scene85():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (244, 210, 172)), (0.34, (238, 200, 162)), (0.60, (206, 172, 152)), (1.0, (152, 132, 120))])
    sp.glow(d, 1030, 480, 54, layers=9, color=(255, 208, 142), a0=12, a_step=4, grow=26)
    d.ellipse([976, 426, 1084, 534], fill=(252, 228, 184, 245))
    for cy, w, col in [(286, 560, (248, 218, 198)), (246, 460, (250, 226, 194)), (340, 600, (244, 214, 210))]:
        d.ellipse([640 - w, cy - 20, 640 + w, cy + 16], fill=col + (50,))
    sp.ridges(d, 1000, [(952, (182, 176, 158), 22)])
    ground(d, 1000, (160, 144, 124), (138, 124, 106), seed=853)
    d.rectangle([0, 1000, W, 1030], fill=(156, 140, 118, 255))
    ground  # noqa
    hall(d, 760, 1000, 620, 360, wall=(156, 122, 88), roof=(62, 46, 40))
    d.rectangle([700, 790, 820, 1000], fill=(44, 34, 32, 255))
    for x in range(700, 826, 10):
        d.line([(x, 790), (x, 1000)], fill=(64, 50, 44, 255), width=2)
    pagoda(d, 250, 1000, tiers=3, w=150, h=250, wall_c=(118, 86, 90), roof_c=(58, 42, 46))
    # 承露盘：庭中，独立高柱
    cy0 = 1330
    d.rectangle([402, 810, 432, cy0], fill=(112, 98, 84, 255))
    d.ellipse([344, 780, 490, 822], fill=(126, 110, 94, 255))
    d.ellipse([358, 790, 476, 812], fill=(176, 160, 140, 255))
    d.rectangle([366, cy0, 468, cy0 + 26], fill=(104, 90, 78, 255))
    # 庭（淡砖地）
    d.polygon([(0, 1160), (W, 1160), (W, 1776), (0, 1776)], fill=(186, 170, 148, 255))
    for y in range(1260, 1776, 120):
        d.line([(0, y), (W, y)], fill=(178, 162, 140, 255), width=2)
    random.seed(854)
    for i in range(26):
        x = random.randint(10, 1315); y = random.randint(1420, 1740)
        d.line([(x, y), (x - 6, y - 22), (x + 3, y - 36)], fill=(118, 118, 84, 160))
    for bx, by, sc in [(600, 620, 0.9), (650, 660, 0.7)]:
        bird(d, bx, by, (76, 62, 58), s=sc)
    sp.caption(d, "宫词", "〔唐〕王建", ["金殿当头紫阁重，", "仙人掌上玉芙蓉。", "太平天子朝迎日，", "五色云车驾六龙。"],
               note="宫词 · 金殿朝日", ink=(58, 44, 36), sub=(104, 82, 62), rule=(160, 138, 100))
    return sp.save(img, os.path.join(OUT, "lesson085.png"))

def scene86():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (230, 234, 238)), (0.36, (218, 222, 216)), (0.62, (196, 196, 180)), (1.0, (124, 124, 108))])
    sp.ridges(d, 1060, [(1000, (192, 192, 178), 22), (1040, (174, 174, 160), 14)])
    ground(d, 1084, (176, 172, 150), (154, 150, 130), seed=861)
    d.rectangle([0, 1084, W, 1106], fill=(168, 162, 140, 255))
    # 茅舍（左）
    d.polygon([(150, 1084), (150, 944), (620, 944), (620, 1084)], fill=(160, 148, 126, 255))
    d.polygon([(112, 948), (200, 876), (570, 876), (656, 948)], fill=(104, 88, 62, 255))
    for i in range(15):
        x = 166 + i * 31
        d.line([(x, 944), (x + 14, 878)], fill=(140, 120, 86, 255), width=3)
    # 窗（灯在其中）
    d.rectangle([246, 962, 456, 1076], fill=(96, 78, 58, 255))
    d.rectangle([262, 976, 440, 1062], fill=(250, 218, 154, 255))
    # 窗内：半身人影（坐读，不画正脸）
    d.ellipse([318, 988, 366, 1036], fill=(58, 50, 44, 255))
    d.polygon([(292, 1062), (300, 1028), (318, 1012), (366, 1012), (384, 1030), (392, 1062)], fill=(58, 60, 72, 255))
    d.polygon([(300, 1052), (392, 1052), (392, 1062), (300, 1062)], fill=(44, 46, 56, 255))
    for x in (352, 440):
        d.line([(x, 976), (x, 1062)], fill=(96, 78, 58, 255), width=5)
    d.line([(262, 1018), (440, 1018)], fill=(96, 78, 58, 255), width=5)
    d.rectangle([246, 1070, 456, 1092], fill=(124, 100, 68, 255))
    sp.glow(d, 350, 1096, 44, layers=6, color=(255, 206, 132), a0=7, a_step=3, grow=18)
    # 邻家墙
    wall(d, 1076, 220, x0=780, x1=1328, body=(148, 138, 118), cap=(96, 86, 70))
    # 枯枝
    d.line([(1030, 1180), (1010, 900)], fill=(88, 72, 56, 255), width=14)
    for ex, ey in [(880, 960), (1160, 940), (950, 840)]:
        d.line([(1016, 1000), (ex, ey)], fill=(88, 72, 56, 255), width=7)
    # 门前土路：由舍前连到下缘
    d.polygon([(340, 1092), (600, 1092), (860, 1776), (200, 1776)], fill=(192, 184, 162, 255))
    random.seed(862)
    for i in range(46):
        x = random.randint(60, 1290); y = random.randint(1300, 1740)
        if x < 700 and y > 1200:
            continue
        d.line([(x, y), (x - 6, y - 20), (x + 3, y - 34)], fill=(126, 124, 88, 170))
    sp.caption(d, "清明", "〔宋〕王禹偁", ["无花无酒过清明，", "兴味萧然似野僧。", "昨日邻家乞新火，", "晓窗分与读书灯。"],
               note="清明 · 晓窗", ink=(48, 50, 48), sub=(88, 92, 84), rule=(150, 146, 108))
    return sp.save(img, os.path.join(OUT, "lesson086.png"))

def scene87():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (234, 238, 228)), (0.34, (222, 228, 212)), (0.60, (200, 206, 186)), (1.0, (140, 146, 124))])
    sp.ridges(d, 1040, [(980, (184, 190, 172), 24), (1020, (166, 172, 152), 16)])
    ground(d, 1040, (162, 166, 138), (140, 146, 118), seed=871)
    d.polygon([(0, 1420), (W, 1390), (W, 1776), (0, 1776)], fill=(124, 146, 140, 255))
    for y in range(1440, 1776, 26):
        sp.hline(d, y, 0, W, (166, 184, 176, 24))
    d.polygon([(0, 1416), (W, 1386), (W, 1400), (0, 1430)], fill=(150, 152, 124, 255))
    # 古木：干＋枝＋叶簇
    d.line([(200, 1430), (232, 980)], fill=(58, 50, 40, 255), width=64)
    for ex, ey, wd in [(60, 900, 30), (420, 860, 26), (140, 780, 18)]:
        d.line([(226, 1060), (ex, ey)], fill=(58, 50, 40, 255), width=wd)
    random.seed(872)
    for bx, by, r in [(80, 900, 210), (420, 850, 200), (170, 770, 160), (300, 760, 150)]:
        for i in range(46):
            x = bx + random.randint(-r, r); y = by + random.randint(-int(r * .55), int(r * .45))
            rr = random.randint(16, 30)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(88, 106, 72), (104, 120, 80), (74, 92, 64), (116, 130, 88)]) + (225,))
    # 系舟
    sp.boat(d, 340, 1450, hull=(60, 46, 32), lip=(88, 64, 42), canopy=(52, 52, 44), pole=True, shadow=False)
    d.line([(452, 1432), (556, 1400)], fill=(74, 58, 40, 255), width=5)
    # 石拱桥（实心弧＋拱洞＋桥面）
    d.pieslice([540, 1180, 1120, 1600], 180, 360, fill=(170, 164, 146, 255))
    d.pieslice([600, 1260, 1060, 1540], 180, 360, fill=(124, 146, 140, 255))
    d.arc([540, 1180, 1120, 1600], 180, 360, fill=(198, 192, 174, 255), width=10)
    for k in range(9):
        ang = 3.14159 * (k / 8.0)
        import math
        x = 830 + 272 * math.cos(ang); y = 1390 - 200 * math.sin(ang)
        d.rectangle([x - 8, y, x + 8, y + 26], fill=(152, 146, 128, 255))
    # 杖藜者：桥上背影
    d.ellipse([802, 1000, 858, 1054], fill=(58, 56, 58, 255))
    d.polygon([(780, 1188), (792, 1068), (862, 1068), (880, 1188)], fill=(64, 68, 80, 255))
    d.line([(880, 1184), (948, 1226)], fill=(96, 74, 50, 255), width=8)
    # 柳（右）
    d.line([(1180, 1420), (1196, 1080)], fill=(86, 72, 50, 255), width=26)
    random.seed(873)
    for i in range(120):
        x = 1196 + random.randint(-150, 150); y = 1080 + random.randint(-30, 330)
        d.line([(x, y), (x + random.randint(-14, 14), y + random.randint(16, 40))], fill=(156, 176, 104, 220), width=2)
    # 杏花：桥东一树
    d.line([(1020, 1200), (1050, 940)], fill=(92, 74, 58, 255), width=16)
    for ex, ey in [(920, 960), (1160, 930)]:
        d.line([(1046, 1020), (ex, ey)], fill=(92, 74, 58, 255), width=9)
    random.seed(874)
    for bx, by, r in [(920, 950, 90), (1150, 930, 86), (1046, 900, 80)]:
        for i in range(28):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(9, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(246, 214, 222, 235))
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(230, 176, 190, 240))
    rain(d, n=200, seed=876, col=(212, 220, 220))
    sp.caption(d, "绝句", "〔唐〕杜甫", ["两个黄鹂鸣翠柳，", "一行白鹭上青天。", "窗含西岭千秋雪，", "门泊东吴万里船。"],
               note="绝句 · 窗中", ink=INK_D, sub=(98, 88, 70), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson016.png"))


def scene17():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 34, 48)), (0.45, (50, 50, 58)), (1.0, (34, 30, 32))])
    sp.moon(d, 980, 340, 52)
    # 廊：柱与梁
    d.rectangle([0, 200, W, 250], fill=(70, 54, 44, 255))
    for x in (120, 1180):
        d.rectangle([x, 250, x + 46, 1560], fill=(78, 60, 46, 255))
    d.rectangle([0, 1520, W, 1580], fill=(64, 50, 40, 255))
    # 香雾
    sp.clouds(d, 900, [(300, 360), (420, 480)])
    # 海棠：红簇
    for cx, cy, r, seed in [(320, 900, 120, 171), (520, 820, 100, 173), (700, 940, 90, 175)]:
        d.line([(140, 900), (300, 870), (420, 820), (cx, cy)], fill=(60, 44, 38, 255), width=5)
        for k in range(3):
            d.line([(cx, cy), (cx + k * 30 - 30, cy - 90 - k * 10)], fill=(60, 44, 38, 255), width=3)
        blossom(d, cx, cy, r, 34, [(190, 58, 66), (212, 88, 92), (232, 138, 136)], seed)
    # 高烛
    d.rectangle([1080, 1120, 1112, 1560], fill=(96, 72, 48, 255))
    d.ellipse([1050, 1552, 1140, 1580], fill=(96, 72, 48, 255))
    candle(d, 1096, 1120, 130, wax=(200, 168, 108))
    sp.caption(d, "海棠", "〔宋〕苏轼", ["东风袅袅泛崇光，", "香雾空蒙月转廊。", "只恐夜深花睡去，", "故烧高烛照红妆。"],
               note="海棠 · 烧烛", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson017.png"))


def scene18():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (156, 164, 160)), (0.5, (168, 172, 164)), (1.0, (112, 112, 100))])
    sp.ridges(d, 980, [(950, (132, 138, 132), 26)])
    ground(d, 1240, (108, 116, 96), (84, 92, 78), seed=181)
    # 路
    d.polygon([(300, H), (520, H), (700, 1240), (620, 1240)], fill=(126, 120, 98, 255))
    # 杏花村
    sp.hut(d, 1000, 1240, roof=(96, 76, 60), wall=(112, 104, 88), lamp=(255, 196, 110))
    d.line([(1060, 1160), (1060, 900)], fill=(90, 70, 50, 255), width=4)
    d.polygon([(1060, 900), (1180, 930), (1060, 990)], fill=(180, 74, 62, 255))
    for cx, cy, r, seed in [(980, 1180, 70, 183), (1120, 1220, 80, 185)]:
        blossom(d, cx, cy, r, 22, [(226, 158, 166), (238, 190, 192), (212, 120, 132)], seed)
    # 牧童与牛
    # 牛
    d.ellipse([470, 1440, 800, 1560], fill=(92, 80, 66, 255))
    for lx in (520, 590, 700, 770):
        d.rectangle([lx, 1540, lx + 16, 1660], fill=(84, 72, 60, 255))
    d.ellipse([430, 1380, 530, 1470], fill=(98, 86, 70, 255))
    d.line([(452, 1390), (424, 1364)], fill=(226, 216, 190, 255), width=5)
    d.line([(510, 1390), (538, 1362)], fill=(226, 216, 190, 255), width=5)
    d.line([(796, 1460), (850, 1510)], fill=(84, 72, 60, 255), width=4)
    # 牧童坐牛背，抬手指远
    figure(d, 640, 1450, 120, cloth=(156, 146, 124), child=True)
    d.line([(652, 1420), (860, 1330)], fill=(156, 146, 124, 255), width=8)
    d.line([(860, 1330), (892, 1318)], fill=(206, 178, 140, 255), width=6)
    # 行人（背影，撑伞）
    figure(d, 380, 1600, 210, cloth=(58, 56, 60))
    d.arc([296, 1340, 470, 1484], 180, 360, fill=(96, 76, 58, 255), width=8)
    d.line([(382, 1408), (382, 1600)], fill=(96, 76, 58, 255), width=4)
    rain(d, 240, seed=187, col=(198, 204, 202))
    sp.caption(d, "清明", "〔唐〕杜牧", ["清明时节雨纷纷，", "路上行人欲断魂。", "借问酒家何处有，", "牧童遥指杏花村。"],
               note="清明 · 杏花村", ink=(44, 48, 46), sub=(78, 84, 80), rule=(120, 132, 120))
    return sp.save(img, os.path.join(OUT, "lesson018.png"))



def wall(d, y0, h, x0=0, x1=W, body=(150, 138, 116), cap=(96, 84, 68)):
    d.rectangle([x0, y0 - h, x1, y0], fill=body + (255,))
    d.rectangle([x0, y0 - h, x1, y0 - h + 26], fill=cap + (255,))
    for by in range(int(y0 - h + 40), int(y0), 44):
        d.line([(x0, by), (x1, by)], fill=(136, 124, 104, 255), width=2)


def wine_flag(d, x, y, col=(178, 70, 58)):
    d.line([(x, y), (x, y - 220)], fill=(88, 66, 46, 255), width=5)
    d.polygon([(x + 4, y - 210), (x + 96, y - 196), (x + 90, y - 120), (x + 4, y - 134)], fill=col + (255,))
    d.line([(x + 20, y - 176), (x + 76, y - 166)], fill=(232, 218, 190, 255), width=3)


def pagoda(d, cx, cy, tiers=3, w=150, h=220, wall_c=(148, 132, 112), roof_c=(72, 62, 54)):
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=wall_c + (255,))
    for i in range(tiers):
        yy = cy - h + i * (h / tiers)
        ww = w * 0.72
        d.polygon([(cx - ww, yy + 26), (cx + ww, yy + 26),
                   (cx + ww - 20, yy - 6), (cx - ww + 20, yy - 6)], fill=roof_c + (255,))
    d.polygon([(cx - w / 2 - 30, cy - h - 8), (cx + w / 2 + 30, cy - h - 8),
               (cx + w / 2 + 6, cy - h - 44), (cx - w / 2 - 6, cy - h - 44)], fill=roof_c + (255,))
    d.line([(cx, cy - h - 44), (cx, cy - h - 74)], fill=roof_c + (255,), width=5)


def wine_table(d, x0, x1, y, top=(104, 68, 48)):
    d.rectangle([x0, y, x1, y + 34], fill=top + (255,))
    d.rectangle([x0 + 24, y + 34, x0 + 54, y + 260], fill=(86, 56, 40, 255))
    d.rectangle([x1 - 54, y + 34, x1 - 24, y + 260], fill=(86, 56, 40, 255))


def jade_bowl(d, cx, cy, r=54, amber=(214, 152, 72)):
    d.polygon([(cx - r, cy - r * 0.4), (cx + r, cy - r * 0.4),
               (cx + r * 0.7, cy + r * 0.5), (cx - r * 0.7, cy + r * 0.5)], fill=(206, 214, 196, 235))
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy - r * 0.18], fill=(178, 190, 172, 255))
    d.ellipse([cx - r * 0.82, cy - r * 0.56, cx + r * 0.82, cy - r * 0.24], fill=amber + (255,))
    sp.glow(d, cx, cy - r * 0.4, 30, layers=5, a0=6, a_step=3, grow=16, color=amber)


def pig_pen(d, cx, cy, w=150, h=90):
    d.rectangle([cx - w / 2, cy, cx + w / 2, cy + h], fill=(120, 106, 88, 255))
    d.line([(cx - w / 2, cy + 10), (cx + w / 2, cy + 10)], fill=(96, 84, 68, 255), width=4)
    d.ellipse([cx - 46, cy + 26, cx + 4, cy + 60], fill=(200, 172, 158, 255))
    d.ellipse([cx + 8, cy + 30, cx + 56, cy + 64], fill=(184, 156, 144, 255))



def scene19():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 208, 156)), (0.4, (230, 186, 130)), (0.7, (206, 162, 112)), (1.0, (118, 92, 66))])
    sp.glow(d, 300, 560, 90, layers=7, a0=5, a_step=2, grow=26, color=(255, 190, 120))
    sp.ridges(d, 900, [(860, (150, 132, 112), 40), (820, (120, 104, 88), 30)])
    ground(d, 1080, (150, 140, 92), (124, 116, 78), seed=191)
    # 稻田
    for i in range(5):
        d.arc([80 + i * 210, 1090, 420 + i * 210, 1200], 200, 340, fill=(176, 168, 96, 220), width=6)
    sp.hut(d, 700, 1120, roof=(96, 70, 46), wall=(108, 94, 76), lamp=(255, 196, 120))
    sp.hut(d, 980, 1150, roof=(88, 64, 42), wall=(100, 88, 70))
    pig_pen(d, 420, 1310)
    random.seed(193)
    for i in range(6):
        d.ellipse([560 + i * 26, 1330 + (i % 2) * 8, 586 + i * 26, 1352 + (i % 2) * 8], fill=(236, 224, 196, 255))
        d.polygon([(578 + i * 26, 1330 + (i % 2) * 8), (588 + i * 26, 1320 + (i % 2) * 8), (582 + i * 26, 1336 + (i % 2) * 8)], fill=(200, 150, 70, 255))
    # 桑柘与斜影
    d.line([(1120, 1650), (1136, 1120)], fill=(74, 58, 44, 255), width=18)
    for k in range(4):
        d.line([(1130, 1220 + k * 34), (1230 - k * 20, 1160 + k * 30)], fill=(74, 58, 44, 255), width=6)
        d.ellipse([1230 - k * 30, 1130 + k * 30, 1290 - k * 30, 1190 + k * 30], fill=(124, 132, 78, 220))
    d.polygon([(1130, 1650), (1290, 1660), (1180, 1776), (1120, 1776)], fill=(78, 66, 52, 90))
    # 扶醉人归：两人一醉
    figure(d, 300, 1600, 210, cloth=(96, 82, 70))
    figure(d, 452, 1600, 210, cloth=(58, 56, 66))
    # 醉者：身歪、头低，靠向两侧
    d.polygon([(368, 1600), (382, 1390), (432, 1382), (446, 1600)], fill=(124, 104, 84, 255))
    d.ellipse([396, 1360, 424, 1390], fill=(56, 46, 40, 255))
    d.line([(318, 1470), (392, 1440)], fill=(96, 82, 70, 255), width=8)
    d.line([(444, 1470), (424, 1440)], fill=(58, 56, 66, 255), width=8)
    # 鸡：冠与身
    for i in range(4):
        x = 596 + i * 34
        d.ellipse([x, 1352, x + 26, 1372], fill=(236, 224, 196, 255))
        d.polygon([(x + 8, 1352), (x + 13, 1344), (x + 18, 1352)], fill=(198, 86, 62, 255))
    sp.caption(d, "社日", "〔唐〕王驾", ["鹅湖山下稻粱肥，", "豚栅鸡栖半掩扉。", "桑柘影斜春社散，", "家家扶得醉人归。"],
               note="社日 · 醉归", ink=(58, 44, 34), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson019.png"))


def scene20():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 220, 198)), (0.45, (228, 202, 178)), (0.7, (192, 164, 146)), (1.0, (96, 76, 70))])
    sp.clouds(d, 900, [(180, 260)])
    sp.ridges(d, 980, [(940, (170, 156, 146), 26)])
    # 城：瓦顶连排
    for i in range(9):
        x = -20 + i * 160
        d.polygon([(x, 1120), (x + 150, 1120), (x + 170, 1060), (x - 20, 1060)], fill=(78, 66, 60, 255))
        d.rectangle([x, 1120, x + 150, 1230], fill=(150, 134, 116, 255))
        d.line([(x + 20, 1140), (x + 130, 1140)], fill=(120, 106, 92, 255), width=3)
    # 御柳
    willow(d, 1080, 1240, 1.15, seed=201, col=(132, 156, 96))
    # 飞花
    random.seed(203)
    for i in range(46):
        x = random.randint(40, 1240); y = random.randint(380, 1200)
        r = random.randint(3, 7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=random.choice([(238, 206, 206), (244, 224, 210), (226, 186, 188)]) + (230,))
    ground(d, 1230, (118, 100, 82), (94, 80, 68), seed=205)
    # 汉宫烛光与烟
    d.rectangle([620, 1080, 780, 1240], fill=(92, 66, 52, 255))
    candle(d, 700, 1240, 90, wax=(200, 168, 108))
    random.seed(207)
    for i in range(5):
        x0 = 720 + i * 6
        pts = [(x0, 1150)]
        for k in range(5):
            pts.append((x0 + 40 + k * 60 + random.randint(-8, 8), 1120 - k * 52))
        d.line(pts, fill=(226, 222, 210, 60), width=4)
    sp.caption(d, "寒食", "〔唐〕韩翃", ["春城无处不飞花，", "寒食东风御柳斜。", "日暮汉宫传蜡烛，", "轻烟散入五侯家。"],
               note="寒食 · 传烛", ink=(54, 42, 34), sub=(92, 72, 60), rule=(150, 116, 80))
    return sp.save(img, os.path.join(OUT, "lesson020.png"))


def scene21():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (204, 214, 208)), (0.45, (196, 204, 192)), (0.7, (176, 184, 170)), (1.0, (120, 130, 118))])
    sp.ridges(d, 960, [(920, (150, 158, 148), 40), (870, (128, 138, 128), 28)])
    sp.water(d, 1060, deep=(120, 136, 128), band=(160, 172, 160, 12), ripple=(190, 200, 188, 26))
    ground(d, 1230, (124, 132, 104), (100, 110, 86), seed=211)
    for i, x in enumerate((220, 560, 900)):
        sp.hut(d, x, 1218 + i * 26, roof=(88, 70, 54), wall=(104, 96, 82))
    wine_flag(d, 460, 1320)
    pagoda(d, 1050, 1390, 3, 150, 230, wall_c=(158, 148, 126), roof_c=(70, 62, 56))
    pagoda(d, 1200, 1450, 2, 96, 150, wall_c=(150, 142, 122), roof_c=(70, 62, 56))
    # 红绿
    for cx, cy, r, seed in [(700, 1420, 76, 213), (1180, 1540, 60, 215)]:
        blossom(d, cx, cy, r, 20, [(206, 96, 100), (222, 130, 128)], seed)
    # 莺
    bird(d, 420, 760, (232, 196, 70), 0.7, up=True)
    bird(d, 500, 700, (232, 196, 70), 0.6, up=False)
    # 烟雨
    random.seed(217)
    for i in range(10):
        y = 400 + i * 90
        d.rectangle([0, y, W, y + 40], fill=(226, 232, 226, 26))
    rain(d, 160, seed=219, col=(210, 218, 212))
    sp.caption(d, "江南春", "〔唐〕杜牧", ["千里莺啼绿映红，", "水村山郭酒旗风。", "南朝四百八十寺，", "多少楼台烟雨中。"],
               note="江南 · 烟雨", ink=INK_D, sub=(92, 82, 68), rule=(150, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson021.png"))


def scene22():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 214, 196)), (0.45, (216, 202, 176)), (0.75, (160, 150, 136)), (1.0, (78, 84, 90))])
    sp.glow(d, 1080, 330, 120, layers=8, a0=5, a_step=2, grow=34, color=(255, 214, 140))
    sp.moon(d, 1080, 330, 82, halo=8, warm=(250, 226, 170))
    # 天上碧桃：高处枝条
    d.line([(120, 700), (420, 520), (760, 420)], fill=(78, 64, 50, 255), width=10)
    for cx, cy, r, seed in [(420, 500, 80, 221), (700, 420, 90, 223)]:
        blossom(d, cx, cy, r, 24, [(206, 178, 170), (226, 202, 192)], seed)
    # 日边红杏
    d.line([(900, 560), (1040, 470)], fill=(78, 64, 50, 255), width=8)
    blossom(d, 1010, 470, 76, 22, [(200, 74, 78), (222, 108, 108)], 225)
    # 秋江芙蓉
    sp.water(d, 1380, deep=(62, 74, 82), band=(96, 110, 116, 12), ripple=(120, 136, 140, 26))
    for i, (cx, cy) in enumerate([(300, 1500), (520, 1560), (760, 1520)]):
        d.line([(cx, cy), (cx, 1600)], fill=(66, 88, 62, 255), width=5)
        for k in range(4):
            a = k * 1.2 + i
            d.ellipse([cx - 40 * math.cos(a) - 16, cy - 18, cx - 40 * math.cos(a) + 16, cy + 18], fill=(120, 144, 104, 240))
        d.ellipse([cx - 18, cy - 60, cx + 18, cy - 24], fill=(232, 160, 172, 255))
        d.ellipse([cx - 8, cy - 52, cx + 8, cy - 34], fill=(236, 204, 120, 255))
    ground(d, 1470, (90, 96, 88), (70, 76, 70), seed=227)
    sp.caption(d, "上高侍郎", "〔唐〕高蟾", ["天上碧桃和露种，", "日边红杏倚云栽。", "芙蓉生在秋江上，", "不向东风怨未开。"],
               note="秋江 · 芙蓉", ink=(50, 46, 38), sub=(88, 80, 66), rule=(150, 126, 84))
    return sp.save(img, os.path.join(OUT, "lesson022.png"))


def scene23():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 212, 200)), (0.5, (196, 200, 184)), (1.0, (128, 128, 112))])
    sp.ridges(d, 900, [(860, (158, 164, 150), 24)])
    ground(d, 1080, (124, 132, 104), (100, 110, 86), seed=231)
    wall(d, 1400, 420, 0, W)
    # 柴扉（关）
    d.rectangle([700, 1000, 940, 1400], fill=(96, 74, 54, 255))
    for by in range(1020, 1400, 52):
        d.line([(706, by), (934, by)], fill=(78, 58, 42, 255), width=3)
    d.line([(820, 1020), (820, 1400)], fill=(72, 54, 40, 255), width=4)
    # 青苔与屐印
    random.seed(233)
    for i in range(12):
        x = random.randint(200, 660); y = random.randint(1410, 1600)
        d.ellipse([x - 30, y - 10, x + 30, y + 12], fill=(104, 126, 82, 200))
    for i in range(4):
        x = 480 + i * 44
        d.ellipse([x - 8, 1560, x - 2, 1574], fill=(78, 90, 66, 220))
        d.ellipse([x + 6, 1560, x + 12, 1574], fill=(78, 90, 66, 220))
    # 红杏出墙
    d.line([(1060, 1000), (1140, 830), (1220, 760)], fill=(84, 66, 50, 255), width=9)
    for cx, cy, r, seed in [(1150, 790, 90, 235), (1240, 720, 70, 237)]:
        blossom(d, cx, cy, r, 26, [(204, 78, 84), (224, 112, 112), (238, 158, 156)], seed)
    # 孩子背影，仰头
    figure(d, 590, 1640, 260, cloth=(88, 90, 104), child=True)
    sp.caption(d, "游园不值", "〔宋〕叶绍翁", ["应怜屐齿印苍苔，", "十扣柴扉九不开。", "春色满园关不住，", "一枝红杏出墙来。"],
               note="游园 · 红杏", ink=(48, 44, 36), sub=(88, 82, 68), rule=(146, 124, 84))
    return sp.save(img, os.path.join(OUT, "lesson023.png"))


def scene24():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (36, 32, 40)), (0.5, (52, 42, 42)), (1.0, (28, 24, 24))])
    sp.stars(d, ymax=520, n=40, seed=241)
    # 窗：夜色
    d.rectangle([860, 220, 1220, 740], fill=(46, 54, 62, 255))
    for gx in range(860, 1221, 90):
        d.line([(gx, 220), (gx, 740)], fill=(30, 26, 28, 255), width=6)
    for gy in range(220, 741, 96):
        d.line([(860, gy), (1220, gy)], fill=(30, 26, 28, 255), width=6)
    sp.moon(d, 1070, 400, 44)
    # 主客先画，案后遮住下身
    figure(d, 300, 1334, 300, cloth=(74, 62, 60))
    figure(d, 980, 1334, 280, cloth=(96, 86, 84))
    # 案与酒器
    wine_table(d, 220, 1080, 1300)
    jade_bowl(d, 520, 1270, 64)
    # 酒坛
    d.ellipse([700, 1150, 830, 1320], fill=(108, 78, 56, 255))
    d.rectangle([746, 1110, 784, 1160], fill=(120, 88, 62, 255))
    d.ellipse([744, 1096, 786, 1120], fill=(150, 116, 82, 255))
    # 郁金香草（香草）
    for k in range(3):
        d.line([(900 + k * 26, 1300), (920 + k * 26, 1180)], fill=(96, 110, 66, 255), width=4)
        d.ellipse([908 + k * 26, 1150, 936 + k * 26, 1186], fill=(196, 168, 84, 240))
    # 主客背影
    # 灯
    d.line([(120, 1450), (120, 1000)], fill=(66, 52, 42, 255), width=5)
    sp.lantern(d, 120, 1010)
    ground(d, 1560, (44, 36, 32), (34, 28, 26), seed=243)
    sp.caption(d, "客中行", "〔唐〕李白", ["兰陵美酒郁金香，", "玉碗盛来琥珀光。", "但使主人能醉客，", "不知何处是他乡。"],
               note="客中 · 琥珀", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson024.png"))



def peach(d, bx, by, h=300, r=110, seed=1, cols=((206, 108, 118), (228, 146, 150), (240, 186, 186))):
    """桃树：主干、三枝、花簇。"""
    d.line([(bx, by), (bx + 8, by - h * 0.62)], fill=(84, 62, 48, 255), width=14)
    for k in (-1, 0, 1):
        d.line([(bx + 8, by - h * 0.55), (bx + k * 78, by - h)], fill=(84, 62, 48, 255), width=7)
    for k in (-1, 0, 1):
        blossom(d, bx + k * 66, by - h - 10, r * (0.8 if k else 1.0), 30, list(cols), seed + k)


def reeds(d, x1, x2, ybase, n=16, col=(150, 148, 92), seed=3):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2)
        h = random.randint(70, 150)
        d.line([(x, ybase), (x + random.randint(-14, 10), ybase - h)], fill=col + (225,), width=3)
        d.ellipse([x - 4, ybase - h - 12, x + 6, ybase - h + 2], fill=(176, 170, 110, 230))


def moss(d, x1, x2, y1, y2, n=18, seed=5):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2); y = random.randint(y1, y2)
        d.ellipse([x - 34, y - 10, x + 34, y + 12], fill=(104, 126, 82, 190))


def rapeseed(d, x1, x2, ybase, n=40, seed=7):
    random.seed(seed)
    for i in range(n):
        x = random.randint(x1, x2)
        h = random.randint(40, 80)
        d.line([(x, ybase), (x, ybase - h)], fill=(112, 128, 66, 230), width=2)
        for k in range(3):
            d.ellipse([x - 8, ybase - h + k * 12 - 8, x + 8, ybase - h + k * 12 + 4], fill=(226, 206, 88, 240))



def scene25():
    img, d = sp.canvas(); sp.vgrad(img, d, DAY)
    sp.clouds(d, 860, [(200, 260)])
    sp.ridges(d, 940, [(900, (162, 172, 158), 30)])
    ground(d, 1120, (138, 146, 108), (114, 124, 92), seed=251)
    # 屋檐横梁（题屏之「屏」：梁间）
    d.rectangle([0, 0, W, 120], fill=(88, 68, 50, 255))
    d.rectangle([0, 120, W, 150], fill=(70, 54, 40, 255))
    d.rectangle([0, 150, 150, 1500], fill=(96, 76, 56, 255))
    d.rectangle([W - 150, 150, W, 1500], fill=(96, 76, 56, 255))
    # 燕巢与双燕
    d.polygon([(760, 150), (880, 150), (860, 210), (780, 210)], fill=(92, 74, 54, 255))
    swallow(d, 700, 230, 1.1, col=(70, 62, 52))
    swallow(d, 930, 250, 1.0, col=(70, 62, 52))
    # 芝山与拄杖人
    d.polygon([(760, 1130), (980, 700), (1200, 1130)], fill=(126, 142, 112, 255))
    d.polygon([(900, 1130), (1040, 840), (1200, 1130)], fill=(112, 130, 100, 255))
    d.polygon([(700, 1130), (1200, 1130), (1180, 1170), (720, 1170)], fill=(104, 118, 92, 255))
    figure(d, 560, 1430, 230, cloth=(70, 66, 60))
    d.line([(590, 1360), (630, 1600)], fill=(112, 86, 58, 255), width=6)
    d.ellipse([500, 1330, 540, 1372], fill=(150, 116, 70, 255))
    sp.caption(d, "题屏", "〔宋〕刘季孙", ["呢喃燕子语梁间，", "底事来惊梦里闲。", "说与旁人浑不解，", "杖藜携酒看芝山。"],
               note="题屏 · 芝山", title_xy=(200, 180), ink=(52, 44, 34), sub=(92, 78, 60), rule=(150, 118, 78))
    return sp.save(img, os.path.join(OUT, "lesson025.png"))


def scene26():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 218, 206)), (0.45, (206, 206, 188)), (0.7, (180, 176, 156)), (1.0, (108, 112, 96))])
    sp.ridges(d, 980, [(940, (152, 158, 146), 30)])
    sp.water(d, 1080, deep=(118, 130, 124), band=(160, 170, 160, 12), ripple=(186, 196, 184, 26))
    ground(d, 1380, (126, 132, 100), (102, 110, 84), seed=261)
    # 芳洲
    d.ellipse([240, 1330, 820, 1460], fill=(134, 140, 104, 255))
    reeds(d, 260, 800, 1400, 22, seed=263)
    # 柳与柳絮
    willow(d, 1080, 1500, 1.0, seed=265, col=(146, 160, 92))
    random.seed(267)
    for i in range(70):
        x = random.randint(40, 1240); y = random.randint(600, 1500)
        r = random.randint(2, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(238, 236, 216, 190))
    # 桃花逐水
    for i in range(26):
        x = random.randint(60, 1260); y = random.randint(1090, 1260)
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=random.choice([(216, 128, 134), (232, 158, 158)]) + (230,))
    figure(d, 520, 1430, 210, cloth=(66, 62, 58))
    d.line([(548, 1370), (580, 1600)], fill=(112, 86, 58, 255), width=6)
    sp.caption(d, "绝句漫兴", "〔唐〕杜甫", ["肠断春江欲尽头，", "杖藜徐步立芳洲。", "颠狂柳絮随风舞，", "轻薄桃花逐水流。"],
               note="漫兴 · 芳洲", ink=(50, 46, 38), sub=(90, 82, 66), rule=(148, 122, 80))
    return sp.save(img, os.path.join(OUT, "lesson026.png"))


def scene27():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 218, 202)), (0.45, (224, 200, 184)), (0.75, (196, 172, 156)), (1.0, (118, 108, 96))])
    sp.ridges(d, 940, [(900, (150, 132, 118), 60), (860, (124, 110, 100), 40)])
    ground(d, 1120, (150, 138, 108), (122, 114, 88), seed=271)
    # 桃林
    for i, (bx, by, h, r, seed) in enumerate([(220, 1240, 330, 120, 273), (560, 1180, 380, 140, 275), (900, 1260, 320, 110, 277), (1180, 1200, 350, 120, 279)]):
        peach(d, bx, by, h, r, seed)
    # 溪：自山中出
    d.polygon([(560, 1120), (700, 1120), (900, H), (420, H)], fill=(116, 134, 128, 255))
    random.seed(281)
    for i in range(20):
        x = random.randint(460, 860); y = random.randint(1250, 1700)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(226, 144, 148, 230))
    # 渔郎小舟
    sp.boat(d, 620, 1520, (70, 52, 40), (92, 66, 46), (52, 50, 46), person=(700, 1520))
    sp.caption(d, "庆全庵桃花", "〔宋〕谢枋得", ["寻得桃源好避秦，", "桃红又是一年春。", "花飞莫遣随流水，", "怕有渔郎来问津。"],
               note="桃源 · 问津", ink=(52, 44, 36), sub=(94, 80, 64), rule=(150, 120, 80))
    return sp.save(img, os.path.join(OUT, "lesson027.png"))


def scene28():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (228, 208, 186)), (0.5, (222, 194, 172)), (1.0, (150, 118, 96))])
    # 红尘
    d.rectangle([0, 1180, W, 1520], fill=(196, 158, 126, 240))
    random.seed(283)
    for i in range(30):
        x = random.randint(0, W); y = random.randint(1180, 1500)
        d.ellipse([x - 40, y - 14, x + 40, y + 14], fill=(206, 170, 136, 90))
    # 观墙与门
    wall(d, 1080, 360, 0, W, body=(168, 146, 124), cap=(88, 74, 62))
    d.rectangle([620, 760, 800, 1080], fill=(96, 72, 56, 255))
    d.rectangle([636, 776, 784, 1080], fill=(120, 90, 68, 255))
    # 桃千树
    for i in range(6):
        x = 80 + i * 220
        peach(d, x, 1120, 260, 96, 285 + i)
    # 看花人（背影）
    for i in range(4):
        figure(d, 260 + i * 190, 1500, 190, cloth=(80, 66, 62))
    sp.caption(d, "玄都观桃花", "〔唐〕刘禹锡", ["紫陌红尘拂面来，", "无人不道看花回。", "玄都观里桃千树，", "尽是刘郎去后栽。"],
               note="玄都 · 刘郎", ink=(58, 42, 32), sub=(96, 76, 60), rule=(160, 118, 74))
    return sp.save(img, os.path.join(OUT, "lesson028.png"))


def scene29():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 220, 200)), (0.5, (210, 206, 184)), (1.0, (140, 138, 118))])
    sp.ridges(d, 900, [(860, (156, 158, 140), 26)])
    ground(d, 1100, (128, 136, 104), (104, 112, 84), seed=291)
    # 院墙（低）
    wall(d, 980, 220, 0, W, body=(158, 146, 124), cap=(92, 80, 66))
    # 百亩庭：苔与菜花
    moss(d, 60, 1240, 1140, 1520, 30, seed=293)
    rapeseed(d, 120, 1180, 1500, 54, seed=295)
    # 空台（种桃处）
    d.polygon([(760, 1120), (1000, 1120), (1030, 1220), (730, 1220)], fill=(146, 134, 112, 255))
    d.rectangle([730, 1220, 1030, 1240], fill=(124, 112, 94, 255))
    # 刘郎独立
    figure(d, 880, 1460, 240, cloth=(62, 58, 58))
    sp.caption(d, "再游玄都观", "〔唐〕刘禹锡", ["百亩庭中半是苔，", "桃花净尽菜花开。", "种桃道士归何处，", "前度刘郎今又来。"],
               note="再游 · 菜花", ink=(50, 46, 38), sub=(90, 84, 68), rule=(146, 124, 82))
    return sp.save(img, os.path.join(OUT, "lesson029.png"))


def scene30():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (198, 206, 204)), (0.45, (186, 194, 188)), (0.7, (150, 160, 154)), (1.0, (74, 84, 82))])
    sp.ridges(d, 900, [(860, (128, 138, 132), 46), (820, (104, 116, 112), 34)])
    ground(d, 1120, (108, 122, 96), (86, 100, 82), seed=301)
    # 涧：两侧岸，中间水
    d.polygon([(0, 1120), (470, 1120), (620, H), (0, H)], fill=(96, 108, 88, 255))
    d.polygon([(860, 1120), (W, 1120), (W, H), (700, H)], fill=(96, 108, 88, 255))
    d.polygon([(470, 1120), (860, 1120), (700, H), (620, H)], fill=(112, 130, 126, 255))
    random.seed(303)
    for i in range(26):
        x = random.randint(620, 700); y = random.randint(1180, 1750)
        d.line([(x, y), (x, y - 26)], fill=(190, 204, 196, 90), width=3)
    # 幽草
    sp.grass(d, 60, 480, 1560, slope=-0.04, col=(104, 128, 76, 230))
    sp.grass(d, 880, 1260, 1560, slope=0.04, col=(104, 128, 76, 230))
    # 深树黄鹂
    d.line([(1080, 1560), (1100, 900)], fill=(64, 56, 48, 255), width=16)
    for k in range(4):
        d.ellipse([1000 + k * 40, 760 - k * 26, 1200 + k * 30, 940 - k * 30], fill=(70, 88, 62, 220))
    bird(d, 1040, 860, (228, 194, 72), 1.1, up=True)
    # 野渡空舟自横
    sp.boat(d, 760, 1480, (58, 46, 38), (82, 62, 44), (40, 44, 42))
    rain(d, 200, seed=305, col=(206, 214, 210))
    sp.caption(d, "滁州西涧", "〔唐〕韦应物", ["独怜幽草涧边生，", "上有黄鹂深树鸣。", "春潮带雨晚来急，", "野渡无人舟自横。"],
               note="西涧 · 野渡", ink=(44, 48, 44), sub=(82, 88, 82), rule=(126, 134, 116))
    return sp.save(img, os.path.join(OUT, "lesson030.png"))



def terrace(d, cx, cy, w=520, h=180, col=(150, 138, 118), cap=(112, 100, 84)):
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy], fill=col + (255,))
    d.rectangle([cx - w / 2, cy - h, cx + w / 2, cy - h + 22], fill=cap + (255,))
    for i in range(3):
        d.rectangle([cx - w / 2 - i * 0, cy - h + 34 + i * 44, cx + w / 2, cy - h + 36 + i * 44], fill=(138, 126, 108, 255))


def frog(d, x, y, s=1.0, col=(96, 128, 76)):
    d.ellipse([x - 18 * s, y - 12 * s, x + 18 * s, y + 10 * s], fill=col + (255,))
    d.ellipse([x - 8 * s, y - 24 * s, x - 2 * s, y - 16 * s], fill=(238, 236, 210, 255))
    d.ellipse([x + 2 * s, y - 24 * s, x + 8 * s, y - 16 * s], fill=(238, 236, 210, 255))
    d.line([(x - 14 * s, y + 8 * s), (x - 26 * s, y + 16 * s)], fill=col + (255,), width=3)
    d.line([(x + 14 * s, y + 8 * s), (x + 26 * s, y + 16 * s)], fill=col + (255,), width=3)


def butterfly(d, x, y, s=1.0, col=(214, 150, 72)):
    for k in (-1, 1):
        d.ellipse([x + k * 8 * s - 10 * s, y - 18 * s, x + k * 8 * s + 10 * s, y], fill=col + (240,))
        d.ellipse([x + k * 6 * s - 7 * s, y, x + k * 6 * s + 7 * s, y + 14 * s], fill=col + (220,))
    d.line([(x, y - 16 * s), (x, y + 12 * s)], fill=(70, 56, 44, 255), width=3)
    d.line([(x, y - 16 * s), (x - 8 * s, y - 26 * s)], fill=(70, 56, 44, 255), width=2)
    d.line([(x, y - 16 * s), (x + 8 * s, y - 26 * s)], fill=(70, 56, 44, 255), width=2)



def scene31():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (52, 62, 86)), (0.42, (96, 92, 96)), (0.66, (120, 100, 90)), (1.0, (40, 36, 40))])
    sp.stars(d, ymax=620, n=40, seed=311)
    sp.moon(d, 1080, 300, 54)
    ground(d, 1150, (96, 94, 82), (72, 72, 66), seed=313)
    terrace(d, 760, 1240, 620, 200)
    for i in range(3):
        d.rectangle([760 - 300 - i * 26, 1240 + i * 22, 760 + 300 + i * 26, 1262 + i * 22], fill=(128, 116, 100, 255))
    # 花影：层叠片影
    random.seed(315)
    for i in range(12):
        w = 160 + i * 46
        d.ellipse([760 - w / 2, 1180 - i * 16, 760 + w / 2, 1210 - i * 16], fill=(36, 34, 40, 26))
    # 花枝
    d.line([(400, 1260), (420, 1000), (500, 900)], fill=(66, 54, 46, 255), width=8)
    blossom(d, 470, 930, 90, 26, [(196, 120, 128), (214, 150, 152)], 317)
    # 扫影的童
    figure(d, 920, 1460, 260, cloth=(126, 114, 100), child=True)
    d.line([(940, 1400), (1040, 1580)], fill=(156, 130, 92, 255), width=6)
    d.polygon([(1028, 1566), (1080, 1600), (1054, 1622), (1012, 1588)], fill=(186, 158, 112, 255))
    # 月光在地上留影
    sp.caption(d, "花影", "〔宋〕苏轼", ["重重叠叠上瑶台，", "几度呼童扫不开。", "刚被太阳收拾去，", "却教明月送将来。"],
               note="花影 · 瑶台", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson031.png"))


def scene32():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 218, 206)), (0.5, (200, 204, 186)), (1.0, (128, 134, 112))])
    # 北山：绿色的坡倾下来
    d.polygon([(0, 1080), (320, 620), (700, 560), (1000, 800), (1120, 1080)], fill=(108, 126, 88, 255))
    d.polygon([(0, 1080), (300, 760), (700, 720), (1100, 1080)], fill=(124, 142, 98, 255))
    d.line([(320, 620), (420, 900), (520, 1080)], fill=(96, 114, 80, 255), width=6)
    d.line([(700, 560), (780, 860), (840, 1080)], fill=(96, 114, 80, 255), width=6)
    d.line([(140, 1080), (420, 820)], fill=(112, 130, 92, 255), width=5)
    ground(d, 1120, (132, 140, 104), (108, 116, 84), seed=321)
    # 横陂与直堑、回塘
    d.ellipse([232, 1142, 908, 1338], fill=(138, 146, 118, 255))
    d.ellipse([248, 1156, 892, 1324], fill=(96, 116, 112, 255))
    d.polygon([(900, 1170), (980, 1170), (1010, 1420), (930, 1420)], fill=(104, 122, 118, 255))
    d.polygon([(640, 1350), (1080, 1330), (1140, 1500), (600, 1500)], fill=(110, 128, 122, 255))
    random.seed(323)
    for i in range(26):
        x = random.randint(280, 880); y = random.randint(1170, 1316)
        d.ellipse([x - 14, y - 5, x + 14, y + 5], fill=(166, 182, 176, 70))
    # 落花
    for i in range(18):
        x = random.randint(180, 900); y = random.randint(1140, 1460)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(214, 156, 150, 220))
    sp.grass(d, 60, 1160, 1500, slope=0.02, col=(112, 134, 82, 220))
    figure(d, 420, 1520, 210, cloth=(70, 66, 62))
    sp.caption(d, "北山", "〔宋〕王安石", ["北山输绿涨横陂，", "直堑回塘滟滟时。", "细数落花因坐久，", "缓寻芳草得归迟。"],
               note="北山 · 坐久", ink=(50, 48, 38), sub=(88, 86, 66), rule=(146, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson032.png"))


def scene33():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 208, 160)), (0.4, (238, 190, 140)), (0.68, (200, 146, 112)), (1.0, (92, 74, 68))])
    sp.glow(d, 320, 760, 110, layers=8, a0=5, a_step=2, grow=30, color=(255, 196, 120))
    sp.moon(d, 320, 760, 66, halo=7, warm=(250, 220, 160))
    sp.ridges(d, 1000, [(960, (170, 140, 120), 30)])
    sp.water(d, 1080, deep=(120, 120, 112), band=(180, 164, 140, 12), ripple=(206, 188, 160, 26))
    ground(d, 1450, (128, 126, 96), (104, 104, 80), seed=331)
    # 红树
    for bx, by, h, r, seed in [(700, 1500, 320, 120, 333), (980, 1540, 280, 100, 335)]:
        d.line([(bx, by), (bx + 10, by - h)], fill=(80, 60, 46, 255), width=12)
        blossom(d, bx + 10, by - h - 10, r, 34, [(196, 82, 92), (214, 108, 108), (232, 146, 146)], seed)
    # 白鹭
    for x, y in [(420, 980), (520, 930), (600, 1010)]:
        egret(d, x, y, 0.9)
    # 莺
    bird(d, 880, 900, (228, 190, 70), 0.9, up=True)
    # 归船与箫鼓
    sp.boat(d, 300, 1360, (56, 44, 36), (80, 60, 44), (44, 46, 44), person=(380, 1360))
    sp.boat(d, 620, 1420, (56, 44, 36), (80, 60, 44), (44, 46, 44))
    sp.caption(d, "湖上", "〔宋〕徐元杰", ["花开红树乱莺啼，", "草长平湖白鹭飞。", "风日晴和人意好，", "夕阳箫鼓几船归。"],
               note="湖上 · 箫鼓", ink=(58, 42, 32), sub=(96, 74, 58), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson033.png"))


def scene34():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 222, 206)), (0.5, (206, 210, 190)), (1.0, (140, 144, 118))])
    sp.ridges(d, 900, [(860, (160, 168, 148), 24)])
    ground(d, 1120, (136, 142, 108), (112, 118, 88), seed=341)
    # 小路铺白毡
    d.polygon([(120, H), (420, H), (520, 1120), (300, 1120)], fill=(196, 194, 174, 255))
    random.seed(343)
    for i in range(90):
        x = random.randint(300, 540); y = random.randint(1140, 1750)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(244, 242, 228, 210))
    # 溪与荷叶
    d.polygon([(760, 1120), (980, 1120), (1060, H), (700, H)], fill=(112, 130, 124, 255))
    for i in range(9):
        x = 790 + (i % 3) * 78; y = 1250 + i * 52
        d.ellipse([x - 46, y - 16, x + 46, y + 16], fill=(104, 140, 92, 240))
        d.line([(x, y), (x, y - 6)], fill=(72, 100, 64, 255), width=2)
        d.ellipse([x - 6, y - 10, x + 6, y + 4], fill=(78, 108, 68, 255))
    # 笋与草
    for x in (620, 660):
        d.polygon([(x, 1400), (x + 18, 1330), (x + 36, 1400)], fill=(176, 168, 110, 255))
    sp.grass(d, 60, 660, 1560, slope=0.02, col=(112, 134, 84, 220))
    # 沙与凫雏
    d.ellipse([960, 1480, 1320, 1620], fill=(198, 188, 162, 255))
    # 母凫
    d.ellipse([1030, 1450, 1140, 1508], fill=(190, 182, 160, 255))
    d.ellipse([1120, 1446, 1150, 1476], fill=(200, 192, 168, 255))
    d.ellipse([1126, 1448, 1136, 1456], fill=(84, 70, 56, 255))
    d.ellipse([1024, 1462, 1054, 1490], fill=(184, 176, 156, 255))
    # 雏凫傍母
    for i in range(3):
        d.ellipse([1148 + i * 34, 1498, 1176 + i * 34, 1520], fill=(204, 196, 176, 255))
        d.ellipse([1170 + i * 34, 1492, 1180 + i * 34, 1502], fill=(214, 206, 186, 255))
    sp.caption(d, "漫兴", "〔唐〕杜甫", ["糁径杨花铺白毡，", "点溪荷叶叠青钱。", "笋根稚子无人见，", "沙上凫雏傍母眠。"],
               note="漫兴 · 凫雏", ink=(48, 48, 38), sub=(86, 86, 68), rule=(144, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson034.png"))


def scene35():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (220, 226, 214)), (0.5, (210, 214, 196)), (1.0, (142, 146, 122))])
    sp.ridges(d, 880, [(840, (164, 172, 152), 24)])
    ground(d, 1060, (130, 140, 104), (106, 116, 84), seed=351)
    wall(d, 1300, 420, 0, W, body=(160, 148, 126), cap=(94, 82, 68))
    # 墙内：残花与叶
    d.line([(300, 1000), (320, 800), (380, 720)], fill=(78, 62, 48, 255), width=9)
    for i in range(5):
        d.ellipse([330 + i * 40, 760 + (i % 2) * 34, 390 + i * 40, 810 + (i % 2) * 34], fill=(112, 136, 84, 230))
    for i in range(3):
        d.ellipse([860 + i * 46, 820 + (i % 2) * 40, 892 + i * 46, 848 + (i % 2) * 40], fill=(198, 128, 128, 220))
    # 蜂蝶过墙
    butterfly(d, 700, 700, 1.2, (206, 150, 74))
    butterfly(d, 800, 640, 1.0, (222, 180, 90))
    butterfly(d, 900, 720, 0.9, (196, 140, 90))
    # 孩子仰头
    figure(d, 560, 1560, 230, cloth=(92, 94, 108), child=True)
    sp.caption(d, "春晴", "〔唐〕王驾", ["雨前初见花间蕊，", "雨后全无叶底花。", "蜂蝶纷纷过墙去，", "却疑春色在邻家。"],
               note="春晴 · 邻家", ink=(48, 46, 38), sub=(86, 84, 68), rule=(144, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson035.png"))


def scene36():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 206, 190)), (0.45, (180, 190, 172)), (0.7, (150, 162, 140), ), (1.0, (74, 84, 74))])
    sp.ridges(d, 940, [(900, (132, 144, 128), 30)])
    ground(d, 1120, (108, 122, 94), (86, 100, 78), seed=361)
    # 绿阴：大树
    d.line([(1040, 1560), (1060, 980)], fill=(58, 52, 44, 255), width=20)
    for cx, cy, r in [(1000, 900, 150), (1120, 850, 120), (950, 1010, 110), (1070, 1010, 100)]:
        d.line([(1055, 1000), (cx, cy)], fill=(58, 52, 44, 255), width=7)
        blossom(d, cx, cy, r, 40, [(74, 96, 66), (86, 110, 74), (64, 86, 60)], 365 + cx % 7)
    # 池塘
    d.ellipse([300, 1300, 1000, 1560], fill=(104, 124, 118, 255))
    d.ellipse([320, 1316, 980, 1544], fill=(86, 108, 104, 255))
    sp.grass(d, 60, 300, 1520, slope=-0.02, col=(104, 130, 76, 225))
    sp.grass(d, 980, 1260, 1520, slope=0.02, col=(104, 130, 76, 225))
    # 青蛙
    for x, y in [(430, 1380), (620, 1420), (820, 1360), (900, 1450)]:
        frog(d, x, y, 1.8)
    # 落花
    random.seed(363)
    for i in range(16):
        x = random.randint(200, 1100); y = random.randint(1200, 1500)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(214, 168, 158, 210))
    sp.caption(d, "春暮", "〔宋〕曹豳", ["门外无人问落花，", "绿阴冉冉遍天涯。", "林莺啼到无声处，", "青草池塘独听蛙。"],
               note="春暮 · 听蛙", ink=(46, 48, 40), sub=(84, 86, 70), rule=(140, 130, 82))
    return sp.save(img, os.path.join(OUT, "lesson036.png"))

def scene37():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 222, 204)), (0.45, (202, 208, 184)), (0.72, (154, 168, 132)), (1.0, (84, 96, 70))])
    sp.ridges(d, 1030, [(1000, (148, 160, 128), 26)])
    ground(d, 1150, (120, 138, 96), (96, 112, 78), seed=371)
    # 青苔斑
    moss(d, 80, 1250, 1180, 1600, n=40, seed=372)
    # 连理枝：两干并生而合
    d.line([(520, 1620), (560, 1150)], fill=(70, 56, 44, 255), width=18)
    d.line([(700, 1620), (660, 1160)], fill=(70, 56, 44, 255), width=18)
    d.line([(556, 1230), (664, 1210)], fill=(70, 56, 44, 255), width=9)
    d.line([(560, 1150), (500, 940), (470, 860)], fill=(70, 56, 44, 255), width=9)
    d.line([(660, 1160), (740, 930), (790, 850)], fill=(70, 56, 44, 255), width=9)
    for bx, by, cx, cy, r in [(470, 860, 400, 780, 88), (470, 860, 520, 760, 80),
                              (790, 850, 720, 770, 84), (790, 850, 850, 790, 78)]:
        d.line([(bx, by), (cx, cy)], fill=(70, 56, 44, 255), width=6)
        blossom(d, cx, cy, r, 34, [(198, 96, 106), (220, 132, 132), (236, 172, 168)], 373 + cx % 11)
    # 妒花风雨：斜线
    random.seed(375)
    for i in range(150):
        x = random.randint(-200, 1328); y = random.randint(120, 900); L = random.randint(30, 70)
        d.line([(x, y), (x - 22, y + L)], fill=(226, 232, 228, 44), width=3)
    # 落花点苔
    random.seed(376)
    for i in range(46):
        x = random.randint(140, 1240); y = random.randint(1230, 1640)
        d.ellipse([x - 6, y - 4, x + 6, y + 5], fill=(220, 156, 152, 230))
    sp.caption(d, "落花", "〔宋〕朱淑真", ["连理枝头花正开，", "妒花风雨便相催。", "愿教青帝常为主，", "莫遣纷纷点翠苔。"],
               note="落花 · 妒花", ink=(48, 46, 36), sub=(84, 82, 64), rule=(146, 126, 80))
    return sp.save(img, os.path.join(OUT, "lesson037.png"))


def scene38():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 214, 198)), (0.45, (212, 200, 178)), (0.72, (186, 172, 146)), (1.0, (104, 96, 78))])
    ground(d, 1210, (138, 124, 96), (112, 100, 78), seed=381)
    # 莓墙：砖墙带苔痕
    wall(d, 1210, 260, 200, 1328, body=(156, 138, 112), cap=(86, 72, 56))
    for y in range(1060, 1210, 46):
        d.line([(200, y), (1328, y)], fill=(132, 116, 94, 160), width=3)
    random.seed(382)
    for i in range(34):
        x = random.randint(280, 1310); y = random.randint(1150, 1396)
        d.ellipse([x - 8, y - 3, x + 8, y + 3], fill=(96, 112, 72, 90))
    # 海棠：新红
    d.line([(420, 1620), (440, 1230)], fill=(74, 56, 44, 255), width=16)
    for ex, ey in [(330, 1090), (520, 1050), (430, 980)]:
        d.line([(436, 1260), (ex, ey)], fill=(74, 56, 44, 255), width=7)
    blossom(d, 330, 1080, 96, 26, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 383)
    blossom(d, 520, 1040, 88, 24, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 384)
    blossom(d, 430, 970, 80, 22, [(196, 84, 96), (216, 116, 116), (232, 156, 152)], 385)
    # 荼蘼架：白花成串
    d.line([(800, 1620), (830, 1180)], fill=(82, 66, 48, 255), width=10)
    d.line([(1100, 1620), (1120, 1180)], fill=(82, 66, 48, 255), width=10)
    d.line([(815, 1210), (1110, 1200)], fill=(82, 66, 48, 255), width=8)
    random.seed(386)
    for i in range(34):
        x = random.randint(812, 1112); y = random.randint(1030, 1215)
        d.ellipse([x - 12, y - 7, x + 12, y + 7], fill=(88, 106, 66, 235))
    for i in range(12):
        cx = random.randint(840, 1090); cy = random.randint(1040, 1200)
        blossom(d, cx, cy, 44, 14, [(226, 226, 210), (238, 236, 222)], 386 + i)
    # 梅粉残妆：远处一株残梅
    d.line([(180, 1620), (176, 1300)], fill=(84, 70, 56, 255), width=10)
    blossom(d, 176, 1280, 70, 14, [(214, 196, 190), (228, 216, 208)], 387)
    # 天棘：细藤爬墙出墙头
    random.seed(388)
    for k, x0 in enumerate((1180, 1240, 1290)):
        pts = [(x0, 1600), (x0 + 20, 1450), (x0 - 10, 1330), (x0 + 24, 1210), (x0 + 8, 1120), (x0 - 6, 1040)]
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=(118, 124, 78, 255), width=4)
        for i in range(len(pts) - 1):
            d.ellipse([pts[i + 1][0] - 8, pts[i + 1][1] - 4, pts[i + 1][0] + 8, pts[i + 1][1] + 4], fill=(132, 140, 88, 255))
    sp.caption(d, "春暮游小园", "〔宋〕王淇", ["一从梅粉褪残妆，", "涂抹新红上海棠。", "开到荼蘼花事了，", "丝丝天棘出莓墙。"],
               note="春暮游小园", ink=(50, 44, 34), sub=(88, 78, 60), rule=(146, 122, 78))
    return sp.save(img, os.path.join(OUT, "lesson038.png"))


def scene39():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (226, 232, 218)), (0.45, (214, 222, 200)), (0.72, (178, 190, 158)), (1.0, (96, 108, 82))])
    sp.ridges(d, 1010, [(980, (146, 160, 128), 28)])
    ground(d, 1100, (116, 140, 92), (92, 114, 74), seed=391)
    # 花如锦：地上层层花毯
    random.seed(392)
    for i in range(140):
        x = random.randint(60, 1300); y = random.randint(1120, 1660)
        c = random.choice([(206, 108, 118), (228, 162, 92), (196, 190, 120), (180, 132, 190)])
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=c)
    # 柳
    d.line([(280, 1640), (300, 1120), (330, 980)], fill=(74, 60, 46, 255), width=16)
    willow(d, 330, 1020, 1.3, 393)
    # 乔木
    d.line([(900, 1620), (920, 1080)], fill=(72, 58, 44, 255), width=16)
    for ex, ey, r in [(760, 940, 100), (1060, 900, 110), (920, 830, 96)]:
        d.line([(916, 1090), (ex, ey)], fill=(72, 58, 44, 255), width=8)
        blossom(d, ex, ey, r, 30, [(86, 108, 74), (100, 124, 84)], 394 + ex % 5)
    # 莺：掷柳迁乔，一只在飞、两只在枝
    bird(d, 560, 1010, (226, 190, 76), 1.0, up=True)
    bird(d, 660, 900, (226, 190, 76), 0.9, up=True)
    bird(d, 840, 960, (214, 176, 66), 0.8, up=False)
    sp.caption(d, "莺梭", "〔宋〕刘克庄", ["掷柳迁乔太有情，", "交交时作弄机声。", "洛阳三月花如锦，", "多少功夫织得成。"],
               note="莺梭 · 织锦", ink=(46, 52, 36), sub=(80, 88, 62), rule=(138, 128, 78))
    return sp.save(img, os.path.join(OUT, "lesson039.png"))


def scene40():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (150, 140, 120)), (0.55, (168, 154, 130)), (1.0, (112, 100, 84))])
    # 小窗：右侧开窗见光
    d.rectangle([880, 300, 1260, 860], fill=(214, 208, 186, 255))
    d.rectangle([900, 320, 1240, 840], fill=(230, 226, 204, 255))
    d.line([(1070, 320), (1070, 840)], fill=(120, 106, 88, 255), width=12)
    d.line([(900, 580), (1240, 580)], fill=(120, 106, 88, 255), width=12)
    d.rectangle([870, 290, 1270, 302], fill=(104, 88, 68, 255))
    d.rectangle([870, 858, 1270, 870], fill=(104, 88, 68, 255))
    # 读书人：背影，坐案后
    figure(d, 1040, 1010, 320, cloth=(88, 80, 66))
    # 书案
    d.rectangle([120, 900, 1220, 960], fill=(126, 92, 64, 255))
    d.rectangle([120, 960, 1220, 1000], fill=(100, 72, 50, 255))
    d.rectangle([200, 1000, 232, 1560], fill=(104, 76, 52, 255))
    d.rectangle([1110, 1000, 1142, 1560], fill=(104, 76, 52, 255))
    # 摊开的书
    d.polygon([(380, 890), (700, 890), (700, 940), (380, 940)], fill=(232, 226, 204, 255))
    d.line([(540, 890), (540, 940)], fill=(180, 168, 140, 255), width=4)
    random.seed(401)
    for i in range(9):
        y = 900 + i * 4
        d.line([(400, y), (520, y)], fill=(150, 146, 128, 130), width=2)
        d.line([(560, y), (680, y)], fill=(150, 146, 128, 130), width=2)
    # 砚池
    d.ellipse([726, 880, 836, 940], fill=(56, 56, 56, 255))
    d.ellipse([744, 892, 818, 928], fill=(32, 34, 36, 255))
    # 瓦雀两只
    bird(d, 300, 870, (128, 100, 74), 0.9, up=False)
    bird(d, 340, 872, (118, 92, 68), 0.8, up=False)
    # 杨花点点入砚
    random.seed(402)
    for i in range(40):
        x = random.randint(600, 1000); y = random.randint(700, 940)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(238, 236, 220, 200))
    for i in range(6):
        x = random.randint(755, 805); y = random.randint(898, 922)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(244, 242, 228, 235))
    sp.caption(d, "暮春即事", "〔宋〕叶采", ["双双瓦雀行书案，", "点点杨花入砚池。", "闲坐小窗读周易，", "不知春去几多时。"],
               note="暮春 · 读易", ink=(58, 48, 36), sub=(96, 84, 66), rule=(150, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson040.png"))


def scene41():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 56)), (0.42, (56, 58, 72)), (0.64, (86, 78, 66)), (1.0, (26, 28, 34))])
    sp.stars(d, ymax=700, n=44, seed=411)
    sp.moon(d, 1000, 320, 58)
    ground(d, 1180, (44, 48, 50), (32, 36, 38), seed=412)
    # 蚕房：左，暖灯
    d.rectangle([80, 620, 520, 1180], fill=(66, 54, 46, 255))
    d.rectangle([100, 640, 330, 1160], fill=(126, 96, 66, 255))
    d.rectangle([96, 600, 340, 630], fill=(48, 40, 34, 255))
    sp.glow(d, 215, 900, 90, layers=7, a0=6, a_step=2, grow=26, color=(255, 186, 104))
    # 蚕箔四层
    for i in range(4):
        y = 760 + i * 74
        d.rectangle([130, y, 300, y + 16], fill=(160, 136, 96, 255))
        random.seed(413 + i)
        for k in range(10):
            x = random.randint(140, 290)
            d.ellipse([x - 7, y - 10, x + 7, y + 2], fill=(212, 206, 178, 210))
    # 蚕妇：起视
    figure(d, 420, 1200, 300, cloth=(112, 96, 84))
    # 楼头：右远，灯火歌舞
    tower(d, 1080, 1180, 200, 300, wall=(84, 64, 56), roof=(44, 36, 32))
    lantern_row(d, [980], [1010, 1150], warm=(255, 196, 104))
    sp.glow(d, 1010, 980, 40, layers=5, a0=5, a_step=2, grow=14, color=(255, 190, 100))
    sp.glow(d, 1150, 980, 40, layers=5, a0=5, a_step=2, grow=14, color=(255, 190, 100))
    # 杨柳月：窗外柳
    willow(d, 620, 1200, 1.0, 414)
    random.seed(415)
    for i in range(26):
        x = random.randint(380, 1180); y = random.randint(1080, 1500)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(60, 66, 62, 180))
    sp.caption(d, "蚕妇吟", "〔宋〕谢枋得", ["子规啼彻四更时，", "起视蚕稠怕叶稀。", "不信楼头杨柳月，", "玉人歌舞未曾归。"],
               note="蚕妇 · 四更", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson041.png"))


def scene42():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 50)), (0.5, (40, 44, 56)), (1.0, (28, 28, 32))])
    # 窗外：月与梅
    d.rectangle([760, 260, 1240, 900], fill=(30, 38, 56, 255))
    sp.moon(d, 1080, 420, 62)
    d.line([(700, 900), (660, 640), (620, 470)], fill=(52, 44, 38, 255), width=12)
    for ex, ey in [(560, 520), (700, 500), (640, 400), (750, 430)]:
        d.line([(662, 560), (ex, ey)], fill=(52, 44, 38, 255), width=5)
        blossom(d, ex, ey, 46, 10, [(214, 208, 196), (232, 226, 212)], 421 + ex % 9)
    d.line([(760, 260), (760, 900)], fill=(72, 60, 48, 255), width=14)
    d.line([(760, 560), (1240, 560)], fill=(72, 60, 48, 255), width=12)
    d.rectangle([744, 248, 1256, 260], fill=(72, 60, 48, 255))
    # 屋内：竹炉与火
    d.rectangle([160, 1180, 520, 1560], fill=(58, 52, 44, 255))
    d.ellipse([200, 1140, 480, 1250], fill=(96, 100, 78, 255))
    sp.glow(d, 340, 1210, 120, layers=8, a0=8, a_step=2, grow=30, color=(255, 152, 92))
    d.ellipse([300, 1170, 380, 1230], fill=(244, 146, 82, 255))
    d.ellipse([322, 1186, 358, 1216], fill=(255, 206, 130, 255))
    # 汤沸：壶
    d.ellipse([250, 1070, 430, 1160], fill=(120, 120, 112, 255))
    d.line([(340, 1070), (340, 1020)], fill=(120, 120, 112, 255), width=10)
    d.line([(430, 1110), (500, 1090)], fill=(120, 120, 112, 255), width=8)
    random.seed(422)
    for i in range(14):
        x = random.randint(300, 390); y = random.randint(960, 1040)
        d.ellipse([x - 6, y - 5, x + 6, y + 5], fill=(224, 228, 222, 60))
    # 茶盏两只
    for cx in (600, 690):
        d.ellipse([cx - 46, 1180, cx + 46, 1218], fill=(210, 204, 180, 255))
        d.ellipse([cx - 30, 1170, cx + 30, 1192], fill=(146, 128, 92, 210))
    # 客与主
    figure(d, 860, 1500, 250, cloth=(66, 70, 84))
    figure(d, 1060, 1500, 250, cloth=(78, 64, 54))
    sp.caption(d, "寒夜", "〔宋〕杜耒", ["寒夜客来茶当酒，", "竹炉汤沸火初红。", "寻常一样窗前月，", "才有梅花便不同。"],
               note="寒夜 · 梅月", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson042.png"))


def scene43():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (208, 216, 200)), (0.45, (192, 202, 182)), (0.72, (148, 162, 132)), (1.0, (78, 92, 72))])
    d.polygon([(0, 1240), (240, 900), (620, 740), (1000, 860), (1328, 1120), (1328, 1780), (0, 1780)], fill=(96, 116, 88, 255))
    d.polygon([(0, 1400), (360, 1150), (760, 1080), (1120, 1220), (1328, 1360), (1328, 1780), (0, 1780)], fill=(110, 130, 96, 255))
    # 竹（在院墙之后）
    for bx in (740, 800, 1000, 1050):
        d.line([(bx, 1060), (bx + 6, 700)], fill=(104, 128, 78, 255), width=8)
        for k in range(5):
            y = 740 + k * 58
            d.line([(bx + 4, y), (bx - 26, y - 24)], fill=(118, 142, 86, 255), width=4)
            d.line([(bx + 4, y), (bx + 32, y - 22)], fill=(118, 142, 86, 255), width=4)
    # 竹院：短墙与门
    d.rectangle([700, 960, 1090, 1050], fill=(138, 120, 96, 255))
    d.rectangle([700, 938, 1090, 962], fill=(96, 82, 64, 255))
    d.rectangle([848, 918, 948, 1050], fill=(72, 60, 46, 255))
    d.line([(700, 1000), (1090, 1000)], fill=(126, 108, 86, 160), width=3)
    # 山径曲折
    for i in range(7):
        x0 = 200 + i * 96
        y0 = 1700 - i * 96
        d.line([(x0, y0), (x0 + 96, y0 - 60)], fill=(186, 170, 134, 255), width=14)
        d.line([(x0 + 96, y0 - 60), (x0 + 96, y0 - 96)], fill=(186, 170, 134, 255), width=14)
    # 僧与客
    figure(d, 890, 1140, 250, cloth=(150, 138, 116))
    figure(d, 975, 1160, 270, cloth=(84, 80, 74))
    sp.grass(d, 120, 900, 1660, slope=0.01, col=(104, 128, 80, 210))
    sp.caption(d, "登山", "〔唐〕李涉", ["终日昏昏醉梦间，", "忽闻春尽强登山。", "因过竹院逢僧话，", "偷得浮生半日闲。"],
               note="登山 · 竹院", ink=(46, 52, 38), sub=(84, 90, 66), rule=(140, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson043.png"))


def scene44():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (226, 218, 202)), (0.45, (216, 206, 184)), (0.72, (176, 168, 140)), (1.0, (96, 92, 76))])
    ground(d, 1280, (124, 128, 96), (100, 104, 78), seed=441)
    # 争芳菲：几种花树，红紫各斗
    trees = [(260, (196, 84, 96), 300, 110, 442), (600, (176, 106, 176), 340, 120, 443),
             (950, (214, 132, 96), 280, 100, 444), (1220, (150, 96, 168), 240, 90, 445)]
    for bx, col, h, r, sd in trees:
        d.line([(bx, 1600), (bx + 8, 1600 - h)], fill=(76, 60, 46, 255), width=13)
        for k in range(3):
            ex = bx + (k - 1) * 90; ey = 1600 - h - 40 + k * 30
            d.line([(bx + 8, 1600 - h + 20), (ex, ey)], fill=(76, 60, 46, 255), width=6)
            blossom(d, ex, ey, r * 0.7, 26, [col, tuple(min(255, c + 26) for c in col)], sd + k)
    # 杨花榆荚：漫天作雪
    random.seed(446)
    for i in range(240):
        x = random.randint(0, 1328); y = random.randint(120, 1660)
        s = random.randint(3, 7)
        d.ellipse([x - s, y - s + 2, x + s, y + s - 2], fill=(242, 240, 228, random.randint(90, 190)))
    for i in range(60):
        x = random.randint(60, 1280); y = random.randint(1300, 1700)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(238, 236, 222, 210))
    sp.caption(d, "晚春", "〔唐〕韩愈", ["草树知春不久归，", "百般红紫斗芳菲。", "杨花榆荚无才思，", "惟解漫天作雪飞。"],
               note="晚春 · 雪飞", ink=(48, 42, 34), sub=(86, 78, 62), rule=(148, 124, 80))
    return sp.save(img, os.path.join(OUT, "lesson044.png"))


def scene45():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (176, 166, 146)), (0.5, (156, 146, 126)), (1.0, (92, 86, 72))])
    # 窗：园中花开，人却不看
    d.rectangle([380, 320, 1120, 980], fill=(206, 200, 178, 255))
    d.rectangle([400, 340, 1100, 960], fill=(216, 218, 200, 255))
    sp.ridges(d, 760, [(740, (150, 168, 142), 22)])
    d.rectangle([400, 780, 1100, 960], fill=(140, 158, 112, 255))
    d.line([(400, 780), (1100, 780)], fill=(126, 146, 100, 255), width=6)
    for bx in (500, 760, 1000):
        d.line([(bx, 960), (bx + 4, 800)], fill=(94, 76, 56, 255), width=8)
        blossom(d, bx + 4, 790, 60, 22, [(206, 120, 122), (226, 160, 148)], 452 + bx % 9)
    random.seed(453)
    for i in range(22):
        x = random.randint(430, 1080); y = random.randint(790, 950)
        c = random.choice([(210, 132, 128), (226, 168, 120), (198, 148, 180)])
        d.ellipse([x - 8, y - 6, x + 8, y + 6], fill=c)
    d.line([(740, 340), (740, 960)], fill=(120, 106, 86, 255), width=10)
    d.line([(400, 650), (1100, 650)], fill=(120, 106, 86, 255), width=10)
    d.rectangle([364, 306, 1136, 322], fill=(104, 90, 72, 255))
    # 空椅
    d.rectangle([170, 1040, 380, 1072], fill=(126, 96, 68, 255))
    d.rectangle([180, 1072, 206, 1360], fill=(112, 86, 62, 255))
    d.rectangle([344, 1072, 370, 1360], fill=(112, 86, 62, 255))
    d.rectangle([170, 900, 194, 1040], fill=(126, 96, 68, 255))
    d.rectangle([170, 900, 380, 926], fill=(136, 104, 74, 255))
    d.rectangle([172, 926, 378, 1000], fill=(118, 90, 64, 255))
    # 人：低头，不看花
    figure(d, 600, 1620, 330, cloth=(96, 88, 76))
    random.seed(454)
    for i in range(16):
        x = random.randint(480, 760); y = random.randint(1540, 1680)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(212, 150, 146, 210))
    sp.caption(d, "伤春", "〔宋〕杨万里", ["准拟今春乐事浓，", "依然枉却一东风。", "年年不带看花眼，", "不是愁中即病中。"],
               note="伤春 · 无眼", ink=(56, 48, 38), sub=(94, 84, 66), rule=(150, 126, 82))
    return sp.save(img, os.path.join(OUT, "lesson045.png"))


def scene46():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (28, 36, 58)), (0.4, (58, 62, 74)), (0.62, (88, 80, 68)), (1.0, (28, 30, 34))])
    sp.stars(d, ymax=660, n=40, seed=461)
    sp.moon(d, 300, 320, 54)
    ground(d, 1180, (46, 50, 50), (34, 38, 38), seed=462)
    # 小檐：屋角
    d.polygon([(700, 700), (1328, 640), (1328, 760), (700, 800)], fill=(54, 44, 38, 255))
    d.polygon([(700, 800), (1328, 760), (1328, 980), (700, 1010)], fill=(70, 56, 46, 255))
    d.rectangle([760, 1010, 1328, 1180], fill=(62, 50, 42, 255))
    # 檐下燕两只
    swallow(d, 900, 860, 1.0, col=(212, 206, 190))
    swallow(d, 1060, 830, 0.9, col=(204, 198, 182))
    # 残花：落了又开
    d.line([(420, 1620), (400, 1200)], fill=(56, 48, 42, 255), width=14)
    for ex, ey in [(300, 1120), (500, 1100), (400, 1020)]:
        d.line([(404, 1210), (ex, ey)], fill=(56, 48, 42, 255), width=6)
        blossom(d, ex, ey, 70, 22, [(198, 96, 106), (216, 130, 128)], 463 + ex % 7)
    # 子规：栖枝啼
    bird(d, 620, 1080, (150, 146, 160), 0.8, up=False)
    random.seed(464)
    for i in range(20):
        x = random.randint(160, 760); y = random.randint(1300, 1620)
        d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(206, 148, 144, 180))
    sp.caption(d, "送春", "〔宋〕王令", ["三月残花落更开，", "小檐日日燕飞来。", "子规夜半犹啼血，", "不信东风唤不回。"],
               note="送春 · 啼血", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson046.png"))


def scene47():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (24, 30, 50)), (0.5, (44, 44, 52)), (1.0, (26, 26, 30))])
    # 窗外晓钟楼与残月
    d.rectangle([820, 260, 1240, 900], fill=(32, 40, 58, 255))
    sp.moon(d, 1130, 380, 52)
    tower(d, 930, 900, 150, 260, wall=(70, 58, 50), roof=(40, 34, 30))
    d.line([(820, 260), (820, 900)], fill=(68, 56, 44, 255), width=12)
    d.line([(820, 260), (1240, 260)], fill=(68, 56, 44, 255), width=12)
    # 案与烛
    d.rectangle([160, 1080, 760, 1130], fill=(104, 76, 52, 255))
    d.rectangle([200, 1130, 232, 1500], fill=(92, 68, 48, 255))
    d.rectangle([690, 1130, 722, 1500], fill=(92, 68, 48, 255))
    candle(d, 300, 1080, 110, wax=(200, 172, 116), flame=(255, 196, 116))
    sp.glow(d, 300, 1010, 90, layers=7, a0=6, a_step=2, grow=28, color=(255, 186, 110))
    # 共君不须睡：两人对坐
    figure(d, 500, 1180, 280, cloth=(72, 74, 86))
    figure(d, 620, 1190, 260, cloth=(88, 76, 62))
    # 残花一盆
    d.rectangle([400, 1040, 470, 1080], fill=(122, 96, 68, 255))
    blossom(d, 434, 1010, 40, 12, [(198, 104, 110), (214, 138, 134)], 471)
    sp.caption(d, "三月晦日送春", "〔唐〕贾岛", ["三月正当三十日，", "风光别我苦吟身。", "共君今夜不须睡，", "未到晓钟犹是春。"],
               note="晦日 · 守春", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson047.png"))


def scene48():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (200, 214, 220)), (0.4, (206, 214, 208)), (0.7, (170, 184, 170)), (1.0, (94, 106, 90))])
    sp.glow(d, 1210, 300, 96, layers=8, a0=5, a_step=2, grow=28, color=(255, 216, 152))
    d.polygon([(0, 1120), (200, 860), (560, 760), (880, 820), (1120, 900), (1328, 1020), (1328, 1780), (0, 1780)], fill=(104, 128, 108, 255))
    d.polygon([(0, 1180), (300, 1020), (700, 960), (1050, 1010), (1328, 1100), (1328, 1780), (0, 1780)], fill=(122, 146, 116, 255))
    ground(d, 1200, (136, 152, 106), (112, 128, 88), seed=481)
    # 残雨初歇
    random.seed(482)
    for i in range(16):
        x = random.randint(120, 1300); y = random.randint(320, 900)
        d.line([(x, y), (x - 4, y + 16)], fill=(222, 232, 232, 80), width=2)
    for bx in (520, 720, 920, 1120):
        d.line([(bx, 1680), (bx + 8, 1360)], fill=(104, 124, 72, 255), width=12)
        d.line([(bx + 8, 1490), (bx - 34, 1460)], fill=(112, 132, 78, 255), width=5)
        d.line([(bx + 8, 1440), (bx + 52, 1412)], fill=(112, 132, 78, 255), width=5)
        cx, cy = bx + 40, 1310
        for k in range(12):
            a = k * 30
            px = cx + int(52 * math.cos(math.radians(a)))
            py = cy + int(52 * math.sin(math.radians(a)))
            d.ellipse([px - 14, py - 9, px + 14, py + 9], fill=(214, 178, 66, 255))
        d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(150, 108, 56, 255))
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(118, 84, 46, 255))
    sp.caption(d, "客中初夏", "〔宋〕司马光", ["四月清和雨乍晴，", "南山当户转分明。", "更无柳絮因风起，", "惟有葵花向日倾。"],
               note="初夏 · 葵花", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson048.png"))

def scene49():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 54)), (0.4, (54, 58, 70)), (0.62, (78, 72, 64)), (1.0, (24, 26, 32))])
    sp.stars(d, ymax=520, n=24, seed=491)
    ground(d, 1240, (40, 46, 46), (30, 34, 34), seed=492)
    # 池与蛙
    d.ellipse([640, 1200, 1328, 1420], fill=(52, 62, 60, 255))
    d.ellipse([660, 1212, 1316, 1404], fill=(40, 52, 52, 255))
    for x, y in [(760, 1300), (900, 1330), (1080, 1290), (1220, 1350)]:
        frog(d, x, y, 1.6, col=(88, 116, 72))
    sp.grass(d, 620, 1328, 1440, slope=0.01, col=(76, 96, 62, 220))
    # 室外雨：黄梅雨
    random.seed(493)
    for i in range(220):
        x = random.randint(-100, 1328); y = random.randint(80, 1000); L = random.randint(40, 90)
        d.line([(x, y), (x - 14, y + L)], fill=(206, 214, 214, 46), width=3)
    # 屋内：窗、案、灯、棋
    d.rectangle([60, 640, 560, 1180], fill=(54, 48, 42, 255))
    d.rectangle([90, 664, 530, 1156], fill=(92, 84, 70, 255))
    d.rectangle([86, 628, 540, 646], fill=(40, 36, 32, 255))
    d.line([(310, 664), (310, 1156)], fill=(66, 58, 50, 255), width=10)
    d.line([(90, 910), (530, 910)], fill=(66, 58, 50, 255), width=10)
    # 案
    d.rectangle([60, 1180, 560, 1220], fill=(96, 70, 50, 255))
    d.rectangle([90, 1220, 118, 1560], fill=(84, 62, 44, 255))
    d.rectangle([500, 1220, 528, 1560], fill=(84, 62, 44, 255))
    # 棋盘与棋子
    d.polygon([(176, 1116), (466, 1108), (466, 1176), (176, 1180)], fill=(196, 178, 138, 255))
    random.seed(494)
    for i in range(14):
        x = random.randint(200, 450); y = random.randint(1124, 1166)
        d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(48, 48, 52, 255) if i % 2 else (238, 232, 214, 255))
    # 灯与灯花
    candle(d, 320, 1104, 120, wax=(198, 172, 120), flame=(255, 198, 120))
    sp.glow(d, 320, 990, 110, layers=8, a0=7, a_step=2, grow=30, color=(255, 190, 110))
    random.seed(495)
    for i in range(7):
        x = random.randint(250, 400); y = random.randint(1040, 1130)
        d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=(206, 120, 76, 180))
    sp.caption(d, "有约", "〔宋〕赵师秀", ["黄梅时节家家雨，", "青草池塘处处蛙。", "有约不来过夜半，", "闲敲棋子落灯花。"],
               note="有约 · 灯花", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson049.png"))


def scene50():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 226, 208)), (0.45, (214, 216, 194)), (0.72, (176, 186, 152)), (1.0, (96, 108, 84))])
    # 窗与芭蕉：分绿与窗纱
    d.rectangle([720, 300, 1240, 1120], fill=(224, 222, 202, 255))
    d.rectangle([742, 322, 1218, 1098], fill=(232, 232, 212, 255))
    d.line([(980, 322), (980, 1098)], fill=(150, 136, 110, 255), width=12)
    d.line([(742, 710), (1218, 710)], fill=(150, 136, 110, 255), width=12)
    d.rectangle([706, 286, 1254, 302], fill=(126, 110, 86, 255))
    # 芭蕉叶：宽叶一角压窗
    for ex, ey, w, h in [(1120, 300, 190, 340), (1240, 470, 170, 330)]:
        d.line([(1238, 300), (ex, ey - h * 0.30)], fill=(96, 120, 78, 255), width=10)
        d.polygon([(ex - w, ey + 40), (ex - 60, ey - h * 0.30), (ex + 20, ey - h * 0.34), (ex + w, ey + 60), (ex, ey + h * 0.26)], fill=(92, 126, 76, 255))
        d.line([(ex, ey + h * 0.26), (ex + 4, ey - h * 0.30)], fill=(118, 152, 92, 255), width=5)
        for k in range(6):
            d.line([(ex + 4, ey - h * 0.30 + k * 46), (ex + 4 + 58, ey - h * 0.30 + k * 46 + 20)], fill=(112, 146, 86, 255), width=3)
            d.line([(ex + 4, ey - h * 0.30 + k * 46), (ex + 4 - 58, ey - h * 0.30 + k * 46 + 20)], fill=(112, 146, 86, 255), width=3)
    # 地面
    ground(d, 1240, (120, 140, 96), (98, 116, 80), seed=501)
    # 梅子一盘
    d.ellipse([150, 1290, 400, 1354], fill=(190, 172, 134, 255))
    for x in (210, 260, 310, 355):
        d.ellipse([x - 26, 1232, x + 26, 1286], fill=(226, 200, 106, 255))
        d.ellipse([x - 10, 1238, x - 2, 1248], fill=(244, 226, 150, 160))
    # 儿童捉柳花（背影）
    figure(d, 520, 1560, 320, cloth=(150, 100, 90), child=True)
    d.line([(566, 1330), (660, 1210)], fill=(160, 130, 96, 255), width=8)
    d.ellipse([628, 1176, 700, 1232], fill=(198, 188, 162, 110))
    # 柳与飘絮
    willow(d, 120, 1620, 1.1, 502, col=(156, 174, 100))
    random.seed(503)
    for i in range(46):
        x = random.randint(60, 1300); y = random.randint(1100, 1660)
        d.ellipse([x - 6, y - 5, x + 6, y + 5], fill=(244, 242, 232, 170))
    sp.caption(d, "闲居初夏午睡起", "〔宋〕杨万里", ["梅子留酸软齿牙，", "芭蕉分绿与窗纱。", "日长睡起无情思，", "闲看儿童捉柳花。"],
               note="初夏 · 捉柳花", ink=(48, 56, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson050.png"))


def scene51():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 226, 222)), (0.42, (210, 220, 210)), (0.68, (176, 190, 168)), (1.0, (96, 112, 88))])
    sp.ridges(d, 1020, [(980, (140, 158, 132), 26), (900, (124, 144, 122), 22)])
    ground(d, 1130, (110, 134, 88), (88, 112, 74), seed=511)
    # 小溪
    d.polygon([(0, 1440), (420, 1320), (760, 1400), (760, 1700), (0, 1700)], fill=(96, 118, 118, 255))
    d.polygon([(0, 1460), (410, 1350), (740, 1420), (740, 1660), (0, 1660)], fill=(72, 96, 100, 255))
    random.seed(512)
    for i in range(18):
        x = random.randint(40, 700); y = random.randint(1400, 1620)
        d.ellipse([x - 16, y - 4, x + 16, y + 4], fill=(150, 172, 172, 60))
    # 小舟到溪尽头
    sp.boat(d, 560, 1430, (64, 50, 40), (92, 70, 50), (44, 46, 44))
    # 山路入绿阴
    d.polygon([(760, 1780), (900, 1500), (1150, 1180), (1328, 1080), (1328, 1780)], fill=(126, 140, 96, 255))
    d.line([(760, 1740), (920, 1480), (1160, 1180), (1320, 1100)], fill=(196, 180, 140, 255), width=20)
    # 绿阴：高树
    for bx, by, h, r, sd in [(940, 1620, 340, 130, 513), (1180, 1660, 300, 118, 514)]:
        d.line([(bx, by), (bx + 6, by - h)], fill=(66, 54, 40, 255), width=14)
        blossom(d, bx + 6, by - h - 10, r, 34, [(84, 112, 74), (98, 130, 84)], sd)
    # 黄鹂四五声
    for x, y in [(980, 1140), (1090, 1220), (1230, 1180)]:
        bird(d, x, y, (222, 190, 72), 0.9, up=True)
    sp.caption(d, "三衢道中", "〔宋〕曾几", ["梅子黄时日日晴，", "小溪泛尽却山行。", "绿阴不减来时路，", "添得黄鹂四五声。"],
               note="三衢 · 黄鹂", ink=(46, 54, 40), sub=(82, 92, 68), rule=(136, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson051.png"))


def scene52():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 214, 174)), (0.38, (238, 196, 158)), (0.66, (206, 156, 126)), (1.0, (92, 74, 66))])
    sp.glow(d, 1080, 700, 120, layers=8, a0=5, a_step=2, grow=34, color=(255, 190, 120))
    sp.ridges(d, 1080, [(1040, (170, 138, 120), 24)])
    ground(d, 1240, (126, 120, 92), (102, 98, 76), seed=521)
    # 竹摇清影罩幽窗
    d.rectangle([120, 520, 780, 1320], fill=(150, 138, 116, 255))
    d.rectangle([144, 544, 756, 1296], fill=(214, 208, 188, 255))
    d.line([(450, 544), (450, 1296)], fill=(140, 126, 104, 255), width=12)
    d.line([(144, 920), (756, 920)], fill=(140, 126, 104, 255), width=12)
    d.rectangle([108, 506, 792, 522], fill=(120, 106, 86, 255))
    random.seed(522)
    for i in range(28):
        x = random.randint(150, 740); y = random.randint(550, 1280)
        d.line([(x, y), (x + 90, y + 46)], fill=(88, 108, 82, 26), width=16)
        d.line([(x + 70, y), (x + 150, y + 40)], fill=(88, 108, 82, 20), width=10)
    for bx in (1080, 1140, 1210):
        d.line([(bx, 1400), (bx + 6, 820)], fill=(92, 110, 84, 255), width=8)
        for k in range(5):
            y = 880 + k * 92
            d.line([(bx + 6, y), (bx + 46, y + 26)], fill=(106, 126, 92, 255), width=4)
            d.line([(bx + 6, y - 40), (bx - 40, y - 12)], fill=(106, 126, 92, 255), width=4)
    # 两两时禽噪夕阳
    for x, y in [(900, 620), (960, 640), (1010, 700), (1070, 710)]:
        bird(d, x, y, (86, 70, 60), 0.85, up=False)
    # 海棠谢、柳絮尽
    d.line([(840, 1620), (850, 1320)], fill=(80, 62, 46, 255), width=12)
    blossom(d, 852, 1300, 90, 10, [(196, 148, 140), (212, 172, 162)], 523)
    random.seed(524)
    for i in range(28):
        x = random.randint(760, 1300); y = random.randint(1280, 1680)
        d.ellipse([x - 6, y - 4, x + 6, y + 4], fill=(208, 154, 148, 180))
    sp.caption(d, "即景", "〔宋〕朱淑真", ["竹摇清影罩幽窗，", "两两时禽噪夕阳。", "谢却海棠飞尽絮，", "困人天气日初长。"],
               note="即景 · 日长", ink=(58, 44, 34), sub=(96, 76, 58), rule=(158, 120, 76))
    return sp.save(img, os.path.join(OUT, "lesson052.png"))


def scene53():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 216, 208)), (0.42, (200, 208, 194)), (0.68, (170, 182, 156)), (1.0, (94, 108, 86))])
    ground(d, 1180, (124, 146, 98), (100, 122, 82), seed=531)
    # 池塘：水浅深
    d.ellipse([120, 1200, 1000, 1560], fill=(136, 150, 118, 255))
    d.ellipse([140, 1214, 980, 1544], fill=(92, 114, 110, 255))
    d.ellipse([420, 1280, 900, 1500], fill=(74, 98, 98, 255))
    # 乳鸭
    for x, y, sc in [(300, 1330, 1.0), (400, 1400, 0.8), (560, 1300, 0.9)]:
        d.ellipse([x - int(34 * sc), y - int(24 * sc), x + int(34 * sc), y + int(24 * sc)], fill=(234, 228, 206, 255))
        d.ellipse([x + int(20 * sc), y - int(46 * sc), x + int(46 * sc), y - int(18 * sc)], fill=(238, 232, 210, 255))
        d.line([(x + int(44 * sc), y - int(34 * sc)), (x + int(58 * sc), y - int(30 * sc))], fill=(214, 160, 84, 255), width=4)
    # 枇杷一树金
    d.line([(1160, 1620), (1170, 1060)], fill=(72, 56, 42, 255), width=14)
    for ex, ey in [(1060, 980), (1270, 1000), (1160, 900)]:
        d.line([(1170, 1080), (ex, ey)], fill=(72, 56, 42, 255), width=7)
        blossom(d, ex, ey, 108, 40, [(86, 116, 74), (100, 132, 82)], 532 + ex % 7)
    random.seed(535)
    for i in range(34):
        x = random.randint(980, 1310); y = random.randint(880, 1140)
        d.ellipse([x - 13, y - 11, x + 13, y + 11], fill=(234, 186, 66, 255))
        d.ellipse([x - 4, y - 5, x + 2, y - 1], fill=(252, 224, 150, 190))
    # 东园载酒
    d.line([(520, 1560), (520, 1490)], fill=(150, 130, 96, 255), width=8)
    d.ellipse([470, 1420, 570, 1500], fill=(120, 118, 108, 255))
    d.line([(570, 1440), (610, 1420)], fill=(120, 118, 108, 255), width=7)
    figure(d, 660, 1600, 260, cloth=(88, 84, 72))
    sp.caption(d, "初夏游张园", "〔宋〕戴复古", ["乳鸭池塘水浅深，", "熟梅天气半晴阴。", "东园载酒西园醉，", "摘尽枇杷一树金。"],
               note="张园 · 枇杷", ink=(46, 54, 38), sub=(84, 92, 66), rule=(138, 130, 78))
    return sp.save(img, os.path.join(OUT, "lesson053.png"))


def scene54():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 44, 62)), (0.36, (52, 68, 82)), (0.6, (92, 108, 106)), (1.0, (30, 40, 42))])
    sp.stars(d, ymax=520, n=36, seed=541)
    sp.moon(d, 320, 340, 62)
    # 十里水光
    sp.water(d, 980, deep=(48, 74, 84), band=(150, 176, 168, 10), ripple=(180, 204, 190, 22))
    sp.ridges(d, 990, [(960, (44, 62, 66), 26)])
    # 芰荷：十里
    random.seed(542)
    for i in range(60):
        x = random.randint(60, 1300); y = random.randint(1030, 1240)
        d.ellipse([x - 30, y - 9, x + 30, y + 9], fill=(62, 88, 70, 210))
    for i in range(14):
        x = random.randint(100, 1260); y = random.randint(1010, 1200)
        d.ellipse([x - 9, y - 20, x + 9, y - 2], fill=(214, 178, 190, 235))
    # 南楼：楼台与栏
    d.rectangle([120, 760, 620, 1180], fill=(56, 48, 44, 255))
    d.polygon([(80, 780), (660, 780), (620, 700), (140, 700)], fill=(38, 34, 32, 255))
    d.rectangle([120, 760, 620, 790], fill=(78, 64, 54, 255))
    for i in range(6):
        x = 150 + i * 80
        d.rectangle([x, 790, x + 12, 1180], fill=(46, 40, 38, 255))
    d.rectangle([120, 1080, 620, 1100], fill=(96, 78, 60, 255))
    # 窗内暖光
    d.rectangle([220, 860, 400, 1030], fill=(150, 124, 84, 255))
    sp.glow(d, 310, 940, 70, layers=6, a0=5, a_step=2, grow=22, color=(255, 200, 130))
    # 凭栏人：背影
    figure(d, 560, 1084, 290, cloth=(72, 74, 84))
    sp.caption(d, "鄂州南楼书事", "〔宋〕黄庭坚", ["四顾山光接水光，", "凭栏十里芰荷香。", "清风明月无人管，", "并作南楼一味凉。"],
               note="南楼 · 一味凉", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson054.png"))


def cow(d, cx, cy, s=1.0, col=(154, 138, 120), horn=(212, 196, 158)):
    """平涂水牛（朝左）：身、四腿、颈、头、角、尾。cy 为蹄底。"""
    bw, bh = 240 * s, 118 * s
    # 身
    d.ellipse([cx - bw / 2, cy - bh - 96 * s, cx + bw / 2, cy - 96 * s + bh * 0.6], fill=col + (255,))
    d.rectangle([cx - bw / 2 + 18 * s, cy - 118 * s, cx + bw / 2 - 18 * s, cy - 50 * s], fill=col + (255,))
    # 四腿
    for lx in (cx - bw / 2 + 34 * s, cx - bw / 2 + 86 * s, cx + bw / 2 - 86 * s, cx + bw / 2 - 34 * s):
        d.rectangle([lx - 13 * s, cy - 110 * s, lx + 13 * s, cy], fill=(col[0] - 24, col[1] - 24, col[2] - 22, 255))
        d.rectangle([lx - 13 * s, cy - 8 * s, lx + 13 * s, cy], fill=(64, 58, 52, 255))
    # 颈：从肩斜上
    d.polygon([(cx - bw / 2 + 40 * s, cy - 190 * s), (cx - bw / 2 - 90 * s, cy - 210 * s),
               (cx - bw / 2 - 96 * s, cy - 150 * s), (cx - bw / 2 + 46 * s, cy - 120 * s)], fill=col + (255,))
    # 头
    d.ellipse([cx - bw / 2 - 168 * s, cy - 226 * s, cx - bw / 2 - 56 * s, cy - 140 * s], fill=col + (255,))
    # 口鼻
    d.ellipse([cx - bw / 2 - 176 * s, cy - 182 * s, cx - bw / 2 - 128 * s, cy - 148 * s], fill=(178, 156, 136, 255))
    d.ellipse([cx - bw / 2 - 166 * s, cy - 176 * s, cx - bw / 2 - 154 * s, cy - 164 * s], fill=(60, 54, 48, 255))
    # 角
    d.line([(cx - bw / 2 - 150 * s, cy - 222 * s), (cx - bw / 2 - 194 * s, cy - 246 * s)], fill=horn + (255,), width=int(8 * s))
    d.line([(cx - bw / 2 - 78 * s, cy - 224 * s), (cx - bw / 2 - 52 * s, cy - 258 * s)], fill=horn + (255,), width=int(8 * s))
    # 耳
    d.ellipse([cx - bw / 2 - 118 * s, cy - 236 * s, cx - bw / 2 - 86 * s, cy - 208 * s], fill=(col[0] - 10, col[1] - 10, col[2] - 12, 255))
    # 眼
    d.ellipse([cx - bw / 2 - 116 * s, cy - 204 * s, cx - bw / 2 - 100 * s, cy - 188 * s], fill=(48, 42, 36, 255))
    # 尾
    d.line([(cx + bw / 2 - 4 * s, cy - 170 * s), (cx + bw / 2 + 26 * s, cy - 70 * s)], fill=(col[0] - 24, col[1] - 24, col[2] - 22, 255), width=int(6 * s))
    d.ellipse([cx + bw / 2 + 18 * s, cy - 78 * s, cx + bw / 2 + 38 * s, cy - 48 * s], fill=(92, 84, 72, 255))


def scene55():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (212, 222, 206)), (0.42, (200, 212, 194)), (0.66, (162, 176, 152)), (1.0, (88, 104, 82))])
    ground(d, 1080, (118, 140, 96), (96, 118, 82), seed=551)
    # 池塘：楼台倒影
    d.ellipse([180, 1180, 1180, 1600], fill=(136, 152, 118, 255))
    d.ellipse([204, 1196, 1156, 1582], fill=(88, 112, 106, 255))
    # 倒影：楼台
    # 倒影：影入池塘，比水暗
    d.polygon([(470, 1186), (850, 1186), (800, 1252), (520, 1252)], fill=(30, 40, 44, 200))
    d.rectangle([500, 1192, 820, 1300], fill=(58, 70, 66, 190))
    for x in (546, 670, 786):
        d.rectangle([x, 1192, x + 22, 1300], fill=(44, 54, 52, 200))
    d.rectangle([606, 1150, 714, 1188], fill=(70, 80, 74, 120))
    # 楼台
    d.rectangle([430, 860, 890, 1180], fill=(154, 138, 112, 255))
    d.polygon([(400, 880), (920, 880), (860, 800), (460, 800)], fill=(90, 78, 64, 255))
    d.rectangle([430, 860, 890, 890], fill=(112, 98, 80, 255))
    for x in (500, 640, 780):
        d.rectangle([x, 890, x + 26, 1180], fill=(132, 118, 96, 255))
    # 水精帘：亭前垂帘
    d.rectangle([560, 890, 760, 1000], fill=(212, 222, 214, 90))
    for i in range(26):
        x = 566 + i * 7
        d.line([(x, 892), (x + 3, 998)], fill=(228, 236, 226, 150), width=3)
    # 满架蔷薇
    # 蔷薇架：两柱三横
    for bx in (96, 380):
        d.line([(bx, 1560), (bx, 1000)], fill=(96, 78, 58, 255), width=9)
    for y in (1040, 1160, 1280, 1400):
        d.line([(96, y), (380, y)], fill=(108, 88, 64, 255), width=7)
    for i in range(6):
        x = 120 + i * 48
        d.line([(x, 1560), (x + 8, 1420)], fill=(104, 124, 82, 255), width=4)
    for cx, cy, r in [(140, 1080, 66), (250, 1150, 62), (330, 1240, 58), (170, 1330, 54), (280, 1390, 50)]:
        blossom(d, cx, cy, r, 18, [(198, 120, 140), (216, 152, 164), (232, 186, 196)], 552 + cx % 9)
    # 绿树阴浓
    d.line([(1120, 1640), (1140, 960)], fill=(64, 52, 40, 255), width=18)
    for ex, ey in [(1000, 900), (1240, 860)]:
        d.line([(1136, 1000), (ex, ey)], fill=(64, 52, 40, 255), width=8)
        blossom(d, ex, ey, 120, 36, [(82, 110, 72), (96, 128, 84)], 553 + ex % 7)
    sp.caption(d, "山亭夏日", "〔唐〕高骈", ["绿树阴浓夏日长，", "楼台倒影入池塘。", "水精帘动微风起，", "满架蔷薇一院香。"],
               note="山亭 · 蔷薇", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson055.png"))


def scene56():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 222, 200)), (0.44, (204, 214, 188)), (0.68, (166, 180, 150)), (1.0, (92, 106, 84))])
    # 远处田垄与耘者
    d.polygon([(0, 1180), (1328, 1100), (1328, 1320), (0, 1400)], fill=(126, 146, 100, 255))
    for i in range(9):
        d.line([(0, 1200 + i * 22), (1328, 1120 + i * 22)], fill=(108, 128, 86, 255), width=5)
    figure(d, 1020, 1180, 150, cloth=(82, 78, 70))
    figure(d, 1120, 1170, 140, cloth=(96, 84, 72))
    ground(d, 1370, (116, 138, 96), (96, 116, 80), seed=561)
    # 桑树阴
    d.line([(420, 1700), (440, 1000)], fill=(70, 56, 42, 255), width=22)
    for ex, ey, r in [(280, 860, 130), (600, 840, 140), (440, 740, 120)]:
        d.line([(436, 1040), (ex, ey)], fill=(70, 56, 42, 255), width=9)
        blossom(d, ex, ey, r, 38, [(84, 112, 72), (98, 132, 84), (72, 98, 66)], 562 + ex % 7)
    # 童孙学种瓜
    figure(d, 760, 1560, 260, cloth=(146, 102, 92), child=True)
    figure(d, 860, 1570, 250, cloth=(120, 132, 104), child=True)
    d.line([(790, 1420), (830, 1560)], fill=(150, 122, 88, 255), width=6)
    d.polygon([(806, 1556), (846, 1578), (826, 1592), (794, 1572)], fill=(176, 148, 106, 255))
    random.seed(563)
    for i in range(6):
        x = random.randint(720, 940); y = random.randint(1590, 1680)
        d.ellipse([x - 10, y - 6, x + 10, y + 6], fill=(120, 148, 88, 220))
    sp.caption(d, "田家", "〔宋〕范成大", ["昼出耘田夜绩麻，", "村庄儿女各当家。", "童孙未解供耕织，", "也傍桑阴学种瓜。"],
               note="田家 · 学种瓜", ink=(46, 54, 38), sub=(84, 92, 66), rule=(138, 130, 78))
    return sp.save(img, os.path.join(OUT, "lesson056.png"))


def scene57():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (198, 208, 196)), (0.4, (196, 206, 190)), (0.66, (168, 182, 160)), (1.0, (96, 110, 92))])
    sp.ridges(d, 980, [(940, (128, 146, 124), 30), (880, (112, 132, 114), 24)])
    # 白满川：水田
    d.polygon([(0, 1180), (1328, 1100), (1328, 1560), (0, 1620)], fill=(146, 158, 138, 255))
    for i in range(5):
        d.polygon([(0, 1220 + i * 80), (1328, 1140 + i * 80), (1328, 1170 + i * 80), (0, 1250 + i * 80)], fill=(196, 204, 186, 255))
    # 禾苗点点
    random.seed(571)
    for i in range(150):
        x = random.randint(20, 1300); y = random.randint(1240, 1540)
        d.line([(x, y), (x + 4, y - 14)], fill=(104, 132, 84, 220), width=3)
    # 插田人
    figure(d, 400, 1440, 190, cloth=(84, 80, 72))
    figure(d, 720, 1470, 180, cloth=(96, 88, 74))
    # 烟雨
    random.seed(572)
    for i in range(160):
        x = random.randint(-120, 1328); y = random.randint(140, 1000)
        d.ellipse([x, y, x + 90, y + 10], fill=(232, 236, 228, 22))
    for i in range(80):
        x = random.randint(0, 1328); y = random.randint(200, 900)
        d.line([(x, y), (x - 6, y + 24)], fill=(230, 234, 228, 40), width=2)
    # 子规
    d.line([(1120, 1240), (1100, 900)], fill=(74, 60, 44, 255), width=10)
    bird(d, 1146, 880, (150, 148, 160), 0.9, up=False)
    sp.caption(d, "村居即事", "〔宋〕翁卷", ["绿遍山原白满川，", "子规声里雨如烟。", "乡村四月闲人少，", "才了蚕桑又插田。"],
               note="村居 · 四月", ink=(44, 52, 40), sub=(80, 90, 68), rule=(134, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson057.png"))


def scene58():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 208, 188)), (0.45, (198, 198, 176)), (0.7, (156, 160, 134)), (1.0, (88, 94, 76))])
    ground(d, 1160, (128, 138, 100), (104, 114, 82), seed=581)
    # 苍苔：地上绿斑
    moss(d, 120, 1200, 1150, 1700, n=44, seed=582)
    # 无车马：空径
    d.polygon([(0, 1660), (1328, 1560), (1328, 1700), (0, 1780)], fill=(170, 160, 130, 255))
    for i in range(5):
        d.line([(0, 1580 + i * 26), (1328, 1500 + i * 26)], fill=(152, 142, 114, 255), width=4)
    # 榴树
    d.line([(760, 1700), (780, 1020)], fill=(78, 62, 46, 255), width=18)
    for ex, ey, r in [(620, 900, 120), (900, 880, 130), (760, 800, 110), (1000, 980, 100)]:
        d.line([(776, 1060), (ex, ey)], fill=(78, 62, 46, 255), width=8)
        blossom(d, ex, ey, r, 30, [(196, 74, 70), (214, 100, 92), (230, 132, 118)], 583 + ex % 5)
        # 子初成：小果
        random.seed(584 + ex)
        for k in range(4):
            x = ex + random.randint(-70, 70); y = ey + random.randint(20, 70)
            d.ellipse([x - 13, y - 14, x + 13, y + 14], fill=(176, 122, 74, 255))
            d.ellipse([x - 4, y - 6, x + 4, y - 1], fill=(204, 158, 104, 190))
    # 落绛英
    random.seed(586)
    for i in range(40):
        x = random.randint(300, 1100); y = random.randint(1200, 1660)
        d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=(198, 82, 78, 235))
    sp.caption(d, "题榴花", "〔唐〕韩愈", ["五月榴花照眼明，", "枝间时见子初成。", "可怜此地无车马，", "颠倒苍苔落绛英。"],
               note="榴花 · 苍苔", ink=(48, 44, 36), sub=(86, 80, 64), rule=(146, 124, 82))
    return sp.save(img, os.path.join(OUT, "lesson058.png"))


def scene59():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 206, 160)), (0.36, (238, 190, 140)), (0.62, (206, 148, 112)), (1.0, (84, 72, 66))])
    sp.glow(d, 980, 840, 130, layers=8, a0=5, a_step=2, grow=36, color=(255, 186, 110))
    sp.moon(d, 980, 840, 74, halo=7, warm=(252, 214, 152))
    # 山衔落日
    d.polygon([(0, 1180), (360, 940), (760, 900), (1120, 960), (1328, 1060), (1328, 1780), (0, 1780)], fill=(98, 116, 94, 255))
    d.polygon([(0, 1260), (420, 1060), (900, 1020), (1250, 1100), (1328, 1160), (1328, 1780), (0, 1780)], fill=(112, 132, 100, 255))
    # 池塘草满水满
    d.ellipse([180, 1300, 1160, 1660], fill=(132, 148, 112, 255))
    d.ellipse([206, 1316, 1136, 1644], fill=(150, 160, 122, 255))
    sp.grass(d, 220, 1120, 1420, slope=-0.005, col=(104, 132, 76, 230))
    sp.grass(d, 220, 1120, 1620, slope=0.005, col=(96, 124, 70, 230))
    # 牧童横牛背
    cow(d, 700, 1460, 1.25)
    figure(d, 690, 1310, 240, cloth=(146, 110, 90), child=True)
    d.line([(700, 1210), (820, 1120)], fill=(150, 130, 96, 255), width=6)
    d.ellipse([812, 1104, 840, 1132], fill=(196, 168, 118, 255))
    sp.caption(d, "村晚", "〔宋〕雷震", ["草满池塘水满陂，", "山衔落日浸寒漪。", "牧童归去横牛背，", "短笛无腔信口吹。"],
               note="村晚 · 横牛", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson059.png"))


def scene60():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (212, 222, 208)), (0.42, (200, 212, 192)), (0.66, (160, 176, 148)), (1.0, (88, 104, 80))])
    # 两山排闼：左右如山门
    d.polygon([(0, 1780), (0, 620), (300, 760), (420, 1180), (300, 1780)], fill=(96, 120, 90, 255))
    d.polygon([(1328, 1780), (1328, 580), (1010, 740), (900, 1180), (1010, 1780)], fill=(96, 120, 90, 255))
    d.polygon([(0, 1780), (0, 760), (250, 900), (330, 1240), (240, 1780)], fill=(110, 134, 98, 255))
    d.polygon([(1328, 1780), (1328, 720), (1080, 880), (1000, 1240), (1090, 1780)], fill=(110, 134, 98, 255))
    # 一水护田
    d.polygon([(300, 1400), (1000, 1360), (1060, 1500), (260, 1540)], fill=(104, 124, 118, 255))
    d.polygon([(300, 1560), (1010, 1520), (1050, 1620), (270, 1660)], fill=(96, 116, 112, 255))
    d.polygon([(330, 1430), (560, 1420), (560, 1640), (300, 1640)], fill=(150, 158, 116, 255))
    for i in range(5):
        d.line([(350, 1470 + i * 34), (540, 1460 + i * 34)], fill=(126, 146, 96, 255), width=6)
    # 茅檐
    d.rectangle([520, 1080, 880, 1360], fill=(180, 158, 122, 255))
    d.polygon([(490, 1090), (910, 1090), (860, 1000), (540, 1000)], fill=(146, 124, 94, 255))
    for i in range(14):
        d.line([(500 + i * 30, 1004), (520 + i * 30, 1088)], fill=(160, 140, 106, 255), width=3)
    d.rectangle([600, 1180, 700, 1360], fill=(120, 98, 74, 255))
    # 花木成畦
    for i in range(4):
        y = 1420 + i * 60
        d.rectangle([540, y, 900, y + 10], fill=(122, 140, 94, 255))
        for k in range(6):
            x = 560 + k * 56
            d.ellipse([x - 12, y - 26, x + 12, y + 4], fill=(196, 128, 132, 255) if i % 2 else (150, 170, 100, 255))
    sp.caption(d, "书湖阴先生壁", "〔宋〕王安石", ["茅檐长扫净无苔，", "花木成畦手自栽。", "一水护田将绿绕，", "两山排闼送青来。"],
               note="湖阴 · 送青", ink=(46, 54, 40), sub=(84, 92, 68), rule=(138, 128, 80))
    return sp.save(img, os.path.join(OUT, "lesson060.png"))


def scene61():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (238, 214, 178)), (0.4, (236, 198, 158)), (0.66, (200, 152, 122)), (1.0, (92, 74, 66))])
    sp.glow(d, 1080, 840, 120, layers=7, a0=5, a_step=2, grow=32, color=(255, 190, 120))
    sp.moon(d, 1080, 840, 58, halo=6, warm=(250, 208, 150))
    sp.ridges(d, 1040, [(1000, (168, 138, 118), 24)])
    ground(d, 1180, (128, 116, 88), (104, 94, 72), seed=611)
    # 秦淮水
    d.polygon([(0, 1330), (1328, 1330), (1328, 1780), (0, 1780)], fill=(120, 138, 134, 255))
    for ry in (1400, 1470, 1540, 1620, 1700):
        d.line([(36, ry), (1290, ry - 8)], fill=(148, 164, 158, 255), width=4)
    # 朱雀桥：石拱桥横跨水上
    for ax in (330, 880):
        d.chord([ax, 1322, ax + 260, 1470], 160, 20, fill=(156, 146, 122, 255))
        d.chord([ax + 28, 1328, ax + 232, 1462], 160, 20, fill=(74, 92, 92, 255))
    d.rectangle([0, 1288, 1328, 1336], fill=(176, 166, 142, 255))
    d.rectangle([0, 1282, 1328, 1294], fill=(150, 140, 116, 255))
    for x in range(24, 1330, 72):
        d.rectangle([x, 1250, x + 10, 1290], fill=(146, 136, 112, 255))
    d.line([(0, 1248), (1328, 1248)], fill=(152, 142, 118, 255), width=8)
    # 桥边野草花：桥头草地
    random.seed(612)
    for i in range(26):
        x = random.randint(150, 1180); y = random.randint(1232, 1300)
        d.ellipse([x - 8, y - 6, x + 8, y + 6], fill=random.choice([(198, 168, 96), (206, 148, 168), (222, 214, 178)]))
    # 乌衣巷：老墙与巷口
    d.rectangle([40, 800, 320, 1250], fill=(140, 126, 104, 255))
    d.rectangle([40, 782, 330, 806], fill=(92, 80, 62, 255))
    d.rectangle([40, 1010, 560, 1250], fill=(128, 114, 94, 255))
    d.rectangle([40, 992, 570, 1016], fill=(88, 76, 60, 255))
    # 寻常百姓家：小屋顶
    d.rectangle([780, 1060, 1160, 1250], fill=(168, 152, 124, 255))
    d.polygon([(740, 1068), (1200, 1068), (1140, 970), (800, 970)], fill=(120, 102, 82, 255))
    d.rectangle([910, 1120, 990, 1250], fill=(94, 78, 60, 255))
    # 旧时王谢堂前燕，飞入寻常百姓家
    for x, y, sc2 in [(600, 1010, 0.9), (700, 940, 0.8), (830, 1060, 0.75), (920, 1130, 0.7)]:
        swallow(d, x, y, sc2, col=(70, 62, 58))
    sp.caption(d, "乌衣巷", "〔唐〕刘禹锡", ["朱雀桥边野草花，", "乌衣巷口夕阳斜。", "旧时王谢堂前燕，", "飞入寻常百姓家。"],
               note="乌衣巷 · 燕", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson061.png"))


def scene62():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 208, 206)), (0.4, (200, 212, 202)), (0.68, (176, 190, 162)), (1.0, (98, 110, 84))])
    # 远关：阳关之外
    d.polygon([(1100, 1180), (1328, 1080), (1328, 1180)], fill=(146, 138, 112, 255))
    ground(d, 1180, (132, 148, 100), (108, 124, 84), seed=621)
    d.rectangle([1060, 1120, 1200, 1180], fill=(150, 138, 112, 255))
    d.rectangle([1080, 1100, 1180, 1120], fill=(132, 120, 96, 255))
    # 客舍
    d.rectangle([420, 900, 860, 1260], fill=(180, 164, 132, 255))
    d.polygon([(380, 910), (900, 910), (840, 810), (440, 810)], fill=(126, 108, 84, 255))
    d.rectangle([560, 1060, 690, 1260], fill=(108, 90, 68, 255))
    # 朝雨：细雨斜线
    random.seed(622)
    for i in range(120):
        x = random.randint(-60, 1328); y = random.randint(120, 900); L = random.randint(30, 64)
        d.line([(x, y), (x - 14, y + L)], fill=(214, 222, 216, 52), width=3)
    # 柳色新
    d.line([(260, 1660), (280, 1080)], fill=(80, 66, 50, 255), width=14)
    for ex, ey in [(180, 1000), (380, 990)]:
        d.line([(278, 1120), (ex, ey)], fill=(80, 66, 50, 255), width=7)
    willow(d, 280, 1180, 1.0, 623, col=(172, 190, 110))
    # 客舍对饮
    d.rectangle([420, 1420, 720, 1450], fill=(126, 96, 68, 255))
    d.rectangle([440, 1450, 470, 1660], fill=(112, 86, 62, 255))
    d.rectangle([670, 1450, 700, 1660], fill=(112, 86, 62, 255))
    figure(d, 420, 1430, 300, cloth=(88, 90, 100))
    figure(d, 700, 1430, 300, cloth=(120, 100, 78))
    for cx in (540, 610):
        d.ellipse([cx - 30, 1380, cx + 30, 1412], fill=(214, 208, 186, 255))
    sp.caption(d, "送元二使安西", "〔唐〕王维", ["渭城朝雨浥轻尘，", "客舍青青柳色新。", "劝君更尽一杯酒，", "西出阳关无故人。"],
               note="渭城 · 劝酒", ink=(46, 54, 44), sub=(82, 90, 66), rule=(136, 128, 82))
    return sp.save(img, os.path.join(OUT, "lesson062.png"))


def scene63():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (240, 216, 180)), (0.36, (238, 196, 156)), (0.62, (208, 156, 128)), (1.0, (86, 72, 66))])
    sp.glow(d, 300, 780, 110, layers=7, a0=5, a_step=2, grow=30, color=(255, 196, 130))
    sp.water(d, 1100, deep=(126, 126, 112), band=(196, 174, 146, 10), ripple=(214, 194, 160, 22))
    sp.ridges(d, 1040, [(1000, (172, 140, 122), 26)])
    ground(d, 1400, (128, 118, 92), (104, 96, 76), seed=631)
    # 黄鹤楼
    d.rectangle([700, 860, 1040, 1400], fill=(152, 128, 104, 255))
    for i, y in enumerate((860, 1000, 1140)):
        d.polygon([(660 + i * 10, y), (1080 - i * 10, y), (1030 - i * 4, y - 70), (710 + i * 4, y - 70)], fill=(94, 70, 56, 255))
        d.rectangle([660 + i * 10, y - 12, 1080 - i * 10, y + 6], fill=(120, 92, 70, 255))
    for x in (760, 880, 990):
        d.rectangle([x, 1160, x + 22, 1400], fill=(132, 108, 86, 255))
    # 楼中人吹笛
    figure(d, 860, 1160, 220, cloth=(84, 80, 78))
    d.line([(900, 1030), (980, 990)], fill=(196, 176, 132, 255), width=6)
    # 江城五月落梅花：笛声化作落梅
    random.seed(632)
    for i in range(70):
        x = random.randint(560, 1320); y = random.randint(620, 1180)
        s = random.randint(6, 11)
        for k in range(5):
            a = k * 72
            d.ellipse([x + int(s * math.cos(math.radians(a))) - 6,
                       y + int(s * math.sin(math.radians(a))) - 6,
                       x + int(s * math.cos(math.radians(a))) + 6,
                       y + int(s * math.sin(math.radians(a))) + 6], fill=(236, 226, 214, 210))
    sp.caption(d, "题北榭碑", "〔唐〕李白", ["一为迁客去长沙，", "西望长安不见家。", "黄鹤楼中吹玉笛，", "江城五月落梅花。"],
               note="北榭 · 落梅", ink=(58, 42, 32), sub=(96, 74, 56), rule=(160, 118, 72))
    return sp.save(img, os.path.join(OUT, "lesson063.png"))


def scene64():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (208, 214, 208)), (0.4, (200, 208, 202)), (0.68, (166, 180, 168)), (1.0, (92, 104, 94))])
    # 楚江秋：水
    sp.water(d, 900, deep=(112, 130, 128), band=(184, 196, 186, 10), ripple=(206, 216, 202, 20))
    # 白苹：水边浮草
    random.seed(641)
    for i in range(60):
        x = random.randint(60, 1300); y = random.randint(880, 1080)
        d.ellipse([x - 22, y - 7, x + 22, y + 7], fill=(210, 216, 202, 210))
    ground(d, 1240, (122, 138, 104), (98, 114, 86), seed=642)
    # 晚山相对
    d.polygon([(0, 1500), (120, 1040), (420, 980), (560, 1180), (520, 1500), (0, 1500)], fill=(96, 116, 96, 255))
    d.polygon([(1328, 1500), (1220, 1020), (940, 960), (800, 1180), (840, 1500), (1328, 1500)], fill=(96, 116, 96, 255))
    d.polygon([(0, 1560), (160, 1160), (420, 1100), (540, 1280), (500, 1600), (0, 1600)], fill=(110, 132, 104, 255))
    d.polygon([(1328, 1560), (1180, 1120), (940, 1080), (830, 1280), (860, 1620), (1328, 1620)], fill=(110, 132, 104, 255))
    # 道人
    figure(d, 660, 1480, 320, cloth=(140, 132, 112))
    sp.caption(d, "题淮南寺", "〔宋〕程颢", ["南去北来休便休，", "白苹吹尽楚江秋。", "道人不是悲秋客，", "一任晚山相对愁。"],
               note="淮南 · 晚山", ink=(46, 54, 46), sub=(82, 92, 70), rule=(136, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson064.png"))


def scene65():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 224, 222)), (0.4, (206, 216, 210)), (0.66, (176, 190, 174)), (1.0, (96, 112, 92))])
    # 碧山头
    d.polygon([(0, 1160), (300, 860), (700, 800), (1000, 880), (1328, 1020), (1328, 1780), (0, 1780)], fill=(96, 124, 96, 255))
    d.polygon([(0, 1240), (340, 1000), (760, 960), (1100, 1040), (1328, 1120), (1328, 1780), (0, 1780)], fill=(114, 142, 106, 255))
    # 清溪流过
    pts = [(560 + int(46 * math.sin(t / 9.0)), 940 + i * 26) for i, t in enumerate(range(0, 34))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(152, 176, 178, 255), width=44)
        d.line([pts[i], pts[i + 1]], fill=(190, 208, 202, 255), width=20)
    d.ellipse([pts[0][0] - 60, 910, pts[0][0] + 60, 976], fill=(176, 198, 194, 255))
    ground(d, 1380, (130, 148, 108), (106, 124, 90), seed=651)
    # 白云
    random.seed(652)
    for i in range(3):
        cx = random.randint(700, 1100); cy = random.randint(680, 820)
        for k in range(7):
            x = cx + k * 58 - 180; y = cy + random.randint(-18, 18)
            d.ellipse([x, y, x + 150, y + 60], fill=(240, 242, 236, 120))
    # 红叶
    d.line([(980, 1600), (1000, 1160)], fill=(78, 62, 46, 255), width=14)
    for ex, ey in [(900, 1100), (1100, 1080), (1000, 1000)]:
        d.line([(996, 1180), (ex, ey)], fill=(78, 62, 46, 255), width=6)
        blossom(d, ex, ey, 100, 30, [(196, 100, 72), (216, 130, 92), (230, 160, 120)], 653 + ex % 7)
    sp.caption(d, "秋月", "〔宋〕朱熹", ["清溪流过碧山头，", "空水澄鲜一色秋。", "隔断红尘三十里，", "白云红叶两悠悠。"],
               note="秋月 · 红叶", ink=(46, 56, 46), sub=(82, 94, 70), rule=(136, 128, 84))
    return sp.save(img, os.path.join(OUT, "lesson065.png"))


def scene66():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 52)), (0.42, (38, 44, 64)), (0.68, (66, 62, 72)), (1.0, (24, 26, 32))])
    sp.stars(d, ymax=900, n=70, seed=661)
    # 银河
    random.seed(664)
    for i in range(260):
        t = random.uniform(0, 1)
        x = 60 + int(1220 * t)
        y = 300 + int(90 * math.sin(t * 6.0)) + random.randint(-46, 46)
        r = random.randint(2, 5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(228, 232, 242, random.randint(40, 120)))
    # 牵牛织女二星
    for x, y, c in [(380, 300, (238, 232, 214)), (1000, 300, (232, 226, 236))]:
        sp.glow(d, x, y, 40, layers=6, a0=6, a_step=2, grow=16, color=c)
    sp.moon(d, 700, 150, 34, halo=5)
    # 云上与织女弄金梭
    for k in range(9):
        x = 820 + k * 50; y = 660 + (k % 3) * 14
        d.ellipse([x, y, x + 180, y + 64], fill=(150, 158, 176, 46))
    figure(d, 1020, 760, 220, cloth=(206, 190, 210))
    d.line([(1060, 640), (1160, 600)], fill=(214, 186, 104, 255), width=6)
    d.polygon([(1140, 586), (1180, 606), (1150, 626)], fill=(226, 196, 112, 255))
    # 牵牛：牛与篮
    cow(d, 340, 940, 0.75, col=(60, 58, 62), horn=(180, 176, 170))
    d.ellipse([420, 880, 480, 910], fill=(120, 116, 108, 255))
    # 星河下人间灯
    ground(d, 1180, (36, 40, 42), (26, 30, 32), seed=662)
    random.seed(663)
    for i in range(10):
        x = random.randint(80, 1260); y = random.randint(1150, 1500)
        sp.glow(d, x, y, 20, layers=4, a0=4, a_step=2, grow=10, color=(255, 196, 120))
    sp.caption(d, "七夕", "〔宋〕杨朴", ["未会牵牛意若何，", "须邀织女弄金梭。", "年年乞与人间巧，", "不道人间巧已多。"],
               note="七夕 · 乞巧", ink=INK_N, sub=(206, 196, 172), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson066.png"))


def softglow(d, cx, cy, r, color=(240, 240, 230), alpha=110, n=70, grow=5.0):
    for k in range(n):
        rr = r + k * grow
        a = int(alpha * (1 - k / n) ** 2)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=color + (a,))


def leafshape(d, cx, cy, rx=26, ry=12, ang=0, col=(160, 140, 78), rib=(104, 88, 52)):
    pl = []
    for k in range(28):
        a = 2 * math.pi * k / 28
        x = rx * math.cos(a); y = ry * math.sin(a)
        ca, sa = math.cos(ang), math.sin(ang)
        pl.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    d.polygon(pl, fill=col)
    d.line([(cx - rx * math.cos(ang), cy - rx * math.sin(ang)),
            (cx + rx * math.cos(ang), cy + rx * math.sin(ang))], fill=rib, width=2)


def screen(d, x0, y0, x1, y1, body=(238, 236, 228), frame=(96, 78, 60), paint=None):
    d.rectangle([x0, y0, x1, y1], fill=body)
    d.rectangle([x0, y0, x1, y1], outline=frame, width=8)
    d.rectangle([x0 - 14, y1 - 10, x1 + 14, y1 + 16], fill=frame)
    for lx in (x0 + 12, x1 - 30):
        d.rectangle([lx, y1 + 14, lx + 18, y1 + 74], fill=frame)
        d.rectangle([lx - 26, y1 + 66, lx + 46, y1 + 80], fill=frame)
    if paint:
        for i in range(3):
            d.line([(x0 + 30, y0 + 60 + i * 70), (x1 - 30, y0 + 60 + i * 70)], fill=paint, width=3)


def fan(d, cx, cy, r=44, col=(228, 214, 176), rib=(150, 130, 96), ang=0):
    a0 = ang - 52
    d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a0 + 104, fill=col)
    for k in range(5):
        aa = math.radians(a0 + 20 + k * 16)
        d.line([(cx, cy), (cx + r * math.cos(aa), cy + r * math.sin(aa))], fill=rib, width=3)
    d.line([(cx, cy), (cx, cy + 26)], fill=rib, width=6)


def leaf_wt(d, cx, cy, r=26, ang=0, col=(150, 132, 74)):
    for k in range(5):
        a = ang + k * 72
        dx, dy = int(r * math.cos(math.radians(a))), int(r * math.sin(math.radians(a)))
        d.ellipse([cx + dx - 14, cy + dy - 8, cx + dx + 14, cy + dy + 8], fill=col)


def wutong(d, bx, by, h=520, seed=9, bark=(84, 68, 50), leaf=(148, 132, 76)):
    d.line([(bx, by), (bx, by - h)], fill=bark, width=18)
    random.seed(seed)
    for i in range(4):
        up = by - h + i * 70
        dx = (-1) ** i * random.randint(120, 200)
        d.line([(bx, up), (bx + dx, up - 90)], fill=bark, width=9)
    for i in range(46):
        x = bx + random.randint(-230, 230); y = by - h + random.randint(-30, 190)
        leaf_wt(d, x, y, random.randint(16, 26), random.uniform(0, 1), leaf if i % 3 else (176, 158, 96))


def lotus_bed(d, y0, y1, c_leaf=(74, 126, 82), c_dark=(56, 104, 70), n=60, seed=5, flower=None):
    random.seed(seed)
    for i in range(n):
        cx = random.randint(-20, 1348); cy = y0 + random.randint(0, y1 - y0)
        rw = random.randint(44, 78); rh = random.randint(16, 24)
        d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=c_dark if i % 4 == 0 else c_leaf)
        d.arc([cx - rw, cy - rh, cx + rw, cy + rh], 200, 340, fill=(96, 148, 96))
    if flower:
        random.seed(seed + 1)
        for i in range(flowers_n(seed)):
            cx = random.randint(60, 1270); cy = y0 + random.randint(10, max(20, y1 - y0 - 10))
            for k in range(6):
                a = k * 60
                px, py = cx + int(26 * math.cos(math.radians(a))), cy - 10 + int(20 * math.sin(math.radians(a)))
                d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=flower)
            d.ellipse([cx - 12, cy - 26, cx + 12, cy - 2], fill=(232, 196, 96, 220))


def flowers_n(seed):
    random.seed(seed * 7 + 3)
    return random.randint(9, 14)


def scene67():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 34, 52)), (0.3, (44, 50, 62)), (0.62, (86, 84, 82)), (1.0, (30, 34, 38))])
    sp.stars(d, ymax=760, n=46, seed=671)
    sp.moon(d, 1010, 300, 52, halo=6)
    # 梧树与大叶
    wutong(d, 1120, 1360, 900, 672)
    ground(d, 1200, (74, 78, 70), (58, 62, 58), seed=673)
    # 玉屏风
    screen(d, 250, 560, 700, 1130, body=(226, 226, 218), frame=(70, 64, 54))
    # 一枕新凉
    d.rectangle([770, 1102, 1078, 1194], fill=(190, 174, 148, 255))
    d.rounded_rectangle([800, 1058, 1040, 1160], radius=30, fill=(228, 218, 196, 255))
    d.arc([800, 1040, 1040, 1110], 190, 350, fill=(206, 194, 172, 255))
    # 一扇风：扇在枕边，扇面朝上
    fan(d, 730, 1150, 56, col=(230, 218, 190), ang=-64)
    # 阶与梧叶
    steps(d, 1240, 1420, 4, (86, 88, 80))
    random.seed(674)
    for i in range(26):
        x = random.randint(120, 1260); y = random.randint(1250, 1450)
        leafshape(d, x, y, random.randint(20, 30), random.randint(9, 13),
                  random.uniform(-0.5, 0.5), (176, 154, 86) if i % 2 else (146, 128, 74))
    # 乳鸦散
    for x, y, sc2 in [(184, 640, 0.6), (168, 720, 0.5)]:
        bird(d, x, y, (58, 54, 50), sc2)
    sp.caption(d, "立秋", "〔宋〕刘翰", ["乳鸦啼散玉屏空，", "一枕新凉一扇风。", "睡起秋声无觅处，", "满阶梧叶月明中。"],
               note="立秋 · 梧叶", ink=INK_N, sub=(210, 200, 176), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson067.png"))


def scene68():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (24, 30, 48)), (0.34, (40, 46, 62)), (0.66, (72, 70, 74)), (1.0, (28, 30, 34))])
    sp.stars(d, ymax=820, n=40, seed=681)
    ground(d, 1150, (66, 68, 64), (50, 52, 50), seed=682)
    # 画屏：屏上有小山水画
    screen(d, 700, 520, 1140, 1120, body=(226, 222, 210), frame=(66, 58, 48))
    d.polygon([(740, 900), (860, 730), (980, 900)], fill=(120, 140, 132, 255))
    d.polygon([(940, 920), (1060, 790), (1110, 920)], fill=(98, 122, 116, 255))
    d.line([(750, 950), (1110, 950)], fill=(150, 160, 150, 255), width=4)
    # 银烛
    candle(d, 400, 1000, 120, wax=(212, 210, 200))
    sp.glow(d, 400, 980, 36, layers=5, a0=4, a_step=2, grow=14, color=(255, 214, 150))
    # 轻罗小扇扑流萤
    figure(d, 620, 1090, 300, cloth=(206, 200, 196))
    fan(d, 690, 860, 54, col=(236, 228, 206), ang=-46)
    random.seed(683)
    for i in range(16):
        x = random.randint(420, 1240); y = random.randint(700, 1150)
        sp.glow(d, x, y, 12, layers=4, a0=5, a_step=2, grow=7, color=(212, 226, 130))
    # 天阶
    steps(d, 1170, 1400, 5, (96, 98, 92))
    # 牵牛织女
    for x, y in [(320, 260), (520, 220)]:
        sp.glow(d, x, y, 26, layers=5, a0=5, a_step=2, grow=11, color=(238, 234, 220))
    sp.caption(d, "秋夕", "〔唐〕杜牧", ["银烛秋光冷画屏，", "轻罗小扇扑流萤。", "天阶夜色凉如水，", "卧看牵牛织女星。"],
               note="秋夕 · 流萤", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson068.png"))


def scene69():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (18, 26, 44)), (0.36, (34, 42, 60)), (0.66, (76, 78, 84)), (1.0, (26, 28, 32))])
    sp.stars(d, ymax=700, n=52, seed=691)
    # 银汉无声
    random.seed(692)
    for i in range(150):
        t = random.uniform(0, 1)
        x = 80 + int(1160 * t); y = 380 + int(40 * math.sin(t * 5.0)) + random.randint(-30, 30)
        r = random.randint(2, 4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(226, 230, 240, random.randint(40, 110)))
    # 玉盘：一轮满月
    softglow(d, 760, 470, 150, color=(226, 232, 236), alpha=52, n=46, grow=5.0)
    sp.moon(d, 760, 470, 150, halo=3, warm=(248, 244, 228))
    # 暮云收尽：天边余两三缕
    for k in range(3):
        x = 180 + k * 420; y = 700 + k * 24
        d.ellipse([x, y, x + 300, y + 48], fill=(150, 156, 170, 30))
    ground(d, 1150, (66, 68, 62), (52, 54, 50), seed=693)
    # 庭中一人独看
    figure(d, 560, 1290, 300, cloth=(120, 116, 104))
    sp.caption(d, "中秋月", "〔宋〕苏轼", ["暮云收尽溢清寒，", "银汉无声转玉盘。", "此生此夜不长好，", "明月明年何处看。"],
               note="中秋 · 玉盘", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson069.png"))


def scene70():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 30, 48)), (0.34, (40, 46, 62)), (0.64, (72, 78, 82)), (1.0, (26, 30, 34))])
    sp.moon(d, 980, 320, 62, halo=6)
    # 江：月光如水
    sp.water(d, 1120, deep=(58, 74, 92), band=(150, 170, 188, 12), ripple=(190, 200, 214, 18))
    softglow(d, 980, 320, 62, color=(230, 234, 240), alpha=40, n=26, grow=5.0)
    # 江楼
    d.rectangle([330, 700, 760, 1120], fill=(96, 84, 70, 255))
    for y in (700, 820, 940):
        d.polygon([(300, y), (790, y), (740, y - 84), (350, y - 84)], fill=(58, 50, 44, 255))
        d.rectangle([300, y - 10, 790, y + 6], fill=(74, 62, 52, 255))
    for x in (380, 520, 660):
        d.rectangle([x, 960, x + 20, 1120], fill=(84, 72, 60, 255))
    # 楼影入水（深色镜像，不作浅色台阶）
    for k, ry in enumerate(range(1132, 1280, 16)):
        half = 190 - k * 12
        d.line([(560 - half, ry), (560 + half, ry)], fill=(26, 36, 46, 120 - k * 8), width=9)
    # 独上：楼头人影
    figure(d, 560, 962, 190, cloth=(62, 60, 70))
    sp.caption(d, "江楼有感", "〔唐〕赵嘏", ["独上江楼思悄然，", "月光如水水如天。", "同来玩月人何在，", "风景依稀似去年。"],
               note="江楼 · 玩月", ink=INK_N, sub=(206, 200, 184), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson070.png"))


def scene71():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (30, 34, 52)), (0.32, (58, 54, 70)), (0.6, (120, 96, 92)), (1.0, (28, 30, 36))])
    # 山外青山
    d.polygon([(0, 900), (300, 700), (640, 660), (1000, 730), (1328, 880), (1328, 1150), (0, 1150)], fill=(44, 56, 60, 255))
    d.polygon([(0, 1010), (360, 840), (760, 800), (1120, 870), (1328, 990), (1328, 1200), (0, 1200)], fill=(52, 68, 68, 255))
    # 楼外楼：三层楼阁剪影，层层灯火
    for i, (cx, base, wdt, hgt) in enumerate([(280, 1180, 380, 260), (700, 1130, 420, 340), (1100, 1180, 400, 300)]):
        d.rectangle([cx - wdt // 2, base - hgt, cx + wdt // 2, base], fill=(38, 36, 40, 255))
        d.polygon([(cx - wdt // 2 - 30, base - hgt), (cx + wdt // 2 + 30, base - hgt),
                   (cx + wdt // 2 - 20, base - hgt - 78), (cx - wdt // 2 + 20, base - hgt - 78)], fill=(26, 26, 30, 255))
        for x in range(cx - wdt // 2 + 40, cx + wdt // 2 - 60, 86):
            d.rectangle([x, base - hgt + 46, x + 46, base - hgt + 92], fill=(246, 196, 112, 235))
    # 西湖
    sp.water(d, 1180, deep=(40, 56, 66), band=(150, 160, 168, 10), ripple=(190, 190, 196, 14))
    # 画舫与歌舞
    d.polygon([(160, 1300), (620, 1300), (670, 1360), (110, 1360)], fill=(54, 44, 44, 255))
    d.rectangle([230, 1230, 560, 1300], fill=(72, 56, 52, 255))
    for x in (270, 390, 500):
        d.rectangle([x, 1252, x + 34, 1282], fill=(246, 196, 112, 230))
    figure(d, 300, 1232, 108, cloth=(196, 150, 150))
    figure(d, 380, 1232, 108, cloth=(156, 170, 190))
    d.line([(300, 1200), (340, 1180)], fill=(206, 172, 160, 200), width=6)
    # 岸：湖堤
    d.rectangle([0, 1490, 1328, 1780], fill=(34, 36, 40, 255))
    d.rectangle([0, 1484, 1328, 1504], fill=(52, 54, 58, 255))
    for x in range(40, 1328, 120):
        sp.glow(d, x, 1512, 16, layers=4, a0=4, a_step=2, grow=9, color=(240, 190, 120))
    # 暖风游人
    for i, x in enumerate((300, 400, 980, 1080, 1180)):
        figure(d, x, 1500 + (i % 2) * 30, 150, cloth=(88, 84, 92) if i % 2 else (128, 112, 96))
    sp.caption(d, "题临安邸", "〔宋〕林升", ["山外青山楼外楼，", "西湖歌舞几时休。", "暖风熏得游人醉，", "直把杭州作汴州。"],
               note="临安 · 歌舞", ink=INK_N, sub=(212, 200, 180), rule=(210, 168, 96))
    return sp.save(img, os.path.join(OUT, "lesson071.png"))


def scene72():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (246, 232, 200)), (0.3, (244, 224, 190)), (0.55, (216, 214, 186)), (1.0, (150, 172, 150))])
    sp.glow(d, 1120, 560, 150, layers=7, a0=5, a_step=2, grow=34, color=(255, 228, 170))
    sp.moon(d, 1120, 560, 70, halo=6, warm=(252, 238, 200))
    # 净慈寺塔与寺
    pagoda(d, 420, 940, 4, 160, 400, wall_c=(160, 148, 122), roof_c=(78, 68, 56))
    d.rectangle([180, 900, 660, 1180], fill=(178, 164, 138, 255))
    d.polygon([(150, 906), (690, 906), (640, 840), (200, 840)], fill=(86, 74, 60, 255))
    # 六月西湖：莲叶无穷碧、荷花别样红
    sp.water(d, 1000, deep=(96, 138, 120), band=(160, 186, 160, 10), ripple=(190, 208, 180, 16))
    lotus_bed(d, 1010, 1320, c_leaf=(78, 132, 84), c_dark=(60, 110, 74), n=70, seed=721,
              flower=(214, 72, 82))
    lotus_bed(d, 1320, 1780, c_leaf=(66, 118, 76), c_dark=(52, 98, 68), n=60, seed=722,
              flower=(226, 88, 96))
    # 送人：岸上两人
    d.rectangle([60, 1420, 340, 1780], fill=(126, 142, 96, 255))
    figure(d, 170, 1440, 250, cloth=(92, 96, 112))
    figure(d, 280, 1450, 240, cloth=(150, 128, 104))
    sp.caption(d, "晓出净慈寺送林子方", "〔宋〕杨万里", ["毕竟西湖六月中，", "风光不与四时同。", "接天莲叶无穷碧，", "映日荷花别样红。"],
               note="西湖 · 荷", ink=(46, 54, 44), sub=(86, 96, 72), rule=(150, 138, 88))
    return sp.save(img, os.path.join(OUT, "lesson072.png"))


def crescent(d, cx, cy, r=58, col=(246, 240, 216), thick=0.86, tilt=-34):
    pl = []
    for k in range(61):
        a = math.radians(-96 + 192 * k / 60 + tilt)
        pl.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    r2 = r * thick
    cx2 = cx + r * 0.52 * math.cos(math.radians(tilt))
    cy2 = cy + r * 0.52 * math.sin(math.radians(tilt))
    for k in range(61):
        a = math.radians(96 - 192 * k / 60 + tilt)
        pl.append((cx2 + r2 * math.cos(a), cy2 + r2 * math.sin(a)))
    d.polygon(pl, fill=col + (238,))


def crape(d, x, y, r=90, n=26, seed=3, col=((198, 120, 168), (218, 150, 190), (232, 184, 214))):
    random.seed(seed)
    for i in range(n):
        ax = x + random.randint(-r, r); ay = y + random.randint(-r // 2, r // 2)
        rr = random.randint(10, 20)
        d.ellipse([ax - rr, ay - rr, ax + rr, ay + rr], fill=random.choice(col))


def bamboo_hut(d, cx, base, w=380, h=300, col=(150, 140, 96), roof=(96, 108, 74)):
    d.rectangle([cx - w // 2, base - h, cx + w // 2, base], fill=col)
    for x in range(cx - w // 2 + 18, cx + w // 2, 34):
        d.line([(x, base - h + 6), (x, base - 4)], fill=(126, 118, 80, 210), width=6)
    d.polygon([(cx - w // 2 - 40, base - h), (cx + w // 2 + 40, base - h),
               (cx + w // 2 - 20, base - h - 96), (cx - w // 2 + 20, base - h - 96)], fill=roof)
    d.rectangle([cx - w // 2 - 14, base - 34, cx + w // 2 + 14, base - 6], fill=(120, 112, 78, 255))


def clepsydra(d, cx, cy, s=1.0, col=(120, 116, 104)):
    d.ellipse([cx - 46 * s, cy - 30 * s, cx + 46 * s, cy + 30 * s], fill=col)
    d.rectangle([cx - 44 * s, cy - 70 * s, cx + 44 * s, cy - 18 * s], fill=col)
    d.ellipse([cx - 44 * s, cy - 78 * s, cx + 44 * s, cy - 58 * s], fill=(146, 142, 128))
    d.rectangle([cx - 6 * s, cy - 8 * s, cx + 6 * s, cy + 40 * s], fill=(104, 100, 90))
    d.ellipse([cx - 30 * s, cy + 36 * s, cx + 30 * s, cy + 62 * s], fill=(110, 106, 96))


def scene73():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (26, 32, 50)), (0.34, (44, 52, 68)), (0.66, (86, 90, 88)), (1.0, (30, 34, 36))])
    sp.stars(d, ymax=700, n=34, seed=731)
    crescent(d, 1100, 300, 70)
    sp.stars(d, ymax=340, n=8, seed=732)
    ground(d, 1180, (78, 88, 74), (62, 70, 60), seed=733)
    # 宫墙
    d.rectangle([0, 760, 1328, 880], fill=(96, 84, 76, 255))
    d.rectangle([0, 740, 1328, 766], fill=(62, 54, 48, 255))
    # 绿槐夹道：两列树
    for x in (140, 340, 540, 760, 980, 1180):
        d.line([(x, 1240), (x, 900)], fill=(78, 66, 50, 255), width=16)
        for i in range(3):
            cx = x + (-1) ** i * 60; cy = 880 - i * 40
            blossom(d, cx, cy, 96, 26, [(78, 108, 66), (96, 126, 76), (116, 142, 82)], 734 + x % 9)
    # 集昏鸦
    random.seed(735)
    for i in range(12):
        bird(d, random.randint(120, 1220), random.randint(840, 940), (38, 36, 34), 0.55)
    # 玉堂与紫薇
    d.rectangle([860, 940, 1220, 1240], fill=(120, 104, 86, 255))
    d.polygon([(830, 946), (1250, 946), (1190, 866), (890, 866)], fill=(70, 58, 48, 255))
    d.rectangle([1000, 1050, 1090, 1240], fill=(196, 176, 130, 235))
    crape(d, 700, 1120, 110, 30, 736)
    d.line([(700, 1240), (700, 1100)], fill=(76, 64, 48, 255), width=10)
    # 赐坐赐茶：案与盏
    d.rectangle([200, 1330, 460, 1362], fill=(96, 70, 50, 255))
    d.ellipse([290, 1300, 350, 1334], fill=(214, 206, 184, 255))
    figure(d, 200, 1360, 240, cloth=(88, 92, 108))
    sp.caption(d, "入直", "〔宋〕周必大", ["绿槐夹道集昏鸦，", "敕使传宣坐赐茶。", "归到玉堂清不寐，", "月钩初上紫薇花。"],
               note="入直 · 紫薇", ink=INK_N, sub=(208, 200, 182), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson073.png"))


def scene74():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (228, 228, 216)), (0.34, (226, 220, 198)), (0.64, (198, 200, 176)), (1.0, (120, 138, 112))])
    sp.ridges(d, 1020, [(980, (150, 160, 142), 30)])
    sp.water(d, 1120, deep=(120, 146, 132), band=(186, 202, 186, 12), ripple=(206, 216, 200, 20))
    ground(d, 1240, (140, 156, 108), (116, 132, 92), seed=741)
    # 亭
    d.rectangle([420, 860, 1000, 1120], fill=(176, 164, 132, 255))
    d.polygon([(380, 866), (1040, 866), (960, 760), (460, 760)], fill=(104, 90, 70, 255))
    for x in (470, 950):
        d.rectangle([x, 990, x + 26, 1240], fill=(120, 104, 82, 255))
    # 纸屏石枕竹方床
    d.rectangle([540, 1030, 800, 1046], fill=(150, 134, 106, 255))
    screen(d, 580, 900, 780, 1030, body=(236, 232, 218), frame=(128, 112, 86))
    d.rectangle([560, 1060, 830, 1120], fill=(214, 200, 172, 255))
    d.ellipse([600, 1024, 700, 1072], fill=(198, 192, 178, 255))
    # 卧者：头在石枕，身横在竹床
    d.ellipse([626, 1030, 706, 1102], fill=(206, 176, 146, 255))
    d.rounded_rectangle([676, 1056, 886, 1120], radius=26, fill=(198, 188, 170, 255))
    d.line([(878, 1106), (936, 1124)], fill=(176, 166, 148, 255), width=10)
    # 抛书：书在床沿地上
    d.rectangle([300, 1272, 400, 1310], fill=(236, 230, 214, 255))
    d.line([(374, 1278), (396, 1304)], fill=(198, 190, 172, 255), width=5)
    # 渔舟吹笛
    sp.boat(d, 1120, 1300, hull=(96, 74, 52), canopy=(70, 66, 54), shadow=True)
    figure(d, 1120, 1290, 120, cloth=(88, 84, 76))
    d.line([(1128, 1200), (1170, 1178)], fill=(210, 196, 160, 255), width=5)
    for i in range(3):
        d.arc([1150 + i * 30, 1160 - i * 16, 1230 + i * 30, 1200 - i * 16], 200, 340, fill=(210, 210, 190, 120))
    sp.caption(d, "夏日登车盖亭", "〔宋〕蔡确", ["纸屏石枕竹方床，", "手倦抛书午梦长。", "睡起莞然成独笑，", "数声渔笛在沧浪。"],
               note="车盖亭 · 午梦", ink=(48, 52, 44), sub=(84, 90, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson074.png"))


def scene75():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 28, 46)), (0.32, (38, 44, 62)), (0.62, (70, 74, 80)), (1.0, (26, 30, 34))])
    sp.stars(d, ymax=760, n=40, seed=751)
    ground(d, 1160, (68, 72, 66), (52, 56, 52), seed=752)
    # 禁门深锁
    d.rectangle([60, 700, 520, 1160], fill=(74, 62, 56, 255))
    d.rectangle([60, 680, 530, 706], fill=(50, 42, 38, 255))
    d.rectangle([150, 860, 300, 1160], fill=(46, 40, 38, 255))
    d.rectangle([320, 900, 440, 1160], fill=(46, 40, 38, 255))
    for x in (170, 250, 350, 410):
        d.ellipse([x, 1000, x + 16, 1046], fill=(198, 172, 96, 235))
    # 案上浓墨与麻纸
    d.rectangle([620, 1080, 1000, 1112], fill=(88, 66, 50, 255))
    d.rectangle([650, 1030, 780, 1080], fill=(230, 224, 206, 255))
    d.rectangle([800, 1036, 900, 1080], fill=(232, 226, 208, 255))
    d.ellipse([820, 1016, 870, 1040], fill=(30, 30, 32, 255))
    d.rectangle([930, 1000, 946, 1060], fill=(120, 104, 80, 255))  # 笔
    figure(d, 700, 1110, 210, cloth=(86, 88, 100))
    # 一墀月浸紫薇花：殿前台阶承月
    for i in range(4):
        d.rectangle([560, 1226 + i * 26, 1310, 1250 + i * 26], fill=(120 - i * 6, 118 - i * 6, 104 - i * 6, 255))
        d.line([(560, 1226 + i * 26), (1310, 1226 + i * 26)], fill=(158, 156, 138, 255), width=3)
    softglow(d, 930, 1250, 30, color=(226, 232, 226), alpha=48, n=24, grow=4.0)
    crape(d, 1180, 1200, 100, 26, 753, col=((186, 118, 166), (206, 144, 184), (224, 178, 208)))
    d.line([(1180, 1330), (1180, 1200)], fill=(70, 60, 46, 255), width=9)
    sp.caption(d, "直玉堂作", "〔宋〕洪咨夔", ["禁门深锁寂无哗，", "浓墨淋漓两相麻。", "唱彻五更天未晓，", "一池月浸紫薇花。"],
               note="玉堂 · 夜值", ink=INK_N, sub=(206, 198, 180), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson075.png"))


def scene76():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (216, 226, 220)), (0.36, (212, 222, 212)), (0.66, (176, 192, 170)), (1.0, (108, 128, 106))])
    sp.water(d, 1080, deep=(112, 138, 128), band=(180, 196, 178, 12), ripple=(200, 210, 194, 20))
    ground(d, 1240, (128, 148, 104), (106, 124, 88), seed=761)
    # 西江取竹起高楼
    bamboo_hut(d, 420, 1240, 460, 420)
    for i in range(4):
        d.rectangle([420 - 230 + i * 8, 1100 + i * 30, 420 - 210 + i * 8, 1240], fill=(140, 150, 96, 255))
    # 纱帽闲眠
    d.ellipse([560, 1010, 700, 1060], fill=(58, 58, 60, 255))
    d.rectangle([600, 1060, 660, 1100], fill=(70, 70, 72, 255))
    figure(d, 700, 1120, 240, cloth=(190, 184, 168))  # 闲眠者伏案
    # 水鸥
    for x, y, sc2 in [(1000, 1000, 1.0), (1120, 960, 0.85)]:
        egret(d, x, y, sc2)
    # 蒲葵扇搁着
    d.ellipse([520, 1160, 640, 1206], fill=(206, 186, 128, 255))
    for k in range(4):
        d.line([(520 + k * 30, 1204), (560 + k * 30, 1164)], fill=(170, 150, 100, 255), width=4)
    sp.caption(d, "竹楼", "〔唐〕李嘉祐", ["傲吏身闲笑五侯，", "西江取竹起高楼。", "南风不用蒲葵扇，", "纱帽闲眠对水鸥。"],
               note="竹楼 · 水鸥", ink=(46, 54, 44), sub=(84, 94, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson076.png"))


def scene77():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 206, 172)), (0.32, (226, 184, 148)), (0.6, (176, 144, 118)), (1.0, (74, 68, 62))])
    ground(d, 1180, (120, 110, 88), (100, 90, 72), seed=771)
    # 丝纶阁（中书省）
    d.rectangle([200, 820, 900, 1180], fill=(146, 128, 104, 255))
    d.polygon([(160, 826), (940, 826), (880, 740), (220, 740)], fill=(86, 72, 58, 255))
    d.rectangle([300, 940, 470, 1180], fill=(196, 176, 132, 235))
    d.rectangle([620, 940, 790, 1180], fill=(196, 176, 132, 235))
    # 钟鼓楼
    tower(d, 1080, 1180, 190, 300, wall=(130, 112, 92), roof=(70, 58, 50))
    # 刻漏
    clepsydra(d, 520, 1080, 1.1)
    # 独坐之人
    figure(d, 700, 1120, 260, cloth=(92, 88, 82))
    # 紫薇花对紫微郎
    crape(d, 950, 1080, 120, 30, 772)
    d.line([(950, 1180), (950, 1060)], fill=(74, 62, 46, 255), width=10)
    sp.caption(d, "直中书省", "〔唐〕白居易", ["丝纶阁下文章静，", "钟鼓楼中刻漏长。", "独坐黄昏谁是伴，", "紫薇花对紫微郎。"],
               note="中书省 · 紫薇", ink=(52, 42, 34), sub=(92, 78, 62), rule=(150, 124, 84))
    return sp.save(img, os.path.join(OUT, "lesson077.png"))


def scene78():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (222, 232, 228)), (0.34, (214, 226, 220)), (0.6, (186, 204, 190)), (1.0, (110, 128, 106))])
    ground(d, 1000, (150, 162, 118), (128, 142, 100), seed=781)
    # 半亩方塘
    d.ellipse([180, 1120, 1180, 1640], fill=(126, 146, 138, 255))
    d.ellipse([210, 1136, 1150, 1618], fill=(150, 172, 162, 255))
    # 天光云影共徘徊
    random.seed(782)
    for i in range(4):
        cx = random.randint(340, 980); cy = random.randint(1220, 1500)
        for k in range(5):
            d.ellipse([cx + k * 44 - 110, cy, cx + k * 44 + 30, cy + 44], fill=(238, 240, 232, 110))
    softglow(d, 760, 1260, 40, color=(255, 252, 224), alpha=70, n=26, grow=3.0)
    # 源头活水
    d.polygon([(1180, 1300), (1328, 1250), (1328, 1330), (1180, 1370)], fill=(158, 184, 172, 255))
    d.arc([1080, 1280, 1240, 1400], 200, 340, fill=(200, 214, 200, 200))
    for i in range(3):
        d.arc([1140 + i * 26, 1264 + i * 20, 1220 + i * 26, 1300 + i * 20], 210, 330, fill=(206, 218, 204, 150))
    # 塘沿石
    for x in range(220, 1160, 84):
        d.ellipse([x, 1600, x + 92, 1640], fill=(168, 172, 148, 210))
    sp.caption(d, "观书有感", "〔宋〕朱熹", ["半亩方塘一鉴开，", "天光云影共徘徊。", "问渠那得清如许，", "为有源头活水来。"],
               note="方塘 · 源头", ink=(46, 54, 44), sub=(84, 94, 70), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson078.png"))


def scene79():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (214, 226, 224)), (0.34, (206, 220, 216)), (0.6, (176, 196, 184)), (1.0, (96, 118, 108))])
    sp.ridges(d, 940, [(900, (150, 170, 160), 26)])
    sp.water(d, 1000, deep=(110, 140, 146), band=(184, 202, 200, 12), ripple=(206, 218, 210, 18))
    d.polygon([(0, 1160), (250, 1130), (330, 1240), (300, 1780), (0, 1780)], fill=(128, 144, 108, 255))
    d.polygon([(1328, 1160), (1120, 1140), (1080, 1780), (1328, 1780)], fill=(120, 136, 102, 255))
    # 昨夜春水生：岸边水痕
    d.line([(0, 1030), (1328, 1016)], fill=(178, 194, 178, 120), width=3)
    # 蒙冲巨舰：大船在中流
    d.polygon([(440, 1220), (960, 1220), (1020, 1300), (380, 1300)], fill=(96, 78, 58, 255))
    d.polygon([(440, 1220), (960, 1220), (970, 1240), (430, 1240)], fill=(140, 112, 80, 255))
    for x in (560, 700, 840):
        d.line([(x, 1220), (x, 940)], fill=(88, 70, 52, 255), width=10)
    d.polygon([(556, 880), (706, 880), (690, 960), (570, 960)], fill=(224, 214, 190, 140))
    d.line([(1000, 1010), (1000, 1220)], fill=(88, 70, 52, 255), width=8)
    d.polygon([(1000, 1050), (1090, 1120), (1000, 1190)], fill=(214, 202, 178, 150))
    # 一毛轻：水线贴着船腹
    d.line([(380, 1300), (1020, 1300)], fill=(206, 216, 206, 150), width=4)
    # 岸边人（向来枉费推移力的地方）
    figure(d, 180, 1180, 250, cloth=(96, 100, 112))
    sp.caption(d, "泛舟", "〔宋〕朱熹", ["昨夜江边春水生，", "蒙冲巨舰一毛轻。", "向来枉费推移力，", "此日中流自在行。"],
               note="江上 · 中流", ink=(46, 54, 46), sub=(84, 94, 72), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson079.png"))


def scene80():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (206, 218, 216)), (0.34, (198, 212, 204)), (0.62, (168, 186, 168)), (1.0, (96, 112, 96))])
    # 山
    d.polygon([(0, 1080), (300, 760), (720, 700), (1080, 800), (1328, 980), (1328, 1180), (0, 1180)], fill=(110, 134, 102, 255))
    d.polygon([(0, 1160), (360, 900), (800, 860), (1150, 980), (1328, 1100), (1328, 1300), (0, 1300)], fill=(128, 150, 112, 255))
    # 冷泉：山间泉眼与溪流
    for k in range(7):
        d.ellipse([430 + k * 26, 1006 + (k % 3) * 12, 470 + k * 26, 1036 + (k % 3) * 12], fill=(126, 124, 108, 235))
    d.ellipse([470, 1016, 620, 1064], fill=(150, 176, 172, 255))
    d.ellipse([488, 1024, 602, 1054], fill=(192, 210, 202, 255))
    pts = [(548 + int(34 * math.sin(t / 6.0)), 1050 + i * 24) for i, t in enumerate(range(0, 27))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(160, 184, 180, 255), width=34)
        d.line([pts[i], pts[i + 1]], fill=(196, 212, 204, 255), width=16)
    ground(d, 1260, (122, 138, 100), (100, 114, 84), seed=801)
    # 冷泉亭
    d.rectangle([640, 940, 940, 1240], fill=(178, 166, 138, 255))
    d.polygon([(610, 946), (970, 946), (900, 860), (680, 860)], fill=(96, 82, 64, 255))
    for x in (660, 900):
        d.rectangle([x, 1020, x + 22, 1240], fill=(120, 104, 82, 255))
    d.rectangle([740, 1040, 850, 1240], fill=(92, 78, 60, 255))
    d.rectangle([742, 1042, 848, 1240], outline=(140, 124, 96), width=4)
    # 流出西湖载歌舞：远处城与湖
    d.rectangle([1060, 980, 1300, 1080], fill=(150, 136, 112, 255))
    d.rectangle([1090, 940, 1270, 980], fill=(132, 118, 96, 255))
    d.polygon([(1330, 1120), (1330, 1020), (1180, 1120)], fill=(130, 154, 152, 255))
    sp.caption(d, "冷泉亭", "〔宋〕林稹", ["一泓清可沁诗脾，", "冷暖年来只自知。", "流出西湖载歌舞，", "回头不似在山时。"],
               note="冷泉 · 在山", ink=(46, 54, 46), sub=(84, 94, 72), rule=(140, 132, 88))
    return sp.save(img, os.path.join(OUT, "lesson080.png"))


def scene81():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (196, 208, 214)), (0.34, (192, 202, 208)), (0.62, (172, 182, 180)), (1.0, (104, 112, 104))])
    ground(d, 1120, (120, 128, 106), (100, 108, 88), seed=811)
    # 荷尽：残荷塘
    d.ellipse([90, 1260, 700, 1460], fill=(110, 126, 120, 255))
    d.ellipse([120, 1276, 670, 1444], fill=(126, 142, 132, 255))
    random.seed(812)
    for i in range(9):
        x = random.randint(180, 640); y = random.randint(1300, 1410)
        d.line([(x, y), (x + random.randint(-20, 20), y - random.randint(110, 170))], fill=(92, 84, 56, 255), width=6)
        d.line([(x, y - 110), (x + random.randint(30, 60), y - 70)], fill=(92, 84, 56, 255), width=5)
        d.arc([x - 40, y - 150, x + 60, y - 84], 200, 24, fill=(84, 76, 52, 255))
    # 菊残犹有傲霜枝
    d.line([(1010, 1440), (1000, 1180)], fill=(96, 92, 66, 255), width=8)
    for i in range(4):
        d.line([(1004, 1300 + i * 30), (940 - i * 10, 1260 + i * 20)], fill=(96, 92, 66, 255), width=5)
        blossom(d, 934 - i * 10, 1256 + i * 20, 26, 9, [(182, 152, 76), (196, 170, 92), (160, 132, 62)], 813 + i)
    # 橙黄橘绿
    d.line([(860, 1620), (880, 1180)], fill=(86, 70, 50, 255), width=13)
    for ex, ey in [(720, 1140), (1010, 1110)]:
        d.line([(876, 1250), (ex, ey)], fill=(86, 70, 50, 255), width=7)
    for cx, cy in [(700, 1090), (800, 1050), (1030, 1080), (1070, 1140)]:
        blossom(d, cx, cy, 60, 18, [(108, 138, 80), (132, 158, 92), (150, 172, 104)], 814 + cx % 7)
    random.seed(815)
    for i in range(7):
        cx = random.randint(690, 1090); cy = random.randint(1090, 1180)
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(232, 156, 60) if i % 2 else (146, 176, 96))
    sp.caption(d, "冬景", "〔宋〕苏轼", ["荷尽已无擎雨盖，", "菊残犹有傲霜枝。", "一年好景君须记，", "最是橙黄橘绿时。"],
               note="冬景 · 橙橘", ink=(46, 52, 48), sub=(84, 90, 74), rule=(140, 130, 88))
    return sp.save(img, os.path.join(OUT, "lesson081.png"))


def scene82():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (22, 28, 44)), (0.3, (36, 42, 58)), (0.58, (72, 74, 80)), (1.0, (24, 28, 32))])
    # 月落
    softglow(d, 320, 640, 46, color=(236, 232, 214), alpha=70, n=30, grow=4.0)
    d.ellipse([280, 600, 360, 680], fill=(240, 236, 220, 235))
    # 霜满天：疏白点
    random.seed(821)
    for i in range(90):
        x = random.randint(0, 1328); y = random.randint(120, 900); r = random.randint(1, 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(226, 232, 236, random.randint(30, 90)))
    # 乌啼
    for x, y, s2 in [(520, 600, 0.6), (560, 540, 0.5)]:
        bird(d, x, y, (26, 26, 30), s2)
    sp.water(d, 1040, deep=(30, 44, 54), band=(120, 140, 150, 10), ripple=(170, 184, 190, 18))
    ground(d, 1240, (46, 50, 48), (34, 38, 38), seed=822)
    # 江枫
    for x in (180, 340):
        d.line([(x, 1240), (x, 900)], fill=(40, 34, 30, 255), width=12)
        blossom(d, x + 20, 860, 130, 34, [(96, 70, 62), (120, 86, 72), (76, 56, 52)], 823 + x % 7)
    # 渔火与客船
    sp.boat(d, 900, 1160, hull=(52, 40, 34), canopy=(34, 36, 38), shadow=True)
    for x in (860, 960):
        sp.glow(d, x, 1120, 18, layers=4, a0=4, a_step=2, grow=10, color=(255, 186, 110))
    # 寒山寺与钟声
    pagoda(d, 1180, 1140, 3, 130, 250, wall_c=(70, 66, 60), roof_c=(38, 36, 34))
    for i in range(4):
        d.arc([1000 + i * 12, 880 + i * 30, 1300 + i * 12, 1140 + i * 30], 210, 330, fill=(210, 214, 208, 40))
    sp.caption(d, "枫桥夜泊", "〔唐〕张继", ["月落乌啼霜满天，", "江枫渔火对愁眠。", "姑苏城外寒山寺，", "夜半钟声到客船。"],
               note="枫桥 · 夜钟", ink=INK_N, sub=(206, 198, 180), rule=(206, 170, 96))
    return sp.save(img, os.path.join(OUT, "lesson082.png"))


def scene83():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (16, 22, 40)), (0.3, (30, 38, 56)), (0.58, (62, 68, 78)), (1.0, (20, 24, 30))])
    # 月中霜里斗婵娟：双月轮相叠
    softglow(d, 780, 420, 130, color=(226, 230, 238), alpha=70, n=50, grow=5.0)
    d.ellipse([680, 320, 880, 520], fill=(240, 242, 246, 240))
    random.seed(831)
    for i in range(40):
        x = random.randint(700, 860); y = random.randint(344, 496)
        d.ellipse([x - 8, y - 4, x + 14, y + 6], fill=(248, 250, 250, 60))
    # 百尺楼台
    tower(d, 300, 1180, 240, 330, wall=(62, 66, 74), roof=(28, 32, 38))
    for x in (240, 340):
        d.rectangle([x, 1080, x + 24, 1180], fill=(48, 52, 60, 255))
    for i in range(3):
        d.rectangle([250, 900 + i * 70, 360, 930 + i * 70], fill=(86, 90, 100, 235))
    # 水接天
    sp.water(d, 1180, deep=(28, 42, 56), band=(110, 130, 146, 10), ripple=(160, 174, 188, 16))
    # 征雁
    for x, y, s2 in [(1000, 700, 0.7), (1080, 660, 0.6), (1150, 630, 0.5)]:
        bird(d, x, y, (206, 206, 198), s2)
    # 霜华
    random.seed(832)
    for i in range(60):
        x = random.randint(0, 1328); y = random.randint(130, 1000); r = random.randint(1, 2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 236, 240, random.randint(24, 70)))
    sp.caption(d, "霜夜", "〔唐〕李商隐", ["初闻征雁已无蝉，", "百尺楼台水接天。", "青女素娥俱耐冷，", "月中霜里斗婵娟。"],
               note="霜夜 · 婵娟", ink=INK_N, sub=(208, 202, 186), rule=(208, 172, 100))
    return sp.save(img, os.path.join(OUT, "lesson083.png"))


def scene84():
    img, d = sp.canvas(); sp.vgrad(img, d, [(0.0, (232, 238, 236)), (0.34, (226, 234, 230)), (0.62, (200, 212, 204)), (1.0, (124, 140, 124))])
    ground(d, 1120, (186, 192, 176), (168, 176, 160), seed=841)  # 霜白
    # 溪桥
    d.rectangle([80, 1240, 620, 1268], fill=(150, 140, 120, 255))
    for x in range(100, 620, 60):
        d.rectangle([x, 1216, x + 10, 1246], fill=(132, 122, 104, 255))
    d.line([(90, 1214), (610, 1218)], fill=(158, 148, 126, 255), width=6)
    # 溪
    d.ellipse([0, 1300, 760, 1480], fill=(170, 190, 186, 255))
    d.ellipse([30, 1312, 730, 1468], fill=(196, 212, 206, 255))
    # 一树寒梅：枝白如雪
    d.line([(900, 1400), (880, 1000)], fill=(92, 78, 62, 255), width=16)
    for ex, ey in [(740, 940), (1040, 920), (920, 860)]:
        d.line([(886, 1080), (ex, ey)], fill=(92, 78, 62, 255), width=8)
    random.seed(842)
    for bx, by, r in [(740, 940, 120), (1040, 920, 130), (920, 860, 110), (880, 1000, 140)]:
        for i in range(26):
            x = bx + random.randint(-r, r); y = by + random.randint(-r // 2, r // 2)
            rr = random.randint(9, 17)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(248, 248, 244, 240))
    # 村路与人家
    d.rectangle([140, 1000, 420, 1120], fill=(176, 168, 148, 255))
    d.polygon([(110, 1006), (450, 1006), (400, 930), (160, 930)], fill=(112, 100, 82, 255))
    sp.caption(d, "早梅", "〔唐〕张谓", ["一树寒梅白玉条，", "迥临村路傍溪桥。", "不知近水花先发，", "疑是经冬雪未销。"],
               note="早梅 · 溪桥", ink=(46, 54, 46), sub=(86, 94, 74), rule=(142, 134, 90))
    return sp.save(img, os.path.join(OUT, "lesson084.png"))




def cu_column(d, x, y, h=300, dish=70, col=(126, 118, 96)):
    d.rectangle([x - 12, y - h, x + 12, y], fill=col + (255,))
    d.rectangle([x - 34, y - 26, x + 34, y], fill=(104, 96, 78, 255))
    d.ellipse([x - dish, y - h - 22, x + dish, y - h + 26], fill=(150, 142, 118, 255))
    d.ellipse([x - dish + 10, y - h - 12, x + dish - 10, y - h + 16], fill=(190, 182, 156, 255))


def scene85():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (244, 210, 172)), (0.34, (238, 200, 162)), (0.60, (206, 172, 152)), (1.0, (152, 132, 120))])
    sp.glow(d, 1030, 480, 54, layers=9, color=(255, 208, 142), a0=12, a_step=4, grow=26)
    d.ellipse([976, 426, 1084, 534], fill=(252, 228, 184, 245))
    for cy, w, col in [(286, 560, (248, 218, 198)), (246, 460, (250, 226, 194)), (340, 600, (244, 214, 210))]:
        d.ellipse([640 - w, cy - 20, 640 + w, cy + 16], fill=col + (50,))
    sp.ridges(d, 1000, [(952, (182, 176, 158), 22)])
    ground(d, 1000, (160, 144, 124), (138, 124, 106), seed=853)
    d.rectangle([0, 1000, W, 1030], fill=(156, 140, 118, 255))
    ground  # noqa
    hall(d, 760, 1000, 620, 360, wall=(156, 122, 88), roof=(62, 46, 40))
    d.rectangle([700, 790, 820, 1000], fill=(44, 34, 32, 255))
    for x in range(700, 826, 10):
        d.line([(x, 790), (x, 1000)], fill=(64, 50, 44, 255), width=2)
    pagoda(d, 250, 1000, tiers=3, w=150, h=250, wall_c=(118, 86, 90), roof_c=(58, 42, 46))
    # 承露盘：庭中，独立高柱
    cy0 = 1330
    d.rectangle([402, 810, 432, cy0], fill=(112, 98, 84, 255))
    d.ellipse([344, 780, 490, 822], fill=(126, 110, 94, 255))
    d.ellipse([358, 790, 476, 812], fill=(176, 160, 140, 255))
    d.rectangle([366, cy0, 468, cy0 + 26], fill=(104, 90, 78, 255))
    # 庭（淡砖地）
    d.polygon([(0, 1160), (W, 1160), (W, 1776), (0, 1776)], fill=(186, 170, 148, 255))
    for y in range(1260, 1776, 120):
        d.line([(0, y), (W, y)], fill=(178, 162, 140, 255), width=2)
    random.seed(854)
    for i in range(26):
        x = random.randint(10, 1315); y = random.randint(1420, 1740)
        d.line([(x, y), (x - 6, y - 22), (x + 3, y - 36)], fill=(118, 118, 84, 160))
    for bx, by, sc in [(600, 620, 0.9), (650, 660, 0.7)]:
        bird(d, bx, by, (76, 62, 58), s=sc)
    sp.caption(d, "宫词", "〔唐〕王建", ["金殿当头紫阁重，", "仙人掌上玉芙蓉。", "太平天子朝迎日，", "五色云车驾六龙。"],
               note="宫词 · 金殿朝日", ink=(58, 44, 36), sub=(104, 82, 62), rule=(160, 138, 100))
    return sp.save(img, os.path.join(OUT, "lesson085.png"))

def scene86():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (230, 234, 238)), (0.36, (218, 222, 216)), (0.62, (196, 196, 180)), (1.0, (124, 124, 108))])
    sp.ridges(d, 1060, [(1000, (192, 192, 178), 22), (1040, (174, 174, 160), 14)])
    ground(d, 1084, (176, 172, 150), (154, 150, 130), seed=861)
    d.rectangle([0, 1084, W, 1106], fill=(168, 162, 140, 255))
    # 茅舍（左）
    d.polygon([(150, 1084), (150, 944), (620, 944), (620, 1084)], fill=(160, 148, 126, 255))
    d.polygon([(112, 948), (200, 876), (570, 876), (656, 948)], fill=(104, 88, 62, 255))
    for i in range(15):
        x = 166 + i * 31
        d.line([(x, 944), (x + 14, 878)], fill=(140, 120, 86, 255), width=3)
    # 窗（灯在其中）
    d.rectangle([246, 962, 456, 1076], fill=(96, 78, 58, 255))
    d.rectangle([262, 976, 440, 1062], fill=(250, 218, 154, 255))
    # 窗内：半身人影（坐读，不画正脸）
    d.ellipse([318, 988, 366, 1036], fill=(58, 50, 44, 255))
    d.polygon([(292, 1062), (300, 1028), (318, 1012), (366, 1012), (384, 1030), (392, 1062)], fill=(58, 60, 72, 255))
    d.polygon([(300, 1052), (392, 1052), (392, 1062), (300, 1062)], fill=(44, 46, 56, 255))
    for x in (352, 440):
        d.line([(x, 976), (x, 1062)], fill=(96, 78, 58, 255), width=5)
    d.line([(262, 1018), (440, 1018)], fill=(96, 78, 58, 255), width=5)
    d.rectangle([246, 1070, 456, 1092], fill=(124, 100, 68, 255))
    sp.glow(d, 350, 1096, 44, layers=6, color=(255, 206, 132), a0=7, a_step=3, grow=18)
    # 邻家墙
    wall(d, 1076, 220, x0=780, x1=1328, body=(148, 138, 118), cap=(96, 86, 70))
    # 枯枝
    d.line([(1030, 1180), (1010, 900)], fill=(88, 72, 56, 255), width=14)
    for ex, ey in [(880, 960), (1160, 940), (950, 840)]:
        d.line([(1016, 1000), (ex, ey)], fill=(88, 72, 56, 255), width=7)
    # 门前土路：由舍前连到下缘
    d.polygon([(340, 1092), (600, 1092), (860, 1776), (200, 1776)], fill=(192, 184, 162, 255))
    random.seed(862)
    for i in range(46):
        x = random.randint(60, 1290); y = random.randint(1300, 1740)
        if x < 700 and y > 1200:
            continue
        d.line([(x, y), (x - 6, y - 20), (x + 3, y - 34)], fill=(126, 124, 88, 170))
    sp.caption(d, "清明", "〔宋〕王禹偁", ["无花无酒过清明，", "兴味萧然似野僧。", "昨日邻家乞新火，", "晓窗分与读书灯。"],
               note="清明 · 晓窗", ink=(48, 50, 48), sub=(88, 92, 84), rule=(150, 146, 108))
    return sp.save(img, os.path.join(OUT, "lesson086.png"))

def scene87():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (234, 238, 228)), (0.34, (222, 228, 212)), (0.60, (200, 206, 186)), (1.0, (140, 146, 124))])
    sp.ridges(d, 1040, [(980, (184, 190, 172), 24), (1020, (166, 172, 152), 16)])
    ground(d, 1040, (162, 166, 138), (140, 146, 118), seed=871)
    d.polygon([(0, 1420), (W, 1390), (W, 1776), (0, 1776)], fill=(124, 146, 140, 255))
    for y in range(1440, 1776, 26):
        sp.hline(d, y, 0, W, (166, 184, 176, 24))
    d.polygon([(0, 1416), (W, 1386), (W, 1400), (0, 1430)], fill=(150, 152, 124, 255))
    # 古木：干＋枝＋叶簇
    d.line([(200, 1430), (232, 980)], fill=(58, 50, 40, 255), width=64)
    for ex, ey, wd in [(60, 900, 30), (420, 860, 26), (140, 780, 18)]:
        d.line([(226, 1060), (ex, ey)], fill=(58, 50, 40, 255), width=wd)
    random.seed(872)
    for bx, by, r in [(80, 900, 210), (420, 850, 200), (170, 770, 160), (300, 760, 150)]:
        for i in range(46):
            x = bx + random.randint(-r, r); y = by + random.randint(-int(r * .55), int(r * .45))
            rr = random.randint(16, 30)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(88, 106, 72), (104, 120, 80), (74, 92, 64), (116, 130, 88)]) + (225,))
    # 系舟
    sp.boat(d, 340, 1450, hull=(60, 46, 32), lip=(88, 64, 42), canopy=(52, 52, 44), pole=True, shadow=False)
    d.line([(452, 1432), (556, 1400)], fill=(74, 58, 40, 255), width=5)
    # 石拱桥（实心弧＋拱洞＋桥面）
    d.pieslice([540, 1180, 1120, 1600], 180, 360, fill=(170, 164, 146, 255))
    d.pieslice([600, 1260, 1060, 1540], 180, 360, fill=(124, 146, 140, 255))
    d.arc([540, 1180, 1120, 1600], 180, 360, fill=(198, 192, 174, 255), width=10)
    for k in range(9):
        ang = 3.14159 * (k / 8.0)
        import math
        x = 830 + 272 * math.cos(ang); y = 1390 - 200 * math.sin(ang)
        d.rectangle([x - 8, y, x + 8, y + 26], fill=(152, 146, 128, 255))
    # 杖藜者：桥上背影
    d.ellipse([802, 1000, 858, 1054], fill=(58, 56, 58, 255))
    d.polygon([(780, 1188), (792, 1068), (862, 1068), (880, 1188)], fill=(64, 68, 80, 255))
    d.line([(880, 1184), (948, 1226)], fill=(96, 74, 50, 255), width=8)
    # 柳（右）
    d.line([(1180, 1420), (1196, 1080)], fill=(86, 72, 50, 255), width=26)
    random.seed(873)
    for i in range(120):
        x = 1196 + random.randint(-150, 150); y = 1080 + random.randint(-30, 330)
        d.line([(x, y), (x + random.randint(-14, 14), y + random.randint(16, 40))], fill=(156, 176, 104, 220), width=2)
    # 杏花：桥东一树
    d.line([(1020, 1200), (1050, 940)], fill=(92, 74, 58, 255), width=16)
    for ex, ey in [(920, 960), (1160, 930)]:
        d.line([(1046, 1020), (ex, ey)], fill=(92, 74, 58, 255), width=9)
    random.seed(874)
    for bx, by, r in [(920, 950, 90), (1150, 930, 86), (1046, 900, 80)]:
        for i in range(28):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(9, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(246, 214, 222, 235))
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(230, 176, 190, 240))
    rain(d, n=200, seed=876, col=(212, 220, 220))
    sp.caption(d, "绝句", "〔宋〕志南", ["古木阴中系短篷，", "杖藜扶我过桥东。", "沾衣欲湿杏花雨，", "吹面不寒杨柳风。"],
               note="绝句 · 杏花雨", ink=(44, 50, 42), sub=(84, 92, 74), rule=(146, 150, 104))
    return sp.save(img, os.path.join(OUT, "lesson087.png"))


def scene88():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (238, 240, 236)), (0.32, (228, 232, 228)), (0.58, (206, 212, 206)), (1.0, (160, 170, 164))])
    sp.ridges(d, 1000, [(940, (176, 188, 184), 26), (974, (156, 168, 162), 18)])
    sp.water(d, 1000, deep=(132, 152, 152), band=(180, 198, 192, 22), ripple=(202, 216, 208, 46))
    sp.light_path(d, 500, 1000, color=(252, 242, 208), n=120, width0=30, grow=2.4, alpha0=78)
    for cx, cy, w in [(1080, 760, 420), (1000, 880, 360), (1200, 640, 300)]:
        d.ellipse([cx - w, cy - 26, cx + w, cy + 22], fill=(222, 230, 228, 68))
    rain(d, n=150, seed=881, col=(210, 220, 218))
    sp.boat(d, 540, 1240, hull=(56, 42, 30), lip=(86, 62, 40), canopy=(52, 50, 42), pole=True, shadow=False)
    figure(d, 500, 1200, h=210, cloth=(74, 76, 86), skin=(204, 174, 142))
    # 远岸垂柳（右）
    d.line([(1250, 1010), (1264, 780)], fill=(92, 78, 54, 255), width=18)
    random.seed(882)
    for i in range(90):
        x = 1264 + random.randint(-120, 120); y = 780 + random.randint(-20, 300)
        d.line([(x, y), (x + random.randint(-16, 16), y + random.randint(40, 110))], fill=(150, 170, 100, 210), width=2)
    sp.caption(d, "饮湖上初晴后雨", "〔宋〕苏轼", ["水光潋滟晴方好，", "山色空蒙雨亦奇。", "欲把西湖比西子，", "淡妆浓抹总相宜。"],
               note="西湖 · 晴雨", ink=(40, 48, 46), sub=(84, 94, 88), rule=(146, 150, 110))
    return sp.save(img, os.path.join(OUT, "lesson088.png"))

def scene89():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 236, 230)), (0.36, (222, 226, 216)), (0.62, (196, 198, 180)), (1.0, (134, 136, 118))])
    sp.ridges(d, 1080, [(1020, (190, 194, 178), 20)])
    ground(d, 1080, (172, 170, 150), (150, 148, 130), seed=891)
    d.rectangle([0, 1080, W, 1104], fill=(164, 162, 142, 255))
    # 茅舍（右后）
    d.polygon([(940, 1104), (940, 1010), (1210, 1010), (1210, 1104)], fill=(148, 136, 112, 255))
    d.polygon([(906, 1014), (972, 946), (1184, 946), (1244, 1014)], fill=(104, 84, 54, 255))
    for i in range(9):
        x = 960 + i * 30
        d.line([(x, 1010), (x + 10, 950)], fill=(134, 110, 72, 255), width=3)
    d.rectangle([1040, 1030, 1114, 1104], fill=(50, 42, 34, 255))
    # 竹篱（中景，短）
    base, top = 1300, 1216
    for x in range(-10, 1330, 40):
        d.line([(x, base), (x + 6, top)], fill=(126, 104, 66, 255), width=9)
    for y in (1236, 1272):
        d.line([(0, y), (W, y + 6)], fill=(146, 122, 76, 255), width=7)
    # 一树白梅（左中）
    d.line([(420, 1300), (410, 1010)], fill=(84, 70, 56, 255), width=22)
    for ex, ey in [(250, 960), (600, 940), (430, 880)]:
        d.line([(410, 1090), (ex, ey)], fill=(84, 70, 56, 255), width=11)
    random.seed(892)
    for bx, by, r in [(250, 960, 116), (600, 940, 122), (430, 870, 96), (520, 1020, 86)]:
        for i in range(30):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(10, 18)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 250, 246, 238))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(232, 208, 194, 235))
    # 篱外一鹤
    ex, ey = 880, 1300
    d.ellipse([ex - 58, ey - 112, ex + 46, ey - 42], fill=(250, 250, 246, 255))
    d.line([(ex + 10, ey - 104), (ex + 46, ey - 210)], fill=(250, 250, 246, 255), width=16)
    d.ellipse([ex + 28, ey - 232, ex + 68, ey - 196], fill=(250, 250, 246, 255))
    d.polygon([(ex + 66, ey - 216), (ex + 118, ey - 206), (ex + 66, ey - 196)], fill=(214, 158, 66, 255))
    d.line([(ex - 6, ey - 44), (ex - 12, ey)], fill=(196, 176, 96, 255), width=5)
    d.line([(ex + 26, ey - 44), (ex + 34, ey)], fill=(196, 176, 96, 255), width=5)
    d.line([(ex + 6, ey - 70), (ex + 20, ey - 40)], fill=(220, 224, 210, 255), width=4)
    random.seed(893)
    for i in range(26):
        x = random.randint(10, 1300); y = random.randint(1440, 1740)
        d.line([(x, y), (x - 6, y - 18), (x + 3, y - 30)], fill=(112, 122, 82, 150))
    sp.caption(d, "梅", "〔宋〕王淇", ["不受尘埃半点侵，", "竹篱茅舍自甘心。", "只因误识林和靖，", "惹得诗人说到今。"],
               note="梅 · 竹篱", ink=(42, 44, 42), sub=(82, 86, 78), rule=(142, 140, 104))
    return sp.save(img, os.path.join(OUT, "lesson089.png"))


def scene90():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (188, 200, 212)), (0.30, (204, 212, 214)), (0.58, (200, 206, 204)), (1.0, (146, 152, 152))])
    sp.moon(d, 1010, 420, 58, halo=8, warm=(240, 242, 232))
    sp.ridges(d, 1120, [(1060, (186, 196, 200), 22), (1100, (172, 182, 186), 14)])
    ground(d, 1120, (208, 212, 210), (190, 194, 192), seed=901)
    d.rectangle([0, 1120, W, 1144], fill=(200, 204, 202, 255))
    # 雪坡（左低右高）
    d.polygon([(0, 1290), (400, 1250), (700, 1300), (700, 1776), (0, 1776)], fill=(216, 220, 218, 255))
    # 池水（左下）与沙（右下）
    d.ellipse([-160, 1400, 560, 1620], fill=(154, 170, 176, 255))
    d.ellipse([-120, 1414, 520, 1600], fill=(182, 200, 202, 255))
    d.polygon([(560, 1560), (1328, 1520), (1328, 1776), (520, 1776)], fill=(206, 196, 174, 255))
    # 烟带
    for cx, cy, w in [(700, 940, 520), (1080, 1000, 380), (400, 1040, 340)]:
        d.ellipse([cx - w, cy - 22, cx + w, cy + 18], fill=(228, 232, 230, 60))
    # 南枝（自左下出枝，两三花）
    d.line([(120, 1500), (300, 1210)], fill=(74, 62, 50, 255), width=18)
    d.line([(300, 1210), (352, 1010), ], fill=(74, 62, 50, 255), width=14)
    for ex, ey, wd in [(452, 1120, 10), (250, 1150, 10), (390, 1060, 8)]:
        d.line([(320, 1150), (ex, ey)], fill=(74, 62, 50, 255), width=wd)
    random.seed(902)
    for bx, by, r, n in [(452, 1114, 26, 3), (392, 1054, 24, 2), (250, 1146, 22, 2)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(13, 19)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(252, 250, 246, 245))
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(232, 206, 194, 240))
    # 枝上积雪
    d.line([(310, 1200), (352, 1020)], fill=(246, 248, 246, 255), width=6)
    d.ellipse([128, 1470, 250, 1512], fill=(246, 248, 246, 240))
    random.seed(903)
    for i in range(26):
        x = random.randint(360, 1290); y = random.randint(1450, 1740)
        d.line([(x, y), (x - 6, y - 16)], fill=(150, 156, 142, 150))
    sp.caption(d, "早春", "〔宋〕白玉蟾", ["南枝才放两三花，", "雪里吟香弄粉些。", "淡淡著烟浓著月，", "深深笼水浅笼沙。"],
               note="早春 · 雪枝", ink=(42, 50, 52), sub=(84, 94, 96), rule=(148, 154, 146))
    return sp.save(img, os.path.join(OUT, "lesson090.png"))


def snow_drift(d, x0, x1, y, col=(236, 240, 240)):
    d.ellipse([x0, y - 60, x1, y + 20], fill=col + (255,))


def scene91():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (196, 208, 218)), (0.34, (212, 220, 222)), (0.62, (214, 218, 214)), (1.0, (162, 168, 164))])
    sp.ridges(d, 1080, [(1020, (194, 202, 206), 20)])
    ground(d, 1080, (232, 236, 234), (214, 218, 214), seed=911)
    snow_drift(d, -60, 700, 1100); snow_drift(d, 620, 1340, 1096)
    # 梅树：干自雪中出
    d.line([(470, 1230), (452, 980)], fill=(78, 66, 54, 255), width=24)
    for ex, ey, wd in [(300, 930, 12), (640, 900, 11), (470, 850, 9)]:
        d.line([(456, 1040), (ex, ey)], fill=(78, 66, 54, 255), width=wd)
    random.seed(912)
    for bx, by, r, n in [(300, 930, 110, 26), (640, 900, 120, 28), (470, 850, 90, 20)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(10, 17)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(252, 250, 246, 242))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(230, 200, 190, 238))
    # 枝上积雪
    d.line([(462, 1050), (310, 936)], fill=(246, 250, 250, 255), width=7)
    d.line([(462, 1050), (634, 906)], fill=(246, 250, 250, 255), width=7)
    # 雪压草梢、远处一抹寒
    random.seed(913)
    for i in range(30):
        x = random.randint(10, 1300); y = random.randint(1420, 1740)
        d.line([(x, y), (x - 6, y - 22)], fill=(198, 202, 196, 190))
    sp.caption(d, "雪梅", "〔宋〕卢梅坡", ["梅雪争春未肯降，", "骚人阁笔费评章。", "梅须逊雪三分白，", "雪却输梅一段香。"],
               note="雪梅 · 争春", ink=(50, 56, 58), sub=(92, 98, 98), rule=(154, 158, 148))
    return sp.save(img, os.path.join(OUT, "lesson091.png"))


def scene92():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 196, 176)), (0.30, (232, 198, 172)), (0.56, (206, 176, 158)), (1.0, (130, 116, 108))])
    d.ellipse([948, 470, 1072, 594], fill=(250, 214, 176, 232))
    sp.ridges(d, 1080, [(1020, (176, 170, 160), 22)])
    ground(d, 1080, (222, 220, 212), (200, 198, 190), seed=921)
    # 雪地远坡
    d.ellipse([-80, 1090, 780, 1180], fill=(238, 238, 232, 255))
    # 梅（左）
    d.line([(320, 1230), (330, 1010)], fill=(80, 66, 54, 255), width=18)
    for ex, ey in [(190, 1030), (470, 1000)]:
        d.line([(328, 1090), (ex, ey)], fill=(80, 66, 54, 255), width=8)
    random.seed(922)
    for bx, by, r, n in [(190, 1030, 78, 18), (470, 1000, 76, 16)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(9, 15)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(252, 248, 244, 240))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(228, 198, 188, 236))
    # 案（案上一纸、一笔）
    d.rectangle([720, 1180, 1180, 1210], fill=(120, 86, 58, 255))
    d.rectangle([760, 1210, 800, 1330], fill=(104, 72, 48, 255))
    d.rectangle([1100, 1210, 1140, 1330], fill=(104, 72, 48, 255))
    d.polygon([(800, 1150), (940, 1120), (1100, 1150), (960, 1180)], fill=(250, 246, 236, 255))
    d.line([(1010, 1140), (1076, 1060)], fill=(72, 56, 40, 255), width=9)
    # 飞雪
    random.seed(923)
    for i in range(260):
        x = random.randint(20, 1310); y = random.randint(120, 1500)
        r = random.randint(3, 7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(252, 252, 250, 200))
    sp.caption(d, "雪梅", "〔宋〕卢梅坡", ["有梅无雪不精神，", "有雪无诗俗了人。", "日暮诗成天又雪，", "与梅并作十分春。"],
               note="雪梅 · 十分春", ink=(58, 44, 38), sub=(104, 82, 66), rule=(160, 132, 96))
    return sp.save(img, os.path.join(OUT, "lesson092.png"))


def scene93():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 214, 168)), (0.32, (226, 206, 158)), (0.58, (188, 180, 146)), (1.0, (116, 118, 98))])
    sp.ridges(d, 1080, [(1010, (176, 176, 148), 26)])
    ground(d, 1080, (150, 158, 116), (128, 136, 98), seed=931)
    sp.grass(d, 0, 1328, 1240, slope=6, col=(112, 124, 76, 170), step=19)
    sp.grass(d, 0, 1328, 1500, slope=5, col=(126, 138, 84, 160), step=21)
    # 远村、牛群
    sp.hut(d, 1010, 1080, roof=(110, 92, 60), wall=(120, 108, 84), lamp=None)
    for cx, cy, w, h in [(700, 1170, 150, 90), (830, 1150, 128, 78)]:
        d.ellipse([cx - w // 2, cy - h, cx + w // 2, cy], fill=(84, 74, 62, 255))
        d.ellipse([cx - w // 2 - 14, cy - h - 6, cx - w // 2 + 20, cy - h + 26], fill=(84, 74, 62, 255))
        d.line([(cx - w // 2 + 20, cy), (cx - w // 2 + 24, cy + 20)], fill=(84, 74, 62, 255), width=6)
        d.line([(cx + w // 2 - 24, cy), (cx + w // 2 - 20, cy + 20)], fill=(84, 74, 62, 255), width=6)
    # 牧童：蓑衣卧地，草帽、短笛
    # 蓑衣（卧地的斗篷形）与草帽
    d.ellipse([260, 1330, 620, 1440], fill=(120, 106, 72, 255))
    d.ellipse([300, 1340, 580, 1430], fill=(96, 84, 60, 255))
    d.arc([300, 1340, 580, 1430], 200, 340, fill=(142, 126, 86, 255), width=8)
    for k in range(6):
        d.line([(320 + k * 44, 1350), (300 + k * 44, 1424)], fill=(126, 112, 78, 255), width=3)
    d.ellipse([196, 1372, 268, 1416], fill=(236, 228, 202, 255))
    d.line([(212, 1414), (196, 1440)], fill=(86, 72, 52, 255), width=8)
    # 月（黄昏初上）
    sp.moon(d, 1050, 760, 44, halo=6, warm=(248, 240, 208))
    sp.caption(d, "牧童", "〔唐〕吕岩", ["草铺横野六七里，", "笛弄晚风三四声。", "归来饱饭黄昏后，", "不脱蓑衣卧月明。"],
               note="牧童 · 卧月", ink=(48, 46, 36), sub=(92, 88, 62), rule=(154, 142, 92))
    return sp.save(img, os.path.join(OUT, "lesson093.png"))


def scene94():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (46, 58, 74)), (0.34, (60, 74, 92)), (0.60, (74, 88, 100)), (1.0, (34, 42, 50))])
    sp.moon(d, 960, 420, 56, halo=8, warm=(240, 238, 220))
    sp.ridges(d, 1000, [(950, (62, 74, 88), 22)])
    sp.water(d, 1000, deep=(36, 50, 64), band=(140, 156, 176, 18), ripple=(170, 186, 200, 30))
    sp.light_path(d, 960, 1000, color=(238, 236, 210), n=90, width0=22, grow=2.6, alpha0=58)
    # 岸与酒家
    wall(d, 1000, 120, x0=0, x1=1328, body=(66, 70, 78), cap=(44, 46, 52))
    d.rectangle([1040, 880, 1220, 1000], fill=(58, 60, 66, 255))
    d.polygon([(1016, 884), (1060, 840), (1204, 840), (1244, 884)], fill=(38, 40, 46, 255))
    wine_flag(d, 1180, 856)
    d.rectangle([1100, 900, 1180, 1000], fill=(96, 74, 50, 255))
    sp.glow(d, 1116, 936, 44, layers=7, color=(255, 194, 116), a0=8, a_step=3, grow=18)
    # 舟
    sp.boat(d, 420, 1300, hull=(52, 44, 38), lip=(74, 62, 48), canopy=(46, 48, 44), pole=True, shadow=False)
    figure(d, 380, 1260, h=190, cloth=(58, 62, 78), skin=(196, 172, 146))
    # 烟
    for cx, cy, w in [(500, 880, 460), (900, 920, 380), (300, 950, 340)]:
        d.ellipse([cx - w, cy - 26, cx + w, cy + 22], fill=(96, 108, 122, 66))
    sp.caption(d, "泊秦淮", "〔唐〕杜牧", ["烟笼寒水月笼沙，", "夜泊秦淮近酒家。", "商女不知亡国恨，", "隔江犹唱后庭花。"],
               note="秦淮 · 夜泊", ink=(228, 226, 214), sub=(178, 180, 168), rule=(120, 126, 130))
    return sp.save(img, os.path.join(OUT, "lesson094.png"))


def scene95():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (196, 214, 214)), (0.34, (206, 220, 218)), (0.60, (196, 206, 200)), (1.0, (128, 140, 136))])
    sp.moon(d, 420, 470, 46, halo=7, warm=(240, 240, 226))
    sp.ridges(d, 1020, [(960, (168, 182, 180), 24)])
    sp.water(d, 1020, deep=(120, 148, 146), band=(172, 192, 188, 18), ripple=(198, 214, 208, 34))
    # 沙洲与苔岸
    d.polygon([(0, 1180), (420, 1140), (620, 1200), (300, 1290), (0, 1290)], fill=(216, 206, 178, 255))
    d.ellipse([-40, 1250, 360, 1330], fill=(96, 118, 74, 255))
    random.seed(951)
    for i in range(70):
        x = random.randint(0, 400); y = random.randint(1250, 1320)
        d.ellipse([x - 8, y - 6, x + 8, y + 6], fill=(108, 130, 82, 220))
    # 归雁：斜行数只
    for bx, by, s in [(900, 520, 1.5), (990, 590, 1.4), (1080, 650, 1.2), (1120, 470, 1.1)]:
        d.line([(bx - 26 * s, by + 6 * s), (bx, by - 10 * s)], fill=(54, 54, 52, 255), width=int(6 * s))
        d.line([(bx, by - 10 * s), (bx + 26 * s, by + 6 * s)], fill=(54, 54, 52, 255), width=int(6 * s))
    # 月下瑟：弦纹（借作夜月琴声）
    d.line([(760, 1020), (1180, 1020)], fill=(160, 128, 96, 200), width=6)
    random.seed(952)
    for i in range(60):
        x = random.randint(20, 700); y = random.randint(1400, 1740)
        d.line([(x, y), (x - 4, y - 20)], fill=(150, 166, 140, 150))
    sp.caption(d, "归雁", "〔唐〕钱起", ["潇湘何事等闲回，", "水碧沙明两岸苔。", "二十五弦弹夜月，", "不胜清怨却飞来。"],
               note="归雁 · 潇湘", ink=(42, 52, 52), sub=(84, 94, 92), rule=(146, 154, 142))
    return sp.save(img, os.path.join(OUT, "lesson095.png"))


def scene96():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (60, 56, 52)), (0.34, (78, 70, 62)), (0.62, (92, 82, 70)), (1.0, (58, 52, 46))])
    # 一面墙
    d.rectangle([0, 0, 1328, 1300], fill=(112, 100, 88, 255))
    for y in range(0, 1300, 90):
        d.line([(0, y), (1328, y)], fill=(104, 92, 80, 255), width=2)
    # 地面
    d.rectangle([0, 1300, 1328, 1776], fill=(86, 76, 66, 255))
    # 炉（右）：砖炉与火
    d.rectangle([900, 1250, 1200, 1500], fill=(96, 82, 68, 255))
    d.polygon([(880, 1252), (940, 1210), (1160, 1210), (1220, 1252)], fill=(72, 62, 52, 255))
    d.ellipse([960, 1260, 1140, 1360], fill=(70, 58, 48, 255))
    random.seed(961)
    for i in range(3):
        x = 980 + i * 50; y = 1300 + (i % 2) * 24
        d.rectangle([x, y - 30, x + 90, y], fill=(120, 92, 62, 255))
    for k in range(5):
        rr = 70 + k * 22
        d.ellipse([1040 - rr, 1330 - rr, 1040 + rr, 1330 + rr], fill=(255, 160, 90, 14))
    d.polygon([(1000, 1330), (1030, 1270), (1050, 1300), (1074, 1256), (1096, 1330)], fill=(242, 168, 96, 255))
    # 一团茅草（左）：蓬蓬一堆
    random.seed(962)
    for i in range(80):
        x = 300 + random.randint(-110, 110); y = 1400 + random.randint(-40, 60)
        ang = random.uniform(-1.2, 1.2)
        d.line([(x, y), (x + 60 * ang, y - random.randint(60, 150))], fill=(184, 164, 108, 220), width=3)
    # 一点余火与烟
    sp.glow(d, 300, 1400, 40, layers=6, color=(240, 170, 90), a0=8, a_step=3, grow=16)
    for cx, cy, w in [(300, 900, 160), (360, 760, 120), (260, 640, 90)]:
        d.ellipse([cx - w, cy - 22, cx + w, cy + 18], fill=(150, 148, 142, 44))
    sp.caption(d, "题壁", "佚名", ["一团茅草乱蓬蓬，", "蓦地烧天蓦地空。", "争似满炉煨榾柮，", "慢腾腾地暖烘烘。"],
               note="题壁 · 炉火", ink=(232, 224, 208), sub=(196, 184, 164), rule=(150, 130, 96))
    return sp.save(img, os.path.join(OUT, "lesson096.png"))


def scene97():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (238, 226, 206)), (0.32, (232, 216, 194)), (0.58, (206, 194, 176)), (1.0, (146, 142, 126))])
    sp.ridges(d, 1080, [(1020, (196, 190, 174), 22)])
    ground(d, 1080, (176, 168, 138), (152, 146, 120), seed=971)
    d.rectangle([0, 1080, W, 1110], fill=(168, 160, 132, 255))
    # 花树（左）：一树春红
    d.line([(300, 1230), (316, 990)], fill=(78, 62, 48, 255), width=20)
    for ex, ey in [(150, 1010), (470, 980)]:
        d.line([(312, 1080), (ex, ey)], fill=(78, 62, 48, 255), width=9)
    random.seed(972)
    for bx, by, r, n in [(150, 1010, 96, 22), (470, 980, 92, 20), (316, 940, 88, 18)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(9, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(240, 200, 204), (232, 186, 194), (246, 214, 216)]) + (236,))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(206, 148, 152, 235))
    # 落花满地
    random.seed(973)
    for i in range(70):
        x = random.randint(40, 1290); y = random.randint(1220, 1700)
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=random.choice([(236, 196, 200), (222, 176, 186)]) + (215,))
    # 窗（右）：半开，晨光
    d.rectangle([860, 900, 1240, 1210], fill=(96, 78, 58, 255))
    d.rectangle([880, 918, 1220, 1192], fill=(250, 240, 220, 255))
    for x in (1000, 1100):
        d.rectangle([x, 918, x + 8, 1192], fill=(104, 84, 62, 255))
    d.rectangle([880, 1050, 1220, 1058], fill=(104, 84, 62, 255))
    sp.glow(d, 1050, 1150, 120, layers=8, color=(255, 226, 168), a0=8, a_step=2, grow=30)
    # 啼鸟
    bird(d, 640, 760, (72, 60, 56), s=1.6)
    bird(d, 760, 690, (86, 70, 62), s=1.2)
    sp.caption(d, "春眠", "〔唐〕孟浩然", ["春眠不觉晓，", "处处闻啼鸟。", "夜来风雨声，", "花落知多少。"],
               note="春晓 · 花落", ink=(54, 46, 38), sub=(100, 86, 64), rule=(160, 140, 100))
    return sp.save(img, os.path.join(OUT, "lesson097.png"))


def scene98():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (228, 228, 222)), (0.34, (218, 220, 212)), (0.60, (196, 196, 182)), (1.0, (132, 132, 116))])
    sp.ridges(d, 1100, [(1040, (190, 190, 176), 20)])
    ground(d, 1100, (170, 168, 146), (146, 144, 124), seed=981)
    d.rectangle([0, 1100, W, 1128], fill=(160, 158, 136, 255))
    # 门（右）：叩而不应
    d.rectangle([860, 780, 1240, 1108], fill=(120, 96, 68, 255))
    d.rectangle([880, 800, 1220, 1108], fill=(84, 66, 48, 255))
    for x in (960, 1040, 1120):
        d.line([(x, 800), (x, 1108)], fill=(176, 150, 106, 255), width=4)
    d.ellipse([1046, 930, 1074, 1000], fill=(196, 170, 112, 255))
    # 门前石阶与叩门者（背影）
    d.rectangle([820, 1108, 1280, 1128], fill=(176, 172, 152, 255))
    d.ellipse([790, 940, 848, 1000], fill=(60, 56, 52, 255))
    d.polygon([(768, 1128), (782, 1006), (856, 1006), (872, 1128)], fill=(70, 74, 88, 255))
    d.line([(872, 1128), (912, 1024)], fill=(96, 82, 62, 255), width=7)
    # 梅（左）：梅早
    d.line([(330, 1230), (346, 1010)], fill=(80, 66, 52, 255), width=18)
    for ex, ey in [(190, 1030), (480, 1000)]:
        d.line([(342, 1080), (ex, ey)], fill=(80, 66, 52, 255), width=8)
    random.seed(982)
    for bx, by, r, n in [(190, 1030, 86, 16), (480, 1000, 84, 14)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(10, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 248, 242, 240))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(226, 200, 188, 236))
    # 空庭落叶
    random.seed(983)
    for i in range(30):
        x = random.randint(560, 820); y = random.randint(1240, 1700)
        d.line([(x, y), (x - 12, y - 6)], fill=(176, 160, 120, 200), width=4)
    sp.caption(d, "访袁拾遗不遇", "〔唐〕孟浩然", ["洛阳访才子，", "江岭作流人。", "闻说梅花早，", "何如此地春。"],
               note="洛阳 · 访友不遇", ink=(50, 50, 44), sub=(96, 96, 78), rule=(154, 150, 112))
    return sp.save(img, os.path.join(OUT, "lesson098.png"))


def scene99():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (58, 72, 88)), (0.30, (70, 86, 100)), (0.56, (88, 104, 112)), (1.0, (34, 44, 52))])
    sp.moon(d, 980, 400, 52, halo=8, warm=(240, 240, 224))
    sp.ridges(d, 1000, [(950, (70, 84, 96), 20)])
    sp.water(d, 1000, deep=(44, 60, 72), band=(140, 160, 172, 16), ripple=(174, 192, 200, 30))
    sp.light_path(d, 980, 1000, color=(236, 238, 218), n=80, width0=20, grow=2.6, alpha0=54)
    # 门与岸
    wall(d, 1000, 150, x0=0, x1=1328, body=(64, 68, 74), cap=(42, 44, 48))
    d.rectangle([60, 830, 520, 1004], fill=(74, 66, 58, 255))
    d.rectangle([96, 856, 480, 1004], fill=(52, 46, 40, 255))
    sp.glow(d, 300, 940, 90, layers=8, color=(255, 198, 122), a0=8, a_step=3, grow=22)
    # 马（主人留骑）
    d.ellipse([430, 1010, 640, 1090], fill=(70, 62, 54, 255))
    d.ellipse([596, 940, 690, 1030], fill=(70, 62, 54, 255))
    d.line([(470, 1086), (466, 1128)], fill=(70, 62, 54, 255), width=9)
    d.line([(600, 1086), (606, 1128)], fill=(70, 62, 54, 255), width=9)
    # 舟与远客
    sp.boat(d, 760, 1290, hull=(50, 44, 40), lip=(74, 62, 50), canopy=(44, 46, 44), pole=True, shadow=False)
    figure(d, 720, 1250, h=180, cloth=(62, 68, 84), skin=(198, 174, 146))
    sp.caption(d, "送郭司仓", "〔唐〕王昌龄", ["映门淮水绿，", "留骑主人心。", "明月随良掾，", "春潮夜夜深。"],
               note="淮水 · 送别", ink=(228, 226, 212), sub=(180, 184, 172), rule=(122, 130, 132))
    return sp.save(img, os.path.join(OUT, "lesson099.png"))


def scene100():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 232, 216)), (0.32, (222, 226, 204)), (0.58, (198, 198, 172)), (1.0, (138, 136, 112))])
    sp.ridges(d, 1030, [(980, (188, 190, 166), 22)])
    ground(d, 1030, (168, 164, 130), (146, 142, 112), seed=1001)
    # 大道直如发（透视线收于地平）
    d.polygon([(420, 1030), (900, 1030), (1280, 1776), (40, 1776)], fill=(196, 186, 156, 255))
    for k in range(9):
        t = k / 8.0
        y = 1030 + (746 * t * t)
        half = (240 + 380 * t * t)
        d.line([(660 - half, y), (660 + half, y)], fill=(178, 168, 138, 255), width=max(2, int(2 + 7 * t)))
    # 两侧柳
    for bx in (150, 1170):
        d.line([(bx, 1200), (bx + 14, 930)], fill=(86, 72, 50, 255), width=16)
        random.seed(1002 + bx)
        for i in range(70):
            x = bx + 14 + random.randint(-90, 90); y = 930 + random.randint(-20, 220)
            d.line([(x, y), (x + random.randint(-12, 12), y + random.randint(26, 60))], fill=(150, 172, 96, 215), width=2)
    # 五陵公子：双骑
    for cx, s in [(700, 1.0), (800, 0.9)]:
        d.ellipse([cx - 60 * s, 1180, cx + 60 * s, 1260], fill=(74, 60, 48, 255))
        d.ellipse([cx + 46 * s, 1112, cx + 96 * s, 1164], fill=(74, 60, 48, 255))
        d.line([(cx - 40 * s, 1256), (cx - 44 * s, 1300)], fill=(74, 60, 48, 255), width=8)
        d.line([(cx + 40 * s, 1256), (cx + 46 * s, 1300)], fill=(74, 60, 48, 255), width=8)
        d.ellipse([cx - 16 * s, 1100, cx + 20 * s, 1142], fill=(62, 56, 60, 255))
        d.polygon([(cx - 26 * s, 1196), (cx - 18 * s, 1136), (cx + 22 * s, 1136), (cx + 30 * s, 1196)], fill=(92, 66, 62, 255))
        sp.glow(d, cx + 60 * s, 1150, 26, layers=5, color=(236, 226, 186), a0=8, a_step=3, grow=10)
    sp.caption(d, "洛阳道", "〔唐〕储光羲", ["大道直如发，", "春来佳气多。", "五陵贵公子，", "双双鸣玉珂。"],
               note="洛阳 · 大道", ink=(48, 50, 38), sub=(92, 94, 66), rule=(150, 148, 96))
    return sp.save(img, os.path.join(OUT, "lesson100.png"))


def scene101():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 214, 220)), (0.32, (214, 220, 220)), (0.60, (198, 200, 190)), (1.0, (140, 142, 134))])
    # 山（敬亭）
    d.polygon([(0, 1080), (360, 720), (560, 940), (760, 660), (1080, 1010), (1328, 900), (1328, 1080)], fill=(150, 158, 158, 255))
    d.polygon([(0, 1080), (300, 830), (520, 1000), (700, 800), (960, 1040), (0, 1080)], fill=(168, 174, 172, 255))
    ground(d, 1080, (176, 172, 152), (152, 148, 130), seed=1011)
    d.rectangle([0, 1080, W, 1108], fill=(166, 162, 142, 255))
    # 孤云
    for cx, cy, w in [(980, 560, 150), (860, 600, 110)]:
        d.ellipse([cx - w, cy - 24, cx + w, cy + 18], fill=(236, 238, 236, 62))
    # 众鸟高飞尽：远点
    random.seed(1012)
    for i in range(7):
        x = 300 + i * 90 + random.randint(-20, 20); y = 420 + random.randint(-60, 60)
        bird(d, x, y, (150, 152, 150), s=0.9)
    # 独坐者（背影，石上）
    d.ellipse([520, 1190, 720, 1260], fill=(158, 154, 138, 255))
    d.ellipse([600, 1076, 660, 1134], fill=(58, 54, 52, 255))
    d.polygon([(570, 1196), (584, 1102), (676, 1102), (692, 1196)], fill=(64, 70, 84, 255))
    random.seed(1013)
    for i in range(28):
        x = random.randint(20, 1300); y = random.randint(1320, 1740)
        d.line([(x, y), (x - 5, y - 20)], fill=(120, 126, 92, 150))
    sp.caption(d, "独坐敬亭山", "〔唐〕李白", ["众鸟高飞尽，", "孤云独去闲。", "相看两不厌，", "只有敬亭山。"],
               note="敬亭 · 独坐", ink=(48, 54, 56), sub=(92, 98, 98), rule=(150, 154, 146))
    return sp.save(img, os.path.join(OUT, "lesson101.png"))


def scene102():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (236, 206, 168)), (0.30, (238, 198, 156)), (0.56, (212, 176, 150)), (1.0, (140, 124, 112))])
    d.ellipse([900, 520, 1060, 680], fill=(252, 218, 158, 232))
    sp.ridges(d, 1080, [(1010, (172, 156, 148), 24)])
    # 黄河：自右后向左前
    d.polygon([(1180, 900), (1328, 980), (1328, 1776), (700, 1776), (900, 1180), (1080, 1020)], fill=(178, 168, 132, 255))
    ground(d, 1120, (170, 154, 128), (148, 134, 110), seed=1021)
    # 楼（左）：两层
    cx, base = 420, 1300
    d.rectangle([cx - 200, base - 320, cx + 200, base], fill=(110, 78, 54, 255))
    d.rectangle([cx - 160, base - 560, cx + 160, base - 320], fill=(120, 86, 58, 255))
    for y, w in [(base - 320, 250), (base - 560, 200)]:
        d.polygon([(cx - w - 50, y), (cx - w + 20, y - 90), (cx + w - 20, y - 90), (cx + w + 50, y)], fill=(64, 48, 40, 255))
    for x in range(cx - 140, cx + 141, 70):
        d.rectangle([x, base - 280, x + 16, base - 40], fill=(144, 100, 66, 255))
    # 窗与凭栏人
    d.rectangle([cx - 90, base - 520, cx + 90, base - 380], fill=(86, 66, 50, 255))
    d.ellipse([cx - 24, base - 512, cx + 24, base - 464], fill=(60, 54, 50, 255))
    d.rectangle([cx - 30, base - 470, cx + 30, base - 380], fill=(66, 70, 86, 255))
    # 阶
    for k in range(3):
        d.rectangle([cx - 240 - k * 30, base + k * 30, cx + 240 + k * 30, base + (k + 1) * 30], fill=(170, 156, 134, 255))
    sp.caption(d, "登鹳雀楼", "〔唐〕王之涣", ["白日依山尽，", "黄河入海流。", "欲穷千里目，", "更上一层楼。"],
               note="鹳雀楼 · 更上一层", ink=(56, 44, 36), sub=(102, 82, 62), rule=(160, 134, 94))
    return sp.save(img, os.path.join(OUT, "lesson102.png"))

def scene103():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 214, 186)), (0.30, (224, 202, 170)), (0.56, (198, 176, 146)), (1.0, (150, 132, 110))])
    sp.ridges(d, 1060, [(1000, (186, 164, 136), 26), (960, (168, 148, 122), 18)])
    ground(d, 1060, (178, 158, 130), (146, 130, 108), seed=1031)
    # 关塞城墙
    d.rectangle([0, 900, W, 940], fill=(112, 96, 76, 255))
    d.rectangle([0, 940, W, 1060], fill=(132, 114, 90, 255))
    for x in range(20, W, 96):
        d.rectangle([x, 870, x + 52, 900], fill=(124, 106, 84, 255))
    d.rectangle([520, 700, 800, 940], fill=(120, 102, 80, 255))
    d.rectangle([560, 740, 760, 820], fill=(88, 74, 58, 255))
    # 车驾（公主入蕃）：车、马、从骑
    d.rectangle([300, 1076, 560, 1230], fill=(120, 60, 52, 255))
    d.polygon([(286, 1076), (574, 1076), (560, 1040), (300, 1040)], fill=(96, 44, 40, 255))
    for cx in (330, 522):
        d.ellipse([cx - 34, 1210, cx + 34, 1278], fill=(70, 54, 44, 255))
    d.line([(560, 1130), (700, 1170)], fill=(88, 70, 52, 255), width=6)
    figure(d, 760, 1180, h=130, cloth=(74, 62, 52))
    # 稀少的莺花：几株矮草花
    random.seed(1032)
    for i in range(26):
        x = random.randint(40, 1290); y = random.randint(1290, 1680)
        d.line([(x, y), (x + random.randint(-6, 6), y - random.randint(18, 40))], fill=(130, 138, 96, 220), width=3)
    for bx, by in [(120, 1420), (1130, 1400), (980, 1560)]:
        blossom(d, bx, by, 34, 6, [(232, 210, 196), (222, 196, 182)], seed=1033)
    sp.caption(d, "观永乐公主入蕃", "〔唐〕孙逖", ["边地莺花少，", "年来未觉新。", "美人天上落，", "龙塞始应春。"],
               note="边地 · 入蕃", ink=(56, 44, 36), sub=(102, 82, 62), rule=(160, 134, 94))
    return sp.save(img, os.path.join(OUT, "lesson103.png"))


def scene104():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (236, 226, 208)), (0.34, (230, 218, 200)), (0.62, (204, 194, 176)), (1.0, (150, 142, 128))])
    ground(d, 1090, (182, 172, 148), (150, 142, 120), seed=1041)
    # 庭院矮墙
    wall(d, 1090, 130, 0, W, body=(158, 146, 122), cap=(100, 88, 70))
    # 春枝（中）：一树垂枝，黄莺踞枝
    d.line([(620, 1210), (636, 880)], fill=(78, 62, 48, 255), width=20)
    for ex, ey in [(430, 860), (830, 840), (700, 760)]:
        d.line([(632, 960), (ex, ey)], fill=(78, 62, 48, 255), width=9)
    random.seed(1042)
    for bx, by, r, n in [(430, 860, 110, 22), (830, 840, 106, 20), (700, 760, 96, 16)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(10, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(238, 226, 178), (226, 212, 160), (244, 234, 196)]) + (232,))
    # 黄莺两只
    bird(d, 560, 1000, (196, 168, 74), s=1.5)
    bird(d, 720, 940, (208, 182, 86), s=1.2)
    # 窗（右）：梦断之处
    d.rectangle([900, 860, 1250, 1150], fill=(96, 78, 58, 255))
    d.rectangle([918, 878, 1232, 1132], fill=(246, 238, 220, 255))
    d.rectangle([918, 1000, 1232, 1008], fill=(104, 84, 62, 255))
    d.rectangle([1070, 878, 1078, 1132], fill=(104, 84, 62, 255))
    sp.glow(d, 1070, 1180, 110, layers=7, color=(255, 232, 178), a0=7, a_step=2, grow=28)
    # 窗内人（背影半身）
    d.ellipse([1046, 940, 1094, 990], fill=(56, 50, 48, 255))
    d.polygon([(1026, 1132), (1036, 990), (1104, 990), (1114, 1132)], fill=(72, 68, 84, 255))
    sp.caption(d, "伊州歌", "〔唐〕盖嘉运", ["打起黄莺儿，", "莫教枝上啼。", "啼时惊妾梦，", "不得到辽西。"],
               note="春怨 · 辽西梦", ink=(56, 44, 36), sub=(102, 82, 62), rule=(160, 134, 94))
    return sp.save(img, os.path.join(OUT, "lesson104.png"))


def scene105():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 231, 236)), (0.34, (219, 226, 232)), (0.62, (196, 202, 208)), (1.0, (150, 155, 160))])
    ground(d, 1120, (188, 192, 194), (156, 160, 162), seed=1051)
    # 宫墙（左）：一段低墙，墙头覆瓦
    wall(d, 1120, 210, 0, 690, body=(150, 74, 66), cap=(92, 54, 50))
    # 玉阶（右下）：三段白石阶，自庭心引向宫墙
    for k in range(3):
        y = 1118 + k * 26
        d.rectangle([700, y, 1300, y + 16], fill=(200 - k * 6, 200 - k * 6, 198 - k * 6, 255))
        d.rectangle([700, y + 16, 1300, y + 26], fill=(162 - k * 5, 164 - k * 5, 166 - k * 5, 255))
    # 梨花树（中）：干在阶侧，花枝探向玉阶
    d.line([(860, 1250), (872, 940)], fill=(70, 58, 48, 255), width=20)
    for ex, ey in [(690, 900), (1050, 880), (960, 790)]:
        d.line([(866, 1020), (ex, ey)], fill=(70, 58, 48, 255), width=8)
    random.seed(1052)
    for bx, by, r, n in [(690, 900, 70, 24), (1030, 890, 68, 22), (950, 800, 60, 18)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(11, 17)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(250, 250, 246, 240))
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(208, 202, 188, 228))
    # 风过：几片花瓣斜斜飞向阶上
    random.seed(1053)
    for i in range(34):
        x = random.randint(920, 1290); y = random.randint(860, 1220)
        d.ellipse([x, y, x + 16, y + 10], fill=(252, 252, 248, 225))
    sp.caption(d, "左掖梨花", "〔唐〕丘为", ["冷艳全欺雪，", "余香乍入衣。", "春风且莫定，", "吹向玉阶飞。"],
               note="梨花 · 玉阶", ink=(48, 48, 50), sub=(92, 92, 94), rule=(140, 142, 146))
    return sp.save(img, os.path.join(OUT, "lesson105.png"))


def scene106():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 208, 196)), (0.30, (222, 200, 186)), (0.58, (198, 176, 162)), (1.0, (146, 130, 118))])
    ground(d, 1090, (176, 156, 136), (146, 128, 110), seed=1061)
    # 长门宫墙（中右）：一重深门，久不开
    d.rectangle([560, 700, 1080, 1090], fill=(126, 78, 66, 255))
    d.rectangle([600, 740, 1040, 1030], fill=(88, 52, 46, 255))
    for x in (700, 840, 980):
        d.line([(x, 740), (x, 1030)], fill=(168, 118, 92, 255), width=4)
    d.ellipse([806, 860, 834, 930], fill=(186, 154, 96, 255))
    d.rectangle([540, 690, 1100, 724], fill=(70, 48, 44, 255))
    # 长门前的空阶
    for k in range(3):
        d.rectangle([540 - k * 26, 1090 + k * 30, 1100 + k * 26, 1120 + k * 30], fill=(172, 152, 132, 255))
    # 小苑（左）：莺歇，枝上空
    d.line([(300, 1220), (312, 940)], fill=(80, 66, 52, 255), width=16)
    for ex, ey in [(160, 960), (450, 930)]:
        d.line([(310, 1030), (ex, ey)], fill=(80, 66, 52, 255), width=7)
    random.seed(1062)
    for bx, by, r, n in [(160, 960, 84, 12), (450, 930, 80, 10)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 12, y - 9, x + 12, y + 9], fill=(214, 190, 150, 210))
    # 蝶多：几只蝴蝶绕着宫墙
    random.seed(1063)
    for i in range(9):
        x = random.randint(420, 1180); y = random.randint(820, 1180)
        s0 = random.randint(10, 16)
        col = random.choice([(226, 196, 148), (212, 180, 140), (236, 210, 168)])
        d.polygon([(x, y), (x - s0, y - s0 // 2), (x - s0, y + s0 // 2)], fill=col + (220,))
        d.polygon([(x, y), (x + s0, y - s0 // 2), (x + s0, y + s0 // 2)], fill=col + (220,))
    sp.caption(d, "思君恩", "〔唐〕令狐楚", ["小苑莺歌歇，", "长门蝶舞多。", "眼看春又去，", "翠辇不曾过。"],
               note="长门 · 春去", ink=(56, 44, 38), sub=(102, 84, 64), rule=(160, 136, 100))
    return sp.save(img, os.path.join(OUT, "lesson106.png"))


def scene107():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (224, 232, 224)), (0.32, (216, 226, 216)), (0.60, (190, 200, 188)), (1.0, (140, 148, 136))])
    sp.ridges(d, 1040, [(990, (178, 188, 176), 26)])
    ground(d, 1040, (172, 180, 160), (142, 150, 132), seed=1071)
    # 林（左）：三株高树，冠作团，不作星叶
    for bx, by, cr in [(150, 1240, 96), (330, 1270, 84), (250, 1200, 70)]:
        d.line([(bx, by), (bx + 6, by - 300)], fill=(58, 48, 40, 255), width=22)
        d.line([(bx + 2, by - 220), (bx - 96, by - 320)], fill=(58, 48, 40, 255), width=8)
        d.line([(bx + 4, by - 250), (bx + 104, by - 340)], fill=(58, 48, 40, 255), width=8)
        random.seed(bx)
        for k in range(26):
            cx0 = bx + random.randint(-cr, cr); cy0 = by - 360 + random.randint(-cr // 2, cr // 2)
            r0 = random.randint(30, 54)
            d.ellipse([cx0 - r0, cy0 - r0, cx0 + r0, cy0 + r0],
                      fill=random.choice([(116, 142, 100, 210), (102, 128, 90, 210), (132, 156, 112, 200)]))
    # 泉（右）：林下一泓小池
    d.ellipse([700, 1250, 1180, 1450], fill=(96, 118, 104, 255))
    d.ellipse([716, 1258, 1164, 1426], fill=(128, 150, 134, 255))
    random.seed(1072)
    for i in range(16):
        x = random.randint(750, 1120); y = random.randint(1280, 1410)
        d.line([(x, y), (x + random.randint(30, 80), y)], fill=(178, 198, 176, 60), width=2)
    # 池畔大石与偶坐者（坐姿）、酒壶
    d.ellipse([880, 1178, 1160, 1256], fill=(150, 148, 136, 255))
    d.ellipse([892, 1168, 1148, 1228], fill=(172, 170, 158, 255))
    cx, cy = 1000, 1170
    d.ellipse([cx - 24, cy - 156, cx + 24, cy - 108], fill=(58, 52, 50, 255))
    d.polygon([(cx - 34, cy - 108), (cx + 34, cy - 108), (cx + 40, cy - 26), (cx - 40, cy - 26)], fill=(66, 74, 88, 255))
    d.rectangle([cx - 40, cy - 34, cx + 46, cy - 16], fill=(58, 64, 76, 255))
    d.ellipse([cx + 70, cy - 44, cx + 108, cy - 12], fill=(88, 96, 100, 255))
    d.rectangle([cx + 76, cy - 76, cx + 102, cy - 40], fill=(96, 104, 108, 255))
    sp.caption(d, "题袁氏别业", "〔唐〕贺知章", ["主人不相识，", "偶坐为林泉。", "莫谩愁沽酒，", "囊中自有钱。"],
               note="林泉 · 沽酒", ink=(48, 50, 44), sub=(94, 96, 88), rule=(140, 144, 132))
    return sp.save(img, os.path.join(OUT, "lesson107.png"))


def scene108():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (44, 54, 74)), (0.26, (52, 62, 82)), (0.48, (72, 84, 104)), (1.0, (34, 42, 54))])
    sp.stars(d, ymax=560, n=48, seed=1081)
    sp.ridges(d, 980, [(930, (52, 62, 78), 22), (890, (44, 54, 70), 16)])
    # 前川：月光满河
    sp.water(d, 980, deep=(40, 52, 70), band=(96, 112, 140, 12), ripple=(128, 144, 170, 34), seed=1082)
    # 左岸：只压左半幅，右侧留出满川月光
    d.polygon([(0, 980), (470, 990), (430, 1180), (330, 1400), (0, 1440)], fill=(46, 52, 60, 255))
    d.polygon([(0, 980), (470, 990), (466, 1012), (0, 1004)], fill=(60, 66, 74, 255))
    sp.moon(d, 940, 470, 96, halo=8, warm=(240, 236, 214))
    sp.light_path(d, 940, 990, color=(232, 228, 208), n=110, width0=22, grow=1.5, alpha0=60, step=6)
    # 岸（左）：两人一马，送君还旧府
    random.seed(1083)
    for i in range(40):
        x = random.randint(0, 430); y = random.randint(1016, 1400)
        d.line([(x, y), (x + 10, y - 4)], fill=(62, 70, 78, 200), width=3)
    figure(d, 250, 1170, h=150, cloth=(58, 62, 74))
    figure(d, 330, 1180, h=150, cloth=(74, 66, 58))
    d.rectangle([354, 1156, 420, 1188], fill=(46, 44, 42, 255))
    # 岸树影
    d.line([(120, 1010), (128, 760)], fill=(30, 34, 42, 255), width=14)
    for ex, ey in [(40, 790), (216, 770)]:
        d.line([(126, 850), (ex, ey)], fill=(30, 34, 42, 255), width=7)
    sp.caption(d, "夜送赵纵", "〔唐〕杨炯", ["赵氏连城璧，", "由来天下传。", "送君还旧府，", "明月满前川。"],
               note="赵璧 · 明月前川", ink=(212, 208, 190), sub=(170, 168, 156), rule=(120, 128, 140))
    return sp.save(img, os.path.join(OUT, "lesson108.png"))


def scene109():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (56, 68, 72)), (0.26, (64, 78, 82)), (0.50, (86, 100, 102)), (1.0, (36, 44, 46))])
    sp.moon(d, 980, 420, 88, halo=7, warm=(238, 238, 220))
    ground(d, 1180, (52, 66, 62), (36, 48, 44), seed=1091)
    # 幽篁：一片竹，左密右疏
    random.seed(1092)
    for i in range(26):
        x = random.randint(30, 1180)
        top = random.randint(300, 640)
        w = random.randint(7, 13)
        col = random.choice([(58, 82, 60, 235), (46, 70, 52, 235), (68, 92, 68, 225)])
        d.line([(x, 1330), (x + random.randint(-20, 20), top)], fill=col, width=w)
        for k in range(4):
            yy = top + 60 + k * 90
            if yy < 1320:
                d.line([(x, yy), (x + random.choice([-1, 1]) * random.randint(30, 62), yy - 26)], fill=col, width=5)
    # 竹间一人：席地，琴横膝
    d.ellipse([770, 1120, 812, 1160], fill=(56, 52, 48, 255))
    d.polygon([(756, 1330), (762, 1164), (818, 1164), (826, 1330)], fill=(64, 66, 78, 255))
    d.rectangle([690, 1252, 878, 1276], fill=(126, 96, 64, 255))
    d.line([(690, 1264), (688, 1300)], fill=(126, 96, 64, 255), width=6)
    # 月光落地
    sp.glow(d, 960, 1300, 150, layers=6, color=(206, 214, 196), a0=4, a_step=2, grow=26)
    sp.caption(d, "竹里馆", "〔唐〕王维", ["独坐幽篁里，", "弹琴复长啸。", "深林人不知，", "明月来相照。"],
               note="幽篁 · 明月", ink=(212, 214, 200), sub=(168, 172, 160), rule=(118, 126, 118))
    return sp.save(img, os.path.join(OUT, "lesson109.png"))


def scene110():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (230, 220, 200)), (0.32, (224, 212, 190)), (0.60, (198, 186, 164)), (1.0, (146, 136, 118))])
    sp.ridges(d, 1060, [(1000, (184, 172, 150), 24)])
    ground(d, 1060, (172, 160, 138), (144, 134, 114), seed=1101)
    # 远五陵：三重封土
    for cx, w in [(430, 300), (760, 240), (1060, 210)]:
        d.ellipse([cx - w // 2, 968, cx + w // 2, 1032], fill=(150, 140, 118, 255))
        d.rectangle([cx - w // 2, 1000, cx + w // 2, 1060], fill=(158, 148, 126, 255))
    # 道旁：两人分手，一剑横赠
    figure(d, 470, 1210, h=176, cloth=(60, 64, 78))
    figure(d, 610, 1210, h=176, cloth=(78, 70, 58))
    d.line([(536, 1150), (566, 1100)], fill=(206, 200, 184, 255), width=9)
    d.line([(566, 1100), (588, 1086)], fill=(150, 146, 130, 255), width=5)
    d.line([(540, 1156), (534, 1092)], fill=(120, 96, 68, 255), width=7)
    # 道
    d.polygon([(620, 1776), (760, 1776), (640, 1300), (560, 1300)], fill=(160, 150, 128, 255))
    sp.caption(d, "送朱大入秦", "〔唐〕王维", ["避人五陵去，", "宝剑值千金。", "分手脱相赠，", "平生一片心。"],
               note="赠剑 · 一片心", ink=(56, 44, 36), sub=(102, 82, 62), rule=(160, 134, 94))
    return sp.save(img, os.path.join(OUT, "lesson110.png"))


def scene111():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (218, 226, 232)), (0.30, (212, 222, 228)), (0.46, (186, 198, 206)), (1.0, (58, 72, 84))])
    sp.ridges(d, 900, [(860, (146, 158, 168), 20)])
    sp.water(d, 900, deep=(52, 68, 80), band=(120, 136, 152, 14), ripple=(146, 162, 178, 34), seed=1111)
    # 两舟相并：一船女子，一船行客
    sp.boat(d, 380, 1130, hull=(84, 60, 42), lip=(112, 82, 56), canopy=(66, 56, 48), shadow=False)
    sp.boat(d, 900, 1160, hull=(92, 66, 46), lip=(118, 88, 60), canopy=(74, 62, 52), shadow=False)
    # 女子立于船头（背影），行客坐船头
    d.ellipse([470, 1010, 506, 1046], fill=(52, 46, 44, 255))
    d.polygon([(458, 1120), (464, 1050), (512, 1050), (518, 1120)], fill=(186, 172, 150, 255))
    figure(d, 860, 1090, h=130, cloth=(58, 62, 74))
    # 水边人家：横塘
    sp.hut(d, 120, 940, roof=(96, 74, 44), wall=(70, 60, 48), lamp=None)
    sp.caption(d, "长干行", "〔唐〕崔颢", ["君家在何处，", "妾住在横塘。", "停船暂借问，", "或恐是同乡。"],
               note="横塘 · 停船一问", ink=(40, 46, 52), sub=(84, 92, 100), rule=(130, 138, 146))
    return sp.save(img, os.path.join(OUT, "lesson111.png"))


def scene112():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (224, 226, 222)), (0.34, (218, 220, 214)), (0.62, (192, 192, 184)), (1.0, (140, 140, 132))])
    ground(d, 1130, (166, 164, 150), (138, 136, 124), seed=1121)
    # 古道少人行：一条冻土道，两侧枯草
    d.polygon([(250, 1776), (470, 1776), (430, 1130), (330, 1130)], fill=(176, 172, 156, 255))
    random.seed(1122)
    for i in range(60):
        x = random.randint(20, 1290); y = random.randint(1180, 1700)
        d.line([(x, y), (x + random.randint(-8, 8), y - random.randint(16, 40))], fill=(146, 142, 116, 210), width=3)
    # 赠袍：一人解袍递向寒士
    figure(d, 700, 1190, h=180, cloth=(70, 74, 88))
    figure(d, 880, 1220, h=168, cloth=(96, 90, 82))
    d.polygon([(744, 1080), (806, 1080), (812, 1140), (738, 1140)], fill=(112, 96, 74, 255))
    d.line([(806, 1110), (856, 1104)], fill=(96, 82, 62, 255), width=8)
    sp.caption(d, "咏史", "〔唐〕高适", ["尚有绨袍赠，", "应怜范叔寒。", "不知天下士，", "犹作布衣看。"],
               note="绨袍 · 布衣看", ink=(46, 46, 42), sub=(90, 90, 86), rule=(136, 136, 130))
    return sp.save(img, os.path.join(OUT, "lesson112.png"))


def scene113():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 216, 206)), (0.32, (220, 208, 196)), (0.60, (194, 182, 170)), (1.0, (142, 132, 122))])
    ground(d, 1120, (172, 160, 146), (142, 132, 120), seed=1131)
    # 相府门：门钉犹在，车马已无
    d.rectangle([420, 700, 900, 1120], fill=(120, 82, 70, 255))
    d.rectangle([452, 736, 868, 1090], fill=(82, 56, 48, 255))
    for x in (560, 760):
        d.line([(x, 736), (x, 1090)], fill=(150, 108, 88, 255), width=4)
    for x in range(470, 860, 46):
        for y in range(770, 1080, 54):
            d.ellipse([x, y, x + 12, y + 12], fill=(176, 140, 100, 220))
    d.rectangle([400, 686, 920, 716], fill=(70, 50, 46, 255))
    # 阶
    for k in range(3):
        d.rectangle([400 - k * 30, 1120 + k * 30, 920 + k * 30, 1148 + k * 30], fill=(170, 156, 140, 255))
    # 阶前：一几一壶一杯，无人
    d.rectangle([620, 1170, 850, 1198], fill=(104, 70, 50, 255))
    d.rectangle([632, 1198, 650, 1290], fill=(96, 64, 46, 255))
    d.rectangle([820, 1198, 838, 1290], fill=(96, 64, 46, 255))
    d.ellipse([700, 1132, 742, 1170], fill=(96, 100, 104, 255))
    d.ellipse([782, 1146, 806, 1166], fill=(200, 190, 172, 255))
    sp.caption(d, "罢相作", "〔唐〕李适之", ["避贤初罢相，", "乐圣且衔杯。", "为问门前客，", "今朝几个来。"],
               note="罢相 · 门前客", ink=(54, 44, 38), sub=(98, 82, 62), rule=(156, 132, 96))
    return sp.save(img, os.path.join(OUT, "lesson113.png"))


def scene114():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (234, 198, 152)), (0.22, (228, 186, 138)), (0.44, (204, 158, 110)), (1.0, (150, 116, 86))])
    sp.ridges(d, 1010, [(970, (176, 132, 100), 26), (938, (156, 116, 88), 16)])
    ground(d, 1010, (166, 128, 96), (138, 106, 80), seed=1141)
    # 日将斜：低日在左，道在右
    sp.moon(d, 780, 700, 56, halo=6, warm=(250, 216, 160))
    # 剧孟家：酒肆一间，墙、门、挑檐、酒旗
    d.rectangle([760, 860, 1060, 1010], fill=(74, 58, 44, 255))
    d.polygon([(736, 860), (1084, 860), (1060, 812), (760, 812)], fill=(50, 40, 32, 255))
    d.rectangle([742, 850, 1078, 868], fill=(96, 70, 46, 255))
    d.rectangle([860, 890, 960, 1010], fill=(52, 40, 32, 255))
    d.rectangle([784, 900, 846, 960], fill=(60, 46, 36, 255))
    d.rectangle([988, 900, 1046, 960], fill=(60, 46, 36, 255))
    # 酒旗：竿自店内屋顶穿出，旗在竿上
    d.line([(1000, 860), (1000, 690)], fill=(78, 58, 42, 255), width=7)
    d.polygon([(1002, 700), (1082, 716), (1082, 780), (1002, 766)], fill=(168, 64, 54, 255))
    # 古树（左）
    d.line([(240, 1010), (250, 690)], fill=(60, 48, 38, 255), width=22)
    d.line([(248, 860), (130, 790)], fill=(60, 48, 38, 255), width=8)
    d.line([(248, 820), (352, 760)], fill=(60, 48, 38, 255), width=8)
    random.seed(1142)
    for bx, by, r, n in [(130, 790, 74, 18), (352, 760, 68, 16)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            r0 = random.randint(18, 30)
            d.ellipse([x - r0, y - r0, x + r0, y + r0], fill=random.choice([(116, 94, 58, 210), (128, 106, 66, 208)]))
    # 相逢二人：佩剑悬于腰侧
    figure(d, 470, 1230, h=200, cloth=(58, 62, 76))
    figure(d, 620, 1236, h=200, cloth=(84, 70, 54))
    for x0, x1 in [(508, 536), (658, 686)]:
        d.line([(x0, 1130), (x1, 1244)], fill=(84, 78, 64, 255), width=9)
        d.line([(x0 - 10, 1126), (x0 + 6, 1138)], fill=(206, 200, 184, 255), width=6)
    # 道
    d.polygon([(700, 1776), (930, 1776), (880, 1260), (800, 1260)], fill=(158, 138, 112, 255))
    sp.caption(d, "逢侠者", "〔唐〕钱起", ["燕赵悲歌士，", "相逢剧孟家。", "寸心言不尽，", "前路日将斜。"],
               note="燕赵 · 日斜", ink=(56, 40, 32), sub=(104, 78, 58), rule=(158, 124, 88))
    return sp.save(img, os.path.join(OUT, "lesson114.png"))


def scene115():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (196, 204, 210)), (0.26, (190, 198, 204)), (0.44, (168, 176, 182)), (1.0, (96, 108, 116))])
    # 匡庐：两重山，尽在云雾
    sp.ridges(d, 980, [(900, (108, 120, 126), 60), (860, (86, 98, 106), 44)])
    for cy, span in [(700, 900), (760, 820), (820, 700), (880, 620)]:
        d.ellipse([-100, cy - 26, 1330, cy + 26], fill=(214, 218, 220, 60))
    # 江
    sp.water(d, 980, deep=(58, 76, 86), band=(130, 146, 156, 14), ripple=(152, 168, 178, 36), seed=1151)
    # 雨丝
    random.seed(1152)
    for i in range(150):
        x = random.randint(0, 1328); y = random.randint(560, 1200)
        d.line([(x, y), (x - 10, y + 34)], fill=(206, 212, 216, 110), width=2)
    # 江行小舟（背影一人）
    sp.boat(d, 880, 1250, hull=(64, 50, 40), lip=(90, 70, 50), canopy=(52, 52, 50), shadow=False)
    d.ellipse([946, 1150, 978, 1182], fill=(54, 50, 48, 255))
    d.polygon([(936, 1250), (942, 1184), (984, 1184), (990, 1250)], fill=(72, 76, 90, 255))
    sp.caption(d, "江行望匡庐", "〔唐〕钱起", ["咫尺愁风雨，", "匡庐不可登。", "只疑云雾窟，", "犹有六朝僧。"],
               note="匡庐 · 云雾窟", ink=(44, 50, 54), sub=(88, 94, 98), rule=(134, 140, 144))
    return sp.save(img, os.path.join(OUT, "lesson115.png"))


def scene116():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (218, 226, 214)), (0.30, (210, 220, 208)), (0.54, (184, 196, 184)), (1.0, (128, 140, 130))])
    ground(d, 1080, (166, 178, 158), (138, 150, 132), seed=1161)
    # 林（左）：三株，冠团
    for bx, by, cr in [(130, 1210, 90), (330, 1240, 78)]:
        d.line([(bx, by), (bx + 6, by - 280)], fill=(56, 46, 38, 255), width=20)
        d.line([(bx + 4, by - 200), (bx - 90, by - 300)], fill=(56, 46, 38, 255), width=8)
        random.seed(bx)
        for k in range(24):
            cx0 = bx + random.randint(-cr, cr); cy0 = by - 340 + random.randint(-cr // 2, cr // 2)
            r0 = random.randint(28, 50)
            d.ellipse([cx0 - r0, cy0 - r0, cx0 + r0, cy0 + r0],
                      fill=random.choice([(112, 140, 100, 210), (98, 126, 88, 210), (128, 154, 110, 200)]))
    # 溪（右）
    d.ellipse([620, 1130, 1328, 1330], fill=(96, 118, 112, 255))
    d.ellipse([636, 1140, 1320, 1312], fill=(128, 152, 142, 255))
    # 溪上石：书卷放在石上
    d.ellipse([600, 1270, 780, 1320], fill=(150, 148, 136, 255))
    d.rectangle([650, 1244, 730, 1276], fill=(232, 224, 202, 255))
    d.line([(690, 1244), (690, 1276)], fill=(180, 168, 146, 255), width=3)
    # 鸥：三只浮水
    egret(d, 900, 1200, 1.0)
    egret(d, 1010, 1230, 0.8)
    egret(d, 1140, 1190, 0.7)
    sp.caption(d, "答李瀚", "〔唐〕韦应物", ["林中观易罢，", "溪上对鸥闲。", "楚俗饶词客，", "何人最往还。"],
               note="观易 · 对鸥", ink=(44, 50, 44), sub=(86, 92, 86), rule=(132, 138, 130))
    return sp.save(img, os.path.join(OUT, "lesson116.png"))


def scene117():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 220, 226)), (0.30, (210, 216, 222)), (0.56, (184, 190, 196)), (1.0, (130, 136, 142))])
    ground(d, 1110, (172, 174, 168), (144, 146, 140), seed=1171)
    # 庭树（中）：一株，枝疏
    d.line([(660, 1250), (672, 860)], fill=(72, 60, 48, 255), width=22)
    for ex, ey in [(470, 900), (860, 880), (740, 780)]:
        d.line([(668, 980), (ex, ey)], fill=(72, 60, 48, 255), width=9)
    random.seed(1172)
    for bx, by, r, n in [(470, 900, 96, 18), (860, 880, 92, 16), (740, 780, 80, 14)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 14, y - 9, x + 14, y + 9], fill=random.choice([(170, 158, 96, 200), (156, 144, 86, 200), (186, 172, 108, 190)]))
    # 秋风入树：几片叶斜飞
    random.seed(1173)
    for i in range(26):
        x = random.randint(700, 1250); y = random.randint(780, 1200)
        d.ellipse([x, y, x + 16, y + 8], fill=(176, 162, 100, 210))
    # 雁群：自右上斜飞
    for k, (sx, sy, s0) in enumerate([(880, 560, 1.0), (960, 520, 0.9), (1040, 500, 0.8),
                                      (900, 640, 0.85), (990, 610, 0.75), (1080, 590, 0.7)]):
        bird(d, sx, sy, (70, 74, 82), s=s0)
    sp.caption(d, "秋风引", "〔唐〕刘禹锡", ["何处秋风至，", "萧萧送雁群。", "朝来入庭树，", "孤客最先闻。"],
               note="秋风 · 孤客", ink=(46, 50, 56), sub=(88, 92, 98), rule=(134, 138, 144))
    return sp.save(img, os.path.join(OUT, "lesson117.png"))


def scene118():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (44, 54, 66)), (0.28, (52, 62, 74)), (0.50, (72, 84, 96)), (1.0, (34, 42, 52))])
    sp.stars(d, ymax=520, n=46, seed=1181)
    sp.moon(d, 1000, 380, 70, halo=7, warm=(238, 236, 216))
    sp.ridges(d, 1040, [(990, (46, 56, 66), 26), (950, (38, 48, 58), 18)])
    ground(d, 1040, (68, 74, 74), (52, 58, 58), seed=1182)
    sp.glow(d, 820, 1260, 260, layers=7, color=(206, 210, 196), a0=5, a_step=2, grow=40)
    # 松：两株，针叶作团
    for bx, by, cr in [(200, 1300, 84), (400, 1320, 70)]:
        d.line([(bx, by), (bx + 4, by - 300)], fill=(38, 44, 42, 255), width=18)
        d.line([(bx + 2, by - 260), (bx - 96, by - 330)], fill=(38, 44, 42, 255), width=7)
        # 松：三层伞盖，取塔形
        for tier, (ty, tw) in enumerate([(-440, 104), (-372, 136), (-296, 164)]):
            d.polygon([(bx - tw, by + ty + 40), (bx, by + ty - 46), (bx + tw, by + ty + 40)],
                      fill=(40 + tier * 2, 58 + tier * 2, 50 + tier * 2, 226))
    # 松子落地：几点
    random.seed(1183)
    for i in range(10):
        x = random.randint(120, 460); y = random.randint(1340, 1500)
        d.ellipse([x, y, x + 8, y + 6], fill=(96, 82, 58, 230))
    # 散步者（一影）
    figure(d, 760, 1300, h=170, cloth=(78, 84, 96))
    sp.caption(d, "秋夜寄丘员外", "〔唐〕韦应物", ["怀君属秋夜，", "散步咏凉天。", "山空松子落，", "幽人应未眠。"],
               note="秋夜 · 松子落", ink=(208, 208, 192), sub=(166, 168, 158), rule=(118, 124, 126))
    return sp.save(img, os.path.join(OUT, "lesson118.png"))


def scene119():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (228, 202, 168)), (0.22, (222, 190, 152)), (0.40, (198, 166, 130)), (1.0, (146, 122, 96))])
    sp.ridges(d, 1020, [(980, (172, 146, 118), 24)])
    ground(d, 1020, (158, 136, 106), (132, 114, 88), seed=1191)
    # 巷（左）：两堵墙夹出窄巷，斜阳自口入
    d.rectangle([0, 700, 210, 1020], fill=(126, 108, 88, 255))
    d.polygon([(-20, 700), (230, 700), (214, 676), (-20, 676)], fill=(78, 64, 54, 255))
    d.rectangle([330, 760, 560, 1020], fill=(136, 118, 98, 255))
    d.polygon([(312, 760), (578, 760), (566, 736), (312, 736)], fill=(80, 66, 56, 255))
    d.polygon([(210, 1020), (330, 1020), (330, 760), (210, 700)], fill=(150, 130, 108, 255))
    d.polygon([(214, 1012), (326, 1012), (326, 770), (214, 712)], fill=(214, 186, 150, 255))
    # 返照：一道斜光铺到巷底
    d.polygon([(214, 1020), (700, 1020), (560, 860), (326, 900)], fill=(226, 196, 154, 70))
    # 古道（右）：自巷口延出
    d.polygon([(560, 1020), (900, 1020), (1328, 1776), (620, 1776)], fill=(168, 146, 116, 255))
    # 禾黍：两侧一片
    random.seed(1192)
    for i in range(120):
        x = random.randint(560, 1320); y = random.randint(1040, 1700)
        if 620 < x < 1328 and y > 1300:
            h = random.randint(40, 78)
            d.line([(x, y), (x + random.randint(-6, 6), y - h)], fill=random.choice([(156, 138, 84, 225), (170, 152, 94, 220)]), width=3)
            d.line([(x + 2, y - h + 8), (x + random.randint(10, 18), y - h - 6)], fill=(172, 156, 98, 220), width=3)
    # 远行者一人（背影）
    figure(d, 700, 1300, h=150, cloth=(70, 64, 56))
    sp.caption(d, "秋日", "〔唐〕耿湋", ["返照入闾巷，", "忧来谁共语。", "古道少人行，", "秋风动禾黍。"],
               note="返照 · 禾黍", ink=(54, 42, 34), sub=(100, 80, 62), rule=(156, 130, 96))
    return sp.save(img, os.path.join(OUT, "lesson119.png"))


def scene120():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (236, 190, 148)), (0.18, (228, 176, 134)), (0.34, (200, 152, 118)), (1.0, (78, 82, 96))])
    # 落日将没（大半沉入水面）
    sp.moon(d, 760, 860, 84, halo=8, warm=(250, 214, 162))
    sp.water(d, 900, deep=(70, 84, 100), band=(160, 150, 140, 16), ripple=(186, 168, 148, 40), seed=1201)
    sp.light_path(d, 760, 906, color=(240, 206, 158), n=120, width0=26, grow=1.6, alpha0=58, step=6)
    # 烟波：几层薄雾横过水面
    for cy, span in [(1010, 1100), (1070, 900), (1130, 760)]:
        d.ellipse([-60, cy - 24, 1340, cy + 24], fill=(212, 200, 186, 46))
    # 湖上一舟
    sp.boat(d, 1080, 1320, hull=(56, 46, 40), lip=(84, 66, 50), canopy=(46, 46, 46), shadow=False)
    figure(d, 1140, 1280, h=120, cloth=(62, 64, 74))
    sp.caption(d, "秋日湖上", "〔唐〕薛莹", ["落日五湖游，", "烟波处处愁。", "浮沉千古事，", "谁与问东流。"],
               note="五湖 · 东流", ink=(58, 42, 34), sub=(104, 80, 60), rule=(158, 130, 94))
    return sp.save(img, os.path.join(OUT, "lesson120.png"))


def scene121():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 222, 206)), (0.30, (226, 214, 196)), (0.58, (198, 184, 166)), (1.0, (146, 134, 118))])
    ground(d, 1100, (176, 164, 142), (146, 136, 118), seed=1211)
    # 宫墙（右）
    wall(d, 1100, 240, 860, W, body=(136, 76, 66), cap=(84, 52, 48))
    # 辇路（左中）：一条宽道，草从砖缝出
    d.polygon([(360, 1776), (700, 1776), (620, 1120), (430, 1120)], fill=(178, 170, 152, 255))
    random.seed(1212)
    for i in range(90):
        x = random.randint(420, 640); y = random.randint(1140, 1720)
        h = random.randint(14, 36)
        d.line([(x, y), (x + random.randint(-6, 6), y - h)], fill=random.choice([(150, 148, 96, 220), (132, 138, 86, 220)]), width=3)
    # 上林花满枝：一株繁花自墙头探出
    d.line([(1010, 1260), (1022, 860)], fill=(74, 60, 48, 255), width=20)
    for ex, ey in [(880, 900), (1180, 880), (1060, 780)]:
        d.line([(1018, 980), (ex, ey)], fill=(74, 60, 48, 255), width=9)
    random.seed(1213)
    for bx, by, r, n in [(880, 900, 86, 22), (1180, 880, 84, 20), (1060, 780, 76, 18)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(10, 16)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(226, 178, 176), (216, 162, 164), (238, 196, 192)]) + (235,))
    # 凭高：一座石砌高台，栏杆在侧，人立于台上
    d.rectangle([40, 640, 360, 700], fill=(140, 120, 96, 255))
    d.rectangle([60, 700, 340, 1140], fill=(122, 104, 84, 255))
    for y in range(720, 1120, 46):
        d.line([(60, y), (340, y)], fill=(112, 96, 78, 220), width=3)
    for x in (60, 340):
        d.line([(x, 640), (x, 1140)], fill=(100, 86, 70, 255), width=6)
    for x in range(76, 344, 54):
        d.rectangle([x, 604, x + 12, 640], fill=(146, 126, 100, 255))
    figure(d, 200, 640, h=164, cloth=(70, 60, 54))
    sp.caption(d, "宫中题", "〔唐〕文宗皇帝", ["辇路生秋草，", "上林花满枝。", "凭高何限意，", "无复侍臣知。"],
               note="辇路 · 秋草", ink=(56, 44, 36), sub=(100, 82, 62), rule=(158, 134, 96))
    return sp.save(img, os.path.join(OUT, "lesson121.png"))


def scene122():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (208, 216, 222)), (0.26, (204, 212, 218)), (0.44, (178, 188, 196)), (1.0, (110, 124, 134))])
    sp.ridges(d, 940, [(890, (128, 140, 150), 34), (850, (108, 122, 134), 26)])
    # 白云：被北风扯成条
    random.seed(1221)
    for cy in (500, 560, 620, 690):
        for k in range(5):
            x = random.randint(-60, 1200); w = random.randint(160, 320)
            d.ellipse([x, cy, x + w, cy + 26], fill=(236, 238, 238, 120))
    # 河汾
    sp.water(d, 940, deep=(72, 92, 104), band=(146, 160, 170, 14), ripple=(168, 180, 190, 36), seed=1222)
    # 渡船与人
    sp.boat(d, 780, 1240, hull=(62, 50, 40), lip=(90, 72, 52), canopy=(54, 52, 50), shadow=False)
    figure(d, 850, 1210, h=140, cloth=(66, 70, 82))
    # 岸（左）：芦苇被风吹倒
    d.polygon([(0, 940), (420, 950), (380, 1776), (0, 1776)], fill=(150, 148, 120, 255))
    random.seed(1223)
    for i in range(70):
        x = random.randint(10, 400); y = random.randint(980, 1700)
        d.line([(x, y), (x + random.randint(24, 56), y - random.randint(60, 110))], fill=(160, 156, 116, 225), width=4)
    sp.caption(d, "汾上惊秋", "〔唐〕苏颋", ["北风吹白云，", "万里渡河汾。", "心绪逢摇落，", "秋声不可闻。"],
               note="汾水 · 秋声", ink=(44, 48, 54), sub=(86, 92, 98), rule=(132, 138, 144))
    return sp.save(img, os.path.join(OUT, "lesson122.png"))


def scene123():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 232, 226)), (0.30, (218, 226, 218)), (0.50, (186, 198, 188)), (1.0, (128, 142, 132))])
    # 山：高峻两重，云深处不见顶
    sp.ridges(d, 1120, [(760, (128, 146, 132), 70), (620, (108, 128, 114), 54)])
    ground(d, 1120, (166, 178, 158), (138, 150, 132), seed=1231)
    # 云：横在山腰
    for cy in (700, 760, 820):
        d.ellipse([-100, cy, 1400, cy + 48], fill=(238, 240, 236, 90))
    # 松（右）：虬干
    d.line([(1000, 1250), (1012, 880)], fill=(70, 58, 46, 255), width=22)
    for ex, ey in [(860, 900), (1160, 880), (1060, 800)]:
        d.line([(1008, 990), (ex, ey)], fill=(70, 58, 46, 255), width=8)
    for tier, (ty, tw) in enumerate([(-500, 130), (-430, 168), (-348, 206), (-262, 236)]):
        d.polygon([(1012 - tw, 1250 + ty + 56), (1012, 1250 + ty - 60), (1012 + tw, 1250 + ty + 56)],
                  fill=(42 + tier * 3, 66 + tier * 3, 52 + tier * 3, 226))
    # 松下童子（小）
    figure(d, 880, 1250, h=104, cloth=(74, 78, 88), child=True)
    sp.caption(d, "寻隐者不遇", "〔唐〕贾岛", ["松下问童子，", "言师采药去。", "只在此山中，", "云深不知处。"],
               note="松下 · 云深", ink=(44, 50, 44), sub=(86, 92, 86), rule=(132, 138, 130))
    return sp.save(img, os.path.join(OUT, "lesson123.png"))


def scene124():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 214, 196)), (0.28, (220, 204, 184)), (0.48, (192, 176, 158)), (1.0, (138, 126, 112))])
    sp.ridges(d, 950, [(900, (170, 156, 136), 40), (860, (148, 136, 120), 30)])
    ground(d, 950, (166, 146, 120), (138, 122, 102), seed=1241)
    # 蜀道：盘曲山径
    pts = [(0, 1500), (200, 1420), (420, 1460), (640, 1380), (880, 1400), (1100, 1320), (1328, 1340)]
    d.line(pts, fill=(178, 160, 134, 255), width=44)
    # 远洛阳城：城楼一角
    d.rectangle([980, 860, 1180, 950], fill=(118, 96, 76, 255))
    d.polygon([(960, 860), (1200, 860), (1140, 816), (1020, 816)], fill=(70, 54, 46, 255))
    # 赶路人（背影），秋风扫叶
    figure(d, 700, 1340, h=150, cloth=(72, 62, 52))
    random.seed(1242)
    for i in range(30):
        x = random.randint(760, 1300); y = random.randint(1000, 1380)
        d.ellipse([x, y, x + 16, y + 8], fill=(176, 148, 96, 215))
    # 栈道木栈
    for k in range(6):
        x0 = 240 + k * 120
        d.line([(x0, 1470 - k * 18), (x0, 1560 - k * 18)], fill=(92, 72, 52, 255), width=7)
    sp.caption(d, "蜀道后期", "〔唐〕张说", ["客心争日月，", "来往预期程。", "秋风不相待，", "先至洛阳城。"],
               note="蜀道 · 先至洛阳", ink=(54, 44, 36), sub=(98, 82, 62), rule=(156, 132, 96))
    return sp.save(img, os.path.join(OUT, "lesson124.png"))


def scene125():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (86, 96, 116)), (0.34, (78, 88, 108)), (0.52, (60, 68, 86)), (1.0, (38, 44, 56))])
    sp.moon(d, 980, 330, 84, halo=8, warm=(244, 242, 224))
    ground(d, 1160, (52, 58, 70), (38, 44, 54), seed=1251)
    # 窗：月光自窗入
    d.rectangle([760, 620, 1200, 980], fill=(44, 48, 58, 255))
    d.rectangle([780, 640, 1180, 960], fill=(214, 216, 208, 255))
    d.rectangle([780, 790, 1180, 800], fill=(60, 64, 72, 255))
    d.rectangle([972, 640, 982, 960], fill=(60, 64, 72, 255))
    # 光落地：一块斜方
    d.polygon([(500, 1690), (1240, 1700), (1160, 1040), (720, 1050)], fill=(228, 230, 220, 34))
    d.polygon([(520, 1690), (760, 1694), (740, 1060), (740, 1060)], fill=(238, 238, 230, 26))
    # 床：矮榻，一半在光里
    d.rectangle([300, 1230, 700, 1420], fill=(72, 66, 60, 255))
    d.rectangle([300, 1210, 700, 1238], fill=(96, 88, 78, 255))
    d.rectangle([330, 1250, 470, 1300], fill=(176, 172, 158, 255))
    # 人坐榻上（背影），抬头望月
    d.ellipse([560, 1080, 606, 1124], fill=(56, 52, 50, 255))
    d.polygon([(536, 1230), (544, 1126), (616, 1126), (624, 1230)], fill=(66, 68, 82, 255))
    sp.caption(d, "静夜思", "〔唐〕李白", ["床前明月光，", "疑是地上霜。", "举头望明月，", "低头思故乡。"],
               note="明月 · 故乡", ink=(216, 216, 204), sub=(172, 174, 164), rule=(120, 126, 126))
    return sp.save(img, os.path.join(OUT, "lesson125.png"))


def scene126():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 206, 200)), (0.32, (198, 198, 192)), (0.58, (172, 172, 164)), (1.0, (120, 120, 114))])
    ground(d, 1140, (160, 158, 148), (132, 130, 122), seed=1261)
    # 铜镜：一枚大圆镜立在案上
    d.ellipse([520, 760, 1000, 1240], fill=(150, 128, 92, 255))
    d.ellipse([544, 784, 976, 1216], fill=(196, 196, 190, 255))
    d.ellipse([584, 824, 936, 1176], fill=(166, 168, 166, 255))
    # 镜中：一头白发人（背影、白发垂肩）
    d.ellipse([730, 880, 790, 940], fill=(70, 64, 60, 255))
    d.polygon([(700, 1160), (708, 946), (812, 946), (820, 1160)], fill=(84, 86, 96, 255))
    random.seed(1262)
    for k in range(16):
        x = 716 + k * 5; y = 946
        d.line([(x, y), (x + random.randint(-8, 8), y + random.randint(70, 118))], fill=(240, 240, 234, 210), width=3)
    # 案
    d.rectangle([480, 1240, 1040, 1276], fill=(104, 76, 52, 255))
    d.rectangle([510, 1276, 536, 1420], fill=(96, 70, 48, 255))
    d.rectangle([984, 1276, 1010, 1420], fill=(96, 70, 48, 255))
    # 秋霜：镜外几片霜花影
    random.seed(1263)
    for i in range(24):
        x = random.randint(120, 460); y = random.randint(1180, 1600)
        d.ellipse([x, y, x + 10, y + 8], fill=(240, 242, 238, 150))
    sp.caption(d, "秋浦歌", "〔唐〕李白", ["白发三千丈，", "缘愁似个长。", "不知明镜里，", "何处得秋霜。"],
               note="白发 · 秋霜", ink=(48, 46, 42), sub=(92, 90, 84), rule=(138, 136, 128))
    return sp.save(img, os.path.join(OUT, "lesson126.png"))


def scene127():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 220, 208)), (0.30, (220, 212, 198)), (0.52, (186, 178, 164)), (1.0, (132, 126, 116))])
    sp.ridges(d, 960, [(900, (150, 144, 130), 30)])
    ground(d, 960, (168, 160, 144), (140, 132, 118), seed=1271)
    # 云阁：三层楼阁，画功臣像处
    for tier, (ty, tw) in enumerate([(700, 130), (640, 108), (580, 88)]):
        d.rectangle([240 - tw, ty, 240 + tw, ty + 84], fill=(122, 104, 84, 255))
        d.polygon([(240 - tw - 26, ty), (240 + tw + 26, ty), (240 + tw, ty - 26), (240 - tw, ty - 26)], fill=(58, 46, 40, 255))
        d.line([(240 + tw + 26, ty), (240 + tw + 34, ty - 12)], fill=(58, 46, 40, 255), width=5)
        d.line([(240 - tw - 26, ty), (240 - tw - 34, ty - 12)], fill=(58, 46, 40, 255), width=5)
        for x in range(240 - tw + 18, 240 + tw - 10, 46):
            d.rectangle([x, ty + 14, x + 18, ty + 80], fill=(96, 80, 64, 255))
    d.rectangle([200, 764, 280, 960], fill=(108, 92, 74, 255))
    # 汉廷：右后一排宫墙短檐（简）
    d.rectangle([980, 840, 1328, 960], fill=(126, 88, 74, 255))
    d.polygon([(960, 840), (1340, 840), (1300, 812), (1000, 812)], fill=(70, 52, 46, 255))
    # 骢马与白发御史：前景
    # 骢马：青白杂毛，侧立，有腹线、四肢与尾
    hx, hy = 720, 1420
    d.polygon([(hx - 84, hy - 118), (hx + 66, hy - 130), (hx + 92, hy - 58), (hx + 50, hy - 34),
               (hx - 70, hy - 46), (hx - 96, hy - 82)], fill=(198, 200, 198, 255))          # 躯干
    d.line([(hx + 66, hy - 126), (hx + 96, hy - 206)], fill=(176, 178, 176, 255), width=26)  # 颈
    d.polygon([(hx + 82, hy - 214), (hx + 126, hy - 224), (hx + 134, hy - 196), (hx + 96, hy - 186)],
              fill=(198, 200, 198, 255))                                                  # 头
    d.line([(hx + 96, hy - 224), (hx + 92, hy - 244)], fill=(84, 78, 72, 255), width=6)  # 耳
    d.line([(hx + 130, hy - 204), (hx + 140, hy - 200)], fill=(70, 64, 60, 255), width=6)  # 鼻
    for lx, ln in [(-72, 0), (-40, 4), (36, 2), (62, 0)]:
        d.line([(hx + lx, hy - 44), (hx + lx + ln, hy + 10)], fill=(176, 178, 176, 255), width=11)
        d.ellipse([hx + lx + ln - 8, hy + 6, hx + lx + ln + 10, hy + 26], fill=(96, 92, 88, 255))
    d.line([(hx - 94, hy - 112), (hx - 118, hy - 30)], fill=(150, 152, 150, 255), width=8)   # 尾
    d.line([(hx - 30, hy - 128), (hx - 26, hy - 160)], fill=(150, 152, 150, 255), width=16)  # 鬃
    random.seed(1273)
    for i in range(90):   # 青白杂毛
        x = hx + random.randint(-92, 88); y = hy + random.randint(-160, -36)
        d.ellipse([x, y, x + 7, y + 5], fill=(120, 126, 124, 190))
    figure(d, 900, 1300, h=160, cloth=(58, 58, 66))
    random.seed(1272)
    for k in range(10):
        x = 862 + k * 4
        d.line([(x, 1086), (x + random.randint(-4, 4), 1086 + random.randint(34, 58))], fill=(236, 236, 230, 230), width=3)
    sp.caption(d, "赠乔侍郎", "〔唐〕陈子昂", ["汉廷荣巧宦，", "云阁薄边功。", "可怜骢马使，", "白首为谁雄。"],
               note="骢马 · 白首", ink=(52, 46, 40), sub=(96, 88, 78), rule=(150, 140, 124))
    return sp.save(img, os.path.join(OUT, "lesson127.png"))


def scene128():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 214, 196)), (0.32, (214, 204, 186)), (0.54, (182, 170, 152)), (1.0, (128, 118, 104))])
    sp.ridges(d, 900, [(850, (156, 142, 122), 34)])
    ground(d, 900, (172, 156, 132), (144, 130, 110), seed=1281)
    # 大梁城门（右后）
    d.rectangle([980, 620, 1328, 900], fill=(120, 100, 82, 255))
    d.rectangle([1150, 700, 1300, 900], fill=(70, 56, 46, 255))
    d.polygon([(960, 620), (1340, 620), (1290, 586), (1010, 586)], fill=(64, 50, 44, 255))
    for x in range(996, 1320, 46):
        d.rectangle([x, 596, x + 24, 622], fill=(78, 62, 52, 255))
    # 道（斜向城门）
    d.polygon([(0, 1776), (420, 1776), (980, 940), (900, 900)], fill=(178, 164, 138, 255))
    # 剑客：负剑独行（背影）
    figure(d, 560, 1420, h=164, cloth=(58, 66, 78))
    d.line([(600, 1300), (640, 1150)], fill=(150, 70, 56, 255), width=9)
    d.line([(636, 1156), (664, 1146)], fill=(196, 180, 140, 255), width=6)
    sp.caption(d, "答五陵太守", "〔唐〕王昌龄", ["仗剑行千里，", "微躯敢一言。", "曾为大梁客，", "不负信陵恩。"],
               note="仗剑 · 大梁客", ink=(52, 44, 36), sub=(96, 84, 68), rule=(152, 134, 104))
    return sp.save(img, os.path.join(OUT, "lesson128.png"))


def scene129():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 212, 194)), (0.30, (216, 204, 184)), (0.52, (176, 164, 148)), (1.0, (118, 112, 104))])
    sp.ridges(d, 1000, [(920, (146, 138, 122), 44)])
    ground(d, 1000, (166, 152, 128), (138, 126, 106), seed=1291)
    # 高处（左侧山坡）人形背影
    d.polygon([(0, 1000), (360, 960), (420, 1300), (0, 1340)], fill=(156, 146, 120, 255))
    figure(d, 200, 1040, h=160, cloth=(64, 62, 70))
    # 战场：远处城头残破、烽烟
    d.rectangle([900, 880, 1200, 1000], fill=(118, 98, 80, 255))
    d.polygon([(880, 880), (1220, 880), (1180, 856), (920, 856)], fill=(64, 52, 46, 255))
    for x in range(910, 1200, 40):
        d.rectangle([x, 852, x + 18, 880], fill=(64, 52, 46, 255))
    random.seed(1292)
    for cx, cy, r in [(1000, 740, 60), (1080, 690, 44), (1160, 740, 34)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r * 0.7], fill=(150, 146, 140, 90))
    # 故园菊：右前几丛
    random.seed(1293)
    for i in range(26):
        x = random.randint(1080, 1300); y = random.randint(1080, 1700)
        d.line([(x, y), (x + random.randint(-8, 8), y - random.randint(40, 80))], fill=(92, 110, 74, 230), width=4)
        if i % 4 == 0:
            d.ellipse([x - 12, y - 88, x + 12, y - 62], fill=(214, 176, 88, 235))
    sp.caption(d, "行军九日思长安故园", "〔唐〕岑参", ["强欲登高去，", "无人送酒来。", "遥怜故园菊，", "应傍战场开。"],
               note="登高 · 故园菊", ink=(54, 46, 38), sub=(98, 86, 70), rule=(154, 136, 106))
    return sp.save(img, os.path.join(OUT, "lesson129.png"))


def scene130():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (230, 216, 210)), (0.34, (224, 208, 202)), (0.56, (192, 174, 168)), (1.0, (134, 120, 116))])
    ground(d, 1120, (176, 158, 148), (148, 132, 122), seed=1301)
    # 建章宫墙（右）：花枝自墙内探出
    d.rectangle([880, 960, 1328, 1120], fill=(142, 82, 74, 255))
    d.rectangle([880, 900, 1328, 960], fill=(106, 62, 56, 255))
    d.line([(1060, 1000), (1040, 760)], fill=(80, 66, 50, 255), width=14)
    for ex, ey in [(940, 790), (1180, 770)]:
        d.line([(1046, 860), (ex, ey)], fill=(80, 66, 50, 255), width=7)
    random.seed(1302)
    for bx, by, r, n in [(940, 780, 70, 16), (1180, 762, 66, 14), (1080, 730, 60, 12)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            rr = random.randint(9, 13)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(224, 168, 172) + (238,))
    # 昭阳殿一角（左）：凤管声起，绘一执扇宫人背影
    d.rectangle([40, 780, 420, 1120], fill=(120, 100, 84, 255))
    d.polygon([(20, 780), (440, 780), (380, 742), (80, 742)], fill=(66, 54, 48, 255))
    for x in (80, 170, 260, 350):
        d.rectangle([x, 820, x + 26, 1100], fill=(98, 82, 66, 255))
    figure(d, 300, 1300, h=170, cloth=(96, 88, 104))
    d.ellipse([360, 1180, 440, 1260], fill=(232, 226, 210, 235))
    sp.caption(d, "婕妤怨", "〔唐〕皇甫冉", ["花枝出建章，", "凤管发昭阳。", "借问承恩者，", "双蛾几许长。"],
               note="昭阳 · 双蛾", ink=(56, 44, 44), sub=(102, 84, 82), rule=(158, 132, 130))
    return sp.save(img, os.path.join(OUT, "lesson130.png"))


def scene131():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (218, 228, 222)), (0.30, (210, 222, 214)), (0.52, (176, 190, 180)), (1.0, (116, 132, 122))])
    sp.ridges(d, 1080, [(780, (124, 146, 128), 56)])
    ground(d, 1080, (154, 172, 146), (126, 144, 124), seed=1311)
    # 竹林：左右两丛高竹
    def zhuzi(x0, n, top):
        random.seed(1312)
        for i in range(n):
            x = x0 + random.randint(-60, 90)
            h = random.randint(200, 300)
            d.line([(x, 1500), (x + random.randint(-14, 8), 1500 - h)], fill=(78, 106, 72, 240), width=8)
            for y in range(1500 - 60, 1500 - h, -54):
                d.line([(x, y), (x - random.randint(26, 44), y - 16)], fill=(92, 122, 82, 225), width=5)
                d.line([(x, y - 12), (x + random.randint(26, 44), y - 30)], fill=(92, 122, 82, 225), width=5)
                for k in range(4):
                    lx = x + random.randint(-46, 46); ly = y - random.randint(6, 46)
                    d.ellipse([lx - 14, ly - 5, lx + 14, ly + 5], fill=(96, 128, 84, 210))
    zhuzi(110, 16, 300); zhuzi(1160, 14, 290)
    # 寺檐（中）：一檐一阶
    d.polygon([(300, 900), (680, 900), (620, 856), (360, 856)], fill=(64, 54, 48, 255))
    d.rectangle([380, 900, 600, 1010], fill=(126, 106, 86, 255))
    d.rectangle([430, 1010, 550, 1120], fill=(70, 58, 50, 255))
    random.seed(1313)
    for i in range(3):
        d.rectangle([300 + i * 4, 1120 + i * 26, 680 - i * 4, 1146 + i * 26], fill=(166, 170, 162, 255))
    for x in range(316, 676, 26):
        d.line([(x, 902), (x, 1006)], fill=(92, 76, 60, 210), width=3)
    # 烟霞：几缕横带
    for cy, a in [(660, 70), (712, 56), (764, 44)]:
        d.ellipse([-80, cy, 1400, cy + 40], fill=(238, 240, 234, a))
    sp.caption(d, "题竹林寺", "〔唐〕朱放", ["岁月人间促，", "烟霞此地多。", "殷勤竹林寺，", "更得几回过。"],
               note="烟霞 · 竹林寺", ink=(44, 50, 44), sub=(86, 94, 86), rule=(130, 138, 130))
    return sp.save(img, os.path.join(OUT, "lesson131.png"))


def scene132():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 208, 190)), (0.26, (218, 198, 178)), (0.46, (178, 158, 136)), (1.0, (110, 96, 84))])
    sp.ridges(d, 860, [(820, (138, 122, 104), 36)])
    # 沅湘：中景一条大江横陈
    sp.water(d, 860, deep=(86, 92, 92), band=(150, 148, 140, 14), ripple=(168, 164, 152, 32), seed=1321)
    # 前景：岸，自 1200 以下
    ground(d, 1200, (158, 142, 118), (132, 118, 98), seed=1324)
    # 三闾庙（左前）：檐脊、门
    d.polygon([(60, 1330), (420, 1330), (372, 1286), (108, 1286)], fill=(62, 50, 44, 255))
    d.rectangle([114, 1330, 368, 1470], fill=(132, 112, 92, 255))
    d.rectangle([196, 1470, 290, 1600], fill=(70, 58, 50, 255))
    for x in range(130, 362, 24):
        d.line([(x, 1332), (x, 1468)], fill=(104, 86, 70, 200), width=3)
    d.rectangle([196, 1258, 286, 1286], fill=(46, 38, 34, 255))
    # 枫树林（右前）：深红团冠
    random.seed(1322)
    for k in range(3):
        tx = 880 + k * 130; ty = 1420 + (k % 2) * 50
        d.line([(tx, 1760), (tx + 6, ty)], fill=(66, 52, 40, 255), width=14)
        for i in range(26):
            x = tx + random.randint(-86, 86); y = ty + random.randint(-70, 60)
            rr = random.randint(18, 30)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(150, 66, 50), (138, 58, 46), (166, 80, 54)]) + (232,))
    # 秋风：落叶横扫、江面风纹
    random.seed(1323)
    for i in range(26):
        x = random.randint(500, 1300); y = random.randint(1000, 1400)
        d.ellipse([x, y, x + 14, y + 8], fill=(176, 120, 78, 210))
    # 日暮：低日
    sp.moon(d, 300, 760, 54, halo=6, warm=(232, 190, 150))
    sp.caption(d, "三闾庙", "〔唐〕戴叔伦", ["沅湘流不尽，", "屈子怨何深。", "日暮秋风起，", "萧萧枫树林。"],
               note="沅湘 · 枫林", ink=(52, 42, 36), sub=(98, 84, 68), rule=(156, 134, 102))
    return sp.save(img, os.path.join(OUT, "lesson132.png"))


def _palace(d, x0, x1, y, roof=(58, 44, 38), wall=(126, 88, 72), dh=1.0):
    """宫阙：台基、柱列、额枋、庑殿顶（出檐、正脊、鸱尾）、斗拱。y 为台基下缘。"""
    w = x1 - x0; h = int(196 * dh)
    d.rectangle([x0 - 40, y - 4, x1 + 40, y + 34], fill=(152, 144, 130, 255))
    d.line([(x0 - 40, y - 4), (x1 + 40, y - 4)], fill=(128, 120, 108, 255), width=5)
    d.rectangle([x0, y - h, x1, y - 4], fill=wall + (255,))
    n = max(3, int(w / 96))
    for k in range(n):
        cx = x0 + w * (k + 0.5) / n
        d.rectangle([cx - 13, y - h + 6, cx + 13, y - 10], fill=(96, 66, 56, 255))
    d.rectangle([x0 - 8, y - h - 18, x1 + 8, y - h + 6], fill=(104, 64, 54, 255))
    eave = y - h - 18
    rise = int(72 * dh)
    d.polygon([(x0 - 62, eave + 16), (x1 + 62, eave + 16), (x1 + 26, eave - 16), (x0 - 26, eave - 16)],
              fill=roof + (255,))
    d.polygon([(x0 - 26, eave - 16), (x1 + 26, eave - 16), (x1 - 54, eave - rise), (x0 + 54, eave - rise)],
              fill=tuple(min(255, c + 10) for c in roof) + (255,))
    d.polygon([(x0 - 14, eave - rise - 2), (x1 + 14, eave - rise - 2), (x1 - 16, eave - rise - 16), (x0 + 16, eave - rise - 16)],
              fill=tuple(min(255, c + 24) for c in roof) + (255,))
    d.line([(x0 - 62, eave + 16), (x1 + 62, eave + 16)], fill=tuple(max(0, c - 14) for c in roof) + (255,), width=6)
    for ex in (x0 + 20, x1 - 16):
        d.polygon([(ex - 8, eave - rise - 4), (ex + 8, eave - rise - 4), (ex + 2, eave - rise - 30), (ex - 6, eave - rise - 30)],
                  fill=tuple(min(255, c + 26) for c in roof) + (255,))
    for k in range(n + 1):
        bx = x0 + w * k / n
        d.rectangle([bx - 6, y - h - 40, bx + 6, y - h - 20], fill=(152, 120, 72, 255))


def _steps(d, cx, y0, y1, w0, w1, col=(168, 160, 146)):
    d.polygon([(cx - w0, y0), (cx + w0, y0), (cx + w1, y1), (cx - w1, y1)], fill=col + (255,))
    n = 5
    for k in range(1, n):
        t = k / float(n)
        y = y0 + (y1 - y0) * t
        half = w0 + (w1 - w0) * t
        d.line([(cx - half, y), (cx + half, y)], fill=(148, 140, 126, 255), width=3)


def _candle(d, cx, base, h=150):
    d.rectangle([cx - 9, base - h, cx + 9, base], fill=(236, 232, 218, 255))
    d.ellipse([cx - 15, base - h - 26, cx + 15, base - h + 4], fill=(250, 242, 210, 255))
    sp.glow(d, cx, base - h - 10, 30, layers=4, color=(250, 232, 176), a0=16, a_step=5, grow=9)


def scene136():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (92, 100, 122)), (0.24, (100, 108, 126)), (0.40, (146, 146, 142)), (1.0, (80, 74, 68))])
    ground(d, 1240, (104, 92, 80), (82, 72, 64), seed=1361)
    _palace(d, 560, 1180, 1210, dh=1.15)
    _steps(d, 870, 1240, 1560, 220, 330)
    # 弱柳垂青琐（右）
    d.line([(1290, 1500), (1304, 1010)], fill=(78, 66, 50, 255), width=16)
    random.seed(1362)
    for i in range(140):
        x = 1304 + random.randint(-92, 92); y = 1010 + random.randint(-10, 300)
        d.line([(x, y), (x + random.randint(-10, 10), y + random.randint(28, 64))], fill=(112, 138, 90, 222), width=3)
    # 银烛与捧烛人（前景左）
    for cx, ph in ((330, 186), (470, 176)):
        d.polygon([(cx - 34, 1562), (cx - 26, 1400), (cx + 26, 1400), (cx + 34, 1562)], fill=(62, 66, 80, 255))
        d.ellipse([cx - 20, 1346, cx + 20, 1390], fill=(52, 44, 38, 255))
        d.ellipse([cx - 24, 1338, cx + 24, 1364], fill=(44, 38, 34, 255))
        d.line([(cx - 40, 1470), (cx + 8, 1428)], fill=(58, 62, 74, 255), width=12)
        _candle(d, cx - 62, 1436, h=210)
    # 流莺三只
    for bx, by, sd in [(720, 660, 1.0), (800, 620, 0.9), (880, 680, 1.0)]:
        bird(d, bx, by, (150, 132, 74), s=sd)
    sp.caption(d, "早朝大明宫", "〔唐〕贾至",
               ["银烛朝天紫陌长，", "禁城春色晓苍苍。", "千条弱柳垂青琐，", "百啭流莺绕建章。",
                "剑佩声随玉墀步，", "衣冠身惹御炉香。", "共沐恩波凤池上，", "朝朝染翰侍君王。"],
               note="银烛 · 大明宫", ink=(230, 228, 216), sub=(178, 178, 172), rule=(122, 124, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson136.png"))


def scene137():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 208, 196)), (0.26, (220, 208, 192)), (0.46, (188, 174, 156)), (1.0, (124, 112, 100))])
    ground(d, 1180, (162, 148, 130), (134, 122, 106), seed=1371)
    _palace(d, 600, 1240, 1150, dh=1.1)
    _steps(d, 920, 1180, 1440, 180, 280)
    # 仙桃（左）：一树繁花
    d.line([(300, 1560), (312, 980)], fill=(74, 60, 46, 255), width=20)
    for ex, ey in [(200, 1060), (420, 1030)]:
        d.line([(306, 1240), (ex, ey)], fill=(74, 60, 46, 255), width=9)
    random.seed(1372)
    for bx, by, r, n in [(200, 1060, 96, 26), (420, 1030, 88, 22), (312, 960, 78, 20)]:
        for i in range(n):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r); rr = random.randint(11, 17)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=random.choice([(206, 126, 118), (220, 150, 134), (192, 112, 104)]) + (236,))
    # 漏壶：铜壶、水线、箭尺与刻度
    hx, by = 1130, 1640
    d.rectangle([hx - 96, by - 190, hx + 96, by], fill=(148, 120, 76, 255))
    d.ellipse([hx - 96, by - 214, hx + 96, by - 168], fill=(172, 144, 96, 255))
    d.ellipse([hx - 84, by - 208, hx + 84, by - 172], fill=(206, 200, 178, 235))
    d.rectangle([hx - 88, by - 120, hx + 88, by - 112], fill=(128, 104, 68, 220))
    d.rectangle([hx - 7, by - 372, hx + 7, by - 176], fill=(216, 208, 186, 255))
    for k in range(11):
        d.line([(hx - 12, by - 356 + k * 16), (hx + 12, by - 356 + k * 16)], fill=(122, 118, 106, 225), width=3)
    d.polygon([(hx - 12, by - 372), (hx + 12, by - 372), (hx, by - 392)], fill=(196, 186, 160, 255))
    # 旌旗：日暖龙蛇
    d.line([(700, 1640), (700, 1180)], fill=(88, 74, 56, 255), width=9)
    d.polygon([(704, 1190), (940, 1240), (916, 1360), (704, 1320)], fill=(156, 68, 56, 246))
    d.line([(714, 1268), (900, 1300)], fill=(214, 190, 132, 235), width=6)
    # 燕雀高
    for bx, by2, sd in [(1030, 720, 0.9), (1110, 690, 0.8)]:
        bird(d, bx, by2, (120, 106, 82), s=sd)
    sp.caption(d, "和贾舍人早朝", "〔唐〕杜甫",
               ["五夜漏声催晓箭，", "九重春色醉仙桃。", "旌旗日暖龙蛇动，", "宫殿风微燕雀高。",
                "朝罢香烟携满袖，", "诗成珠玉在挥毫。", "欲知世掌丝纶美，", "池上于今有凤毛。"],
               note="漏声 · 仙桃", ink=(52, 44, 38), sub=(96, 84, 68), rule=(152, 134, 104),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson137.png"))


def scene138():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (224, 216, 204)), (0.24, (228, 216, 202)), (0.42, (198, 178, 158)), (1.0, (126, 110, 96))])
    ground(d, 1300, (164, 146, 126), (136, 122, 104), seed=1381)
    _palace(d, 300, 700, 1200, dh=1.05)
    _palace(d, 760, 1160, 1200, dh=1.05)
    d.rectangle([686, 1010, 774, 1200], fill=(110, 64, 52, 255))
    d.rectangle([700, 1026, 760, 1192], fill=(86, 46, 38, 255))
    for gy in range(1054, 1180, 34):
        for gx in (714, 736):
            d.ellipse([gx - 5, gy - 5, gx + 5, gy + 5], fill=(196, 162, 92, 255))
    d.polygon([(676, 1010), (784, 1010), (760, 980), (700, 980)], fill=(58, 46, 40, 255))
    _steps(d, 730, 1200, 1420, 120, 200)
    # 仙掌承露与日
    sp.moon(d, 1240, 620, 56, halo=6, warm=(246, 214, 156))
    d.rectangle([1216, 1180, 1252, 1440], fill=(150, 126, 84, 255))
    d.ellipse([1184, 1140, 1284, 1192], fill=(168, 142, 96, 255))
    d.ellipse([1198, 1136, 1270, 1162], fill=(198, 174, 120, 235))
    # 万国衣冠：两列，深浅交错
    for row in range(2):
        for i in range(9):
            x = 160 + i * 118 + (row % 2) * 40
            figure(d, x, 1520 + row * 66, h=142, cloth=(104 - row * 24, 92 - row * 20, 82 - row * 16))
    # 香烟（极淡）
    for cy, a in [(900, 26), (950, 18)]:
        d.ellipse([-60, cy, 1400, cy + 30], fill=(242, 240, 232, a))
    sp.caption(d, "和贾舍人早朝", "〔唐〕王维",
               ["绛帻鸡人报晓筹，", "尚衣方进翠云裘。", "九天阊阖开宫殿，", "万国衣冠拜冕旒。",
                "日色才临仙掌动，", "香烟欲傍衮龙浮。", "朝罢须裁五色诏，", "佩声归到凤池头。"],
               note="绛帻 · 阊阖", ink=(52, 44, 36), sub=(96, 84, 68), rule=(152, 132, 102),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson138.png"))


def scene139():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (204, 208, 214)), (0.26, (202, 206, 212)), (0.44, (176, 176, 178)), (1.0, (112, 110, 108))])
    ground(d, 1190, (152, 150, 144), (124, 122, 118), seed=1391)
    _palace(d, 520, 1080, 1160, dh=1.12)
    # 晓钟：钟架横梁，钟悬于檐前
    d.line([(676, 858), (924, 858)], fill=(96, 78, 58, 255), width=14)
    d.line([(690, 858), (690, 952)], fill=(96, 78, 58, 255), width=10)
    d.line([(910, 858), (910, 952)], fill=(96, 78, 58, 255), width=10)
    d.line([(800, 862), (800, 900)], fill=(70, 56, 44, 255), width=6)
    d.polygon([(760, 900), (840, 900), (826, 1010), (774, 1010)], fill=(146, 112, 70, 255))
    d.ellipse([764, 1002, 836, 1030], fill=(124, 94, 58, 255))
    d.line([(786, 930), (786, 980)], fill=(184, 150, 96, 235), width=4)
    d.line([(814, 930), (814, 980)], fill=(184, 150, 96, 235), width=4)
    # 仙仗千官：阶前两列，持仗
    for i in range(6):
        x = 200 + i * 96
        figure(d, x, 1580, h=150, cloth=(88, 72, 62))
        d.line([(x + 34, 1500), (x + 34, 1330)], fill=(120, 96, 62, 255), width=5)
    for i in range(7):
        x = 760 + i * 82
        figure(d, x, 1590, h=150, cloth=(62, 66, 80))
        d.line([(x + 32, 1510), (x + 32, 1340)], fill=(120, 96, 62, 255), width=5)
    # 花迎剑佩（左前）：花枝与斜倚之剑
    random.seed(1392)
    for i in range(30):
        x = random.randint(90, 380); y = random.randint(1300, 1560)
        d.line([(x, y), (x + random.randint(-6, 6), y - random.randint(34, 64))], fill=(96, 122, 84, 225), width=3)
        if i % 3 == 0:
            d.ellipse([x - 11, y - 74, x + 11, y - 50], fill=(216, 180, 172, 232))
    d.line([(330, 1580), (392, 1450)], fill=(150, 156, 160, 255), width=8)
    d.line([(388, 1456), (410, 1432)], fill=(196, 178, 132, 255), width=6)
    # 柳拂旌旗（右）
    d.line([(1190, 1560), (1206, 1180)], fill=(80, 68, 52, 255), width=13)
    random.seed(1393)
    for i in range(90):
        x = 1206 + random.randint(-70, 70); y = 1180 + random.randint(0, 210)
        d.line([(x, y), (x + random.randint(-8, 8), y + random.randint(30, 62))], fill=(116, 142, 92, 218), width=3)
    d.polygon([(1210, 1200), (1330, 1240), (1310, 1330), (1210, 1300)], fill=(150, 140, 120, 235))
    # 星初落
    for sx, sy in [(560, 300), (640, 340)]:
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(248, 248, 240, 232))
    sp.caption(d, "和贾舍人早朝", "〔唐〕岑参",
               ["鸡鸣紫陌曙光寒，", "莺啭皇州春色阑。", "金阙晓钟开万户，", "玉阶仙仗拥千官。",
                "花迎剑佩星初落，", "柳拂旌旗露未干。", "独有凤凰池上客，", "阳春一曲和皆难。"],
               note="鸡鸣 · 阳春", ink=(48, 46, 44), sub=(90, 88, 84), rule=(140, 138, 132),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson139.png"))


def scene140():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (56, 60, 80)), (0.22, (64, 68, 88)), (0.44, (94, 94, 106)), (1.0, (42, 42, 54))])
    sp.moon(d, 1140, 300, 76, halo=9, warm=(248, 240, 210))
    ground(d, 1240, (50, 48, 56), (36, 36, 44), seed=1401)
    _palace(d, 460, 1000, 1200, roof=(42, 38, 42), wall=(100, 64, 60), dh=1.15)
    # 灯山：两座，层层灯球（不用大面积光晕）
    random.seed(1402)
    for cx, base, rows in [(180, 1500, 6), (1180, 1520, 5)]:
        for r in range(rows):
            n = rows - r
            for k in range(n):
                x = cx + (k - (n - 1) / 2.0) * 54
                y = base - r * 62
                d.rectangle([x - 3, y - 34, x + 3, y - 18], fill=(120, 100, 70, 255))
                d.ellipse([x - 13, y - 34, x + 13, y - 6], fill=(250, 222, 148, 246))
                d.ellipse([x - 6, y - 26, x + 6, y - 16], fill=(254, 248, 220, 250))
    # 万众
    random.seed(1403)
    for i in range(24):
        figure(d, random.randint(80, 1240), random.randint(1660, 1750), h=random.randint(100, 126), cloth=(38, 38, 46))
    sp.caption(d, "上元应制", "〔宋〕蔡襄",
               ["高列千峰宝炬森，", "端门方喜翠华临。", "宸游不为三元夜，", "乐事还同万众心。",
                "天上清光留此夕，", "人间和气阁春阴。", "要知尽庆华封祝，", "四十余年惠爱深。"],
               note="宝炬 · 端门", ink=(238, 232, 216), sub=(182, 178, 168), rule=(126, 124, 118),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson140.png"))


def scene141():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (212, 216, 226)), (0.22, (210, 214, 224)), (0.42, (176, 178, 188)), (1.0, (94, 94, 104))])
    sp.moon(d, 1120, 340, 64, halo=7, warm=(242, 240, 228))
    ground(d, 1220, (172, 168, 164), (142, 138, 134), seed=1411)
    # 残雪
    random.seed(1412)
    for i in range(20):
        x = random.randint(40, 520); y = random.randint(1300, 1720)
        d.ellipse([x, y, x + random.randint(50, 100), y + random.randint(12, 26)], fill=(240, 242, 244, 226))
    _palace(d, 520, 1060, 1180, roof=(48, 44, 48), wall=(120, 76, 66), dh=1.12)
    # 万烛当楼：檐下一排烛
    for i in range(12):
        x = 540 + i * 42
        _candle(d, x, 946, h=44)
    # 六鳌驾山：六只鳌负山，龟甲与首足分明
    d.polygon([(150, 1520), (300, 1310), (520, 1326), (590, 1520)], fill=(84, 86, 96, 255))
    random.seed(1413)
    for i in range(34):
        x = random.randint(180, 556); y = random.randint(1355, 1500)
        d.ellipse([x, y, x + 14, y + 9], fill=(72, 74, 86, 255))
    for k in range(6):
        gx = 168 + k * 78; gy = 1524 + (k % 2) * 10
        d.ellipse([gx - 30, gy, gx + 30, gy + 30], fill=(64, 66, 76, 255))
        d.ellipse([gx - 22, gy + 4, gx + 22, gy + 22], fill=(82, 84, 94, 255))
        d.ellipse([gx + 24, gy + 6, gx + 46, gy + 20], fill=(60, 62, 72, 255))
        for fx in (gx - 24, gx - 10, gx + 6, gx + 20):
            d.line([(fx, gy + 26), (fx - 2, gy + 40)], fill=(56, 58, 68, 255), width=5)
    sp.caption(d, "上元应制", "〔宋〕王洪",
               ["雪消华月满仙台，", "万烛当楼宝扇开。", "双凤云中扶辇下，", "六鳌海上驾山来。",
                "镐京春酒沾周宴，", "汾水秋风陋汉才。", "一曲升平人尽乐，", "君王又进紫霞杯。"],
               note="仙台 · 六鳌", ink=(52, 50, 48), sub=(96, 94, 90), rule=(144, 142, 136),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson141.png"))


def scene142():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 224, 224)), (0.26, (220, 222, 222)), (0.44, (186, 190, 188)), (1.0, (126, 128, 126))])
    # 云汉：一抹横云
    for cy, a in [(430, 34), (470, 26)]:
        d.ellipse([-60, cy, 1400, cy + 40], fill=(242, 244, 244, a))
    sp.ridges(d, 1040, [(940, (146, 156, 146), 70)])
    ground(d, 1040, (166, 172, 156), (138, 144, 130), seed=1421)
    # 池（饮龙川）：前景一泓
    sp.water(d, 1570, deep=(70, 92, 92), band=(146, 162, 158, 16), ripple=(166, 178, 172, 30), seed=1422)
    # 别业：妆楼与舞阁（左右两栋）
    _palace(d, 760, 1120, 1430, roof=(52, 48, 44), wall=(126, 92, 78), dh=1.0)
    d.line([(1140, 1430), (1140, 1330)], fill=(96, 78, 60, 255), width=8)
    d.polygon([(1144, 1334), (1290, 1360), (1272, 1420), (1144, 1400)], fill=(150, 96, 82, 240))
    d.rectangle([180, 1330, 560, 1430], fill=(126, 96, 80, 255))
    d.polygon([(150, 1332), (590, 1332), (546, 1296), (196, 1296)], fill=(54, 48, 44, 255))
    for x in (220, 300, 380, 460):
        d.rectangle([x, 1352, x + 26, 1426], fill=(96, 74, 60, 255))
    # 宴席：案与杯、侍从人形
    d.rectangle([760, 1560, 1120, 1596], fill=(104, 76, 54, 255))
    for cx in (820, 900, 980, 1060):
        d.ellipse([cx - 18, 1532, cx + 18, 1562], fill=(178, 172, 156, 255))
        d.ellipse([cx - 11, 1536, cx + 11, 1558], fill=(126, 92, 62, 255))
    for cx, cl in ((700, (96, 76, 66)), (1180, (96, 76, 66))):
        figure(d, cx, 1600, h=150, cloth=cl)
    sp.caption(d, "侍宴", "〔唐〕沈佺期",
               ["皇家贵主好神仙，", "别业初开云汉边。", "山出尽如鸣凤岭，", "池成不让饮龙川。",
                "妆楼翠幌教春住，", "舞阁金铺借日悬。", "侍从乘舆来此地，", "称觞献寿乐钧天。"],
               note="别业 · 钧天", ink=(50, 54, 52), sub=(92, 96, 94), rule=(140, 144, 140),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson142.png"))


def scene143():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 216, 220)), (0.26, (212, 214, 218)), (0.44, (180, 182, 184)), (1.0, (118, 120, 122))])
    sp.ridges(d, 1000, [(930, (150, 154, 154), 56)])
    ground(d, 1000, (156, 158, 150), (130, 132, 126), seed=1431)
    # 山城（右后）：小城垣与门
    d.rectangle([900, 860, 1180, 1000], fill=(134, 130, 122, 255))
    for x in range(912, 1170, 44):
        d.rectangle([x, 836, x + 22, 862], fill=(134, 130, 122, 255))
    d.rectangle([1030, 900, 1090, 1000], fill=(76, 70, 64, 255))
    # 残雪压枝犹有橘：一株橘，枝上积雪，挂橘
    d.line([(380, 1500), (392, 980)], fill=(70, 60, 48, 255), width=20)
    for ex, ey in [(270, 1060), (520, 1030)]:
        d.line([(388, 1220), (ex, ey)], fill=(70, 60, 48, 255), width=8)
    for bx, by, r in [(270, 1060, 66), (520, 1030, 60), (392, 990, 52)]:
        d.ellipse([bx - r, by - r * 0.7, bx + r, by + r * 0.7], fill=(86, 104, 78, 240))
        d.ellipse([bx - r, by - r * 0.72, bx + r, by - r * 0.3], fill=(236, 240, 242, 235))
    for ox, oy in [(300, 1120), (470, 1100), (420, 1070)]:
        d.ellipse([ox - 13, oy - 13, ox + 13, oy + 13], fill=(214, 142, 62, 250))
    # 冻雷惊笋：竹笋三两
    random.seed(1432)
    for i in range(4):
        x = 720 + i * 46; y = 1520
        d.polygon([(x - 16, y), (x, y - 110), (x + 16, y)], fill=(164, 168, 108, 245))
        d.line([(x - 8, y - 40), (x + 8, y - 46)], fill=(132, 138, 86, 235), width=4)
    # 夜闻啼雁：两只雁
    for bx, by, sd in [(760, 620, 1.0), (840, 660, 0.9)]:
        bird(d, bx, by, (110, 110, 108), s=sd)
    sp.caption(d, "答丁元珍", "〔宋〕欧阳修",
               ["春风疑不到天涯，", "二月山城未见花。", "残雪压枝犹有橘，", "冻雷惊笋欲抽芽。",
                "夜闻啼雁生乡思，", "病入新年感物华。", "曾是洛阳花下客，", "野芳虽晚不须嗟。"],
               note="山城 · 残雪", ink=(48, 50, 52), sub=(90, 92, 94), rule=(138, 140, 142),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson143.png"))


def scene144():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (228, 220, 208)), (0.26, (226, 216, 202)), (0.46, (196, 182, 164)), (1.0, (136, 124, 110))])
    ground(d, 1160, (172, 158, 138), (144, 132, 114), seed=1441)
    # 老人：头插花枝，坐于案前
    cx, base = 760, 1580
    d.polygon([(cx - 62, base), (cx - 48, 1350), (cx + 48, 1350), (cx + 62, base)], fill=(96, 100, 112, 255))
    d.ellipse([cx - 40, 1288, cx + 40, 1358], fill=(52, 46, 42, 255))
    d.ellipse([cx - 44, 1276, cx + 44, 1308], fill=(40, 36, 34, 255))
    random.seed(1442)
    for k in range(9):
        x = cx - 34 + k * 9
        d.line([(x, 1288), (x + random.randint(-16, 16), 1288 - random.randint(56, 96))], fill=(118, 138, 94, 238), width=4)
    for k in range(9):
        bx = cx - 30 + k * 8; by = 1180 + random.randint(-14, 22)
        d.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=(218, 148, 152, 242))
    # 酒卮：手中杯，杯中花影
    d.line([(cx + 46, 1372), (cx + 96, 1396)], fill=(96, 100, 112, 255), width=20)
    d.ellipse([cx + 74, 1392, cx + 152, 1452], fill=(180, 176, 160, 255))
    d.ellipse([cx + 86, 1400, cx + 140, 1444], fill=(122, 90, 60, 255))
    d.ellipse([cx + 100, 1412, cx + 126, 1432], fill=(208, 150, 152, 238))
    # 花树（左）：好花枝
    d.line([(240, 1560), (252, 1120)], fill=(72, 60, 46, 255), width=16)
    random.seed(1443)
    for bx, by, r in [(170, 1180, 62), (320, 1160, 58), (252, 1090, 50)]:
        for i in range(14):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=random.choice([(214, 146, 150), (228, 166, 158)]) + (238,))
    sp.caption(d, "插花吟", "〔宋〕邵雍",
               ["头上花枝照酒卮，", "酒卮中有好花枝。", "身经两世太平日，", "眼见四朝全盛时。",
                "况复筋骸粗康健，", "那堪时节正芳菲。", "酒涵花影红光溜，", "争忍花前不醉归。"],
               note="花枝 · 酒卮", ink=(52, 44, 38), sub=(96, 84, 68), rule=(152, 134, 104),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson144.png"))


def scene145():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (76, 84, 104)), (0.28, (72, 80, 100)), (0.48, (52, 58, 74)), (1.0, (30, 34, 44))])
    sp.moon(d, 1080, 360, 70, halo=8, warm=(232, 230, 214))
    ground(d, 1180, (44, 48, 58), (30, 34, 42), seed=1451)
    # 梨花院落：院墙一角，梨花探出
    d.rectangle([760, 1060, 1240, 1180], fill=(84, 76, 70, 255))
    d.rectangle([760, 1030, 1240, 1060], fill=(58, 52, 48, 255))
    d.line([(1000, 1100), (1012, 780)], fill=(64, 56, 46, 255), width=14)
    random.seed(1452)
    for bx, by, r in [(920, 830, 70), (1100, 810, 66)]:
        for i in range(18):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(236, 236, 228, 225))
    # 柳絮池塘：池与垂柳
    sp.water(d, 1180, deep=(36, 42, 52), band=(86, 92, 102, 16), ripple=(108, 112, 120, 28), seed=1453)
    d.line([(300, 1560), (312, 1120)], fill=(60, 54, 44, 255), width=14)
    random.seed(1454)
    for i in range(80):
        x = 312 + random.randint(-70, 70); y = 1120 + random.randint(0, 200)
        d.line([(x, y), (x + random.randint(-8, 8), y + random.randint(30, 60))], fill=(140, 148, 120, 200), width=3)
    # 柳絮：点点白
    random.seed(1455)
    for i in range(40):
        x = random.randint(200, 700); y = random.randint(1100, 1500)
        d.ellipse([x, y, x + 7, y + 5], fill=(236, 238, 232, 200))
    # 油壁香车不再逢：空车停于院门外
    d.rectangle([520, 1408, 704, 1512], fill=(132, 90, 60, 255))
    d.rectangle([542, 1382, 682, 1408], fill=(96, 70, 52, 255))
    d.line([(536, 1408), (688, 1408)], fill=(176, 140, 92, 235), width=5)
    for wx in (566, 658):
        d.ellipse([wx - 40, 1494, wx + 40, 1574], fill=(64, 52, 40, 255))
        d.ellipse([wx - 32, 1502, wx + 32, 1566], fill=(140, 112, 74, 255))
        for k in range(6):
            ax = wx + 28 * math.cos(k * 1.047); ay = 1534 + 28 * math.sin(k * 1.047)
            d.line([(wx, 1534), (ax, ay)], fill=(96, 76, 54, 255), width=4)
    d.line([(704, 1470), (800, 1500)], fill=(120, 100, 74, 255), width=9)
    sp.caption(d, "寓意", "〔宋〕晏殊",
               ["油壁香车不再逢，", "峡云无迹任西东。", "梨花院落溶溶月，", "柳絮池塘淡淡风。",
                "几日寂寥伤酒后，", "一番萧瑟禁烟中。", "鱼书欲寄何由达，", "水远山长处处同。"],
               note="油壁 · 梨花院落", ink=(222, 222, 210), sub=(172, 174, 168), rule=(120, 122, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson145.png"))


def scene146():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (210, 214, 208)), (0.28, (206, 210, 204)), (0.46, (172, 176, 166)), (1.0, (112, 116, 106))])
    sp.ridges(d, 940, [(880, (140, 148, 136), 44)])
    ground(d, 940, (154, 156, 138), (126, 130, 114), seed=1461)
    # 城头（远处）：一段城垣与笳声之楼
    d.rectangle([900, 840, 1200, 940], fill=(128, 124, 116, 255))
    for x in range(912, 1190, 44):
        d.rectangle([x, 816, x + 22, 842], fill=(128, 124, 116, 255))
    # 柴门村落：一间草屋与柴门
    d.rectangle([300, 1120, 620, 1300], fill=(150, 136, 112, 255))
    d.polygon([(270, 1120), (650, 1120), (610, 1078), (310, 1078)], fill=(112, 98, 80, 255))
    d.rectangle([430, 1180, 520, 1300], fill=(96, 80, 62, 255))
    # 插柳：门前一株柳
    d.line([(700, 1400), (712, 1120)], fill=(74, 62, 48, 255), width=12)
    random.seed(1462)
    for i in range(50):
        x = 712 + random.randint(-50, 50); y = 1120 + random.randint(0, 140)
        d.line([(x, y), (x + random.randint(-8, 8), y + random.randint(26, 56))], fill=(120, 140, 96, 214), width=3)
    # 山溪野径有梨花：右侧小径与梨树
    d.polygon([(820, 1300), (920, 1300), (1080, 1760), (780, 1760)], fill=(170, 162, 144, 255))
    d.line([(1040, 1400), (1052, 1120)], fill=(66, 58, 48, 255), width=10)
    random.seed(1463)
    for bx, by, r in [(980, 1160, 54), (1110, 1150, 50)]:
        for i in range(13):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(236, 236, 228, 228))
    # 一樽竟藉青苔卧：青苔上一人抱壶而卧
    d.ellipse([180, 1480, 420, 1540], fill=(104, 128, 92, 245))
    d.polygon([(210, 1500), (330, 1470), (420, 1500), (330, 1520)], fill=(62, 66, 78, 255))
    d.ellipse([196, 1462, 246, 1510], fill=(50, 46, 42, 255))
    d.ellipse([352, 1470, 396, 1508], fill=(150, 126, 88, 245))
    sp.caption(d, "寒食", "〔宋〕赵元镇",
               ["寂寂柴门村落里，", "也教插柳纪年华。", "禁烟不到粤人国，", "上冢亦携庞老家。",
                "汉寝唐陵无麦饭，", "山溪野径有梨花。", "一樽竟藉青苔卧，", "莫管城头奏暮笳。"],
               note="柴门 · 梨花", ink=(46, 50, 44), sub=(88, 92, 84), rule=(134, 138, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson146.png"))


def scene147():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 206, 208)), (0.24, (200, 200, 202)), (0.40, (166, 164, 164)), (1.0, (104, 102, 100))])
    # 春雷：云与一道雷光
    random.seed(1471)
    for cx, cy, r in [(420, 420, 90), (560, 380, 76), (700, 430, 64)]:
        d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=(132, 134, 140, 120))
    d.line([(560, 470), (530, 560), (588, 552), (548, 660)], fill=(250, 246, 220, 235), width=6)
    ground(d, 1000, (150, 148, 136), (122, 120, 110), seed=1472)
    # 桃李笑：左前一树繁花
    d.line([(240, 1520), (252, 1060)], fill=(70, 58, 46, 255), width=16)
    random.seed(1473)
    for bx, by, r in [(170, 1120, 66), (330, 1100, 62), (252, 1030, 54)]:
        for i in range(16):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=random.choice([(218, 152, 156), (232, 172, 162)]) + (238,))
    # 野田荒冢：几座土冢，杂草
    for cx, cy, rw, hh in [(930, 1560, 118, 96), (1150, 1570, 100, 78), (1035, 1440, 82, 62)]:
        d.pieslice([cx - rw, cy - hh * 2, cx + rw, cy], 180, 360, fill=(128, 124, 110, 255))
        d.rectangle([cx - rw, cy - 8, cx + rw, cy + 6], fill=(140, 136, 120, 255))
        random.seed(cx)
        for k in range(int(rw / 12)):
            gx = cx - rw + 10 + k * 12
            d.line([(gx, cy - hh * 1.2), (gx + random.randint(-6, 6), cy - hh * 1.2 - random.randint(26, 54))],
                   fill=(118, 126, 96, 215), width=3)
        d.rectangle([cx + rw - 34, cy - hh * 2 + 6, cx + rw - 12, cy - hh * 2 + 66], fill=(184, 180, 166, 255))
    random.seed(1474)
    for i in range(70):
        x = random.randint(760, 1328); y = random.randint(1300, 1740)
        d.line([(x, y), (x + random.randint(-8, 8), y - random.randint(24, 56))], fill=(110, 118, 96, 200), width=3)
    # 雨足郊原草木柔：细密雨丝
    random.seed(1475)
    for i in range(120):
        x = random.randint(0, 1328); y = random.randint(560, 1400)
        d.line([(x, y), (x + 6, y + 30)], fill=(188, 192, 196, 90), width=2)
    sp.caption(d, "清明", "〔宋〕黄庭坚",
               ["佳节清明桃李笑，", "野田荒冢只生愁。", "雷惊天地龙蛇蛰，", "雨足郊原草木柔。",
                "人乞祭余骄妾妇，", "士甘焚死不公侯。", "贤愚千载知谁是，", "满眼蓬蒿共一丘。"],
               note="桃李 · 荒冢", ink=(44, 44, 44), sub=(86, 86, 84), rule=(132, 132, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson147.png"))


def scene148():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 226, 214)), (0.24, (218, 224, 208)), (0.42, (176, 186, 158)), (1.0, (120, 132, 104))])
    sp.ridges(d, 1000, [(940, (128, 152, 120), 70), (1010, (110, 138, 106), 46)])
    ground(d, 1010, (128, 148, 104), (100, 120, 84), seed=1481)
    # 柳巷：两列柳成巷
    for bx in (140, 300, 1000, 1180):
        willow(d, bx, 1560, scale=1.0, seed=bx)
    # 乱红：落花
    random.seed(1482)
    for i in range(90):
        x = random.randint(120, 1240); y = random.randint(1180, 1620)
        d.ellipse([x, y, x + 8, y + 6], fill=(222, 138, 140, 226))
    # 流水与苔矶
    sp.water(d, 1500, deep=(96, 122, 118), band=(176, 186, 172, 14), ripple=(196, 204, 186, 28), seed=1483)
    d.ellipse([590, 1500, 810, 1600], fill=(96, 116, 86, 255))
    d.ellipse([616, 1490, 788, 1570], fill=(112, 132, 100, 255))
    d.line([(0, 1500), (1328, 1500)], fill=(150, 168, 150, 40), width=4)
    # 苔矶上坐人
    figure(d, 700, 1500, h=140, cloth=(88, 96, 104))
    # 盏酒
    d.ellipse([840, 1500, 900, 1536], fill=(186, 178, 160, 255))
    d.ellipse([852, 1506, 888, 1530], fill=(122, 92, 62, 255))
    sp.caption(d, "郊行即事", "〔宋〕程颢",
               ["芳原绿野恣行时，", "春入遥山碧四围。", "兴逐乱红穿柳巷，", "困临流水坐苔矶。",
                "莫辞盏酒十分劝，", "只恐风花一片飞。", "况是清明好天气，", "不妨游衍莫忘归。"],
               note="芳原 · 苔矶", ink=(44, 50, 40), sub=(86, 92, 78), rule=(140, 148, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson148.png"))


def scene149():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (228, 222, 212)), (0.24, (226, 218, 206)), (0.42, (196, 180, 164)), (1.0, (132, 118, 104))])
    ground(d, 1120, (168, 152, 132), (140, 126, 108), seed=1491)
    # 小楼（后左）
    d.rectangle([160, 900, 520, 1130], fill=(150, 128, 108, 255))
    d.polygon([(130, 902), (550, 902), (506, 856), (174, 856)], fill=(66, 56, 50, 255))
    for x, w in ((200, 70), (330, 70)):
        d.rectangle([x, 940, x + w, 1120], fill=(106, 90, 76, 255))
        d.line([(x + w / 2, 940), (x + w / 2, 1120)], fill=(126, 108, 90, 255), width=4)
    # 秋千架：两柱一梁，彩绳、花板
    ax0, ax1, ay = 700, 1120, 1060
    for ax in (ax0, ax1):
        d.line([(ax, 1600), (ax, ay)], fill=(96, 72, 54, 255), width=16)
        d.line([(ax - 30, 1600), (ax, ay)], fill=(120, 96, 74, 255), width=7)
        d.line([(ax + 30, 1600), (ax, ay)], fill=(120, 96, 74, 255), width=7)
    d.line([(ax0 - 20, ay), (ax1 + 20, ay)], fill=(92, 70, 52, 255), width=18)
    d.polygon([(ax0 - 26, ay - 4), (ax1 + 26, ay - 4), (ax1 + 16, ay - 20), (ax0 - 16, ay - 20)], fill=(112, 84, 62, 255))
    for rx in (790, 1030):
        d.line([(rx, ay + 6), (rx, 1270)], fill=(96, 148, 118, 255), width=7)
    d.rectangle([764, 1264, 1056, 1288], fill=(168, 122, 82, 255))
    d.line([(770, 1268), (1050, 1268)], fill=(198, 156, 110, 235), width=3)
    # 红裙人：坐板，双腿垂，裙拖地
    d.polygon([(884, 1252), (938, 1252), (952, 1300), (940, 1576), (884, 1576), (872, 1300)], fill=(182, 66, 58, 255))
    d.ellipse([888, 1204, 934, 1250], fill=(48, 40, 36, 255))
    d.line([(892, 1300), (872, 1400)], fill=(182, 66, 58, 255), width=14)
    d.line([(930, 1300), (950, 1400)], fill=(182, 66, 58, 255), width=14)
    d.line([(872, 1400), (866, 1520)], fill=(206, 178, 148, 255), width=10)
    d.line([(950, 1400), (956, 1520)], fill=(206, 178, 148, 255), width=10)
    d.line([(890, 1258), (870, 1206)], fill=(182, 66, 58, 255), width=8)
    d.line([(932, 1258), (952, 1206)], fill=(182, 66, 58, 255), width=8)
    # 绿杨烟、杏花雨
    willow(d, 1240, 1590, scale=1.05, seed=1492)
    random.seed(1493)
    for i in range(40):
        x = random.randint(700, 1200); y = random.randint(1080, 1500)
        d.ellipse([x, y, x + 9, y + 7], fill=(226, 150, 152, 228))
    sp.caption(d, "秋千", "〔宋〕僧惠洪",
               ["画架双裁翠络偏，", "佳人春戏小楼前。", "飘扬血色裙拖地，", "断送玉容人上天。",
                "花板润沾红杏雨，", "彩绳斜挂绿杨烟。", "下来闲处从容立，", "疑是蟾宫谪降仙。"],
               note="彩绳 · 花板", ink=(50, 42, 38), sub=(94, 82, 72), rule=(150, 132, 112),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson149.png"))


def scene150():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 212, 208)), (0.26, (212, 206, 200)), (0.44, (178, 170, 160)), (1.0, (108, 104, 100))])
    ground(d, 1000, (146, 138, 124), (118, 112, 102), seed=1501)
    sp.water(d, 1470, deep=(92, 104, 100), band=(160, 168, 158, 14), ripple=(180, 184, 172, 26), seed=1502)
    # 江上小堂（右）
    d.rectangle([820, 1140, 1120, 1400], fill=(136, 118, 98, 255))
    d.polygon([(790, 1142), (1150, 1142), (1106, 1096), (834, 1096)], fill=(60, 52, 46, 255))
    for x in range(840, 1110, 54):
        d.rectangle([x, 1170, x + 26, 1396], fill=(104, 88, 72, 255))
    # 翡翠鸟巢：小堂檐下
    d.ellipse([940, 1100, 1010, 1140], fill=(88, 76, 62, 255))
    d.ellipse([954, 1110, 976, 1126], fill=(86, 150, 128, 255))
    # 高冢与倒卧麒麟（左）
    d.pieslice([180, 1120, 540, 1420], 180, 360, fill=(132, 128, 114, 255))
    d.rectangle([180, 1400, 540, 1420], fill=(144, 140, 126, 255))
    d.polygon([(300, 1410), (420, 1410), (420, 1450), (300, 1450)], fill=(154, 150, 136, 255))
    d.ellipse([300, 1370, 420, 1420], fill=(160, 156, 142, 255))
    # 万点落花
    random.seed(1503)
    for i in range(120):
        x = random.randint(40, 1300); y = random.randint(760, 1500)
        d.ellipse([x, y, x + 8, y + 6], fill=(228, 150, 148, 224))
    sp.caption(d, "曲江二首 其一", "〔唐〕杜甫",
               ["一片花飞减却春，", "风飘万点正愁人。", "且看欲尽花经眼，", "莫厌伤多酒入唇。",
                "江上小堂巢翡翠，", "苑边高冢卧麒麟。", "细推物理须行乐，", "何用浮名绊此身。"],
               note="花飞 · 高冢", ink=(46, 44, 42), sub=(88, 86, 82), rule=(136, 134, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson150.png"))


def scene151():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 218, 206)), (0.26, (220, 214, 200)), (0.44, (184, 176, 160)), (1.0, (118, 112, 104))])
    ground(d, 1180, (152, 144, 126), (126, 120, 106), seed=1511)
    sp.water(d, 1520, deep=(96, 106, 98), band=(168, 172, 158, 14), ripple=(186, 188, 170, 26), seed=1512)
    # 江头：花丛（蛱蝶穿花）
    random.seed(1513)
    for i in range(60):
        x = random.randint(80, 1240); y = random.randint(1200, 1500)
        d.line([(x, y), (x, y - random.randint(50, 110))], fill=(106, 132, 90, 220), width=3)
        if i % 3 == 0:
            d.ellipse([x - 13, y - 130, x + 13, y - 104], fill=(224, 148, 150, 234))
    # 蛱蝶两只（穿花深处）
    for bx, by in [(360, 1330), (620, 1380)]:
        d.line([(bx - 20, by - 14), (bx - 4, by)], fill=(70, 58, 48, 255), width=4)
        d.ellipse([bx - 26, by - 30, bx - 2, by - 6], fill=(206, 130, 132, 245))
        d.ellipse([bx + 2, by - 30, bx + 26, by - 6], fill=(206, 130, 132, 245))
        d.ellipse([bx - 4, by - 20, bx + 4, by - 10], fill=(70, 58, 48, 255))
    # 蜻蜓点水（水边低飞）
    d.ellipse([850, 1524, 906, 1538], fill=(112, 148, 156, 245))
    d.line([(878, 1530), (916, 1516)], fill=(112, 148, 156, 235), width=4)
    d.ellipse([846, 1508, 868, 1534], fill=(196, 212, 214, 220))
    # 醉归人（背影，衣襟散）
    figure(d, 1080, 1600, h=164, cloth=(96, 92, 104))
    d.line([(1060, 1470), (1030, 1420)], fill=(96, 92, 104, 255), width=12)
    # 典衣：包袱搭臂
    d.ellipse([1030, 1390, 1096, 1440], fill=(148, 128, 100, 255))
    sp.caption(d, "曲江二首 其二", "〔唐〕杜甫",
               ["朝回日日典春衣，", "每日江头尽醉归。", "酒债寻常行处有，", "人生七十古来稀。",
                "穿花蛱蝶深深见，", "点水蜻蜓款款飞。", "传语风光共流转，", "暂时相赏莫相违。"],
               note="蛱蝶 · 蜻蜓", ink=(46, 44, 40), sub=(88, 86, 80), rule=(136, 134, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson151.png"))


def scene152():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (208, 214, 218)), (0.24, (206, 212, 216)), (0.42, (178, 182, 184)), (1.0, (112, 116, 118))])
    # 白云千载
    sp.clouds(d, 700, [(560, 520), (620, 380)])
    sp.clouds(d, 1040, [(520, 380), (580, 300)])
    sp.ridges(d, 1020, [(960, (152, 158, 156), 40)])
    sp.water(d, 1240, deep=(96, 110, 112), band=(160, 170, 168, 14), ripple=(180, 188, 182, 26), seed=1522)
    # 黄鹤楼：三层重檐
    cx = 660
    d.rectangle([cx - 120, 1060, cx + 120, 1240], fill=(150, 130, 106, 255))
    for k in range(3):
        y = 1240 - k * 130
        w = 130 - k * 18
        d.rectangle([cx - w, y - 96, cx + w, y], fill=(160, 138, 112, 255))
        for x in range(cx - w + 18, cx + w - 10, 42):
            d.rectangle([x, y - 88, x + 16, y - 8], fill=(112, 92, 74, 255))
        d.polygon([(cx - w - 34, y - 96), (cx + w + 34, y - 96), (cx + w + 8, y - 128), (cx - w - 8, y - 128)],
                  fill=(66, 56, 50, 255))
        d.polygon([(cx - w - 8, y - 128), (cx + w + 8, y - 128), (cx + w - 18, y - 168), (cx - w + 18, y - 168)],
                  fill=(82, 70, 62, 255))
    # 黄鹤飞去
    d.line([(880, 560), (1000, 620)], fill=(238, 226, 196, 255), width=3)
    bird(d, 940, 560, (236, 224, 194), s=1.4)
    # 汉阳树（左前）
    random.seed(1523)
    for bx in (150, 280):
        d.line([(bx, 1600), (bx + 6, 1300)], fill=(72, 62, 50, 255), width=14)
        for ex, ey in [(bx - 56, 1240), (bx + 58, 1230), (bx - 16, 1180)]:
            d.line([(bx + 4, 1360), (ex, ey)], fill=(72, 62, 50, 255), width=7)
            d.ellipse([ex - 46, ey - 26, ex + 46, ey + 30], fill=(96, 118, 84, 238))
            d.ellipse([ex - 30, ey - 40, ex + 30, ey + 4], fill=(110, 132, 94, 232))
    # 鹦鹉洲芳草
    d.ellipse([700, 1250, 1200, 1330], fill=(122, 140, 96, 246))
    for gx in range(710, 1196, 26):
        d.line([(gx, 1290), (gx + 4, 1270)], fill=(146, 164, 112, 225), width=3)
    sp.caption(d, "黄鹤楼", "〔唐〕崔颢",
               ["昔人已乘黄鹤去，", "此地空余黄鹤楼。", "黄鹤一去不复返，", "白云千载空悠悠。",
                "晴川历历汉阳树，", "芳草萋萋鹦鹉洲。", "日暮乡关何处是，", "烟波江上使人愁。"],
               note="黄鹤 · 晴川", ink=(46, 48, 50), sub=(88, 90, 92), rule=(134, 136, 138),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson152.png"))


def scene153():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (60, 68, 88)), (0.26, (64, 72, 92)), (0.46, (46, 52, 70)), (1.0, (26, 30, 42))])
    sp.moon(d, 1040, 400, 62, halo=7, warm=(236, 234, 218))
    ground(d, 1150, (40, 44, 56), (28, 32, 42), seed=1531)
    # 楚城（远处城垣）
    d.rectangle([760, 1000, 1140, 1150], fill=(78, 82, 92, 255))
    for x in range(772, 1130, 44):
        d.rectangle([x, 976, x + 22, 1002], fill=(78, 82, 92, 255))
    d.rectangle([920, 1050, 980, 1150], fill=(56, 60, 70, 255))
    # 五湖烟波（前景水）
    sp.water(d, 1480, deep=(34, 44, 56), band=(88, 100, 116, 14), ripple=(112, 124, 138, 26), seed=1532)
    # 子规枝上月
    d.line([(360, 1580), (382, 1080)], fill=(56, 48, 40, 255), width=16)
    for ex, ey in [(250, 1160), (500, 1140)]:
        d.line([(376, 1300), (ex, ey)], fill=(56, 48, 40, 255), width=8)
    for bx, by, r in [(250, 1160, 56), (500, 1140, 52)]:
        d.ellipse([bx - r, by - r * 0.6, bx + r, by + r * 0.5], fill=(48, 56, 54, 236))
        for k in range(4):
            ex = bx + (k - 1.5) * r * 0.6; ey = by - r * 0.5
            d.ellipse([ex - 24, ey - 22, ex + 24, ey + 6], fill=(58, 68, 62, 232))
    # 子规：枝上一鸟
    bird(d, 470, 1210, (66, 62, 70), s=0.8)
    # 蝶影（梦里）
    random.seed(1533)
    for i in range(3):
        x = 720 + i * 70; y = 700 + i * 40
        d.ellipse([x - 22, y - 12, x - 2, y + 6], fill=(150, 140, 150, 130))
        d.ellipse([x + 2, y - 12, x + 22, y + 6], fill=(150, 140, 150, 130))
    # 落花
    random.seed(1534)
    for i in range(60):
        x = random.randint(40, 700); y = random.randint(1000, 1560)
        d.ellipse([x, y, x + 7, y + 5], fill=(196, 150, 150, 150))
    sp.caption(d, "旅怀", "〔唐〕崔涂",
               ["水流花谢两无情，", "送尽东风过楚城。", "胡蝶梦中家万里，", "子规枝上月三更。",
                "故园书动经年绝，", "华发春催两鬓生。", "自是不归归便得，", "五湖烟景有谁争。"],
               note="子规 · 五湖", ink=(226, 226, 218), sub=(168, 170, 168), rule=(116, 120, 122),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson153.png"))


def scene154():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 216, 220)), (0.26, (212, 212, 216)), (0.46, (172, 172, 180)), (1.0, (58, 58, 72))])
    sp.moon(d, 700, 700, 54, halo=6, warm=(238, 238, 226))
    ground(d, 1240, (96, 96, 106), (74, 74, 86), seed=1541)
    # 西楼：二层小楼，窗中有灯
    d.rectangle([880, 1080, 1220, 1500], fill=(98, 92, 96, 255))
    d.polygon([(856, 1082), (1244, 1082), (1204, 1036), (896, 1036)], fill=(52, 50, 56, 255))
    d.rectangle([960, 1140, 1140, 1280], fill=(232, 208, 140, 240))
    d.line([(1050, 1140), (1050, 1280)], fill=(84, 70, 56, 255), width=6)
    d.line([(960, 1210), (1140, 1210)], fill=(84, 70, 56, 255), width=6)
    d.rectangle([960, 1320, 1140, 1490], fill=(70, 66, 70, 255))
    # 楼上凭窗之人
    d.ellipse([1040, 1180, 1070, 1214], fill=(44, 38, 34, 255))
    # 花开：一树白花（去年今日花开）
    d.line([(420, 1520), (436, 1000)], fill=(62, 54, 44, 255), width=18)
    random.seed(1542)
    for bx, by, r in [(340, 1080, 76), (540, 1060, 70), (436, 990, 58)]:
        for i in range(16):
            x = bx + random.randint(-r, r); y = by + random.randint(-r, r)
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(236, 234, 224, 226))
    # 落花数点（又一年）
    random.seed(1543)
    for i in range(36):
        x = random.randint(300, 700); y = random.randint(1100, 1520)
        d.ellipse([x, y, x + 7, y + 5], fill=(236, 234, 224, 180))
    sp.caption(d, "答李儋", "〔唐〕韦应物",
               ["去年花里逢君别，", "今日花开又一年。", "世事茫茫难自料，", "春愁黯黯独成眠。",
                "身多疾病思田里，", "邑有流亡愧俸钱。", "闻道欲来相问讯，", "西楼望月几回圆。"],
               note="花开 · 西楼", ink=(48, 46, 44), sub=(90, 88, 84), rule=(140, 138, 132),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson154.png"))


def scene155():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 222, 214)), (0.26, (212, 218, 208)), (0.44, (176, 184, 168)), (1.0, (112, 122, 106))])
    ground(d, 1080, (146, 156, 128), (120, 130, 106), seed=1551)
    # 清江一曲抱村：一条弯水绕前
    d.polygon([(0, 1520), (600, 1400), (1328, 1500), (1328, 1776), (0, 1776)], fill=(104, 128, 122, 255))
    for y in range(1450, 1770, 26):
        d.line([(0, y), (1328, y + 20)], fill=(140, 160, 150, 40), width=3)
    # 草堂：堂上燕
    d.rectangle([380, 1080, 760, 1400], fill=(140, 124, 100, 255))
    d.polygon([(350, 1082), (790, 1082), (742, 1036), (398, 1036)], fill=(66, 56, 48, 255))
    d.rectangle([450, 1160, 560, 1396], fill=(96, 82, 66, 255))
    for bx, by in [(700, 1100), (740, 1140)]:
        bird(d, bx, by, (58, 54, 58), s=0.6)
    # 水中鸥
    egret(d, 900, 1570, s=0.9)
    egret(d, 1040, 1610, s=0.8)
    # 老妻画棋、稚子敲针（前景右）
    d.rectangle([900, 1460, 1080, 1500], fill=(176, 168, 150, 255))
    for gx in range(920, 1070, 30):
        d.line([(gx, 1462), (gx, 1498)], fill=(120, 112, 100, 235), width=2)
    for gy in range(1470, 1498, 18):
        d.line([(902, gy), (1078, gy)], fill=(120, 112, 100, 235), width=2)
    figure(d, 860, 1560, h=138, cloth=(84, 88, 96))
    figure(d, 1140, 1580, h=96, cloth=(122, 96, 74), child=True)
    d.line([(1160, 1500), (1190, 1520)], fill=(150, 156, 160, 255), width=5)
    sp.caption(d, "江村", "〔唐〕杜甫",
               ["清江一曲抱村流，", "长夏江村事事幽。", "自去自来堂上燕，", "相亲相近水中鸥。",
                "老妻画纸为棋局，", "稚子敲针作钓钩。", "但有故人供禄米，", "微躯此外更何求。"],
               note="堂燕 · 水中鸥", ink=(44, 50, 42), sub=(86, 92, 84), rule=(136, 144, 130),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson155.png"))


def scene156():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 220, 208)), (0.26, (212, 216, 202)), (0.46, (176, 180, 162)), (1.0, (44, 48, 52))])
    sp.moon(d, 640, 560, 56, halo=7, warm=(240, 238, 216))
    ground(d, 1160, (86, 92, 78), (66, 72, 62), seed=1561)
    # 村墟：屋与檐牙
    d.rectangle([820, 1020, 1220, 1320], fill=(96, 90, 78, 255))
    d.polygon([(790, 1022), (1250, 1022), (1206, 976), (834, 976)], fill=(52, 48, 44, 255))
    # 檐牙翘角
    d.polygon([(1206, 976), (1250, 1022), (1268, 986)], fill=(52, 48, 44, 255))
    for bx, by in [(1180, 980), (1130, 1000)]:
        bird(d, bx, by, (64, 60, 56), s=0.6)
    # 疏帘：窗上半卷竹帘
    d.rectangle([880, 1080, 1080, 1180], fill=(226, 208, 150, 226))
    for yy in range(1084, 1178, 12):
        d.line([(880, yy), (1080, yy)], fill=(150, 132, 92, 236), width=3)
    # 蝶晒粉与花枝
    random.seed(1562)
    for i in range(26):
        x = random.randint(320, 760); y = random.randint(1180, 1500)
        d.line([(x, y), (x, y - random.randint(50, 90))], fill=(104, 126, 86, 220), width=3)
        if i % 3 == 0:
            d.ellipse([x - 12, y - 104, x + 12, y - 82], fill=(212, 138, 140, 232))
    d.ellipse([600, 1230, 646, 1252], fill=(212, 168, 148, 245))
    d.ellipse([622, 1218, 660, 1240], fill=(212, 168, 148, 245))
    # 蛛网：屋角
    for k in range(5):
        d.line([(1220, 1040), (1220 - k * 20, 1040 + k * 16)], fill=(206, 208, 204, 110), width=2)
    # 溪声（前景水）
    sp.water(d, 1620, deep=(48, 54, 58), band=(104, 112, 112, 12), ripple=(126, 134, 132, 24), seed=1563)
    # 枕（虚枕）与卧人
    d.polygon([(200, 1480), (420, 1460), (440, 1516), (210, 1540)], fill=(76, 82, 88, 255))
    d.ellipse([176, 1440, 236, 1500], fill=(44, 40, 36, 255))
    sp.caption(d, "夏日", "〔宋〕张耒",
               ["长夏村墟风日清，", "檐牙燕雀已生成。", "蝶衣晒粉花枝舞，", "蛛网添丝屋角晴。",
                "落落疏帘邀月影，", "嘈嘈虚枕纳溪声。", "久斑两鬓如霜雪，", "直欲樵渔过此生。"],
               note="疏帘 · 溪声", ink=(46, 48, 46), sub=(88, 90, 86), rule=(136, 138, 132),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson156.png"))


def scene157():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (198, 204, 204)), (0.24, (196, 202, 202)), (0.44, (172, 178, 172)), (1.0, (112, 120, 114))])
    # 积雨：雨丝
    random.seed(1571)
    for i in range(150):
        x = random.randint(0, 1328); y = random.randint(420, 1200)
        d.line([(x, y), (x + 8, y + 46)], fill=(206, 212, 212, 110), width=2)
    sp.ridges(d, 1000, [(940, (140, 150, 138), 50)])
    ground(d, 1000, (144, 152, 130), (120, 128, 108), seed=1572)
    # 空林：几株树，林间茅屋与炊烟
    random.seed(1573)
    for bx, hh in [(160, 300), (300, 260), (1120, 290)]:
        d.line([(bx, 1500), (bx + 8, 1500 - hh)], fill=(60, 54, 44, 255), width=14)
        d.ellipse([bx - 60, 1500 - hh - 70, bx + 66, 1500 - hh + 30], fill=(74, 88, 66, 236))
    d.rectangle([430, 1120, 660, 1300], fill=(112, 104, 88, 255))
    d.polygon([(404, 1122), (686, 1122), (648, 1082), (442, 1082)], fill=(58, 52, 46, 255))
    for k in range(4):
        d.ellipse([520 - 10 - k * 8, 1040 - k * 40, 560 + 10 + k * 8, 1080 - k * 40], fill=(214, 214, 206, 60 - k * 10))
    # 漠漠水田与白鹭
    sp.water(d, 1380, deep=(112, 128, 112), band=(180, 188, 172, 14), ripple=(200, 204, 188, 26), seed=1574)
    for ex, ey, s in [(300, 1460, 0.9), (470, 1520, 0.8), (1180, 1490, 0.85)]:
        egret(d, ex, ey, s=s)
    # 夏木黄鹂
    d.line([(980, 1560), (992, 1200)], fill=(62, 56, 46, 255), width=15)
    d.ellipse([900, 1130, 1080, 1260], fill=(66, 84, 62, 240))
    bird(d, 1010, 1210, (208, 178, 92), s=0.7)
    # 松下清斋之人
    d.line([(720, 1600), (736, 1400)], fill=(72, 60, 48, 255), width=12)
    d.ellipse([660, 1330, 800, 1420], fill=(62, 80, 60, 240))
    figure(d, 760, 1600, h=140, cloth=(92, 100, 96))
    sp.caption(d, "辋川积雨", "〔唐〕王维",
               ["积雨空林烟火迟，", "蒸藜炊黍饷东菑。", "漠漠水田飞白鹭，", "阴阴夏木啭黄鹂。",
                "山中习静观朝槿，", "松下清斋折露葵。", "野老与人争席罢，", "海鸥何事更相疑。"],
               note="白鹭 · 朝槿", ink=(44, 48, 44), sub=(86, 90, 86), rule=(136, 140, 134),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson157.png"))


def scene158():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 222, 208)), (0.26, (210, 218, 202)), (0.44, (172, 184, 162)), (1.0, (104, 118, 100))])
    ground(d, 1120, (138, 152, 116), (112, 126, 96), seed=1581)
    # 水中涟漪
    sp.water(d, 1500, deep=(96, 124, 116), band=(168, 184, 172, 14), ripple=(188, 200, 186, 26), seed=1582)
    # 棘篱：一排带刺枝条
    random.seed(1583)
    for x in range(60, 1260, 26):
        d.line([(x, 1440), (x + random.randint(-10, 10), 1180 + random.randint(-30, 30))],
               fill=(104, 92, 64, 235), width=5)
        for k in range(3):
            px = x + random.randint(-12, 12); py = 1240 + random.randint(-50, 60)
            d.line([(px, py), (px + random.randint(-10, 10), py - 12)], fill=(120, 106, 74, 225), width=2)
    d.line([(40, 1260), (1280, 1250)], fill=(118, 104, 72, 245), width=6)
    # 竹：一丛成林，寒碧映水
    random.seed(1584)
    for i in range(16):
        bx = 300 + i * 46 + random.randint(-14, 14); hh = random.randint(420, 640)
        d.line([(bx, 1500), (bx + random.randint(-8, 8), 1500 - hh)], fill=(74, 104, 76, 245), width=9)
        for k in range(5):
            yy = 1500 - hh + 60 + k * 44
            sgn = 1 if k % 2 else -1
            d.line([(bx, yy), (bx + sgn * random.randint(26, 44), yy - random.randint(12, 24))],
                   fill=(88, 122, 88, 235), width=3)
            d.line([(bx, yy + 6), (bx + sgn * random.randint(20, 36), yy + random.randint(10, 22))],
                   fill=(88, 122, 88, 225), width=3)
    # 解箨：地上笋壳
    random.seed(1585)
    for i in range(8):
        x = random.randint(320, 1000); y = random.randint(1440, 1560)
        d.polygon([(x, y), (x + 20, y - 24), (x + 30, y + 4)], fill=(186, 168, 116, 235))
    sp.caption(d, "新竹", "〔宋〕陆游",
               ["插棘编篱谨护持，", "养成寒碧映涟漪。", "清风掠地秋先到，", "赤日行天午不知。",
                "解箨时闻声簌簌，", "放梢初见影离离。", "归闲我欲频来此，", "枕簟仍教到处随。"],
               note="棘篱 · 解箨", ink=(42, 48, 40), sub=(84, 90, 80), rule=(132, 140, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson158.png"))


def scene159():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (54, 60, 80)), (0.26, (58, 64, 84)), (0.46, (44, 50, 66)), (1.0, (28, 32, 44))])
    sp.moon(d, 1080, 380, 52, halo=6, warm=(234, 232, 214))
    ground(d, 1240, (46, 50, 60), (32, 36, 46), seed=1591)
    # 夜合花：一树，花淡白，香满庭
    d.line([(300, 1540), (316, 1080)], fill=(58, 50, 42, 255), width=18)
    for ex, ey in [(190, 1160), (450, 1140)]:
        d.line([(310, 1300), (ex, ey)], fill=(58, 50, 42, 255), width=8)
    random.seed(1592)
    for bx, by, r in [(190, 1160, 62), (450, 1140, 58), (316, 1070, 50)]:
        d.ellipse([bx - r, by - r * 0.7, bx + r, by + r * 0.7], fill=(58, 72, 56, 240))
        for i in range(12):
            x = bx + random.randint(-r, r); y = by + random.randint(-int(r * 0.7), int(r * 0.7))
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(236, 226, 214, 224))
    # 微雨：细雨丝
    random.seed(1593)
    for i in range(90):
        x = random.randint(0, 1328); y = random.randint(560, 1300)
        d.line([(x, y), (x + 5, y + 26)], fill=(188, 194, 200, 100), width=2)
    # 河桥与酒幔
    d.rectangle([760, 1200, 1200, 1250], fill=(84, 78, 72, 255))
    d.polygon([(760, 1200), (1200, 1200), (1200, 1268), (760, 1268)], fill=(66, 60, 56, 255))
    d.line([(760, 1240), (1200, 1240)], fill=(96, 90, 82, 255), width=6)
    for bx in (820, 1140):
        d.line([(bx, 1240), (bx, 1560)], fill=(70, 64, 58, 255), width=12)
    d.line([(980, 1120), (980, 1240)], fill=(70, 64, 58, 255), width=8)
    d.polygon([(984, 1124), (1120, 1152), (1100, 1240), (984, 1216)], fill=(44, 92, 88, 245))
    d.line([(992, 1180), (1104, 1200)], fill=(200, 190, 150, 225), width=4)
    # 孤舟（水之一角）
    sp.water(d, 1620, deep=(30, 40, 50), band=(80, 92, 104, 12), ripple=(104, 116, 126, 24), seed=1594)
    sp.boat(d, 520, 1660, shadow=False)
    sp.caption(d, "夏夜宿表兄话旧", "〔唐〕窦叔向",
               ["夜合花开香满庭，", "夜深微雨醉初醒。", "远书珍重何曾达，", "旧事凄凉不可听。",
                "去日儿童皆长大，", "昔年亲友半凋零。", "明朝又是孤舟别，", "愁见河桥酒幔青。"],
               note="夜合 · 河桥", ink=(224, 224, 214), sub=(168, 170, 166), rule=(114, 118, 118),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson159.png"))


def scene160():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 218, 216)), (0.26, (212, 214, 210)), (0.44, (176, 180, 174)), (1.0, (60, 64, 66))])
    sp.moon(d, 1040, 430, 60, halo=7, warm=(238, 236, 218))
    ground(d, 1120, (96, 102, 96), (74, 80, 76), seed=1601)
    # 月坡：弧形堤
    d.pieslice([-200, 1180, 1520, 1680], 180, 360, fill=(112, 118, 108, 255))
    d.arc([-200, 1180, 1520, 1680], 180, 360, fill=(140, 146, 132, 255), width=6)
    # 百尺台（北，后中）
    d.rectangle([800, 780, 940, 1140], fill=(104, 104, 100, 255))
    d.rectangle([776, 760, 964, 786], fill=(126, 126, 120, 255))
    for x in range(806, 936, 26):
        d.rectangle([x, 800, x + 12, 1134], fill=(88, 88, 86, 255))
    d.polygon([(770, 762), (970, 762), (944, 736), (796, 736)], fill=(70, 70, 70, 255))
    # 堤上徘徊之人
    figure(d, 560, 1280, h=140, cloth=(84, 88, 96))
    # 水心云影：台下浅水
    sp.water(d, 1380, deep=(74, 84, 88), band=(140, 148, 148, 14), ripple=(158, 164, 162, 24), seed=1602)
    # 林下泉声（右侧林与泉）
    random.seed(1603)
    for bx in (1120, 1200, 1260):
        d.line([(bx, 1560), (bx + 4, 1180)], fill=(58, 54, 44, 255), width=12)
        d.ellipse([bx - 48, 1130, bx + 52, 1220], fill=(54, 62, 50, 240))
    d.line([(1160, 1560), (1150, 1720)], fill=(150, 164, 160, 120), width=8)
    sp.caption(d, "游月殿", "〔宋〕程颢",
               ["月坡堤上四徘徊，", "北有中天百尺台。", "万物已随秋气改，", "一樽聊为晚凉开。",
                "水心云影闲相照，", "林下泉声静自来。", "世事无端何足计，", "但逢佳节约重陪。"],
               note="月坡 · 百尺台", ink=(46, 48, 48), sub=(88, 90, 90), rule=(134, 136, 134),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson160.png"))


def scene161():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 218, 206)), (0.26, (220, 212, 196)), (0.44, (188, 176, 158)), (1.0, (120, 112, 100))])
    sp.ridges(d, 1000, [(940, (146, 150, 130), 56)])
    ground(d, 1000, (154, 148, 126), (128, 122, 104), seed=1611)
    # 山郭千家（后右一片屋瓦）
    random.seed(1612)
    for i in range(18):
        x = 700 + i * 34; y = 940 + random.randint(-20, 20)
        d.rectangle([x, y - 40, x + 44, y + 18], fill=(126, 116, 100, 255))
        d.polygon([(x - 6, y - 40), (x + 50, y - 40), (x + 36, y - 56), (x + 8, y - 56)], fill=(72, 66, 58, 255))
    # 江楼（左）：二层，人在楼上
    d.rectangle([180, 1040, 520, 1300], fill=(140, 124, 102, 255))
    d.polygon([(150, 1042), (550, 1042), (508, 998), (192, 998)], fill=(64, 56, 48, 255))
    d.rectangle([210, 1090, 330, 1190], fill=(226, 204, 146, 236))
    d.rectangle([360, 1090, 480, 1190], fill=(226, 204, 146, 236))
    figure(d, 420, 1300, h=148, cloth=(86, 90, 96))
    # 江与渔舟（泛泛）
    sp.water(d, 1420, deep=(104, 118, 110), band=(170, 180, 168, 14), ripple=(188, 194, 178, 26), seed=1613)
    sp.boat(d, 900, 1560, shadow=False)
    sp.boat(d, 1140, 1620, shadow=False)
    # 清秋燕子
    for bx, by in [(640, 900), (700, 950), (760, 890)]:
        bird(d, bx, by, (60, 58, 60), s=0.7)
    sp.caption(d, "秋兴 其一", "〔唐〕杜甫",
               ["千家山郭静朝晖，", "日日江楼坐翠微。", "信宿渔人还泛泛，", "清秋燕子故飞飞。",
                "匡衡抗疏功名薄，", "刘向传经心事违。", "同学少年多不贱，", "五陵裘马自轻肥。"],
               note="江楼 · 渔舟", ink=(48, 44, 40), sub=(90, 86, 80), rule=(140, 134, 124),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson161.png"))


def scene162():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (208, 210, 214)), (0.26, (206, 208, 212)), (0.44, (178, 178, 182)), (1.0, (120, 120, 126))])
    sp.clouds(d, 760, [(560, 470), (600, 360)])
    ground(d, 1220, (146, 144, 140), (122, 120, 118), seed=1621)
    # 蓬莱宫阙：正殿＋阙门
    _palace(d, 470, 900, 1240, roof=(56, 50, 46), wall=(150, 126, 100), dh=1.1)
    _palace(d, 940, 1140, 1240, roof=(56, 50, 46), wall=(150, 126, 100), dh=0.9)
    # 承露金茎
    d.rectangle([1120, 900, 1148, 1240], fill=(178, 152, 96, 255))
    d.rectangle([1100, 878, 1168, 906], fill=(198, 172, 112, 255))
    d.ellipse([1088, 858, 1180, 892], fill=(208, 182, 122, 255))
    d.ellipse([1104, 862, 1164, 882], fill=(228, 208, 158, 236))
    # 宫扇（雉尾）两侧
    for sx in (430, 940):
        d.line([(sx, 1320), (sx, 1120)], fill=(96, 78, 58, 255), width=8)
        d.ellipse([sx - 34, 1060, sx + 34, 1130], fill=(214, 200, 168, 240))
    # 紫气东来：淡淡紫霞
    for i in range(3):
        d.ellipse([-40, 520 + i * 40, 520, 570 + i * 40], fill=(168, 148, 168, 28))
    sp.caption(d, "秋兴 其二", "〔唐〕杜甫",
               ["蓬莱宫阙对南山，", "承露金茎霄汉间。", "西望瑶池降王母，", "东来紫气满函关。",
                "云移雉尾开宫扇，", "日绕龙鳞识圣颜。", "一卧沧江惊岁晚，", "几回青琐点朝班。"],
               note="承露 · 宫扇", ink=(48, 48, 50), sub=(90, 90, 92), rule=(136, 136, 138),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson162.png"))


def scene163():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 204, 198)), (0.24, (202, 198, 190)), (0.42, (166, 160, 150)), (1.0, (78, 74, 70))])
    sp.ridges(d, 980, [(920, (128, 120, 108), 110), (980, (108, 100, 92), 70)])
    ground(d, 1080, (124, 116, 102), (100, 94, 84), seed=1631)
    # 枫林（左）：红叶
    random.seed(1632)
    for bx, hh in [(180, 300), (300, 260), (420, 290)]:
        d.line([(bx, 1520), (bx + 6, 1520 - hh)], fill=(72, 58, 46, 255), width=14)
        for k in range(3):
            d.ellipse([bx - 60 + k * 40, 1520 - hh - 50, bx + 20 + k * 40, 1520 - hh + 30],
                      fill=random.choice([(178, 86, 62), (158, 74, 56), (196, 104, 68)]) + (238,))
    # 巫峡：两壁夹江
    d.polygon([(500, 1520), (640, 760), (760, 780), (720, 1520)], fill=(112, 106, 98, 255))
    d.polygon([(1200, 1520), (1080, 800), (960, 820), (1010, 1520)], fill=(104, 98, 92, 255))
    # 江间波浪
    sp.water(d, 1400, deep=(96, 104, 100), band=(158, 162, 154, 16), ripple=(176, 178, 166, 30), seed=1633)
    for i in range(3):
        d.arc([600 + i * 30, 1400 - i * 20, 1160 - i * 30, 1560 - i * 20], 200, 340, fill=(212, 214, 202, 90), width=6)
    # 丛菊与孤舟
    random.seed(1634)
    for i in range(30):
        x = random.randint(760, 1080); y = random.randint(1420, 1520)
        d.line([(x, y), (x, y - 40)], fill=(96, 112, 78, 225), width=3)
        d.ellipse([x - 8, y - 54, x + 8, y - 38], fill=(212, 178, 76, 240))
    sp.boat(d, 920, 1640, shadow=False)
    sp.moon(d, 1080, 400, 46, halo=5, warm=(232, 230, 222))
    sp.caption(d, "秋兴 其三", "〔唐〕杜甫",
               ["玉露凋伤枫树林，", "巫山巫峡气萧森。", "江间波浪兼天涌，", "塞上风云接地阴。",
                "丛菊两开他日泪，", "孤舟一系故园心。", "寒衣处处催刀尺，", "白帝城高急暮砧。"],
               note="枫林 · 孤舟", ink=(44, 42, 40), sub=(86, 84, 80), rule=(132, 130, 124),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson163.png"))


def scene164():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 210, 214)), (0.26, (204, 208, 212)), (0.44, (176, 178, 180)), (1.0, (112, 116, 118))])
    ground(d, 1180, (140, 144, 138), (116, 120, 116), seed=1641)
    # 昆明池
    sp.water(d, 1320, deep=(96, 108, 110), band=(158, 166, 164, 14), ripple=(178, 184, 178, 26), seed=1642)
    # 织女石像（左）
    d.rectangle([236, 1130, 344, 1320], fill=(128, 126, 120, 255))
    d.ellipse([262, 1058, 318, 1136], fill=(136, 134, 126, 255))
    d.polygon([(236, 1160), (200, 1240), (216, 1250), (246, 1190)], fill=(122, 120, 114, 255))
    d.rectangle([366, 1130, 400, 1320], fill=(118, 116, 110, 255))
    d.rectangle([352, 1130, 414, 1150], fill=(140, 138, 130, 255))
    for k in range(5):
        d.line([(360, 1160 + k * 34), (406, 1160 + k * 34)], fill=(210, 208, 196, 210), width=3)
    # 石鲸（中）
    d.polygon([(520, 1300), (700, 1230), (870, 1284), (884, 1340), (540, 1344)], fill=(118, 118, 114, 255))
    d.polygon([(520, 1300), (700, 1230), (700, 1250), (540, 1320)], fill=(140, 140, 134, 255))
    d.polygon([(866, 1284), (940, 1252), (950, 1298), (884, 1330)], fill=(126, 126, 120, 255))
    d.polygon([(600, 1236), (660, 1180), (700, 1200), (686, 1246)], fill=(130, 130, 124, 255))
    random.seed(1643)
    for i in range(10):
        x = 560 + i * 30
        d.line([(x, 1300), (x + 14, 1330)], fill=(132, 134, 130, 245), width=3)
    # 莲房与菰米
    random.seed(1644)
    for i in range(16):
        x = random.randint(700, 1260); y = random.randint(1360, 1500)
        d.ellipse([x, y, x + 16, y + 12], fill=(150, 116, 108, 236))
        d.ellipse([x + 2, y + 2, x + 14, y + 10], fill=(96, 108, 92, 235))
    # 渔翁（右前）
    figure(d, 1180, 1640, h=150, cloth=(72, 80, 84))
    d.line([(1210, 1560), (1290, 1620)], fill=(110, 96, 70, 255), width=5)
    sp.caption(d, "秋兴 其四", "〔唐〕杜甫",
               ["昆明池水汉时功，", "武帝旌旗在眼中。", "织女机丝虚夜月，", "石鲸鳞甲动秋风。",
                "波飘菰米沉云黑，", "露冷莲房坠粉红。", "关塞极天惟鸟道，", "江湖满地一渔翁。"],
               note="织女 · 石鲸", ink=(46, 48, 50), sub=(88, 90, 92), rule=(134, 136, 138),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson164.png"))


def scene165():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (44, 54, 74)), (0.26, (48, 58, 78)), (0.46, (36, 44, 62)), (1.0, (20, 26, 36))])
    sp.moon(d, 700, 460, 66, halo=8, warm=(238, 238, 222))
    # 水面与月光路
    sp.water(d, 900, deep=(28, 38, 50), band=(84, 96, 112, 14), ripple=(108, 118, 132, 28), seed=1651)
    sp.light_path(d, 700, 900, color=(236, 234, 214), n=90, width0=22, grow=1.5, alpha0=60, step=8)
    # 舟：船身、樯、橹
    d.polygon([(500, 1480), (900, 1480), (860, 1560), (540, 1560)], fill=(58, 48, 40, 255))
    d.line([(500, 1480), (900, 1480)], fill=(92, 76, 58, 255), width=7)
    d.line([(700, 1470), (700, 1060)], fill=(76, 64, 52, 255), width=10)
    d.line([(700, 1080), (830, 1120)], fill=(120, 106, 84, 210), width=6)
    d.line([(560, 1500), (470, 1600)], fill=(96, 84, 66, 255), width=7)
    # 船上之人（背影）
    figure(d, 660, 1480, h=110, cloth=(70, 76, 90))
    # 星辰冷落
    for sx, sy in [(300, 520), (420, 470), (980, 500), (1120, 560)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(238, 240, 232, 226))
    # 红蓼与渔灯
    random.seed(1652)
    for i in range(20):
        x = random.randint(60, 460); y = random.randint(1320, 1500)
        d.line([(x, y), (x, y - 60)], fill=(88, 96, 78, 220), width=3)
        d.ellipse([x - 7, y - 78, x + 7, y - 58], fill=(184, 96, 92, 234))
    for lx in (200, 320, 1080):
        d.line([(lx, 1500), (lx, 1400)], fill=(70, 62, 52, 255), width=5)
        d.ellipse([lx - 16, 1370, lx + 16, 1404], fill=(240, 210, 140, 246))
        sp.glow(d, lx, 1386, 18, layers=3, color=(240, 208, 130), a0=14, a_step=5, grow=10)
    # 断桥与梧桐
    d.arc([1080, 1440, 1400, 1600], 190, 350, fill=(96, 92, 88, 255), width=16)
    d.line([(1200, 1520), (1204, 1300)], fill=(60, 54, 44, 255), width=14)
    d.ellipse([1140, 1220, 1268, 1330], fill=(64, 70, 56, 240))
    random.seed(1653)
    for i in range(6):
        d.ellipse([1180 + i * 12, 1540 + i * 6, 1186 + i * 12, 1548 + i * 6], fill=(200, 206, 200, 120))
    sp.caption(d, "月夜舟中", "〔宋〕戴复古",
               ["满船明月浸虚空，", "绿水无痕夜气冲。", "诗思浮沉樯影里，", "梦魂摇曳橹声中。",
                "星辰冷落碧潭水，", "鸿雁悲鸣红蓼风。", "数点渔灯依古岸，", "断桥垂露滴梧桐。"],
               note="樯影 · 渔灯", ink=(228, 228, 218), sub=(172, 174, 170), rule=(116, 120, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson165.png"))


def scene166():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (204, 206, 210)), (0.24, (202, 204, 208)), (0.40, (170, 170, 172)), (1.0, (86, 84, 86))])
    ground(d, 1040, (128, 126, 120), (104, 102, 98), seed=1661)
    # 汉家宫阙（后）：阙门与飞檐
    _palace(d, 700, 1180, 1060, roof=(58, 52, 48), wall=(146, 126, 104), dh=1.05)
    _steps(d, 950, 1060, 1240, 160, 240)
    # 残星与雁横塞
    for sx, sy in [(400, 560), (470, 520), (540, 590)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(240, 240, 232, 220))
    for bx, by in [(760, 640), (820, 600), (880, 650)]:
        bird(d, bx, by, (72, 70, 72), s=0.8)
    # 长笛一声人倚楼：楼与倚栏之人
    d.rectangle([180, 1120, 480, 1420], fill=(126, 116, 104, 255))
    d.polygon([(150, 1122), (510, 1122), (470, 1080), (190, 1080)], fill=(58, 52, 46, 255))
    d.line([(180, 1240), (480, 1240)], fill=(96, 88, 78, 255), width=6)
    figure(d, 320, 1240, h=132, cloth=(84, 88, 96))
    d.line([(360, 1210), (430, 1150)], fill=(170, 156, 120, 245), width=5)
    # 篱菊、渚莲
    random.seed(1662)
    for i in range(22):
        x = random.randint(520, 900); y = random.randint(1180, 1420)
        d.line([(x, y), (x, y - 54)], fill=(90, 104, 74, 220), width=3)
        d.ellipse([x - 10, y - 70, x + 10, y - 48], fill=(172, 124, 168, 238))
    sp.water(d, 1480, deep=(86, 96, 96), band=(146, 152, 146, 14), ripple=(166, 170, 160, 26), seed=1663)
    random.seed(1664)
    for i in range(12):
        x = random.randint(200, 700); y = random.randint(1500, 1580)
        d.ellipse([x, y, x + 26, y + 12], fill=(176, 108, 100, 220))
    sp.caption(d, "长安秋望", "〔唐〕赵嘏",
               ["云物凄清拂曙流，", "汉家宫阙动高秋。", "残星几点雁横塞，", "长笛一声人倚楼。",
                "紫艳半开篱菊静，", "红衣落尽渚莲愁。", "鲈鱼正美不归去，", "空戴南冠学楚囚。"],
               note="残星 · 倚楼", ink=(46, 46, 48), sub=(88, 88, 90), rule=(134, 134, 136),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson166.png"))


def scene167():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 208, 200)), (0.24, (210, 202, 192)), (0.42, (180, 168, 154)), (1.0, (96, 88, 80))])
    # 火云奇峰
    for cx, cy, r in [(880, 520, 96), (1010, 480, 76), (760, 470, 66)]:
        d.ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=(198, 146, 116, 150))
    d.ellipse([820, 430, 1000, 500], fill=(214, 166, 128, 120))
    sp.ridges(d, 1000, [(940, (146, 140, 128), 54)])
    ground(d, 1000, (150, 142, 124), (124, 118, 104), seed=1671)
    # 园林萧瑟：几株落叶树
    random.seed(1672)
    for bx, hh in [(260, 280), (420, 240), (1140, 260)]:
        d.line([(bx, 1500), (bx + 6, 1500 - hh)], fill=(68, 58, 48, 255), width=12)
        for k in range(3):
            d.line([(bx + 4, 1500 - hh + 40 + k * 40), (bx + (k - 1) * 60, 1500 - hh - 20 + k * 30)],
                   fill=(68, 58, 48, 255), width=6)
        for k in range(6):
            d.ellipse([bx - 50 + k * 18, 1480 - k * 10, bx - 36 + k * 18, 1492 - k * 10], fill=(168, 138, 88, 230))
    # 一叶风：飘叶
    random.seed(1673)
    for i in range(24):
        x = random.randint(200, 1200); y = random.randint(1000, 1500)
        d.ellipse([x, y, x + 14, y + 7], fill=(186, 150, 92, 226))
    # 砧杵：谁家捣衣
    d.rectangle([600, 1300, 700, 1360], fill=(140, 130, 112, 255))
    figure(d, 740, 1420, h=126, cloth=(94, 88, 96))
    d.line([(760, 1360), (700, 1320)], fill=(120, 106, 84, 255), width=5)
    # 蝉与萤
    bird(d, 980, 900, (62, 58, 54), s=0.5)
    random.seed(1674)
    for i in range(9):
        x = random.randint(300, 1000); y = random.randint(1100, 1400)
        sp.glow(d, x, y, 6, layers=3, color=(246, 226, 150), a0=14, a_step=5, grow=5)
    sp.caption(d, "新秋", "〔唐〕杜甫",
               ["火云犹未敛奇峰，", "欹枕初惊一叶风。", "几处园林萧瑟里，", "谁家砧杵寂寥中。",
                "蝉声断续悲残月，", "萤焰高低照暮空。", "赋就金门期再献，", "夜深搔首叹飞蓬。"],
               note="火云 · 一叶风", ink=(48, 42, 38), sub=(92, 84, 76), rule=(142, 130, 116),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson167.png"))


def scene168():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (36, 44, 64)), (0.26, (40, 48, 68)), (0.46, (30, 36, 52)), (1.0, (18, 22, 32))])
    # 皓魄当空：大圆月，月面有兔蟾暗影
    sp.glow(d, 780, 700, 90, layers=8, color=(250, 246, 218), a0=12, a_step=4, grow=26)
    d.ellipse([680, 600, 880, 800], fill=(246, 244, 220, 255))
    d.ellipse([716, 640, 790, 704], fill=(226, 222, 194, 236))
    d.ellipse([800, 700, 850, 748], fill=(222, 218, 190, 230))
    d.ellipse([736, 736, 782, 780], fill=(220, 216, 186, 226))
    d.ellipse([762, 668, 800, 700], fill=(216, 212, 182, 220))
    # 云衢
    sp.clouds(d, 780, [(860, 420), (920, 320)])
    # 地平与人间灯火
    ground(d, 1320, (34, 40, 50), (24, 28, 36), seed=1681)
    random.seed(1682)
    for i in range(22):
        x = random.randint(60, 1260); y = random.randint(1360, 1560)
        d.rectangle([x, y, x + 46, y + 40], fill=(42, 48, 58, 255))
        d.ellipse([x + 16, y + 12, x + 30, y + 28], fill=(246, 226, 160, 236))
    # 灵槎（水边木筏）
    sp.water(d, 1600, deep=(24, 30, 40), band=(74, 84, 96, 12), ripple=(96, 104, 114, 22), seed=1683)
    for k in range(6):
        d.line([(380 + k * 22, 1640), (500 + k * 22, 1640)], fill=(120, 106, 82, 255), width=7)
    d.line([(380, 1640), (620, 1640)], fill=(140, 124, 96, 235), width=4)
    sp.caption(d, "中秋", "〔宋〕李朴",
               ["皓魄当空宝镜升，", "云间仙籁寂无声。", "平分秋色一轮满，", "长伴云衢千里明。",
                "狡兔空从弦外落，", "妖蟆休向眼前生。", "灵槎拟约同携手，", "更待银河彻底清。"],
               note="皓魄 · 灵槎", ink=(236, 232, 214), sub=(180, 178, 168), rule=(122, 122, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson168.png"))


def scene169():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (218, 218, 212)), (0.26, (214, 214, 206)), (0.44, (178, 178, 170)), (1.0, (112, 112, 106))])
    # 玉山两峰（后）
    d.polygon([(820, 980), (980, 640), (1110, 980)], fill=(150, 152, 146, 255))
    d.polygon([(1040, 980), (1180, 700), (1300, 980)], fill=(140, 142, 138, 255))
    d.polygon([(960, 760), (980, 640), (1010, 770)], fill=(234, 234, 228, 240))
    d.polygon([(1160, 800), (1180, 700), (1206, 812)], fill=(234, 234, 228, 240))
    ground(d, 980, (148, 146, 134), (122, 120, 110), seed=1691)
    # 蓝水千涧（前景左）
    random.seed(1692)
    for i in range(3):
        d.line([(200 + i * 60, 1240), (300 + i * 70, 1720)], fill=(126, 146, 148, 130), width=10)
    sp.water(d, 1520, deep=(88, 104, 108), band=(150, 160, 158, 14), ripple=(170, 176, 168, 26), seed=1693)
    # 会饮：席、酒器、两人
    d.rectangle([600, 1400, 1000, 1450], fill=(120, 94, 66, 255))
    for cx in (680, 780, 880):
        d.ellipse([cx - 22, 1370, cx + 22, 1404], fill=(186, 180, 162, 255))
        d.ellipse([cx - 14, 1374, cx + 14, 1398], fill=(126, 94, 62, 255))
    figure(d, 560, 1560, h=150, cloth=(88, 92, 104))
    figure(d, 1060, 1560, h=150, cloth=(96, 88, 78))
    # 茱萸（一枝，红叶）
    d.line([(1130, 1480), (1150, 1180)], fill=(72, 62, 48, 255), width=7)
    random.seed(1694)
    for i in range(9):
        x = 1130 + random.randint(-50, 50); y = 1200 + random.randint(-60, 60)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(184, 92, 76, 240))
    sp.caption(d, "九日蓝田会饮", "〔唐〕杜甫",
               ["老去悲秋强自宽，", "兴来今日尽君欢。", "羞将短发还吹帽，", "笑倩旁人为正冠。",
                "蓝水远从千涧落，", "玉山高并两峰寒。", "明年此会知谁健，", "醉把茱萸仔细看。"],
               note="蓝水 · 茱萸", ink=(46, 44, 42), sub=(88, 86, 82), rule=(134, 132, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson169.png"))


def scene170():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (58, 64, 78)), (0.26, (62, 68, 82)), (0.46, (46, 52, 64)), (1.0, (26, 30, 40))])
    sp.moon(d, 420, 420, 54, halo=6, warm=(234, 232, 216))
    ground(d, 1240, (44, 48, 58), (30, 34, 44), seed=1701)
    # 江湖浪迹一沙鸥：水与一只鸥
    sp.water(d, 1440, deep=(32, 40, 50), band=(84, 94, 104, 12), ripple=(104, 112, 120, 24), seed=1702)
    bird(d, 380, 1560, (232, 232, 226), s=1.0)
    # 深巷月与砧杵
    d.rectangle([840, 1020, 1100, 1440], fill=(56, 60, 70, 255))
    d.rectangle([880, 1100, 1060, 1400], fill=(30, 34, 42, 255))
    d.ellipse([920, 1140, 1020, 1200], fill=(224, 218, 190, 120))
    figure(d, 940, 1440, h=132, cloth=(70, 72, 84))
    d.line([(970, 1360), (900, 1320)], fill=(120, 106, 84, 255), width=5)
    # 井梧摇落叶
    d.rectangle([1160, 1420, 1280, 1460], fill=(104, 100, 94, 255))
    d.line([(1220, 1420), (1226, 1160)], fill=(62, 56, 46, 255), width=13)
    d.ellipse([1150, 1080, 1300, 1200], fill=(58, 66, 54, 240))
    random.seed(1703)
    for i in range(20):
        x = random.randint(1120, 1320); y = random.randint(1180, 1450)
        d.ellipse([x, y, x + 13, y + 7], fill=(150, 140, 94, 220))
    # 百尺楼（遥想）
    d.rectangle([300, 1180, 380, 1480], fill=(70, 72, 78, 130))
    d.rectangle([300, 1100, 380, 1140], fill=(74, 76, 82, 130))
    sp.caption(d, "秋思", "〔宋〕陆游",
               ["利欲驱人万火牛，", "江湖浪迹一沙鸥。", "日长似岁闲方觉，", "事大如天醉亦休。",
                "砧杵敲残深巷月，", "井梧摇落故园秋。", "欲舒老眼无高处，", "安得元龙百尺楼。"],
               note="沙鸥 · 井梧", ink=(226, 226, 216), sub=(170, 172, 168), rule=(114, 118, 118),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson170.png"))


def scene171():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 218, 214)), (0.26, (210, 214, 208)), (0.44, (172, 178, 168)), (1.0, (58, 64, 62))])
    sp.moon(d, 1060, 420, 56, halo=7, warm=(240, 238, 218))
    ground(d, 1140, (108, 112, 100), (86, 90, 82), seed=1711)
    # 园：芋与粟
    random.seed(1712)
    for i in range(10):
        x = random.randint(120, 420); y = random.randint(1260, 1400)
        for k in range(3):
            d.ellipse([x - 20 + k * 14, y - 40, x + 20 + k * 14, y + 4], fill=(96, 116, 82, 232))
    for i in range(8):
        x = random.randint(440, 700); y = random.randint(1280, 1400)
        d.line([(x, y), (x, y - 60)], fill=(150, 130, 84, 236), width=3)
        d.ellipse([x - 7, y - 76, x + 7, y - 52], fill=(192, 166, 98, 238))
    # 锦里先生：乌角巾老人立于园前
    d.polygon([(880, 1420), (900, 1210), (960, 1210), (976, 1420)], fill=(120, 124, 116, 255))
    d.ellipse([896, 1150, 958, 1218], fill=(200, 174, 144, 255))
    d.polygon([(886, 1156), (916, 1100), (966, 1150)], fill=(38, 38, 42, 255))
    d.line([(900, 1180), (884, 1130)], fill=(38, 38, 42, 255), width=6)
    # 阶前鸟雀驯
    for bx, by in [(820, 1440), (860, 1460), (900, 1450)]:
        bird(d, bx, by, (86, 80, 70), s=0.55)
    # 白沙翠竹
    d.ellipse([900, 1520, 1280, 1580], fill=(226, 222, 206, 245))
    random.seed(1713)
    for i in range(7):
        bx = 1180 + i * 26
        d.line([(bx, 1560), (bx, 1160)], fill=(64, 96, 70, 245), width=8)
        for k in range(4):
            d.line([(bx, 1260 + k * 40), (bx - 26, 1240 + k * 40)], fill=(88, 118, 84, 235), width=3)
            d.line([(bx, 1270 + k * 40), (bx + 26, 1250 + k * 40)], fill=(88, 118, 84, 235), width=3)
    # 野航与柴门
    sp.water(d, 1560, deep=(70, 88, 92), band=(134, 146, 144, 14), ripple=(154, 162, 156, 24), seed=1714)
    sp.boat(d, 420, 1640, shadow=False)
    d.rectangle([180, 1400, 240, 1520], fill=(96, 80, 62, 255))
    d.rectangle([320, 1400, 380, 1520], fill=(96, 80, 62, 255))
    d.line([(180, 1410), (380, 1410)], fill=(112, 92, 70, 255), width=9)
    sp.caption(d, "与朱山人", "〔唐〕杜甫",
               ["锦里先生乌角巾，", "园收芋粟未全贫。", "惯看宾客儿童喜，", "得食阶除鸟雀驯。",
                "秋水才深四五尺，", "野航恰受两三人。", "白沙翠竹江村暮，", "相送柴门月色新。"],
               note="乌角巾 · 野航", ink=(28, 30, 28), sub=(70, 72, 68), rule=(116, 118, 114),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson171.png"))


def scene172():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (42, 50, 70)), (0.26, (46, 54, 74)), (0.46, (34, 40, 56)), (1.0, (18, 22, 32))])
    sp.moon(d, 1010, 470, 52, halo=6, warm=(236, 232, 214))
    ground(d, 1240, (34, 38, 50), (22, 26, 36), seed=1721)
    # 画楼（左）：二层，窗内灯
    d.rectangle([160, 1140, 520, 1440], fill=(48, 44, 50, 255))
    d.rectangle([140, 1124, 540, 1152], fill=(70, 62, 58, 255))
    for x in range(156, 540, 34):
        d.rectangle([x, 1096, x + 14, 1128], fill=(64, 56, 52, 255))
    d.polygon([(120, 1126), (560, 1126), (508, 1078), (172, 1078)], fill=(26, 24, 28, 255))
    d.polygon([(172, 1078), (508, 1078), (470, 1052), (210, 1052)], fill=(38, 34, 36, 255))
    d.line([(130, 1420), (540, 1420)], fill=(30, 28, 32, 255), width=8)
    d.rectangle([196, 1108, 300, 1206], fill=(232, 204, 140, 232))
    d.rectangle([396, 1108, 500, 1206], fill=(212, 188, 132, 224))
    d.rectangle([210, 1300, 470, 1330], fill=(40, 36, 40, 255))
    figure(d, 420, 1300, h=142, cloth=(70, 74, 92))
    # 笛：细长，在楼窗边
    d.line([(430, 1240), (520, 1180)], fill=(196, 178, 130, 240), width=5)
    # 声：断续的弧，越远越淡
    for i, r in enumerate([70, 130, 200, 280]):
        d.arc([430 - r, 1180 - r * 0.6, 430 + r, 1180 + r * 0.6], -60, 20,
              fill=(226, 226, 212, max(30, 110 - i * 26)), width=3)
    # 响遏行云：横云被截
    sp.clouds(d, 900, [(620, 300), (660, 220)])
    d.line([(760, 620), (1080, 616)], fill=(226, 226, 214, 60), width=4)
    # 帘栊：右前景窗格
    for gx in (1140, 1200, 1260):
        d.line([(gx, 1000), (gx, 1460)], fill=(70, 74, 88, 255), width=6)
    for gy in (1080, 1180, 1280, 1380):
        d.line([(1110, gy), (1290, gy)], fill=(70, 74, 88, 255), width=6)
    sp.caption(d, "闻笛", "〔唐〕赵嘏",
               ["谁家吹笛画楼中，", "断续声随断续风。", "响遏行云横碧落，", "清和冷月到帘栊。",
                "兴来三弄有桓子，", "赋就一篇怀马融。", "曲罢不知人在否，", "余音嘹亮尚飘空。"],
               note="画楼 · 一声", ink=(228, 228, 218), sub=(172, 174, 170), rule=(116, 120, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson172.png"))


def scene173():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (216, 208, 194)), (0.24, (214, 204, 188)), (0.42, (186, 172, 152)), (1.0, (104, 92, 80))])
    # 朝曦
    sp.glow(d, 300, 420, 60, layers=6, color=(246, 226, 168), a0=14, a_step=4, grow=22)
    d.ellipse([248, 372, 352, 470], fill=(246, 232, 190, 246))
    ground(d, 1120, (146, 134, 112), (120, 110, 94), seed=1731)
    # 竹外（右）
    random.seed(1732)
    for i in range(6):
        bx = 1080 + i * 42
        d.line([(bx, 1560), (bx + 8, 1000)], fill=(64, 84, 60, 245), width=9)
        for k in range(5):
            d.line([(bx + 4, 1060 + k * 70), (bx - 34, 1040 + k * 70)], fill=(78, 100, 70, 235), width=3)
    # 暖阁（中左）：小屋带灯
    sp.hut(d, 300, 1400, roof=(92, 70, 48), wall=(72, 60, 48), lamp=(300, 1330))
    d.rectangle([240, 1400, 420, 1440], fill=(112, 96, 74, 255))
    # 熨衣：案、衣、童
    d.rectangle([520, 1440, 820, 1480], fill=(120, 96, 68, 255))
    d.polygon([(560, 1444), (700, 1436), (712, 1462), (566, 1470)], fill=(206, 198, 182, 255))
    figure(d, 780, 1500, h=120, cloth=(94, 88, 96), child=True)
    # 茶酒蟹橙（右下）
    d.rectangle([880, 1400, 1240, 1440], fill=(126, 100, 70, 255))
    for cx in (920, 1010):
        d.ellipse([cx - 26, 1362, cx + 26, 1404], fill=(226, 220, 204, 255))
        d.ellipse([cx - 18, 1368, cx + 18, 1398], fill=(126, 150, 96, 220))
    d.ellipse([1100, 1360, 1170, 1412], fill=(226, 152, 62, 246))
    d.line([(1100, 1362), (1170, 1362)], fill=(200, 128, 48, 240), width=3)
    d.ellipse([1180, 1382, 1250, 1434], fill=(178, 74, 56, 246))
    for k in range(4):
        d.line([(1186 + k * 18, 1412), (1186 + k * 18, 1440)], fill=(150, 60, 46, 240), width=4)
    # 蓉菊满园
    random.seed(1733)
    for i in range(26):
        x = random.randint(120, 900); y = random.randint(1450, 1560)
        d.line([(x, y), (x, y - 60)], fill=(92, 106, 74, 225), width=3)
        d.ellipse([x - 12, y - 80, x + 12, y - 56], fill=random.choice([(196, 128, 168), (214, 172, 78), (186, 118, 128)]) + (238,))
    sp.caption(d, "冬景", "〔宋〕刘克庄",
               ["晴窗早觉爱朝曦，", "竹外秋声渐作威。", "命仆安排新暖阁，", "呼童熨贴旧寒衣。",
                "叶浮嫩绿酒初熟，", "橙切香黄蟹正肥。", "蓉菊满园皆可羡，", "赏心从此莫相违。"],
               note="暖阁 · 蟹肥", ink=(46, 42, 38), sub=(90, 84, 78), rule=(138, 130, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson173.png"))


def scene174():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (200, 208, 214)), (0.24, (200, 206, 210)), (0.42, (172, 172, 172)), (1.0, (96, 94, 92))])
    ground(d, 1020, (150, 148, 142), (124, 122, 116), seed=1741)
    # 岸与江
    sp.water(d, 1680, deep=(84, 94, 96), band=(150, 158, 154, 12), ripple=(170, 176, 164, 24), seed=1742)
    # 岸容待腊：柳未舒
    for bx in (200, 300):
        d.line([(bx, 1620), (bx + 10, 1180)], fill=(74, 68, 56, 255), width=13)
        random.seed(1743)
        for k in range(5):
            d.line([(bx + 8, 1240 + k * 70), (bx + (34 if k % 2 else -40), 1200 + k * 70)], fill=(74, 68, 56, 255), width=5)
    # 山意冲寒：山与一点梅
    d.polygon([(880, 1060), (1040, 660), (1200, 1060)], fill=(142, 142, 136, 255))
    d.polygon([(1030, 760), (1040, 660), (1060, 770)], fill=(232, 230, 224, 236))
    random.seed(1744)
    for i in range(9):
        x = 960 + random.randint(0, 120); y = 900 + random.randint(0, 120)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(226, 226, 222, 240))
    # 刺绣五纹添弱线：案与女工、线
    d.rectangle([420, 1440, 780, 1480], fill=(122, 96, 68, 255))
    d.rectangle([470, 1408, 700, 1446], fill=(214, 206, 190, 255))
    for k in range(5):
        d.line([(486, 1420 + k * 6), (686, 1414 + k * 6)], fill=((186, 106, 96), (198, 178, 92), (110, 142, 118), (128, 120, 156), (200, 152, 96))[k] + (238,), width=2)
    figure(d, 760, 1520, h=140, cloth=(96, 90, 104))
    # 吹葭六琯：六根律管与浮灰
    for k in range(6):
        cx = 1090 + k * 26
        d.rectangle([cx - 8, 1290 + k * 4, cx + 8, 1520], fill=(176, 172, 160, 255))
        d.ellipse([cx - 8, 1286 + k * 4, cx + 8, 1296 + k * 4], fill=(206, 202, 190, 255))
        for g in range(3):
            d.ellipse([cx + 20 + g * 9, 1270 + k * 4 + g * 8, cx + 26 + g * 9, 1276 + k * 4 + g * 8],
                      fill=(236, 232, 216, 150))
    sp.caption(d, "冬至", "〔唐〕杜甫",
               ["天时人事日相催，", "冬至阳生春又来。", "刺绣五纹添弱线，", "吹葭六琯动浮灰。",
                "岸容待腊将舒柳，", "山意冲寒欲放梅。", "云物不殊乡国异，", "教儿且覆掌中杯。"],
               note="阳生 · 添线", ink=(44, 46, 48), sub=(86, 88, 90), rule=(132, 134, 136),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson174.png"))


def scene175():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (196, 200, 206)), (0.26, (196, 198, 200)), (0.44, (164, 164, 162)), (1.0, (116, 112, 106))])
    sp.moon(d, 1020, 520, 56, halo=6, warm=(240, 226, 176))
    ground(d, 1080, (142, 138, 128), (118, 114, 104), seed=1751)
    # 清浅的水
    sp.water(d, 1460, deep=(126, 136, 134), band=(178, 184, 172, 10), ripple=(192, 196, 180, 22), seed=1752)
    # 疏影横斜：梅枝自右向左斜出
    d.line([(1320, 1040), (1180, 1010), (1040, 1050), (880, 1030), (760, 1064)],
           fill=(56, 48, 42, 255), width=13)
    d.line([(1180, 1010), (1120, 900)], fill=(56, 48, 42, 255), width=7)
    d.line([(1040, 1048), (1010, 950)], fill=(56, 48, 42, 255), width=6)
    d.line([(880, 1030), (852, 1140)], fill=(56, 48, 42, 255), width=6)
    random.seed(1753)
    for i in range(22):
        x = random.randint(660, 1300); y = random.randint(860, 1140)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(232, 228, 222, 238))
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(190, 168, 108, 230))
    # 水中倒影
    for i in range(10):
        x = random.randint(700, 1280); y = random.randint(1480, 1560)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(206, 206, 198, 90))
    # 霜禽欲下先偷眼
    bird(d, 760, 780, (82, 78, 72), s=0.9)
    # 暗香浮动：几缕淡气
    for i in range(3):
        d.arc([740 + i * 60, 900 - i * 30, 1140 + i * 60, 1100 - i * 30], 190, 320,
              fill=(236, 232, 214, 40), width=5)
    sp.caption(d, "梅花", "〔宋〕林逋",
               ["众芳摇落独鲜妍，", "占断风情向小园。", "疏影横斜水清浅，", "暗香浮动月黄昏。",
                "霜禽欲下先偷眼，", "粉蝶如知合断魂。", "幸有微吟可相狎，", "不须檀板共金樽。"],
               note="疏影 · 暗香", ink=(42, 42, 42), sub=(84, 84, 84), rule=(130, 130, 130),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson175.png"))


def scene176():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 208, 210)), (0.26, (204, 206, 208)), (0.44, (172, 174, 176)), (1.0, (130, 132, 134))])
    sp.clouds(d, 460, [(520, 420), (560, 320)])
    # 秦岭
    d.polygon([(120, 1000), (360, 700), (600, 1000)], fill=(150, 152, 152, 255))
    d.polygon([(420, 1000), (640, 740), (860, 1000)], fill=(140, 142, 142, 255))
    ground(d, 1000, (206, 206, 204), (180, 182, 180), seed=1761)
    # 蓝关：关墙与门
    d.rectangle([700, 860, 1140, 1010], fill=(150, 146, 138, 255))
    d.rectangle([870, 860, 970, 1000], fill=(52, 50, 48, 255))
    d.rectangle([690, 846, 1150, 868], fill=(126, 122, 116, 255))
    for x in range(700, 1150, 60):
        d.rectangle([x, 876, x + 22, 930], fill=(138, 134, 126, 255))
    # 雪拥：雪堆
    random.seed(1762)
    for i in range(26):
        x = random.randint(80, 1260); y = random.randint(1010, 1260)
        d.ellipse([x - 50, y - 16, x + 50, y + 16], fill=(238, 238, 236, 210))
    # 马不前：马与人（雪中）
    d.polygon([(560, 1400), (620, 1370), (700, 1374), (706, 1424), (660, 1438), (566, 1432)],
              fill=(52, 50, 48, 255))
    d.polygon([(700, 1374), (716, 1322), (742, 1312), (752, 1330), (724, 1348), (712, 1400)],
              fill=(52, 50, 48, 255))
    d.polygon([(742, 1312), (770, 1296), (782, 1310), (758, 1322)], fill=(52, 50, 48, 255))
    for lx in (584, 626, 684, 704):
        d.line([(lx, 1430), (lx - 4, 1526)], fill=(46, 44, 42, 255), width=8)
    d.line([(566, 1404), (520, 1450)], fill=(46, 44, 42, 255), width=6)
    figure(d, 470, 1520, h=150, cloth=(64, 66, 78))
    sp.caption(d, "左迁至蓝关示侄孙湘", "〔唐〕韩愈",
               ["一封朝奏九重天，", "夕贬潮阳路八千。", "本为圣明除弊事，", "肯将衰朽惜残年。",
                "云横秦岭家何在，", "雪拥蓝关马不前。", "知汝远来应有意，", "好收吾骨瘴江边。"],
               note="秦岭 · 雪拥", ink=(44, 44, 46), sub=(86, 86, 88), rule=(130, 132, 134),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson176.png"))


def scene177():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (44, 48, 62)), (0.24, (48, 52, 66)), (0.44, (36, 40, 52)), (1.0, (20, 22, 30))])
    # 远处兵火
    sp.glow(d, 1000, 980, 40, layers=5, color=(226, 138, 78), a0=14, a_step=4, grow=26)
    for i in range(3):
        d.polygon([(940 + i * 60, 1000), (960 + i * 60, 900), (990 + i * 60, 1000)], fill=(210, 132, 84, 120))
    ground(d, 1060, (40, 42, 50), (26, 28, 36), seed=1771)
    # 荒田与兵
    random.seed(1772)
    for i in range(16):
        x = random.randint(120, 900); y = random.randint(1100, 1260)
        d.line([(x, y), (x + 30, y - 40)], fill=(70, 66, 60, 235), width=5)
    # 老人（两鬓丝）
    figure(d, 420, 1560, h=170, cloth=(64, 66, 78))
    d.ellipse([400, 1392, 420, 1408], fill=(228, 228, 222, 240))
    d.ellipse([424, 1392, 444, 1408], fill=(228, 228, 222, 240))
    # 乌鹊巢寒月：枝与巢
    sp.moon(d, 820, 460, 50, halo=6, warm=(232, 230, 212))
    d.line([(1160, 1500), (1180, 1120), (1150, 940)], fill=(58, 54, 48, 255), width=14)
    d.line([(1178, 1180), (1080, 1100)], fill=(58, 54, 48, 255), width=7)
    d.ellipse([1040, 1080, 1108, 1112], fill=(70, 62, 52, 255))
    bird(d, 1072, 1066, (46, 46, 50), s=0.6, up=False)
    # 千日酒：酒瓮
    d.ellipse([600, 1480, 720, 1600], fill=(56, 50, 46, 255))
    d.rectangle([630, 1440, 690, 1490], fill=(56, 50, 46, 255))
    d.ellipse([628, 1430, 692, 1456], fill=(88, 78, 66, 255))
    sp.caption(d, "干戈", "〔宋〕王中",
               ["干戈未定欲何之，", "一事无成两鬓丝。", "踪迹大纲王粲传，", "情怀小样杜陵诗。",
                "鹡鸰音断人千里，", "乌鹊巢寒月一枝。", "安得中山千日酒，", "酩然直到太平时。"],
               note="乌鹊 · 千日酒", ink=(228, 228, 218), sub=(172, 174, 170), rule=(116, 120, 120),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson177.png"))


def scene178():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 218, 216)), (0.26, (212, 216, 212)), (0.44, (176, 182, 170)), (1.0, (104, 116, 100))])
    sp.ridges(d, 1000, [(940, (138, 154, 132), 70), (990, (112, 130, 108), 44)])
    ground(d, 1080, (140, 148, 124), (116, 124, 104), seed=1781)
    # 红尘路（左）：尘土与车辙
    d.polygon([(0, 1400), (360, 1240), (420, 1420), (0, 1560)], fill=(178, 170, 148, 255))
    for i in range(4):
        d.line([(30 + i * 80, 1420), (430 + i * 60, 1300)], fill=(160, 152, 132, 200), width=4)
    # 旧隐：小屋与旧书担
    sp.hut(d, 900, 1240, roof=(96, 78, 52), wall=(74, 66, 52), lamp=(900, 1180))
    d.rectangle([760, 1250, 830, 1290], fill=(120, 96, 66, 255))
    d.polygon([(700, 1290), (860, 1290), (846, 1500), (714, 1500)], fill=(126, 104, 74, 255))
    for k in range(4):
        d.rectangle([730 + k * 26, 1330, 750 + k * 26, 1420], fill=(210, 200, 178, 255))
    # 人：携书归来
    figure(d, 660, 1560, h=160, cloth=(84, 88, 100))
    d.line([(690, 1500), (740, 1460)], fill=(140, 118, 84, 240), width=5)
    # 野花啼鸟
    random.seed(1782)
    for i in range(30):
        x = random.randint(120, 1260); y = random.randint(1420, 1560)
        d.line([(x, y), (x, y - 46)], fill=(96, 112, 80, 220), width=3)
        d.ellipse([x - 8, y - 62, x + 8, y - 44], fill=random.choice([(214, 186, 92), (186, 126, 156), (198, 198, 194)]) + (236,))
    for bx, by in [(400, 1340), (1020, 1100), (1140, 1260)]:
        bird(d, bx, by, (86, 80, 66), s=0.6)
    sp.caption(d, "归隐", "〔宋〕陈抟",
               ["十年踪迹走红尘，", "回首青山入梦频。", "紫绶纵荣争及睡，", "朱门虽富不如贫。",
                "愁闻剑戟扶危主，", "闷听笙歌聒醉人。", "携取旧书归旧隐，", "野花啼鸟一般春。"],
               note="青山 · 旧书", ink=(42, 46, 42), sub=(84, 88, 82), rule=(128, 132, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson178.png"))


def scene179():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (204, 200, 190)), (0.24, (200, 194, 182)), (0.44, (168, 158, 142)), (1.0, (96, 86, 76))])
    ground(d, 1080, (128, 116, 98), (102, 92, 78), seed=1791)
    # 荒尽田园：枯苗残垄
    random.seed(1792)
    for i in range(24):
        x = random.randint(60, 1260); y = random.randint(1100, 1300)
        d.line([(x, y), (x + 12, y - 34)], fill=(116, 104, 76, 220), width=4)
        d.ellipse([x + 8, y - 40, x + 18, y - 30], fill=(150, 128, 88, 180))
    # 桑柘废：秃树
    for bx in (240, 360):
        d.line([(bx, 1440), (bx + 6, 1180)], fill=(70, 62, 50, 255), width=12)
        d.line([(bx + 4, 1240), (bx - 44, 1190)], fill=(70, 62, 50, 255), width=6)
        d.line([(bx + 6, 1280), (bx + 52, 1236)], fill=(70, 62, 50, 255), width=6)
    # 蓬茅屋（右）
    d.polygon([(860, 1440), (890, 1210), (1150, 1216), (1184, 1440)], fill=(152, 134, 100, 255))
    d.polygon([(832, 1236), (1204, 1242), (1166, 1180), (874, 1174)], fill=(112, 96, 68, 255))
    random.seed(1793)
    for i in range(46):
        x = random.randint(836, 1204); y = random.randint(1180, 1242)
        d.line([(x, y), (x + 2, y + 26)], fill=(146, 126, 92, 210), width=2)
    d.rectangle([966, 1300, 1064, 1440], fill=(70, 62, 50, 255))
    d.polygon([(952, 1304), (1078, 1304), (1064, 1282), (966, 1282)], fill=(84, 76, 62, 255))
    for x in range(896, 1150, 52):
        d.line([(x, 1246), (x, 1436)], fill=(128, 112, 84, 200), width=3)
    # 农妇：麻衣、焦发
    figure(d, 700, 1560, h=158, cloth=(114, 106, 92))
    d.ellipse([680, 1400, 720, 1424], fill=(108, 96, 84, 255))
    # 野菜和根煮：锅与灶烟
    d.ellipse([420, 1470, 560, 1540], fill=(58, 54, 50, 255))
    d.ellipse([436, 1478, 544, 1526], fill=(120, 132, 96, 240))
    for k in range(3):
        d.arc([440 + k * 26, 1380, 560 + k * 26, 1470], 200, 340, fill=(198, 192, 180, 60), width=6)
    # 生柴带叶
    random.seed(1794)
    for i in range(7):
        x = 560 + i * 26
        d.line([(x, 1530), (x + 40, 1490)], fill=(96, 82, 62, 240), width=5)
        d.ellipse([x + 30, 1476, x + 52, 1496], fill=(104, 118, 78, 230))
    sp.caption(d, "时世行", "〔唐〕杜荀鹤",
               ["夫因兵乱守蓬茅，", "麻苎裙衫鬓发焦。", "桑柘废来犹纳税，", "田园荒尽尚徵苗。",
                "时挑野菜和根煮，", "旋砍生柴带叶烧。", "任是深山最深处，", "也应无计避征徭。"],
               note="蓬茅 · 征徭", ink=(44, 40, 36), sub=(86, 82, 78), rule=(132, 128, 122),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson179.png"))


def scene180():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 210, 216)), (0.24, (204, 208, 214)), (0.44, (176, 180, 184)), (1.0, (120, 126, 130))])
    # 霜落芝城：城与霜
    d.rectangle([60, 1040, 560, 1220], fill=(132, 130, 124, 255))
    for x in range(80, 540, 70):
        d.rectangle([x, 952, x + 40, 1046], fill=(142, 140, 134, 255))
    d.rectangle([60, 1010, 560, 1046], fill=(112, 110, 106, 255))
    for y in range(1060, 1220, 34):
        d.line([(66, y), (554, y)], fill=(120, 118, 112, 255), width=3)
    d.rectangle([250, 1090, 350, 1220], fill=(52, 50, 48, 255))
    d.polygon([(240, 1094), (360, 1094), (350, 1070), (250, 1070)], fill=(64, 62, 58, 255))
    ground(d, 1220, (156, 156, 150), (130, 132, 128), seed=1801)
    # 柳影疏
    for bx in (620, 700):
        d.line([(bx, 1420), (bx + 8, 1160)], fill=(74, 68, 58, 245), width=10)
        for k in range(3):
            d.line([(bx + 6, 1200 + k * 50), (bx + (30 if k % 2 else -34), 1180 + k * 50)], fill=(74, 68, 58, 240), width=4)
    # 鄱湖与舟
    sp.water(d, 1440, deep=(104, 116, 118), band=(166, 174, 168, 12), ripple=(184, 188, 176, 22), seed=1802)
    sp.boat(d, 980, 1620, shadow=False)
    figure(d, 700, 1420, h=150, cloth=(92, 88, 96))
    # 法物：黄金甲锁雷霆印、红锦日月符
    d.rectangle([160, 1300, 300, 1420], fill=(62, 56, 46, 255))
    d.rectangle([172, 1312, 288, 1408], fill=(198, 166, 84, 255))
    d.rectangle([200, 1336, 260, 1384], fill=(226, 202, 128, 255))
    d.rectangle([206, 1342, 254, 1378], fill=(150, 70, 46, 240))
    d.ellipse([330, 1300, 470, 1400], fill=(158, 64, 52, 245))
    d.ellipse([352, 1330, 448, 1372], fill=(198, 162, 88, 245))
    d.ellipse([376, 1342, 424, 1360], fill=(240, 220, 160, 240))
    # 只鹤
    egret(d, 1120, 900, s=1.4)
    d.line([(1150, 880), (1260, 840)], fill=(238, 236, 228, 200), width=3)
    # 蟠桃
    for px in (1180, 1230):
        d.ellipse([px - 18, 1440, px + 18, 1478], fill=(226, 168, 150, 246))
        d.ellipse([px - 10, 1446, px + 4, 1462], fill=(214, 142, 128, 240))
        d.line([(px, 1440), (px + 14, 1420)], fill=(110, 128, 92, 240), width=3)
    sp.caption(d, "送天师", "〔明〕甯献王",
               ["霜落芝城柳影疏，", "殷勤送客出鄱湖。", "黄金甲锁雷霆印，", "红锦韬缠日月符。",
                "天上晓行骑只鹤，", "人间夜宿解双凫。", "匆匆归到神仙府，", "为问蟠桃熟也无。"],
               note="芝城 · 只鹤", ink=(44, 46, 48), sub=(86, 88, 90), rule=(130, 132, 134),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson180.png"))


def scene181():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 206, 202)), (0.24, (204, 202, 196)), (0.44, (176, 170, 160)), (1.0, (110, 104, 96))])
    # 旌旗电闪：右后方旗列
    random.seed(1811)
    for i, fx in enumerate([1020, 1120, 1220]):
        d.line([(fx, 1500), (fx, 720 + i * 30)], fill=(64, 56, 46, 255), width=9)
        d.polygon([(fx, 730 + i * 30), (fx + 110, 760 + i * 30), (fx + 96, 860 + i * 30), (fx, 840 + i * 30)],
                  fill=(150, 62, 52, 245))
        d.ellipse([fx + 40, 790 + i * 30, fx + 66, 816 + i * 30], fill=(226, 200, 148, 240))
    ground(d, 1180, (146, 138, 124), (120, 114, 102), seed=1812)
    # 鼍鼓：鼓与鼓架
    d.ellipse([690, 1290, 910, 1470], fill=(92, 66, 52, 255))
    d.ellipse([702, 1300, 898, 1460], fill=(172, 78, 60, 255))
    d.ellipse([726, 1316, 874, 1444], fill=(202, 172, 122, 245))
    d.ellipse([762, 1352, 838, 1408], fill=(150, 74, 58, 240))
    d.line([(690, 1300), (690, 1460)], fill=(150, 62, 48, 255), width=5)
    d.line([(910, 1290), (910, 1470)], fill=(150, 62, 48, 255), width=5)
    d.line([(700, 1470), (700, 1560)], fill=(84, 70, 54, 255), width=9)
    d.line([(900, 1470), (900, 1560)], fill=(84, 70, 54, 255), width=9)
    d.line([(686, 1556), (914, 1556)], fill=(84, 70, 54, 255), width=10)
    # 大将：盔甲、雁翎刀
    d.polygon([(400, 1560), (430, 1300), (520, 1300), (550, 1560)], fill=(120, 108, 92, 255))
    d.ellipse([440, 1230, 510, 1306], fill=(206, 176, 142, 255))
    d.polygon([(432, 1240), (476, 1160), (522, 1244)], fill=(72, 68, 62, 255))
    d.line([(430, 1180), (470, 1120)], fill=(180, 62, 52, 240), width=8)
    # 雁翎刀（腰横，斜上）
    d.line([(470, 1400), (700, 1300)], fill=(228, 230, 232, 240), width=9)
    d.line([(470, 1400), (452, 1418)], fill=(120, 96, 66, 255), width=12)
    # 蝼蚁穴（前左）
    d.ellipse([180, 1500, 280, 1540], fill=(122, 106, 84, 255))
    for k in range(4):
        d.ellipse([200 + k * 18, 1510, 210 + k * 18, 1518], fill=(70, 62, 50, 255))
    # 战袍（待解）
    d.polygon([(250, 1360), (330, 1360), (344, 1460), (256, 1460)], fill=(158, 62, 52, 240))
    sp.caption(d, "送毛伯温", "〔明〕明世宗",
               ["大将南征胆气豪，", "腰横秋水雁翎刀。", "风吹鼍鼓山河动，", "电闪旌旗日月高。",
                "天上麒麟原有种，", "穴中蝼蚁岂能逃。", "太平待诏归来日，", "朕与先生解战袍。"],
               note="雁翎 · 解袍", ink=(44, 42, 40), sub=(86, 84, 82), rule=(132, 130, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson181.png"))


def scene133():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 218, 220)), (0.28, (206, 212, 216)), (0.46, (168, 178, 184)), (1.0, (92, 104, 112))])
    sp.ridges(d, 880, [(840, (124, 136, 144), 30)])
    # 易水：一江寒色，宽而低
    sp.water(d, 880, deep=(58, 74, 86), band=(112, 128, 136, 14), ripple=(140, 152, 158, 34), seed=1331)
    # 岸（左前）：白衣送别与壮士背影
    d.polygon([(0, 880), (720, 940), (560, 1776), (0, 1776)], fill=(162, 162, 150, 255))
    d.line([(0, 882), (716, 942)], fill=(132, 134, 126, 255), width=8)
    # 白衣送者三人（简影，衣色淡，不取纯白）
    for cx, hh in ((120, 150), (196, 144), (272, 138)):
        figure(d, cx, 1256, h=hh, cloth=(196, 198, 194))
    # 壮士（前景，背影，冠发竖起）
    figure(d, 430, 1420, h=190, cloth=(64, 66, 78))
    d.polygon([(404, 1252), (456, 1252), (444, 1232), (416, 1232)], fill=(46, 44, 44, 255))   # 冠
    random.seed(1332)
    for k in range(9):  # 冲冠之发
        x = 410 + k * 5
        d.line([(x, 1258), (x + random.randint(-10, 10), 1258 - random.randint(26, 58))], fill=(40, 38, 36, 235), width=3)
    sp.caption(d, "易水送别", "〔唐〕骆宾王", ["此地别燕丹，", "壮士发冲冠。", "昔时人已没，", "今日水犹寒。"],
               note="易水 · 冲冠", ink=(44, 52, 58), sub=(88, 96, 102), rule=(132, 140, 144))
    return sp.save(img, os.path.join(OUT, "lesson133.png"))


def scene134():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (86, 92, 108)), (0.32, (76, 82, 98)), (0.54, (54, 60, 74)), (1.0, (32, 36, 46))])
    sp.moon(d, 1120, 420, 60, halo=7, warm=(226, 222, 204))
    ground(d, 1180, (48, 52, 62), (34, 38, 46), seed=1341)
    # 江与舟：石尤风阻船，帆偏
    sp.water(d, 1180, deep=(38, 44, 54), band=(88, 94, 104, 16), ripple=(110, 116, 126, 30), seed=1342)
    d.polygon([(880, 1420), (1060, 1420), (1024, 1500), (912, 1500)], fill=(58, 48, 40, 255))
    d.line([(960, 1420), (960, 1280)], fill=(78, 66, 52, 255), width=7)
    d.polygon([(964, 1290), (1060, 1330), (964, 1400)], fill=(188, 182, 164, 240))
    random.seed(1343)
    for i in range(60):   # 斜雨/风痕
        x = random.randint(700, 1328); y = random.randint(900, 1450)
        d.line([(x, y), (x + 26, y + 12)], fill=(168, 174, 182, 150), width=3)
    # 岸：案与两只酒盏（故人酒）
    d.rectangle([100, 1440, 480, 1480], fill=(96, 72, 52, 255))
    d.rectangle([130, 1480, 156, 1620], fill=(88, 66, 48, 255))
    d.rectangle([424, 1480, 450, 1620], fill=(88, 66, 48, 255))
    for cx in (200, 300):
        d.ellipse([cx - 26, 1408, cx + 26, 1444], fill=(176, 172, 158, 255))
        d.ellipse([cx - 18, 1412, cx + 18, 1438], fill=(120, 92, 62, 255))
    figure(d, 560, 1480, h=150, cloth=(62, 66, 80))
    figure(d, 640, 1470, h=146, cloth=(74, 70, 70))
    sp.caption(d, "别卢秦卿", "〔唐〕司空曙", ["知有前期在，", "难分此夜中。", "无将故人酒，", "不及石尤风。"],
               note="前期 · 石尤风", ink=(214, 214, 202), sub=(166, 168, 162), rule=(112, 118, 122))
    return sp.save(img, os.path.join(OUT, "lesson134.png"))


def scene135():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (224, 230, 218)), (0.30, (216, 224, 208)), (0.52, (178, 190, 170)), (1.0, (118, 132, 116))])
    sp.ridges(d, 1000, [(860, (136, 152, 132), 42)])
    ground(d, 1000, (156, 166, 140), (128, 140, 118), seed=1351)
    # 松：主干直上，四层枝盖左右错出
    d.line([(1040, 1560), (1032, 860)], fill=(68, 56, 44, 255), width=26)
    random.seed(1353)
    for tier in range(4):
        cy = 980 - tier * 96
        tw = 200 - tier * 34
        d.line([(1034, cy + 30), (1034 - tw, cy - 6)], fill=(68, 56, 44, 255), width=10)
        d.line([(1034, cy + 40), (1034 + tw - 10, cy + 6)], fill=(68, 56, 44, 255), width=10)
        for side in (-1, 1):
            for i in range(16):
                lx = 1034 + side * random.randint(20, tw); ly = cy + random.randint(-14, 26)
                d.ellipse([lx - 26, ly - 12, lx + 26, ly + 12], fill=random.choice([(56, 84, 64), (66, 96, 72), (48, 76, 58)]) + (232,))
    # 石头：一块卧石，人枕其上而眠
    d.ellipse([380, 1340, 760, 1520], fill=(148, 150, 140, 255))
    d.ellipse([400, 1352, 740, 1500], fill=(164, 166, 156, 255))
    # 眠者：倚石而坐睡，头微侧抵石，衣摆铺地（背影，不画正脸）
    d.ellipse([420, 1280, 640, 1480], fill=(152, 154, 144, 255))      # 卧石
    d.ellipse([436, 1290, 626, 1446], fill=(172, 174, 164, 255))
    d.polygon([(470, 1560), (486, 1376), (600, 1370), (618, 1560)], fill=(76, 78, 90, 255))
    d.ellipse([492, 1290, 592, 1376], fill=(52, 48, 46, 255))           # 头（抵石）
    d.ellipse([488, 1272, 596, 1324], fill=(38, 36, 34, 255))           # 发
    d.line([(506, 1360), (582, 1356)], fill=(104, 106, 118, 235), width=6)
    d.polygon([(618, 1500), (760, 1546), (742, 1590), (600, 1560)], fill=(64, 66, 78, 255))  # 衣摆
    sp.caption(d, "答人", "〔唐〕太上隐者", ["偶来松树下，", "高枕石头眠。", "山中无历日，", "寒尽不知年。"],
               note="松石 · 无历日", ink=(44, 52, 42), sub=(84, 92, 82), rule=(128, 136, 122))
    return sp.save(img, os.path.join(OUT, "lesson135.png"))


def montage(paths, out):
    thumbs = [Image.open(p).resize((336, 449)) for p in paths]
    rows = (len(thumbs) + 2) // 3
    sheet = Image.new("RGB", (336 * 3 + 40, 449 * rows + 10 * (rows + 1)), (247, 244, 238))
    for i, t in enumerate(thumbs):
        sheet.paste(t, (10 + (i % 3) * 346, 10 + (i // 3) * 459))
    sheet.save(out)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ps = [f() for f in (scene1, scene2, scene3, scene4, scene5, scene6,
                         scene7, scene8, scene9, scene10, scene11, scene12,
                         scene13, scene14, scene15, scene16, scene17, scene18,
                         scene19, scene20, scene21, scene22, scene23, scene24,
                         scene25, scene26, scene27, scene28, scene29, scene30,
                         scene31, scene32, scene33, scene34, scene35, scene36,
                         scene37, scene38, scene39, scene40, scene41, scene42,
                         scene43, scene44, scene45, scene46, scene47, scene48,
                         scene49, scene50, scene51, scene52, scene53, scene54,
                         scene55, scene56, scene57, scene58, scene59, scene60,
                         scene61, scene62, scene63, scene64, scene65, scene66,
                         scene67, scene68, scene69, scene70, scene71, scene72,
                         scene73, scene74, scene75, scene76, scene77, scene78,
                         scene79, scene80, scene81, scene82, scene83, scene84,
                         scene85, scene86, scene87, scene88, scene89, scene90)]
    print("\n".join(ps))
    print("montage", montage(ps, os.path.join(os.path.dirname(HERE), ".chk", "qjs_figs.png")))



def horse(d, cx, cy, s=1.0, col=(52, 46, 40), dark=(28, 24, 20)):
    """马剪影（侧影，头朝右）：cy 为蹄底。"""
    for lx, dx in ((-48, -6), (-30, -2), (30, 2), (48, 6)):
        d.line([(cx + lx * s, cy - 96 * s), (cx + (lx + dx) * s, cy)], fill=col + (255,), width=max(4, int(8 * s)))
    d.polygon([(cx - 62 * s, cy - 146 * s), (cx - 30 * s, cy - 166 * s), (cx + 26 * s, cy - 164 * s),
               (cx + 56 * s, cy - 140 * s), (cx + 54 * s, cy - 98 * s), (cx + 16 * s, cy - 82 * s),
               (cx - 34 * s, cy - 84 * s), (cx - 64 * s, cy - 104 * s)], fill=col + (255,))   # 躯干
    d.polygon([(cx + 34 * s, cy - 158 * s), (cx + 48 * s, cy - 212 * s), (cx + 74 * s, cy - 216 * s),
               (cx + 66 * s, cy - 150 * s)], fill=col + (255,))                              # 颈
    d.polygon([(cx + 60 * s, cy - 226 * s), (cx + 112 * s, cy - 224 * s), (cx + 114 * s, cy - 202 * s),
               (cx + 66 * s, cy - 198 * s)], fill=col + (255,))                             # 头
    d.polygon([(cx + 62 * s, cy - 226 * s), (cx + 62 * s, cy - 244 * s), (cx + 76 * s, cy - 226 * s)],
              fill=dark + (255,))                                                           # 耳
    d.line([(cx + 52 * s, cy - 210 * s), (cx + 30 * s, cy - 156 * s)], fill=dark + (255,), width=max(3, int(8 * s)))
    d.polygon([(cx - 62 * s, cy - 150 * s), (cx - 92 * s, cy - 72 * s), (cx - 78 * s, cy - 68 * s),
               (cx - 46 * s, cy - 140 * s)], fill=dark + (255,))                             # 尾
    d.ellipse([cx - 26 * s, cy - 160 * s, cx + 18 * s, cy - 136 * s], fill=dark + (190,))

def scene182():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (208, 214, 210)), (0.24, (196, 204, 200)), (0.46, (148, 160, 152)), (1.0, (70, 82, 76))])
    sp.ridges(d, 940, [(760, (152, 164, 158), 36)])
    # 左右崖壁，夹出一线
    d.polygon([(0, 1776), (0, 720), (140, 760), (250, 1020), (286, 1360), (222, 1776)], fill=(96, 108, 100, 255))
    d.polygon([(0, 1776), (0, 790), (104, 826), (186, 1080), (214, 1420), (158, 1776)], fill=(76, 88, 82, 255))
    d.polygon([(1328, 1776), (1328, 560), (1150, 600), (1000, 860), (946, 1180), (994, 1776)], fill=(88, 100, 92, 255))
    d.polygon([(1328, 1776), (1328, 640), (1188, 680), (1076, 920), (1028, 1240), (1068, 1776)], fill=(68, 80, 74, 255))
    random.seed(1822)
    for i in range(18):
        y = 760 + i * 54
        d.line([(random.randint(980, 1070), y), (random.randint(1160, 1328), y + random.randint(-16, 16))],
               fill=(56, 66, 60, 110), width=3)
        d.line([(random.randint(0, 60), y + 26), (random.randint(120, 240), y + random.randint(-12, 12))],
               fill=(62, 72, 66, 100), width=3)
    # 关城：城墙 + 关门 + 关楼
    d.polygon([(430, 1776), (430, 1300), (910, 1300), (910, 1776)], fill=(132, 132, 120, 255))
    for i in range(9):
        x = 436 + i * 54
        d.rectangle([x, 1264, x + 32, 1304], fill=(136, 136, 124, 255))
    for i in range(6):
        d.line([(430, 1352 + i * 70), (910, 1352 + i * 70)], fill=(120, 120, 108, 110), width=2)
    # 门：拱顶门洞
    d.rectangle([604, 1480, 736, 1776], fill=(44, 42, 38, 255))
    d.ellipse([604, 1416, 736, 1544], fill=(44, 42, 38, 255))
    d.rectangle([614, 1484, 726, 1776], fill=(30, 28, 26, 255))
    d.ellipse([614, 1424, 726, 1544], fill=(30, 28, 26, 255))
    d.line([(670, 1430), (670, 1776)], fill=(92, 74, 56, 255), width=5)
    for j in range(6):
        for i in range(4):
            d.ellipse([622 + i * 26, 1490 + j * 46, 636 + i * 26, 1504 + j * 46], fill=(146, 118, 72, 200))
    # 关楼：两层檐
    d.polygon([(524, 1300), (524, 1178), (816, 1178), (816, 1300)], fill=(128, 108, 90, 255))
    d.polygon([(496, 1180), (670, 1112), (844, 1180)], fill=(60, 52, 48, 255))
    d.polygon([(566, 1128), (566, 1062), (774, 1062), (774, 1128)], fill=(138, 116, 96, 255))
    d.polygon([(540, 1064), (670, 1000), (800, 1064)], fill=(52, 46, 44, 255))
    for i in range(4):
        d.line([(600 + i * 46, 1178), (600 + i * 46, 1300)], fill=(94, 76, 60, 255), width=5)
    # 云：三道横云
    for cy, span, a in ((712, 430, 120), (744, 560, 95), (770, 640, 70)):
        d.rectangle([670 - span, cy - 9, 670 + span, cy + 9], fill=(244, 246, 242, a))
        d.ellipse([670 - span, cy - 20, 670 + span, cy + 20], fill=(244, 246, 242, a // 3))
    # 旗与灌木
    d.line([(292, 1560), (292, 940)], fill=(62, 52, 44, 255), width=8)
    d.polygon([(296, 952), (422, 986), (406, 1080), (296, 1048)], fill=(150, 60, 52, 245))
    random.seed(1823)
    for i in range(7):
        bx = 252 + i * 16; by = 1156 + i * 34
        d.ellipse([bx, by, bx + 86, by + 52], fill=(50, 76, 54, 230))
    # 车驾与马
    horse(d, 1060, 1548, s=0.82, col=(54, 48, 42))
    d.polygon([(1120, 1476), (1258, 1476), (1272, 1438), (1132, 1438)], fill=(96, 76, 56, 245))
    d.line([(1062, 1470), (1132, 1452)], fill=(84, 66, 50, 255), width=5)
    sp.caption(d, "幸蜀回至剑门", "〔唐〕玄宗皇帝",
               ["剑阁横云峻，", "銮舆出狩回。", "翠屏千仞合，", "丹嶂五丁开。",
                "灌木萦旗转，", "仙云拂马来。", "乘时方在德，", "嗟尔勒铭才。"],
               note="剑阁 · 勒铭", ink=(40, 44, 40), sub=(84, 88, 82), rule=(148, 144, 126),
               f2size=32, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson182.png"))


def scene183():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 208, 186)), (0.14, (238, 216, 186)), (0.26, (206, 194, 176)), (0.40, (150, 162, 168)), (1.0, (86, 100, 112))])
    # 朝日与霞
    sp.glow(d, 980, 460, 56, layers=8, color=(255, 206, 140), a0=10, a_step=3, grow=22)
    d.ellipse([924, 404, 1036, 516], fill=(246, 176, 122, 240))
    for y, a in ((392, 70), (430, 50), (500, 40)):
        for cx, sp_ in ((420, 300), (760, 260), (1080, 240)):
            d.ellipse([cx - sp_, y - 20, cx + sp_, y + 20], fill=(248, 214, 186, a))
    # 江
    sp.water(d, 700, deep=(96, 118, 130), band=(170, 186, 190, 14), ripple=(196, 206, 206, 34), seed=1831)
    # 梅枝（左）：单枝斜出，素梅
    d.line([(0, 900), (250, 760), (400, 700)], fill=(74, 60, 48, 255), width=14)
    d.line([(130, 830), (210, 700)], fill=(74, 60, 48, 255), width=8)
    random.seed(1832)
    for i in range(26):
        bx = random.randint(20, 420); by = random.randint(680, 870)
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(250, 246, 240, 235))
        d.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=(214, 176, 168, 235))
    # 柳（右）：垂条过江
    d.line([(1130, 860), (1112, 620)], fill=(78, 66, 50, 255), width=16)
    random.seed(1833)
    for i in range(16):
        x0 = 1112 + random.randint(-40, 40)
        d.line([(x0, 640), (x0 + random.randint(-60, 40), 640 + random.randint(120, 300))],
               fill=(132, 156, 78, 220), width=3)
    # 黄鸟
    bird(d, 520, 900, (206, 168, 62), s=1.0)
    bird(d, 620, 830, (206, 168, 62), s=0.85)
    # 绿蘋
    random.seed(1834)
    for i in range(16):
        x = random.randint(120, 1200); y = random.randint(1060, 1660)
        d.ellipse([x - 16, y - 8, x + 16, y + 8], fill=(94, 138, 88, 225))
    sp.caption(d, "和晋陵陆丞早春游望", "〔唐〕杜审言",
               ["独有宦游人，", "偏惊物候新。", "云霞出海曙，", "梅柳渡江春。",
                "淑气催黄鸟，", "晴光转绿蘋。", "忽闻歌古调，", "归思欲沾巾。"],
               note="云霞 · 梅柳", ink=(40, 44, 48), sub=(84, 88, 92), rule=(146, 140, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson183.png"))


def scene184():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (26, 34, 58)), (0.30, (38, 48, 76)), (0.54, (56, 64, 86)), (1.0, (24, 28, 42))])
    sp.stars(d, 700, n=70, seed=1841)
    # 北斗：右上一角，成斗
    stars = [(1000, 150), (1054, 196), (1112, 240), (1178, 276), (1240, 278), (1284, 224), (1310, 168)]
    for i in range(len(stars) - 1):
        d.line([stars[i], stars[i + 1]], fill=(220, 224, 232, 110), width=3)
    for sx, sy in stars:
        sp.glow(d, sx, sy, 4, layers=4, color=(226, 232, 240), a0=12, a_step=4, grow=14)
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(250, 250, 246, 250))
    # 终南山：远山叠
    sp.ridges(d, 980, [(770, (44, 52, 72), 70), (890, (32, 38, 56), 48)])
    for cy, span, a in ((806, 300, 40), (836, 380, 30)):
        d.ellipse([760 - span, cy - 22, 760 + span, cy + 22], fill=(196, 190, 200, a))
    # 金阙：殿与重檐，偏右
    _palace(d, 560, 1120, 1010, roof=(58, 50, 58), wall=(126, 96, 84), dh=1.0)
    _palace(d, 640, 1040, 900, roof=(66, 56, 62), wall=(140, 106, 92), dh=0.84)
    _steps(d, 840, 1000, 1140, 300, 380, col=(118, 106, 102))
    # 树杪玉堂：左前景一株树，梢上一角楼阁
    d.line([(300, 1500), (296, 1130)], fill=(46, 40, 36, 255), width=20)
    random.seed(1842)
    for i in range(70):
        x = 296 + random.randint(-130, 130); y = 1130 + random.randint(-110, 50)
        sp.leaf(d, x, y, random.randint(10, 18), random.choice([(38, 56, 44), (30, 46, 38)]))
    d.line([(150, 1290), (300, 1180)], fill=(46, 40, 36, 255), width=16)
    _palace(d, 196, 372, 1210, roof=(70, 58, 52), wall=(132, 100, 84), dh=0.5)
    _candle(d, 460, 1290, h=110)
    _candle(d, 1050, 1270, h=110)
    sp.caption(d, "蓬莱三殿侍宴奉敕咏终南山", "〔唐〕杜审言",
               ["北斗挂城边，", "南山倚殿前。", "云标金阙回，", "树杪玉堂悬。",
                "半岭通佳气，", "中峰绕瑞烟。", "小臣持献寿，", "长此戴尧天。"],
               note="北斗 · 南山", ink=(230, 228, 216), sub=(198, 196, 184), rule=(186, 158, 96),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson184.png"))

def scene185():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (22, 26, 36)), (0.34, (34, 38, 50)), (0.62, (52, 54, 66)), (1.0, (26, 26, 34))])
    # 窗外：月落高树，银河没入晓天
    d.rectangle([760, 300, 1290, 980], fill=(28, 34, 52, 255))
    for i in range(14):   # 银河斜带
        d.line([(800 + i * 36, 380), (900 + i * 36, 900)], fill=(216, 220, 232, 16), width=10)
    sp.moon(d, 900, 520, 46, halo=6, warm=(230, 226, 206))
    d.line([(1000, 960), (1004, 700)], fill=(36, 30, 26, 255), width=16)
    random.seed(1851)
    for i in range(44):
        x = 1004 + random.randint(-90, 90); y = 720 + random.randint(-60, 200)
        sp.leaf(d, x, y, random.randint(12, 20), random.choice([(30, 42, 38), (22, 34, 32)]))
    # 窗框
    d.rectangle([740, 280, 1310, 1000], outline=(120, 96, 66, 255), width=12)
    d.line([(1024, 280), (1024, 1000)], fill=(120, 96, 66, 255), width=9)
    d.line([(740, 640), (1310, 640)], fill=(120, 96, 66, 255), width=9)
    # 室内：席、金尊、银烛
    d.polygon([(60, 1300), (700, 1260), (740, 1420), (40, 1470)], fill=(70, 48, 40, 255))
    d.line([(60, 1300), (700, 1260)], fill=(104, 74, 56, 255), width=8)
    for bx, by in ((260, 1276), (388, 1266), (516, 1258)):
        d.ellipse([bx - 26, by - 46, bx + 26, by + 6], fill=(198, 158, 62, 240))
        d.ellipse([bx - 26, by - 46, bx + 26, by - 22], fill=(226, 190, 104, 245))
        d.ellipse([bx - 8, by - 50, bx + 8, by - 34], fill=(150, 116, 44, 240))
    _candle(d, 130, 1300, h=190)
    _candle(d, 620, 1300, h=170)
    sp.caption(d, "春夜别友人", "〔唐〕陈子昂",
               ["银烛吐清烟，", "金尊对绮筵。", "离堂思琴瑟，", "别路绕山川。",
                "明月隐高树，", "长河没晓天。", "悠悠洛阳去，", "此会在何年。"],
               note="银烛 · 长河", ink=(232, 226, 210), sub=(200, 194, 178), rule=(190, 158, 94),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson185.png"))


def scene186():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 226, 214)), (0.28, (214, 220, 206)), (0.50, (176, 190, 170)), (1.0, (106, 122, 104))])
    sp.ridges(d, 860, [(700, (170, 184, 168), 46), (820, (140, 156, 142), 28)])
    sp.water(d, 940, deep=(132, 156, 148), band=(186, 200, 192, 16), ripple=(206, 216, 208, 36), seed=1861)
    # 北渚：远洲与烟
    d.ellipse([180, 908, 560, 952], fill=(158, 172, 158, 255))
    for cy, span, a in ((900, 300, 46), (930, 380, 30)):
        d.ellipse([400 - span, cy - 20, 400 + span, cy + 20], fill=(226, 230, 222, a))
    ground(d, 1080, (182, 190, 164), (152, 162, 136), seed=1862)
    # 别业：临青甸
    _palace(d, 780, 1120, 1120, roof=(74, 62, 50), wall=(150, 118, 92), dh=0.86)
    _steps(d, 950, 1110, 1200, 200, 260, col=(176, 170, 154))
    random.seed(1863)
    for i in range(3):
        bx = 1120 + i * 70
        d.line([(bx, 1250), (bx, 1050)], fill=(66, 54, 42, 255), width=14)
        for t in range(4):
            sp.leaf(d, bx + random.randint(-60, 60), 1050 + random.randint(-60, 40), random.randint(14, 22),
                    random.choice([(56, 82, 58), (44, 70, 50)]))
    # 长筵：低案与酒器
    d.polygon([(120, 1400), (620, 1376), (640, 1420), (100, 1444)], fill=(118, 84, 58, 255))
    for bx in (200, 300, 400, 500):
        d.ellipse([bx - 20, 1330, bx + 20, 1372], fill=(204, 168, 96, 240))
    # 侍宴者背影（两人）
    figure(d, 700, 1400, h=150, cloth=(72, 66, 78))
    figure(d, 780, 1420, h=142, cloth=(92, 62, 60))
    # 仙管：凤凰调
    d.line([(660, 1330), (700, 1250)], fill=(148, 132, 96, 255), width=7)
    sp.caption(d, "长宁公主东庄侍宴", "〔唐〕李峤",
               ["别业临青甸，", "鸣銮降紫霄。", "长筵鹓鹭集，", "仙管凤凰调。",
                "树接南山近，", "烟含北渚遥。", "承恩咸已醉，", "恋赏未还镳。"],
               note="别业 · 鸣銮", ink=(42, 46, 40), sub=(84, 88, 82), rule=(148, 142, 124),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson186.png"))


def scene187():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 224, 202)), (0.30, (224, 216, 194)), (0.58, (196, 186, 164)), (1.0, (150, 140, 120))])
    # 书阁：两重檐
    _palace(d, 420, 900, 760, roof=(86, 70, 54), wall=(150, 124, 96), dh=1.0)
    _palace(d, 480, 840, 640, roof=(94, 76, 58), wall=(164, 138, 108), dh=0.78)
    # 东壁：右侧书架格
    d.rectangle([960, 620, 1270, 1300], fill=(112, 84, 60, 255))
    d.rectangle([974, 634, 1256, 1286], fill=(146, 116, 82, 255))
    for i in range(4):
        y = 634 + i * 162
        d.line([(974, y + 162), (1256, y + 162)], fill=(96, 72, 50, 255), width=10)
        random.seed(1870 + i)
        for k in range(9):
            x = 984 + k * 30
            d.rectangle([x, y + 20, x + 22, y + 150], fill=(52, 46, 40, 255))
            d.rectangle([x, y + 20, x + 22, y + 40], fill=random.choice([(150, 96, 66), (110, 118, 132), (140, 130, 92)]))
    # 案与卷
    d.polygon([(180, 1420), (720, 1400), (740, 1480), (160, 1500)], fill=(120, 88, 60, 255))
    d.polygon([(300, 1360), (520, 1352), (528, 1382), (306, 1390)], fill=(238, 232, 214, 245))
    d.ellipse([350, 1300, 420, 1362], fill=(96, 88, 76, 245))
    # 砚与笔
    d.rectangle([560, 1360, 640, 1400], fill=(56, 56, 60, 255))
    d.line([(600, 1360), (640, 1240)], fill=(78, 62, 44, 255), width=6)
    # 星：东壁图书府（窗外一角星）
    random.seed(1877)
    for i in range(26):
        x = random.randint(60, 380); y = random.randint(120, 400)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(250, 244, 220, 235))
    sp.caption(d, "恩赐丽正殿书院赐宴", "〔唐〕张说",
               ["东壁图书府，", "西园翰墨林。", "诵诗闻国政，", "讲易见天心。",
                "位窃和羹重，", "恩叨醉酒深。", "载歌春兴曲，", "情竭为知音。"],
               note="图书 · 翰墨", ink=(52, 42, 32), sub=(98, 84, 66), rule=(158, 128, 84),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson187.png"))


def scene188():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (246, 210, 168)), (0.18, (240, 198, 152)), (0.34, (212, 192, 168)), (0.52, (170, 174, 166)), (1.0, (98, 106, 104))])
    sp.glow(d, 1090, 690, 64, layers=8, color=(255, 202, 132), a0=10, a_step=3, grow=24)
    d.ellipse([1030, 630, 1150, 750], fill=(236, 150, 96, 240))
    sp.ridges(d, 840, [(660, (132, 146, 136), 56), (780, (94, 112, 106), 38)])
    # 东城：城墙与水
    sp.water(d, 900, deep=(120, 142, 150), band=(188, 202, 204, 16), ripple=(208, 216, 216, 34), seed=1881)
    d.polygon([(700, 900), (700, 690), (1328, 690), (1328, 900)], fill=(150, 142, 124, 255))
    for i in range(13):
        x = 712 + i * 48
        d.rectangle([x, 660, x + 30, 700], fill=(154, 146, 128, 255))
    d.polygon([(1000, 900), (1000, 792), (1060, 750), (1120, 792), (1120, 900)], fill=(56, 54, 50, 255))
    for i in range(8):
        d.line([(712, 780 + i * 16), (1320, 778 + i * 16)], fill=(138, 130, 114, 150), width=3)
    ground(d, 1180, (172, 168, 146), (144, 142, 122), seed=1882)
    # 孤蓬：随风滚转的枯蓬
    random.seed(1883)
    d.ellipse([200, 1250, 320, 1370], fill=(150, 130, 96, 80))
    for i in range(30):
        a = random.random() * 6.28; rr = random.randint(18, 58)
        cx0, cy0 = 260, 1310
        d.line([(cx0 + rr * math.cos(a), cy0 + rr * math.sin(a)),
                (cx0 + rr * math.cos(a + 1.1), cy0 + rr * math.sin(a + 1.1))],
               fill=(126, 104, 72, 225), width=3)
    # 班马：两匹，一匹回头长鸣
    horse(d, 620, 1540, s=1.0, col=(58, 50, 44))
    horse(d, 830, 1580, s=0.9, col=(76, 66, 56))
    sp.caption(d, "送友人", "〔唐〕李白",
               ["青山横北郭，", "白水绕东城。", "此地一为别，", "孤蓬万里征。",
                "浮云游子意，", "落日故人情。", "挥手自兹去，", "萧萧班马鸣。"],
               note="青山 · 班马", ink=(44, 40, 36), sub=(90, 84, 76), rule=(156, 138, 110),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson188.png"))

def scene189():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (198, 210, 216)), (0.26, (188, 202, 210)), (0.50, (150, 166, 176)), (1.0, (92, 106, 116))])
    # 右崖：山从人面起
    d.polygon([(1328, 1776), (1328, 300), (1090, 420), (930, 760), (960, 1120), (1040, 1776)], fill=(96, 104, 106, 255))
    d.polygon([(1328, 1776), (1328, 420), (1150, 520), (1030, 820), (1050, 1160), (1110, 1776)], fill=(80, 88, 92, 255))
    # 左崖：低起，留出题款
    d.polygon([(0, 1776), (0, 760), (120, 800), (210, 1080), (240, 1420), (180, 1776)], fill=(102, 110, 112, 255))
    random.seed(1892)
    for i in range(18):
        y = 780 + i * 56
        d.line([(random.randint(960, 1060), y), (random.randint(1160, 1328), y + random.randint(-18, 18))],
               fill=(68, 76, 80, 120), width=3)
    # 春流绕蜀城：崖下一线春水
    d.polygon([(452, 1512), (960, 1492), (960, 1660), (452, 1682)], fill=(128, 152, 158, 255))
    d.polygon([(452, 1512), (960, 1492), (960, 1508), (452, 1530)], fill=(104, 128, 134, 255))
    d.polygon([(452, 1512), (452, 1530), (400, 1560), (452, 1566)], fill=(120, 132, 130, 255))
    random.seed(1894)
    for i in range(6):
        y = 1500 + i * 26
        d.line([(470, y), (952, y - random.randint(0, 8))], fill=(178, 198, 200, 70), width=3)
    tower(d, 1040, 1660, w=110, h=150, wall=(150, 138, 122), roof=(68, 60, 52))
    # 栈道：崖间木栈，斜上
    for i in range(12):
        x0 = 620 + i * 26
        y0 = 1330 - i * 34
        d.line([(x0, y0), (x0 + 30, y0 - 8)], fill=(112, 86, 58, 255), width=9)
        d.line([(x0 + 6, y0), (x0 + 10, y0 + 40)], fill=(92, 70, 48, 255), width=5)
    # 云傍马头生
    for cx, cy, rx, a in ((720, 1180, 200, 74), (790, 1130, 150, 62), (660, 1216, 140, 52)):
        d.ellipse([cx - rx, cy - 32, cx + rx, cy + 32], fill=(240, 242, 242, a))
    # 芳树笼秦栈
    random.seed(1893)
    for i in range(64):
        x = random.randint(560, 900); y = random.randint(980, 1300)
        sp.leaf(d, x, y, random.randint(11, 19), random.choice([(64, 92, 62), (50, 78, 56)]))
    horse(d, 700, 1440, s=0.94, col=(56, 50, 44))
    figure(d, 690, 1320, h=118, cloth=(62, 66, 80))
    sp.caption(d, "送友人入蜀", "〔唐〕李白",
               ["见说蚕丛路，", "崎岖不易行。", "山从人面起，", "云傍马头生。",
                "芳树笼秦栈，", "春流绕蜀城。", "升沉应已定，", "不必问君平。"],
               note="蚕丛 · 秦栈", ink=(42, 46, 48), sub=(86, 90, 92), rule=(146, 146, 136),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson189.png"))

def scene190():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (28, 36, 56)), (0.22, (44, 54, 76)), (0.40, (88, 96, 112)), (0.56, (172, 168, 162)), (1.0, (96, 104, 112))])
    # 海日生残夜：半轮日出
    d.ellipse([860, 660, 1000, 800], fill=(232, 148, 96, 245))
    d.rectangle([860, 730, 1000, 802], fill=(150, 160, 160, 255))
    sp.glow(d, 930, 730, 70, layers=8, color=(250, 186, 130), a0=8, a_step=3, grow=22)
    sp.stars(d, 620, n=40, seed=1901)
    sp.water(d, 730, deep=(72, 88, 102), band=(150, 164, 176, 14), ripple=(180, 194, 200, 34), seed=1902)
    sp.light_path(d, 930, 730, color=(242, 196, 150), n=110, width0=16, grow=1.3, alpha0=60)
    # 北固山：岸石
    d.polygon([(0, 730), (0, 560), (210, 470), (420, 560), (470, 730)], fill=(64, 74, 84, 255))
    d.polygon([(0, 740), (0, 660), (140, 610), (330, 700), (380, 740)], fill=(52, 62, 72, 255))
    # 行舟：一帆悬
    sp.boat(d, 980, 1180, shadow=False)
    d.line([(980, 1180), (978, 900)], fill=(58, 46, 36, 255), width=8)
    d.polygon([(984, 906), (1170, 1120), (984, 1120)], fill=(226, 220, 200, 235))
    d.polygon([(972, 906), (972, 1118), (860, 1118)], fill=(206, 200, 182, 220))
    # 归雁洛阳边
    random.seed(1903)
    for i, (bx, by, s) in enumerate(((300, 300, 1.0), (420, 250, 0.85), (352, 368, 0.78), (520, 300, 0.7))):
        bird(d, bx, by, (58, 62, 70), s=s)
    sp.caption(d, "次北固山下", "〔唐〕王湾",
               ["客路青山外，", "行舟绿水前。", "潮平两岸阔，", "风正一帆悬。",
                "海日生残夜，", "江春入旧年。", "乡书何处达，", "归雁洛阳边。"],
               note="潮平 · 归雁", ink=(228, 230, 228), sub=(196, 198, 196), rule=(186, 164, 108),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson190.png"))


def scene191():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (204, 214, 208)), (0.26, (192, 204, 198)), (0.46, (148, 164, 156)), (1.0, (80, 92, 86))])
    sp.ridges(d, 820, [(660, (152, 166, 158), 52), (780, (116, 134, 126), 34)])
    ground(d, 1080, (152, 164, 146), (120, 134, 118), seed=1911)
    # 别业：门开向南山
    _palace(d, 340, 830, 1080, roof=(70, 58, 46), wall=(150, 118, 90), dh=0.96)
    d.rectangle([520, 900, 690, 1080], fill=(54, 48, 42, 255))
    d.line([(605, 902), (605, 1078)], fill=(96, 78, 60, 255), width=6)
    _steps(d, 605, 1078, 1170, 200, 250, col=(160, 152, 136))
    # 竹覆经冬雪：左侧一丛
    random.seed(1913)
    for i in range(5):
        bx = 96 + i * 54
        tx = bx + 10
        d.line([(bx, 1420), (tx, 860)], fill=(72, 92, 62, 255), width=7)
        for t in range(5):
            y = 900 + t * 96
            d.line([(bx + 2, y), (bx + 8, y)], fill=(50, 66, 44, 255), width=9)
            for sd in (-1, 1):
                for k in range(3):
                    x0 = bx + 4
                    d.line([(x0, y - k * 6), (x0 + sd * random.randint(34, 62), y - 18 - k * 16)],
                           fill=(66, 88, 58, 225), width=4)
        d.line([(tx - 18, 876), (tx + 20, 872)], fill=(240, 244, 242, 235), width=11)
        d.line([(tx - 12, 902), (tx + 14, 899)], fill=(240, 244, 242, 210), width=7)
    # 沣水映园林：池在右前
    d.ellipse([740, 1240, 1230, 1470], fill=(126, 148, 146, 255))
    d.ellipse([752, 1250, 1218, 1460], fill=(148, 170, 166, 255))
    random.seed(1912)
    for i in range(8):
        y = 1272 + i * 24
        d.line([(790, y), (1170, y + random.randint(-6, 6))], fill=(196, 210, 206, 74), width=3)
    _palace(d, 1150, 1330, 1250, roof=(72, 60, 48), wall=(140, 108, 82), dh=0.4)
    # 竹影入池
    random.seed(1914)
    for i in range(22):
        x = random.randint(760, 900); y = random.randint(1300, 1440)
        sp.leaf(d, x, y, 9, (104, 126, 110))
    # 闲坐听春禽：石上闲坐（背影）
    d.ellipse([380, 1420, 610, 1500], fill=(146, 146, 134, 255))
    d.ellipse([392, 1430, 598, 1492], fill=(164, 164, 152, 255))
    figure(d, 500, 1440, h=196, cloth=(64, 62, 74))
    bird(d, 700, 960, (66, 58, 50), s=1.0)
    sp.caption(d, "苏氏别业", "〔唐〕祖咏",
               ["别业居幽处，", "到来生隐心。", "南山当户牖，", "沣水映园林。",
                "竹覆经冬雪，", "庭昏未夕阴。", "寥寥人境外，", "闲坐听春禽。"],
               note="别业 · 春禽", ink=(40, 46, 42), sub=(84, 90, 86), rule=(140, 142, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson191.png"))

def scene192():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (26, 34, 58)), (0.28, (40, 50, 76)), (0.52, (56, 64, 84)), (1.0, (26, 28, 40))])
    sp.stars(d, 700, n=90, seed=1921)
    sp.moon(d, 1080, 250, 42, halo=6, warm=(230, 228, 208))
    # 九霄：高天云
    for cy, span, a in ((300, 320, 34), (350, 380, 26)):
        d.ellipse([1120 - span, cy - 22, 1120 + span, cy + 22], fill=(206, 208, 216, a))
    # 宫墙与掖垣
    d.rectangle([0, 900, 1328, 1180], fill=(112, 64, 56, 255))
    for i in range(18):
        d.line([(i * 76, 960), (i * 76, 1180)], fill=(94, 54, 48, 200), width=3)
    d.polygon([(0, 900), (1328, 888), (1328, 926), (0, 940)], fill=(70, 58, 48, 255))
    # 宫门（金钥）
    d.rectangle([440, 1180, 880, 1600], fill=(84, 72, 60, 255))
    d.rectangle([470, 1206, 850, 1600], fill=(120, 62, 54, 255))
    for i in range(5):
        for j in range(6):
            d.ellipse([492 + i * 76, 1218 + j * 62, 518 + i * 76, 1244 + j * 62], fill=(178, 146, 84, 235))
    d.ellipse([640, 1330, 686, 1392], fill=(196, 164, 96, 240))
    d.ellipse([646, 1336, 680, 1386], fill=(112, 84, 52, 240))
    ground(d, 1600, (58, 56, 52), (40, 40, 38), seed=1922)
    # 花隐掖垣暮：花枝一角
    d.line([(1040, 1600), (1060, 1200), (1130, 1080)], fill=(44, 40, 36, 255), width=12)
    random.seed(1923)
    for i in range(34):
        bx = 1010 + random.randint(-60, 150); by = 1080 + random.randint(-40, 480)
        d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(212, 168, 168, 200))
    # 玉珂：阶下马的暗影
    horse(d, 1080, 1560, s=0.8, col=(44, 42, 46), dark=(30, 30, 34))
    sp.caption(d, "春宿左省", "〔唐〕杜甫",
               ["花隐掖垣暮，", "啾啾栖鸟过。", "星临万户动，", "月傍九霄多。",
                "不寝听金钥，", "因风想玉珂。", "明朝有封事，", "数问夜如何。"],
               note="星临 · 封事", ink=(232, 228, 214), sub=(200, 196, 184), rule=(190, 158, 94),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson192.png"))


def scene193():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (218, 208, 188)), (0.30, (210, 200, 180)), (0.60, (178, 168, 148)), (1.0, (128, 122, 106))])
    # 屋壁与壁画框
    d.rectangle([70, 150, 1258, 1560], fill=(174, 166, 146, 255))
    d.rectangle([130, 230, 1200, 1430], fill=(198, 192, 172, 255))
    d.rectangle([150, 250, 1180, 1410], outline=(116, 102, 78, 255), width=10)
    # 壁画：青天、赤日、石林、江海
    d.rectangle([158, 258, 1172, 900], fill=(204, 214, 208, 255))
    sp.glow(d, 900, 420, 62, layers=6, color=(238, 156, 106), a0=8, a_step=2, grow=18)
    d.ellipse([838, 358, 962, 482], fill=(212, 104, 68, 245))
    random.seed(1931)
    for i in range(7):
        x = 200 + i * 70
        h = random.randint(120, 300)
        d.polygon([(x, 900), (x + 16, 900 - h), (x + 48, 900 - h + 24), (x + 56, 900)],
                  fill=(148, 140, 122, 255))
    d.rectangle([158, 900, 1172, 1400], fill=(148, 172, 176, 255))
    random.seed(1932)
    for i in range(16):
        y = 920 + i * 30
        d.line([(166, y), (1164, y + random.randint(-8, 8))], fill=(196, 212, 212, 100), width=4)
    d.polygon([(158, 900), (1172, 900), (1172, 928), (158, 928)], fill=(124, 144, 148, 255))
    # 禅师：背影跏趺，坐蒲团，侧置禅杖
    d.ellipse([430, 1424, 780, 1506], fill=(126, 102, 76, 245))                                # 蒲团
    d.polygon([(452, 1470), (486, 1318), (536, 1288), (676, 1288), (726, 1318), (760, 1470)],
              fill=(118, 88, 58, 255))                                                          # 僧袍
    d.polygon([(486, 1318), (536, 1288), (676, 1288), (726, 1318), (690, 1340), (522, 1340)],
              fill=(136, 104, 70, 255))                                                         # 肩背
    d.ellipse([556, 1200, 656, 1306], fill=(168, 146, 118, 255))                               # 头（背）
    d.ellipse([544, 1188, 668, 1268], fill=(36, 34, 32, 255))                                   # 发顶
    d.ellipse([600, 1176, 624, 1192], fill=(210, 184, 140, 235))                                # 顶髻
    d.line([(520, 1360), (700, 1352)], fill=(92, 70, 48, 255), width=7)                         # 衣带
    d.polygon([(470, 1466), (748, 1460), (752, 1490), (466, 1496)], fill=(96, 72, 50, 255))     # 衣摆
    d.line([(790, 1560), (800, 1180)], fill=(96, 74, 52, 255), width=10)                        # 禅杖
    d.ellipse([782, 1140, 822, 1192], fill=(176, 144, 90, 245))
    # 香几
    d.polygon([(880, 1560), (1090, 1552), (1100, 1600), (868, 1608)], fill=(112, 84, 58, 255))
    d.ellipse([938, 1490, 1018, 1558], fill=(130, 106, 76, 245))
    random.seed(1933)
    for i in range(3):
        d.line([(978, 1470 - i * 30), (948 + i * 16, 1380 - i * 40)], fill=(206, 206, 206, 60), width=6)
    sp.caption(d, "题玄武禅师屋壁", "〔唐〕杜甫",
               ["何年顾虎头，", "满壁画沧洲。", "赤日石林气，", "青天江海流。",
                "锡飞常近鹤，", "杯渡不惊鸥。", "似得庐山路，", "真随惠远游。"],
               note="壁画 · 沧洲", ink=(46, 42, 36), sub=(92, 86, 76), rule=(152, 132, 100),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson193.png"))


# ===== 卷四 五律 194–205 =====

def scene194():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 220, 214)), (0.24, (204, 212, 206)), (0.46, (162, 176, 164)), (1.0, (96, 110, 100))])
    sp.ridges(d, 900, [(560, (150, 164, 152), 90), (760, (116, 134, 120), 56)])
    # 太乙主峰
    d.polygon([(430, 760), (660, 300), (900, 760)], fill=(96, 114, 100, 255))

    d.polygon([(300, 800), (430, 520), (560, 800)], fill=(110, 128, 112, 255))
    d.polygon([(840, 800), (960, 560), (1080, 800)], fill=(104, 122, 106, 255))
    # 白云回望合：山腰横云
    random.seed(1941)
    for i, cy in enumerate((548, 586, 624)):
        span = 260 + i * 70
        d.rounded_rectangle([660 - span, cy - 12, 660 + span, cy + 12], radius=12,
                            fill=(246, 248, 246, 120))
        d.rounded_rectangle([660 - span + 60, cy - 34, 660 + span - 80, cy - 12], radius=10,
                            fill=(246, 248, 246, 60))
    # 青霭入看无：淡青雾
    d.ellipse([700, 660, 1250, 800], fill=(212, 226, 220, 60))
    ground(d, 1130, (146, 162, 138), (114, 132, 112), seed=1942)
    # 溪水：隔水
    d.polygon([(0, 1300), (1328, 1250), (1328, 1340), (0, 1390)], fill=(132, 156, 158, 255))
    random.seed(1943)
    for i in range(14):
        y = 1300 + i * 7
        d.line([(0, y), (1328, y - 50)], fill=(178, 198, 196, 90), width=3)
    # 樵夫：担柴背影，立水那岸
    figure(d, 828, 1240, h=168, cloth=(70, 66, 58))
    d.line([(772, 1096), (880, 1092)], fill=(96, 76, 54, 255), width=7)      # 柴担
    d.line([(776, 1094), (774, 1140)], fill=(84, 66, 46, 255), width=4)
    d.line([(876, 1092), (878, 1138)], fill=(84, 66, 46, 255), width=4)
    random.seed(1944)
    for k in range(10):
        d.line([(786 + k * 9, 1082), (796 + k * 8, 1116)], fill=(92, 72, 50, 220), width=5)
    # 问路的旅人（此岸，侧影背影）
    figure(d, 420, 1300, h=160, cloth=(58, 64, 78))
    sp.caption(d, "终南山", "〔唐〕王维",
               ["太乙近天都，", "连山到海隅。", "白云回望合，", "青霭入看无。",
                "分野中峰变，", "阴晴众壑殊。", "欲投人处宿，", "隔水问樵夫。"],
               note="太乙 · 樵夫", ink=(40, 44, 42), sub=(84, 88, 84), rule=(140, 142, 128),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson194.png"))


def scene195():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 224, 206)), (0.24, (226, 218, 200)), (0.44, (198, 192, 176)), (1.0, (140, 138, 126))])
    # 五陵烟：远林与雾
    for cy, span, a in ((700, 420, 40), (740, 480, 26)):
        d.ellipse([900 - span, cy - 22, 900 + span, cy + 22], fill=(212, 210, 200, a))
    # 高阁：四重檐
    pagoda(d, 660, 1330, tiers=4, w=250, h=470, wall_c=(154, 124, 94), roof_c=(60, 54, 50))
    d.polygon([(560, 1120), (560, 1260), (760, 1260), (760, 1120)], fill=(128, 100, 76, 255))
    _steps(d, 660, 1250, 1330, 240, 300, col=(176, 170, 156))
    # 万井树：脚下成片的树冠
    random.seed(1951)
    for i in range(70):
        x = random.randint(40, 1290); y = random.randint(1270, 1740)
        r = random.randint(16, 30)
        col = random.choice([(96, 116, 88), (78, 100, 76), (112, 130, 92)])
        d.rectangle([x - 3, y + r * 0.6, x + 3, y + r * 1.6], fill=(74, 62, 48, 235))
        d.ellipse([x - r, y - r, x + r, y + r * 0.8], fill=col)
    # 秦岭低、渭川小：右下窗格
    d.rectangle([930, 980, 1270, 1240], fill=(60, 54, 48, 255))
    d.rectangle([948, 998, 1252, 1224], fill=(206, 212, 206, 255))
    d.polygon([(948, 1150), (1060, 1090), (1180, 1150), (1252, 1120), (1252, 1224), (948, 1224)], fill=(150, 164, 154, 255))
    d.polygon([(948, 1196), (1252, 1196), (1252, 1224), (948, 1224)], fill=(168, 186, 188, 255))
    d.line([(1100, 998), (1100, 1224)], fill=(60, 54, 48, 255), width=8)
    # 香炉一缕
    for i in range(3):
        d.line([(860, 1220 - i * 60), (846 + i * 8, 1170 - i * 60)], fill=(210, 210, 206, 60), width=5)
    sp.caption(d, "登总持阁", "〔唐〕岑参",
               ["高阁逼诸天，", "登临近日边。", "晴开万井树，", "愁看五陵烟。",
                "槛外低秦岭，", "窗中小渭川。", "早知清净理，", "常愿奉金仙。"],
               note="高阁 · 金仙", ink=(44, 40, 34), sub=(90, 84, 74), rule=(152, 132, 100),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson195.png"))


def scene196():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (214, 210, 198)), (0.26, (204, 198, 186)), (0.50, (170, 158, 146)), (1.0, (104, 94, 86))])
    # 宫墙与丹陛
    d.rectangle([0, 760, 1328, 1120], fill=(122, 66, 56, 255))
    for i in range(16):
        d.line([(i * 84, 820), (i * 84, 1120)], fill=(102, 54, 46, 200), width=3)
    d.polygon([(0, 760), (1328, 748), (1328, 792), (0, 806)], fill=(72, 58, 48, 255))
    d.polygon([(300, 1120), (1030, 1120), (940, 1300), (390, 1300)], fill=(176, 74, 58, 255))
    d.polygon([(330, 1140), (1000, 1140), (920, 1290), (410, 1290)], fill=(188, 92, 72, 255))
    for i in range(4):
        d.line([(360 + i * 24, 1160 + i * 40), (980 - i * 20, 1160 + i * 40)], fill=(150, 64, 50, 180), width=4)
    ground(d, 1300, (150, 142, 128), (120, 114, 102), seed=1961)
    # 天仗：旗与戟列
    random.seed(1962)
    for i, fx in enumerate((120, 210, 1120, 1210)):
        d.line([(fx, 1180), (fx, 560)], fill=(74, 62, 48, 255), width=7)
        d.polygon([(fx, 570), (fx + 76, 596), (fx + 66, 676), (fx, 652)], fill=(146, 58, 50, 240))
    # 御香：炉与烟
    d.polygon([(600, 1330), (760, 1330), (742, 1400), (618, 1400)], fill=(150, 116, 72, 255))
    for i in range(4):
        d.line([(676, 1326 - i * 70), (664 + i * 10, 1276 - i * 70)], fill=(232, 232, 226, 80), width=6)
    # 两位官员背影（白发）
    figure(d, 470, 1470, h=220, cloth=(84, 66, 78))
    figure(d, 820, 1470, h=220, cloth=(70, 70, 84))
    d.ellipse([452, 1230, 492, 1270], fill=(226, 222, 214, 245))
    d.ellipse([802, 1230, 842, 1270], fill=(226, 222, 214, 245))
    # 青云飞鸟
    for bx, by, s in ((300, 300, 1.0), (376, 258, 0.8), (980, 280, 0.9)):
        bird(d, bx, by, (70, 74, 82), s=s)
    sp.caption(d, "寄左省杜拾遗", "〔唐〕岑参",
               ["联步趋丹陛，", "分曹限紫微。", "晓随天仗入，", "暮惹御香归。",
                "白发悲花落，", "青云羡鸟飞。", "圣朝无阙事，", "自觉谏书稀。"],
               note="丹陛 · 谏书", ink=(42, 38, 34), sub=(88, 82, 74), rule=(150, 130, 98),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson196.png"))


def scene197():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 220, 204)), (0.26, (218, 212, 196)), (0.48, (180, 178, 164)), (1.0, (110, 112, 104))])
    # 浮云连海岱：远山与云
    sp.ridges(d, 860, [(700, (150, 158, 148), 40)])
    for cy, span, a in ((660, 420, 60), (700, 520, 42)):
        d.ellipse([700 - span, cy - 24, 700 + span, cy + 24], fill=(240, 240, 234, a))
    # 平野
    ground(d, 880, (170, 168, 146), (146, 146, 126), seed=1971)
    d.polygon([(0, 880), (1328, 880), (1328, 960), (0, 960)], fill=(158, 158, 138, 255))
    # 南楼：城楼
    d.polygon([(430, 1300), (430, 1020), (900, 1020), (900, 1300)], fill=(146, 136, 118, 255))
    for i in range(11):
        d.rectangle([434 + i * 44, 986, 462 + i * 44, 1024], fill=(150, 140, 122, 255))
    d.polygon([(380, 1010), (665, 900), (950, 1010)], fill=(62, 54, 48, 255))
    d.polygon([(470, 928), (470, 852), (860, 852), (860, 928)], fill=(158, 128, 98, 255))
    d.polygon([(430, 856), (665, 780), (900, 856)], fill=(56, 50, 46, 255))
    for i in range(4):
        d.line([(520 + i * 96, 856), (520 + i * 96, 928)], fill=(108, 84, 62, 255), width=5)
    # 楼上的背影
    figure(d, 640, 1000, h=110, cloth=(58, 62, 76))
    # 孤嶂秦碑
    d.polygon([(1030, 1300), (1090, 980), (1150, 1300)], fill=(112, 112, 100, 255))
    d.rectangle([1078, 1010, 1106, 1190], fill=(196, 192, 178, 255))
    for i in range(5):
        d.line([(1082, 1030 + i * 32), (1102, 1030 + i * 32)], fill=(126, 122, 110, 220), width=2)
    # 荒城鲁殿（左远）
    d.polygon([(120, 1240), (120, 1080), (330, 1080), (330, 1240)], fill=(140, 130, 112, 255))
    d.polygon([(96, 1086), (225, 1020), (354, 1086)], fill=(74, 64, 56, 255))
    random.seed(1972)
    for i in range(10):
        d.line([(126, 1090 + i * 15), (322, 1088 + i * 15)], fill=(120, 112, 96, 120), width=2)
    sp.caption(d, "登兖州城楼", "〔唐〕杜甫",
               ["东郡趋庭日，", "南楼纵目初。", "浮云连海岱，", "平野入青徐。",
                "孤嶂秦碑在，", "荒城鲁殿余。", "从来多古意，", "临眺独踌躇。"],
               note="海岱 · 秦碑", ink=(42, 40, 34), sub=(88, 84, 74), rule=(150, 132, 100),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson197.png"))


def scene198():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 228, 232)), (0.26, (214, 220, 226)), (0.48, (176, 186, 192)), (1.0, (104, 116, 124))])
    # 三秦：远处城阙
    d.polygon([(0, 880), (0, 720), (300, 720), (300, 880)], fill=(142, 138, 126, 255))
    for i in range(7):
        d.rectangle([10 + i * 42, 690, 40 + i * 42, 724], fill=(146, 142, 130, 255))
    d.polygon([(96, 880), (96, 790), (150, 748), (204, 790), (204, 880)], fill=(60, 56, 50, 255))
    # 风烟望五津：水与烟
    sp.water(d, 900, deep=(126, 146, 152), band=(190, 202, 204, 14), ripple=(210, 218, 218, 30), seed=1981)
    for cy, span, a in ((900, 380, 46), (940, 460, 30)):
        d.ellipse([820 - span, cy - 20, 820 + span, cy + 20], fill=(238, 240, 236, a))
    ground(d, 1200, (168, 166, 146), (140, 138, 118), seed=1982)
    # 歧路：一条岔开的路
    d.polygon([(360, 1776), (520, 1300), (640, 1300), (560, 1776)], fill=(150, 146, 128, 255))
    d.polygon([(560, 1776), (640, 1300), (760, 1300), (860, 1776)], fill=(150, 146, 128, 255))
    # 二人执手（背影）
    figure(d, 600, 1420, h=220, cloth=(64, 68, 82))
    figure(d, 720, 1420, h=220, cloth=(88, 72, 70))
    d.line([(628, 1320), (700, 1316)], fill=(206, 176, 142, 235), width=9)
    # 沾巾：一角巾帕
    d.polygon([(706, 1300), (760, 1288), (772, 1330), (718, 1342)], fill=(240, 238, 232, 235))
    sp.caption(d, "杜少府之任蜀州", "〔唐〕王勃",
               ["城阙辅三秦，", "风烟望五津。", "与君离别意，", "同是宦游人。",
                "海内存知己，", "天涯若比邻。", "无为在歧路，", "儿女共沾巾。"],
               note="知己 · 歧路", ink=(42, 46, 50), sub=(88, 92, 96), rule=(146, 142, 130),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson198.png"))


def scene199():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (206, 208, 200)), (0.24, (198, 200, 192)), (0.46, (150, 156, 148)), (1.0, (84, 90, 86))])
    sp.ridges(d, 820, [(680, (140, 146, 138), 40)])
    ground(d, 1000, (142, 144, 130), (112, 116, 104), seed=1991)
    # 祖帐：连排的军帐
    random.seed(1992)
    for i, (bx, sc) in enumerate(((150, 1.0), (330, 0.86), (990, 0.9), (1160, 0.78))):
        w = int(150 * sc); h = int(120 * sc)
        d.polygon([(bx - w, 1240), (bx, 1240 - h), (bx + w, 1240)], fill=(214, 208, 190, 245))
        d.polygon([(bx - w, 1240), (bx, 1240 - h), (bx + w, 1240)], outline=(150, 142, 124, 255), width=3)
        d.line([(bx, 1240 - h), (bx, 1240)], fill=(150, 142, 124, 200), width=3)
    # 军麾：旗阵
    for i, fx in enumerate((520, 610, 700)):
        d.line([(fx, 1460), (fx, 900)], fill=(68, 58, 46, 255), width=8)
        d.polygon([(fx, 910), (fx + 88, 944), (fx + 78, 1040), (fx, 1012)], fill=(148, 58, 50, 245))
    # 笳：横吹之器
    d.line([(830, 1350), (900, 1320)], fill=(196, 168, 112, 255), width=10)
    d.ellipse([890, 1306, 916, 1332], fill=(216, 190, 136, 255))
    # 秋风落叶
    random.seed(1993)
    for i in range(22):
        x = random.randint(100, 1250); y = random.randint(1000, 1700)
        d.polygon([(x, y), (x + 16, y - 6), (x + 18, y + 8)], fill=(184, 152, 96, 200))
    figure(d, 780, 1500, h=180, cloth=(66, 70, 84))
    sp.caption(d, "送崔融", "〔唐〕杜审言",
               ["君王行出将，", "书记远从征。", "祖帐连河阙，", "军麾动洛城。",
                "旌旗朝朔气，", "笳吹夜边声。", "坐觉烟尘少，", "秋风古北平。"],
               note="祖帐 · 朔气", ink=(40, 44, 42), sub=(86, 90, 88), rule=(142, 140, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson199.png"))


def scene200():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (34, 42, 62)), (0.24, (44, 54, 74)), (0.46, (60, 70, 88)), (1.0, (28, 32, 44))])
    sp.stars(d, 620, n=80, seed=2001)
    sp.ridges(d, 900, [(620, (46, 54, 72), 70), (830, (34, 40, 56), 46)])
    # 帐殿：山间营帐成行
    random.seed(2002)
    for i, (bx, y, sc) in enumerate(((240, 1180, 1.0), (470, 1150, 0.9), (720, 1180, 0.96), (980, 1150, 0.82))):
        w = int(140 * sc); h = int(120 * sc)
        d.polygon([(bx - w, y), (bx, y - h), (bx + w, y)], fill=(206, 198, 176, 245))
        d.line([(bx, y - h - 14), (bx, y)], fill=(120, 100, 78, 255), width=4)
        d.ellipse([bx - 10, y - h - 24, bx + 10, y - h - 4], fill=(236, 190, 110, 245))
    # 夜火杂星：地面火点
    random.seed(2003)
    for i in range(24):
        x = random.randint(120, 1230); y = random.randint(1230, 1480)
        sp.glow(d, x, y, 4, layers=4, color=(250, 190, 120), a0=16, a_step=4, grow=14)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 232, 190, 245))
    # 千旗
    for i in range(7):
        fx = 90 + i * 40
        d.line([(fx, 1300 - i * 6), (fx, 1180 - i * 4)], fill=(40, 36, 32, 255), width=4)
        d.polygon([(fx, 1184 - i * 4), (fx + 30, 1196 - i * 4), (fx + 26, 1232 - i * 4), (fx, 1220 - i * 4)],
                  fill=(132, 56, 48, 240))
    # 山鸣万乘：山影与车驾暗形
    d.polygon([(0, 1776), (0, 1400), (330, 1500), (520, 1776)], fill=(24, 28, 38, 255))
    d.polygon([(1328, 1776), (1328, 1380), (1040, 1500), (900, 1776)], fill=(24, 28, 38, 255))
    sp.caption(d, "扈从登封途中作", "〔唐〕宋之问",
               ["帐殿郁崔嵬，", "仙游实壮哉。", "晓云连幕卷，", "夜火杂星回。",
                "谷暗千旗出，", "山鸣万乘来。", "扈从良可赋，", "终乏掞天才。"],
               note="帐殿 · 万乘", ink=(232, 228, 216), sub=(200, 196, 184), rule=(190, 158, 94),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson200.png"))


def scene201():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (220, 222, 212)), (0.26, (210, 214, 204)), (0.48, (166, 176, 166)), (1.0, (96, 108, 100))])
    sp.ridges(d, 820, [(660, (150, 164, 152), 54), (780, (116, 134, 122), 34)])
    ground(d, 1060, (150, 162, 144), (116, 132, 116), seed=2011)
    # 一峰秀：偏右孤立一峰
    d.polygon([(960, 900), (1070, 520), (1190, 900)], fill=(104, 122, 106, 255))

    # 众壑深：阶前深谷
    d.polygon([(0, 1260), (1328, 1260), (1328, 1400), (0, 1400)], fill=(70, 84, 74, 255))
    for i in range(6):
        d.line([(0, 1276 + i * 20), (1328, 1272 + i * 20)], fill=(58, 72, 62, 200), width=3)
    # 禅房
    d.polygon([(320, 1260), (320, 1010), (700, 1010), (700, 1260)], fill=(120, 106, 84, 255))
    d.polygon([(280, 1014), (510, 916), (740, 1014)], fill=(68, 58, 48, 255))
    d.polygon([(470, 1260), (470, 1110), (560, 1110), (560, 1260)], fill=(52, 46, 40, 255))
    d.rectangle([600, 1070, 668, 1138], fill=(240, 216, 168, 240))
    d.line([(634, 1070), (634, 1138)], fill=(120, 96, 70, 255), width=4)
    d.line([(600, 1104), (668, 1104)], fill=(120, 96, 70, 255), width=4)
    # 莲花池（阶前）
    d.ellipse([760, 1330, 1180, 1470], fill=(126, 148, 146, 255))
    d.ellipse([772, 1340, 1168, 1460], fill=(152, 172, 168, 255))
    random.seed(2012)
    for i in range(6):
        lx = 800 + i * 58; ly = 1400
        d.ellipse([lx - 26, ly - 12, lx + 26, ly + 12], fill=(118, 146, 106, 235))
        d.ellipse([lx - 9, ly - 32, lx + 9, ly - 12], fill=(240, 236, 232, 240))
        d.ellipse([lx - 4, ly - 26, lx + 4, ly - 18], fill=(226, 196, 150, 240))
    # 夕阳与雨脚
    sp.glow(d, 300, 640, 46, layers=6, color=(250, 200, 140), a0=8, a_step=2, grow=18)
    d.ellipse([262, 602, 338, 678], fill=(240, 176, 120, 235))
    random.seed(2013)
    for i in range(30):
        x = random.randint(340, 900); y = random.randint(620, 900)
        d.line([(x, y), (x - 6, y + 30)], fill=(206, 216, 216, 60), width=3)
    sp.caption(d, "题义公禅房", "〔唐〕孟浩然",
               ["义公习禅寂，", "结宇依空林。", "户外一峰秀，", "阶前众壑深。",
                "夕阳连雨足，", "空翠落庭阴。", "看取莲花净，", "方知不染心。"],
               note="禅寂 · 莲花", ink=(40, 44, 40), sub=(84, 88, 84), rule=(140, 140, 126),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson201.png"))


def scene202():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (232, 224, 206)), (0.26, (224, 214, 196)), (0.50, (186, 172, 150)), (1.0, (120, 108, 92))])
    # 案与纸：狂草
    d.polygon([(120, 1300), (760, 1270), (790, 1400), (100, 1436)], fill=(126, 94, 64, 255))
    d.polygon([(160, 1150), (700, 1130), (712, 1300), (170, 1320)], fill=(244, 238, 222, 250))
    random.seed(2021)
    for i in range(5):
        y = 1170 + i * 30
        pts = []
        for k in range(9):
            pts.append((200 + k * 54 + random.randint(-10, 10), y + random.randint(-12, 12)))
        for k in range(len(pts) - 1):
            d.line([pts[k], pts[k + 1]], fill=(38, 36, 34, 200), width=5)
    # 笔与砚
    d.line([(560, 1420), (700, 1372)], fill=(92, 66, 44, 255), width=9)
    d.polygon([(694, 1374), (722, 1360), (710, 1394)], fill=(46, 44, 42, 255))
    d.ellipse([300, 1360, 420, 1420], fill=(52, 52, 56, 255))
    # 醉翁背影：白发、衣襟散
    figure(d, 1070, 1540, h=300, cloth=(104, 84, 66))
    d.ellipse([1016, 1160, 1122, 1262], fill=(60, 56, 52, 255))      # 头
    d.ellipse([1020, 1132, 1118, 1200], fill=(230, 226, 218, 245))   # 白发
    d.polygon([(1036, 1256), (1102, 1256), (1094, 1310), (1044, 1310)], fill=(222, 216, 204, 235))
    d.line([(1020, 1380), (1128, 1372)], fill=(74, 58, 44, 255), width=6)
    # 床头一壶酒
    d.ellipse([880, 1420, 970, 1530], fill=(146, 112, 70, 250))
    d.polygon([(908, 1408), (944, 1408), (938, 1430), (914, 1430)], fill=(120, 92, 58, 255))
    d.ellipse([916, 1420, 934, 1440], fill=(72, 56, 40, 245))
    # 青云与鸟
    bird(d, 1180, 300, (70, 74, 84), s=0.9)
    sp.caption(d, "醉后赠张旭", "〔唐〕高适",
               ["世上漫相识，", "此翁殊不然。", "兴来书自圣，", "醉后语尤颠。",
                "白发老闲事，", "青云在目前。", "床头一壶酒，", "能更几回眠。"],
               note="书圣 · 醉颠", ink=(44, 38, 30), sub=(92, 82, 68), rule=(156, 130, 92),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson202.png"))


def scene203():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (222, 228, 226)), (0.26, (214, 222, 220)), (0.50, (172, 186, 184)), (1.0, (104, 118, 118))])
    sp.ridges(d, 900, [(700, (150, 164, 158), 46), (830, (120, 138, 132), 30)])
    # 北山头
    d.polygon([(880, 900), (1060, 620), (1240, 900)], fill=(110, 128, 122, 255))
    ground(d, 1100, (150, 160, 146), (120, 132, 118), seed=2031)
    # 玉台观：高台之上的宫观
    d.polygon([(240, 1330), (240, 1180), (760, 1180), (760, 1330)], fill=(158, 148, 128, 255))
    _palace(d, 300, 700, 1180, roof=(64, 56, 52), wall=(160, 128, 96), dh=0.9)
    for i in range(6):
        d.line([(260 + i * 84, 1180), (260 + i * 84, 1330)], fill=(136, 126, 108, 255), width=4)
    _steps(d, 500, 1330, 1420, 240, 300, col=(172, 166, 150))
    # 彩云
    for cy, span, a in ((640, 320, 70), (676, 400, 50)):
        d.ellipse([900 - span, cy - 20, 900 + span, cy + 20], fill=(238, 226, 226, a))
    # 笙鹤：一只白鹤掠北山头
    d.ellipse([1040, 660, 1090, 680], fill=(248, 248, 244, 245))
    d.line([(1042, 672), (1020, 660)], fill=(248, 248, 244, 245), width=5)
    d.line([(1042, 674), (1018, 668)], fill=(248, 248, 244, 245), width=5)
    d.polygon([(1086, 664), (1112, 656), (1088, 674)], fill=(240, 238, 230, 245))
    d.line([(1044, 680), (1024, 700)], fill=(236, 234, 226, 240), width=4)
    # 笙：几支竹管
    for i in range(5):
        d.line([(400 + i * 10, 1420), (394 + i * 10, 1520)], fill=(188, 160, 104, 240), width=6)
    d.line([(386, 1470), (444, 1462)], fill=(150, 124, 76, 240), width=5)
    sp.caption(d, "玉台观", "〔唐〕高适",
               ["浩劫因王造，", "平台访古游。", "彩云萧史驻，", "文字鲁恭留。",
                "宫阙通群帝，", "乾坤到十洲。", "人传有笙鹤，", "时过北山头。"],
               note="笙鹤 · 十洲", ink=(40, 46, 46), sub=(86, 92, 92), rule=(140, 142, 132),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson203.png"))


def scene204():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (226, 220, 204)), (0.28, (218, 210, 194)), (0.54, (182, 172, 156)), (1.0, (124, 116, 102))])
    # 展开的画轴：横卷
    d.rectangle([90, 300, 1240, 1120], fill=(238, 232, 214, 255))
    d.rectangle([90, 300, 1240, 340], fill=(120, 96, 70, 255))
    d.rectangle([90, 1080, 1240, 1120], fill=(120, 96, 70, 255))
    d.rectangle([90, 300, 130, 1120], fill=(150, 120, 88, 255))
    d.rectangle([1200, 300, 1240, 1120], fill=(150, 120, 88, 255))
    # 画中：方丈连水
    d.rectangle([132, 342, 1198, 760], fill=(214, 226, 226, 255))
    d.rectangle([132, 760, 1198, 1078], fill=(158, 182, 186, 255))
    random.seed(2041)
    for i in range(12):
        y = 780 + i * 24
        d.line([(140, y), (1190, y + random.randint(-6, 6))], fill=(198, 214, 214, 90), width=3)
    # 画中山：方丈、天台
    d.polygon([(240, 760), (360, 480), (500, 760)], fill=(146, 158, 152, 255))
    d.polygon([(760, 760), (900, 420), (1060, 760)], fill=(132, 146, 140, 255))
    for cy, span, a in ((560, 300, 90), (600, 380, 60)):
        d.ellipse([900 - span, cy - 20, 900 + span, cy + 20], fill=(244, 246, 242, a))
    # 画中舟（范蠡舟偏小）与鹤（王乔）
    d.polygon([(520, 940), (620, 940), (606, 968), (534, 968)], fill=(96, 78, 60, 245))
    d.line([(560, 940), (560, 900)], fill=(96, 78, 60, 245), width=5)
    d.polygon([(562, 906), (612, 924), (562, 936)], fill=(240, 236, 220, 240))
    d.ellipse([930, 840, 966, 854], fill=(250, 250, 246, 245))
    d.line([(966, 846), (992, 838)], fill=(250, 250, 246, 245), width=4)
    # 轴下的案与手（观画）
    d.rectangle([0, 1120, 1328, 1776], fill=(150, 122, 92, 255))
    d.polygon([(0, 1120), (1328, 1120), (1328, 1170), (0, 1170)], fill=(120, 94, 70, 255))
    figure(d, 1150, 1600, h=240, cloth=(58, 62, 76))
    d.ellipse([1080, 1330, 1180, 1370], fill=(206, 176, 142, 245))
    sp.caption(d, "观李固言", "〔唐〕杜甫",
               ["方丈浑连水，", "天台总映云。", "人间长见画，", "老去限空闻。",
                "范蠡舟偏小，", "王乔鹤不群。", "此生随万物，", "何处出尘氛。"],
               note="方丈 · 尘氛", ink=(44, 38, 30), sub=(92, 82, 68), rule=(156, 130, 92),
               f2size=30, gap=42, title_xy=(700, 1200))
    return sp.save(img, os.path.join(OUT, "lesson204.png"))


def scene205():
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (22, 30, 46)), (0.24, (34, 44, 62)), (0.46, (56, 64, 80)), (1.0, (24, 28, 38))])
    sp.stars(d, 600, n=90, seed=2051)
    sp.moon(d, 1040, 240, 46, halo=6, warm=(232, 230, 210))
    # 星垂平野阔
    sp.ridges(d, 780, [(640, (44, 52, 68), 34)])
    sp.water(d, 780, deep=(30, 40, 54), band=(92, 108, 124, 12), ripple=(122, 138, 152, 26), seed=2052)
    sp.light_path(d, 1040, 780, color=(232, 228, 200), n=110, width0=14, grow=1.3, alpha0=54)
    # 细草微风岸（左前景）
    d.polygon([(0, 780), (0, 1300), (300, 1776), (0, 1776)], fill=(30, 36, 44, 255))
    random.seed(2053)
    for i in range(40):
        x = random.randint(0, 260); y = random.randint(820, 1500)
        d.line([(x, y), (x + random.randint(-14, 14), y - random.randint(30, 80))],
               fill=(64, 76, 66, 200), width=3)
    # 危樯独夜舟
    sp.boat(d, 700, 1240, shadow=False)
    d.line([(700, 1240), (698, 850)], fill=(52, 42, 34, 255), width=8)
    for i in range(3):
        d.line([(620 + i * 70, 1240), (640 + i * 70, 1160)], fill=(70, 56, 44, 200), width=3)
    # 月涌大江流：水面光路已画
    # 沙鸥：天地一沙鸥
    d.ellipse([470, 980, 512, 998], fill=(236, 236, 228, 240))
    d.polygon([(512, 988), (534, 982), (512, 996)], fill=(236, 236, 228, 240))
    d.line([(486, 998), (480, 1020)], fill=(226, 226, 218, 220), width=4)
    sp.caption(d, "旅夜书怀", "〔唐〕杜甫",
               ["细草微风岸，", "危樯独夜舟。", "星垂平野阔，", "月涌大江流。",
                "名岂文章著，", "官应老病休。", "飘飘何所似，", "天地一沙鸥。"],
               note="星垂 · 沙鸥", ink=(230, 228, 216), sub=(198, 196, 184), rule=(190, 158, 94),
               f2size=30, gap=42)
    return sp.save(img, os.path.join(OUT, "lesson205.png"))
