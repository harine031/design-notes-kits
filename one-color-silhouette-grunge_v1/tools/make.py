"""ワンカラー影絵グランジの見本 A2・B2・C2 を描く。乱数は固定。
python tools/make.py [A2 B2 C2]  →  examples/out/A2_thumb_skate_fix.png・B2_poster_ride_fix.png・C2_sns_bookmarket_fix.png
"""
import numpy as np
from PIL import Image
import os
from sg import Canvas, S, F_ANTON, F_KILL, ART, OUT
YELLOW = (0xE9, 0xC7, 0x14)

def make_A2():
    """A2：粒を減らしてベタを残す／黒の大きな面／書体を GN-キルゴU に"""
    c = Canvas(1920, 1080, YELLOW, seed=11)
    yy, xx = np.mgrid[0:c.h, 0:c.w]; X, Y = xx / S, yy / S
    # 背景の刷り：巨大な文字。荒らすのは画面の4割の場所だけ、粒は入れない
    top = c.giant('SKATE', -70, -60, 2060, 600)
    bot = c.giant('NIGHT', -40, 560, 2000, 600, flip=True)
    c.paint(c.distress(top | bot, streak=0.16, speck=0, sx=9, patch=0.42, chips=0.10, k=0.4), 2)
    # 太い斜めの帯（黒）
    st = c.stripes(45, on=(26, 120), off=(34, 150))
    reg = ((X > 1420) & (Y < 420)) | ((X < 420) & (Y > 380) & (Y < 700))
    c.paint(c.distress(st & reg & c.blob(70, 0.8), streak=0.10, speck=0, vertical=False, sx=6, patch=0.4, k=0.4), 1)
    c.paint(c.scratches(7, vertical=True, lo=3, hi=7), 1)
    c.glitch(bands=7, hmax=44, dmax=200)
    c.despeckle(60)                                   # 背景の細かい粒を消してベタを残す
    # 黒の大きな面：左下の角から、右を斜めに切る
    mass = c.rough(c.poly([(-10, 668), (1190, 668), (1010, 1090), (-10, 1090)]), r=1.5, k=0.5) | c.brush_band(-200, 640, 1330, 712, fray=0.14)
    c.paint(mass, 1)
    # 荒れは場所を絞って戻す：面の縁の乾いた筋、差し色の一部の粒、斜めの細い線
    dry = c.low(1.5, 90, 0.10) & c.blob(60, 0.38) & mass & ((X > 760) | (Y < 735))
    c.paint(dry, 0)
    grit = c.low(1.3, 1.3, 0.11) & c.blob(34, 0.20)
    c.lab[grit & (c.lab == 2)] = 0
    c.lab[grit & mass & (X > 900)] = 0
    hatch = c.stripes(23, on=(3, 11), off=(9, 30)) & c.poly([(1200, 668), (1380, 668), (1200, 1090), (1020, 1090)]) & c.blob(30, 0.62)
    c.paint(hatch, 1)
    # 影絵（荒らさない）
    c.paint(c.rough(c.silhouette(os.path.join(ART, 'src_skater_silhouette.jpg'), 700, -70, 1250), r=1.0, k=0.3), 1)
    c.paint(c.silhouette(os.path.join(ART, 'src_skater_silhouette.jpg'), 130, 70, 250, mirror=True, rot=12), 1)
    c.paint(c.silhouette(os.path.join(ART, 'src_skater_silhouette.jpg'), 1730, 850, 150, rot=-18), 1)
    c.paint(c.splatter(1190, 930, 120, n=90, rmax=18), 1)
    c.paint(c.splatter(850, 330, 90, n=50, rmax=14), 1)
    c.paint(c.splatter(1560, 610, 110, n=60, rmax=10), 0)
    # 文字（GN-キルゴU）
    m, _ = c.text('夜のスケート会', 70, 742, 168, font=F_KILL, var=None, sx=0.78, name='題'); c.paint(m, 0)
    m, _ = c.text('Night Skate Session vol.7', 76, 934, 40, font=F_KILL, var=None, name='欧文', track=1); c.paint(m, 0)
    m, _ = c.text('12.20 SAT 19:00  河川敷パーク', 76, 990, 40, font=F_KILL, var=None, name='日時', track=1); c.paint(m, 0)
    return c, 'A2_thumb_skate_fix.png'

BLUE, GREEN = (0x1E, 0x0A, 0xC0), (0x11, 0xA4, 0x33)

def make_B2():
    """B2（ポスター 1080x1350／色ベタ＋影絵／ウルトラマリン／スクリプトの自転車）"""
    from shapes import bicycle
    c = Canvas(1080, 1350, BLUE, seed=23, ground=2)
    yy, xx = np.mgrid[0:c.h, 0:c.w]; X, Y = xx / S, yy / S
    # 白抜きの巨大な文字（荒らすのは一部だけ）
    c.paint(c.distress(c.giant('RIDE', -30, 30, 1140, 470), streak=0.16, speck=0, sx=9, patch=0.42, chips=0.10, k=0.4), 0)
    # 色ベタの刷りむら：場所を絞った白い筋
    c.paint(c.low(1.5, 90, 0.07) & c.blob(60, 0.30) & (Y > 500), 0)
    # 太い斜めの帯（黒）
    st = c.stripes(-45, on=(26, 110), off=(40, 150))
    c.paint(c.distress(st & (((X < 300) & (Y < 300)) | ((X > 800) & (Y > 520) & (Y < 640))) & c.blob(70, 0.9), streak=0.10, speck=0, vertical=False, sx=6, patch=0.4, k=0.4), 1)
    c.paint(c.scratches(5, vertical=False, lo=3, hi=7), 1)
    c.glitch(bands=7, hmax=40, dmax=160)
    c.despeckle(60)
    # 黒の大きな面：下を全部、上の辺を斜めに
    mass = c.rough(c.poly([(-10, 1016), (1090, 906), (1090, 1360), (-10, 1360)]), r=1.5, k=0.5)
    c.paint(mass, 1)
    dry = c.low(1.5, 90, 0.10) & c.blob(60, 0.36) & mass & ((Y < 1075 - X * 0.1) | (Y > 1300) | (X > 960))
    c.paint(dry, 2)
    grit = c.low(1.3, 1.3, 0.12) & c.blob(34, 0.32)
    c.lab[grit & (c.lab == 2)] = 0
    hatch = c.stripes(84.3, on=(3, 10), off=(8, 26)) & c.poly([(-10, 950), (1090, 840), (1090, 900), (-10, 1010)]) & c.blob(30, 0.6)
    c.paint(hatch, 1)
    # 影絵（荒らさない）
    bike = bicycle()
    c.paint(c.rough(c.silhouette(bike, 60, 250, 720, rot=14), r=1.0, k=0.3), 1)
    c.paint(c.splatter(300, 960, 110, n=80, rmax=18), 1)
    c.paint(c.splatter(880, 560, 90, n=50, rmax=12), 0)
    # 文字（GN-キルゴU）
    m, _ = c.text('朝の自転車通勤ウィーク', 56, 1086, 104, font=F_KILL, var=None, sx=0.78, name='題'); c.paint(m, 0)
    m, _ = c.text('Morning Ride Week', 60, 1218, 38, font=F_KILL, var=None, name='欧文', track=1); c.paint(m, 0)
    m, _ = c.text('12.15 MON - 12.21 SUN', 60, 1270, 38, font=F_KILL, var=None, name='日時', track=1); c.paint(m, 0)
    return c, 'B2_poster_ride_fix.png'

def make_C2():
    """C2（SNS 1080x1080／白地の題字／緑／絵無し）"""
    c = Canvas(1080, 1080, GREEN, seed=37)
    yy, xx = np.mgrid[0:c.h, 0:c.w]; X, Y = xx / S, yy / S
    # 差し色の横帯2本（ベタを残し、荒らすのは一部）
    bands = c.rect(-10, 190, 1090, 330) | c.rect(-10, 545, 1090, 685)
    c.paint(c.distress(bands, streak=0.14, speck=0, vertical=False, sx=7, patch=0.40, chips=0.06, k=0.5), 2)
    # 太い斜めの帯：右上は差し色、左上は黒の角
    st = c.stripes(45, on=(22, 70), off=(26, 80))
    c.paint(st & (X > 700) & (Y < 150) & c.blob(60, 0.85), 2)
    c.paint(c.rough(c.poly([(-10, -10), (330, -10), (200, 120), (-10, 120)]), r=1.5, k=0.5), 1)
    c.paint(c.scratches(6, vertical=True, lo=3, hi=7), 1)
    c.glitch(bands=5, hmax=30, dmax=120, y0=0, y1=180)
    # 題字（黒、2段）。欠けは一部だけ
    t1 = c.giant('BOOK', 70, 150, 940, 330)
    t2 = c.giant('MARKET', 70, 500, 940, 250)
    c.paint(c.distress(t1 | t2, streak=0.10, speck=0, sx=8, patch=0.35, chips=0.07, k=0.4), 1)
    c.despeckle(60)
    # 黒の大きな面：下を全部、上の辺を斜めに
    mass = c.rough(c.poly([(-10, 950), (1090, 880), (1090, 1090), (-10, 1090)]), r=1.5, k=0.5)
    c.paint(mass, 1)
    c.paint(c.low(1.5, 90, 0.10) & c.blob(60, 0.36) & mass & ((Y < 985 - X * 0.065) | (X > 900)), 0)
    hatch = c.stripes(86.4, on=(3, 10), off=(8, 26)) & c.poly([(380, 885), (1090, 838), (1090, 878), (380, 925)]) & c.blob(30, 0.6)
    c.paint(hatch, 1)
    grit = c.low(1.3, 1.3, 0.12) & c.blob(34, 0.30)
    c.lab[grit & (c.lab == 2)] = 0
    c.lab[grit & (c.lab == 1) & (Y < 760)] = 0
    st2 = c.stripes(-45, on=(20, 60), off=(26, 70))
    c.paint(c.rough(st2 & (X > 640) & (Y > 715) & (Y < 870) & c.blob(60, 0.85), r=1.2, k=0.4), 1)
    c.paint(c.splatter(820, 820, 100, n=80, rmax=18), 1)
    c.paint(c.splatter(180, 420, 80, n=40, rmax=12), 1)
    # 和文の題（差し色）と、黒い面の小さな文字（GN-キルゴU）
    m, _ = c.text('古本市', 70, 765, 150, font=F_KILL, var=None, sx=0.82, name='題'); c.paint(m, 2)
    m, _ = c.text('12.20 SAT 10:00-16:00  駅前ひろば', 70, 1000, 40, font=F_KILL, var=None, name='日時', track=1); c.paint(m, 0)
    return c, 'C2_sns_bookmarket_fix.png'

if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or ['A2', 'B2', 'C2']):
        c, fn = globals()['make_' + k]()
        c.render(os.path.join(OUT, fn))
        print(fn, '枠の点検:', c.check_boxes() or '問題なし', '／文字の下地（黒の割合）:', c.text_contrast())
