# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- ch2 激光器基本结构 ----------
def fig_laser_structure():
    W, H = 920, 430
    img, d = new_canvas(W, H)
    title_bar(d, W, "激光器基本结构图（原创绘制）", "泵浦源激励增益介质；两反射镜构成谐振腔提供正反馈与选模")
    # 增益介质棒
    d.rectangle([300, 170, 620, 260], fill=FILL, outline=BLUE, width=3)
    text(d, (460, 215), "增益介质（工作物质）", size=20, bold=True, color=BLUE, anchor="ma")
    # 全反镜（左）
    d.rectangle([270, 140, 286, 290], fill=INK)
    text(d, (278, 120), "全反射镜", size=18, color=INK, anchor="ma")
    # 输出镜（右）
    d.rectangle([634, 140, 650, 290], fill=GRAY)
    text(d, (642, 120), "部分透射输出镜", size=18, color=INK, anchor="ma")
    # 泵浦源
    d.rectangle([360, 320, 560, 380], outline=ORANGE, width=3)
    text(d, (460, 350), "泵浦源（光泵浦/放电泵浦）", size=18, bold=True, color=ORANGE, anchor="ma")
    arrow(d, 460, 318, 460, 262, ORANGE, 3, 12)
    # 腔内往返光线
    arrow(d, 290, 215, 630, 215, RED, 3, 12)
    arrow(d, 630, 235, 290, 235, RED, 3, 12)
    text(d, (460, 150), "腔内往复振荡（正反馈）", size=16, color=RED, anchor="ma")
    # 输出激光
    arrow(d, 652, 215, 850, 215, GREEN, 4, 16)
    text(d, (750, 185), "输出激光", size=20, bold=True, color=GREEN, anchor="ma")
    text(d, (150, 215), "谐振腔", size=18, color=GRAY, anchor="ma")
    save(img, "ch2-laser-structure.png", OUT)

# ---------- ch2 平面腔 vs 球面腔对比 ----------
def fig_planar_spherical():
    W, H = 940, 430
    img, d = new_canvas(W, H)
    title_bar(d, W, "平面腔与球面腔对比图（原创绘制）")
    # 左：平面平行腔
    text(d, (230, 90), "平面平行腔（平-平腔）", size=21, bold=True, anchor="ma")
    d.rectangle([90, 150, 102, 300], fill=INK)
    d.rectangle([358, 150, 370, 300], fill=INK)
    text(d, (96, 320), "平面镜", size=15, anchor="ma")
    text(d, (364, 320), "平面镜", size=15, anchor="ma")
    # 光线斜逸出
    arrow(d, 110, 225, 350, 190, GRAY, 2, 10)
    arrow(d, 110, 250, 350, 290, GRAY, 2, 10)
    text(d, (230, 150), "平行镜面，略微偏斜的光易逸出", size=15, color=GRAY, anchor="ma")
    text(d, (230, 360), "对准要求高，损耗大", size=16, color=RED, anchor="ma")
    # 分隔
    d.line([470, 100, 470, 380], fill=LIGHT, width=3)
    # 右：球面共焦腔
    text(d, (700, 90), "球面腔（共焦/共心腔）", size=21, bold=True, anchor="ma")
    d.arc([560, 150, 620, 300], -90, 90, fill=INK, width=6)
    d.arc([780, 150, 840, 300], 90, 270, fill=INK, width=6)
    text(d, (590, 320), "球面镜", size=15, anchor="ma")
    text(d, (810, 320), "球面镜", size=15, anchor="ma")
    # 被约束的光线
    arrow(d, 620, 220, 780, 200, GREEN, 2, 10)
    arrow(d, 780, 250, 620, 275, GREEN, 2, 10)
    text(d, (700, 150), "球面镜对傍轴光线有会聚约束", size=15, color=GRAY, anchor="ma")
    text(d, (700, 360), "光线不易横向逸出，较稳定", size=16, color=GREEN, anchor="ma")
    save(img, "ch2-planar-spherical.png", OUT)

# ---------- ch2 三能级 vs 四能级工作过程对比 ----------
def fig_level_process():
    W, H = 960, 500
    img, d = new_canvas(W, H)
    title_bar(d, W, "三能级与四能级工作过程对比图（原创绘制）")
    # 左：三能级
    text(d, (230, 90), "三能级系统", size=21, bold=True, anchor="ma", color=BLUE)
    # E3 泵浦 / E2 上能级 / E1 基态下能级
    y3, y2, y1 = 150, 250, 380
    hline(d, 110, 350, y3, BLUE, 4); text(d, (360, y3-8), "E3 泵浦带", size=16, color=BLUE)
    hline(d, 110, 350, y2, BLUE, 4); text(d, (360, y2-8), "E2 激光上能级", size=16, color=BLUE)
    hline(d, 110, 350, y1, BLUE, 4); text(d, (360, y1-8), "E1 基态（下能级）", size=16, color=BLUE)
    arrow(d, 160, y1, 160, y3, ORANGE, 3, 12)  # 泵浦
    text(d, (120, 200), "泵浦", size=15, color=ORANGE)
    arrow(d, 230, y3, 230, y2, GRAY, 2, 10)    # 弛豫
    arrow(d, 300, y2, 300, y1, GREEN, 3, 12)   # 激光跃迁
    text(d, (300, y2-30), "激光跃迁", size=15, color=GREEN)
    text(d, (230, 430), "下能级为基态，排空难、阈值高", size=15, color=RED, anchor="ma")
    # 分隔
    d.line([480, 100, 480, 460], fill=LIGHT, width=3)
    # 右：四能级
    text(d, (710, 90), "四能级系统", size=21, bold=True, anchor="ma", color=BLUE)
    y0, y1b, y2b, y3b = 400, 330, 230, 150
    hline(d, 590, 830, y0, BLUE, 4); text(d, (840, y0-8), "E0 基态", size=16, color=BLUE)
    hline(d, 590, 830, y1b, BLUE, 4); text(d, (840, y1b-8), "E1 激光下能级", size=16, color=BLUE)
    hline(d, 590, 830, y2b, BLUE, 4); text(d, (840, y2b-8), "E2 激光上能级", size=16, color=BLUE)
    hline(d, 590, 830, y3b, BLUE, 4); text(d, (840, y3b-8), "E3 泵浦带", size=16, color=BLUE)
    arrow(d, 640, y0, 640, y3b, ORANGE, 3, 12)
    text(d, (600, 200), "泵浦", size=15, color=ORANGE)
    arrow(d, 700, y3b, 700, y2b, GRAY, 2, 10)
    arrow(d, 760, y2b, 760, y1b, GREEN, 3, 12)
    text(d, (760, y2b-30), "激光跃迁", size=15, color=GREEN)
    arrow(d, 800, y1b, 800, y0, GRAY, 2, 10)
    text(d, (710, 430), "下能级远离基态且排空快、阈值低", size=15, color=GREEN, anchor="ma")
    save(img, "ch2-level-process.png", OUT)

fig_laser_structure()
fig_planar_spherical()
fig_level_process()
