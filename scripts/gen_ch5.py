# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- ch5 He-Ne 结构及光路 ----------
def fig_he_ne_optical():
    W, H = 920, 400
    img, d = new_canvas(W, H)
    title_bar(d, W, "He-Ne 激光器结构及光路图（原创绘制）", "放电管内 He-Ne 混合气体放电激励；两端布儒斯特窗与反射镜构成谐振腔")
    # 放电管
    d.rectangle([180, 170, 700, 250], fill=FILL, outline=BLUE, width=3)
    text(d, (440, 210), "放电管（He-Ne 混合气体）", size=19, bold=True, color=BLUE, anchor="ma")
    # 电极
    d.rectangle([150, 180, 172, 240], fill=INK)
    d.rectangle([708, 180, 730, 240], fill=INK)
    text(d, (161, 260), "电极", size=14, anchor="ma")
    text(d, (719, 260), "电极", size=14, anchor="ma")
    # 布儒斯特窗
    d.line([196, 170, 196, 250], fill=ORANGE, width=3)
    d.line([684, 170, 684, 250], fill=ORANGE, width=3)
    # 谐振腔镜
    d.rectangle([110, 150, 122, 270], fill=INK)
    d.rectangle([758, 150, 770, 270], fill=GRAY)
    text(d, (116, 290), "全反镜", size=15, anchor="ma")
    text(d, (764, 290), "输出镜", size=15, anchor="ma")
    # 光路
    arrow(d, 124, 210, 756, 210, GREEN, 3, 12)
    arrow(d, 756, 225, 124, 225, RED, 2, 10)
    # 输出
    arrow(d, 772, 210, 870, 210, GREEN, 4, 14)
    text(d, (830, 180), "输出激光", size=18, bold=True, color=GREEN, anchor="ma")
    text(d, (440, 330), "布儒斯特窗提供偏振选择；谐振腔约束轴向振荡，输出线偏振激光", size=15, color=GRAY, anchor="ma")
    save(img, "ch5-he-ne-optical.png", OUT)

# ---------- ch5 PN 结载流子复合 ----------
def fig_pn_recombination():
    W, H = 900, 400
    img, d = new_canvas(W, H)
    title_bar(d, W, "PN 结载流子复合示意图（原创绘制）", "正向注入下电子与空穴在有源区复合，以光子 hν 形式释放能量")
    # P 区 / 结区 / N 区
    d.rectangle([120, 130, 380, 300], fill="#fef2f2", outline=BLUE, width=2)
    d.rectangle([380, 130, 520, 300], fill=FILL, outline=RED, width=2)
    d.rectangle([520, 130, 780, 300], fill="#f0fdf4", outline=BLUE, width=2)
    text(d, (250, 160), "P 区（空穴多）", size=18, bold=True, color=BLUE, anchor="ma")
    text(d, (450, 160), "有源结区", size=16, bold=True, color=RED, anchor="ma")
    text(d, (650, 160), "N 区（电子多）", size=18, bold=True, color=BLUE, anchor="ma")
    # 空穴（红圈）P区→结区；电子（蓝圈）N区→结区
    for y in (210, 250):
        d.ellipse([200, y-12, 224, y+12], fill=RED)
        d.ellipse([620, y-12, 644, y+12], fill=BLUE)
        arrow(d, 226, y, 400, y, RED, 2, 10)
        arrow(d, 618, y, 500, y, BLUE, 2, 10)
    # 复合发光
    d.ellipse([420, 205, 480, 265], fill=ORANGE)
    text(d, (450, 235), "hν", size=18, bold=True, color="#ffffff", anchor="ma")
    text(d, (450, 340), "电子与空穴复合 → 释放光子（自发辐射/受激辐射）", size=15, color=GRAY, anchor="ma")
    save(img, "ch5-pn-recombination.png", OUT)

# ---------- ch5 半导体激光器谐振腔结构 ----------
def fig_semiconductor_cavity():
    W, H = 900, 400
    img, d = new_canvas(W, H)
    title_bar(d, W, "半导体激光器谐振腔结构图（原创绘制）", "晶片解理面自然形成反射腔面；有源层提供增益，电极注入电流")
    # 芯片条
    d.rectangle([220, 170, 680, 260], fill=FILL, outline=BLUE, width=3)
    # 有源层
    d.rectangle([220, 205, 680, 225], fill=ORANGE, outline=ORANGE)
    text(d, (450, 190), "有源层（增益区）", size=16, bold=True, color=ORANGE, anchor="ma")
    # 解理腔面
    d.line([220, 150, 220, 280], fill=INK, width=5)
    d.line([680, 150, 680, 280], fill=INK, width=5)
    text(d, (220, 300), "解理面（反射腔面）", size=15, color=INK, anchor="ma")
    text(d, (680, 300), "解理面（反射腔面）", size=15, color=INK, anchor="ma")
    # 电极
    d.rectangle([300, 140, 600, 158], fill=GRAY)
    d.rectangle([300, 272, 600, 290], fill=GRAY)
    text(d, (450, 120), "电极（注入电流）", size=15, color=GRAY, anchor="ma")
    # 光振荡
    arrow(d, 222, 215, 678, 215, GREEN, 2, 10)
    arrow(d, 678, 230, 222, 230, RED, 2, 10)
    arrow(d, 682, 215, 800, 215, GREEN, 3, 12)
    text(d, (760, 185), "输出激光", size=17, bold=True, color=GREEN, anchor="ma")
    save(img, "ch5-semiconductor-cavity.png", OUT)

fig_he_ne_optical()
fig_pn_recombination()
fig_semiconductor_cavity()
