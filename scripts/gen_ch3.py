# -*- coding: utf-8 -*-
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- ch3 腰斑与瑞利长度 ----------
def fig_waist_rayleigh():
    W, H = 900, 440
    img, d = new_canvas(W, H)
    title_bar(d, W, "腰斑与瑞利长度示意图（原创绘制）", "w(z)=w0·√[1+(z/zR)²]；束腰 w0 在 z=0，zR 为瑞利长度（准直距离尺度）")
    # 坐标轴
    ax_y = 250
    axis(d, 120, ax_y, 820, ax_y, GRAY, 2)
    text(d, (820, ax_y+24), "z（离束腰距离）", size=16, color=GRAY, anchor="ma")
    text(d, (110, 90), "w(z)", size=16, color=GRAY, anchor="ma")
    # 双曲线上下边
    cx = 470
    pts_up, pts_dn = [], []
    for px in range(140, 810, 6):
        z = (px - cx) / 90.0
        w = 26 * math.sqrt(1 + (z / 2.2) ** 2)
        pts_up.append((px, ax_y - w))
        pts_dn.append((px, ax_y + w))
    for i in range(len(pts_up) - 1):
        d.line([pts_up[i], pts_up[i+1]], fill=BLUE, width=3)
        d.line([pts_dn[i], pts_dn[i+1]], fill=BLUE, width=3)
    # 束腰
    d.line([cx, ax_y-26, cx, ax_y+26], fill=RED, width=4)
    text(d, (cx, ax_y-48), "束腰 w0", size=18, bold=True, color=RED, anchor="ma")
    # zR 标注
    zrx = cx + 198
    d.line([cx, ax_y+40, zrx, ax_y+40], fill=GREEN, width=2)
    d.line([cx, ax_y+34, cx, ax_y+46], fill=GREEN, width=2)
    d.line([zrx, ax_y+34, zrx, ax_y+46], fill=GREEN, width=2)
    text(d, ((cx+zrx)//2, ax_y+62), "zR（瑞利长度）", size=16, color=GREEN, anchor="ma")
    # 轴上 z=±zR 提示
    text(d, (zrx, ax_y+90), "z=zR", size=15, color=GRAY, anchor="ma")
    save(img, "ch3-waist-rayleigh.png", OUT)

# ---------- ch3 基模与高阶横模光斑对比 ----------
def spot(d, cx, cy, kind, label):
    if kind == "00":
        d.ellipse([cx-42, cy-42, cx+42, cy+42], fill=BLUE)
        d.ellipse([cx-26, cy-26, cx+26, cy+26], fill="#60a5fa")
    elif kind == "10":
        d.ellipse([cx-46, cy-30, cx-6, cy+30], fill=BLUE)
        d.ellipse([cx+6, cy-30, cx+46, cy+30], fill=BLUE)
        d.line([cx, cy-34, cx, cy+34], fill="#ffffff", width=4)
    elif kind == "20":
        for dx in (-34, 34):
            d.ellipse([cx+dx-20, cy-30, cx+dx+20, cy+30], fill=BLUE)
        d.line([cx, cy-34, cx, cy+34], fill="#ffffff", width=4)
    text(d, (cx, cy+64), label, size=18, bold=True, color=INK, anchor="ma")

def fig_funda_highorder():
    W, H = 880, 320
    img, d = new_canvas(W, H)
    title_bar(d, W, "基模与高阶横模光斑对比图（原创绘制）")
    spot(d, 170, 160, "00", "TEM00 基模")
    spot(d, 440, 160, "10", "TEM10 高阶模")
    spot(d, 710, 160, "20", "TEM20 高阶模")
    text(d, (440, 270), "基模光斑为对称高斯圆斑；高阶横模出现节线与多瓣结构，光斑尺寸更大", size=15, color=GRAY, anchor="ma")
    save(img, "ch3-funda-highorder.png", OUT)

# ---------- ch3 谐振腔稳定性区域图 ----------
def fig_stability_map():
    W, H = 760, 620
    img, d = new_canvas(W, H)
    title_bar(d, W, "谐振腔稳定性区域图（原创绘制）", "稳定判据 0 < g1·g2 < 1；阴影为稳定区，双曲线 g1g2=1 与坐标轴为界")
    ox, oy = 150, 450
    # 坐标轴
    axis(d, ox, oy, ox+520, oy, GRAY, 2)   # g1 轴
    axis(d, ox, oy, ox, 90, GRAY, 2)       # g2 轴
    text(d, (ox+520, oy+28), "g1", size=18, bold=True, color=GRAY, anchor="ma")
    text(d, (ox-30, 90), "g2", size=18, bold=True, color=GRAY, anchor="ma")
    # 稳定区阴影：第一象限 0<g1<1,0<g2<1 内 g1g2<1；第二象限 g1<0,g2<0 乘积>0 也稳定
    # 第一象限稳定矩形
    d.rectangle([ox, oy-150, ox+150, oy], fill=FILL, outline=BLUE, width=2)
    text(d, (ox+75, oy-180), "稳定区", size=16, bold=True, color=BLUE, anchor="ma")
    # 第二象限稳定三角：g1<0 且 g2<0（左下方）
    d.polygon([(ox, oy), (ox-150, oy), (ox, oy+150)], fill=FILL, outline=BLUE)
    text(d, (ox-90, oy+110), "稳定区", size=15, bold=True, color=BLUE, anchor="ma")
    # 双曲线 g1g2=1 第一象限
    prev = None
    for px in range(ox+30, ox+420, 5):
        g1 = (px - ox) / 150.0
        if g1 <= 0.05: continue
        g2 = 1 / g1
        py = oy - g2 * 150
        if py < 80: py = 80
        if prev: d.line([prev, (px, py)], fill=RED, width=2)
        prev = (px, py)
    text(d, (ox+330, 130), "g1·g2 = 1", size=16, color=RED)
    # 坐标轴标度
    text(d, (ox+150, oy+18), "1", size=14, color=GRAY, anchor="ma")
    text(d, (ox-150, oy+18), "−1", size=14, color=GRAY, anchor="ma")
    text(d, (ox-14, oy-150), "1", size=14, color=GRAY, anchor="rm")
    text(d, (ox-14, oy+150), "−1", size=14, color=GRAY, anchor="rm")
    # 非稳标注
    text(d, (ox+330, 300), "非稳区", size=16, color=GRAY)
    text(d, (ox-120, 300), "非稳区", size=16, color=GRAY)
    save(img, "ch3-stability-map.png", OUT)

fig_waist_rayleigh()
fig_funda_highorder()
fig_stability_map()
