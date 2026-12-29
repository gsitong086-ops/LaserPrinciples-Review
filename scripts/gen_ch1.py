# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- ch1 两能级系统能级图 ----------
def fig_two_levels():
    W, H = 860, 520
    img, d = new_canvas(W, H)
    title_bar(d, W, "两能级系统能级图（原创绘制）", "E₂ 激发态 · E₁ 基态 · 跃迁满足 hν = E₂ − E₁")
    x1, x2 = 180, 680
    y2, y1 = 150, 380
    hline(d, x1, x2, y2, BLUE, 5)
    hline(d, x1, x2, y1, BLUE, 5)
    text(d, (x2 + 30, y2), "E₂（激发态）", size=22, bold=True, color=BLUE)
    text(d, (x2 + 30, y1), "E₁（基态）", size=22, bold=True, color=BLUE)
    # 能量差标注
    d.line([120, y2, 120, y1], fill=GRAY, width=2)
    text(d, (96, (y2 + y1) // 2), "ΔE", size=20, color=GRAY, anchor="rm")
    text(d, (150, y2 - 30), "hν = E₂−E₁", size=18, color=RED)
    # 受激吸收（向上）
    arrow(d, 300, y1 - 8, 300, y2 + 8, RED, 3, 14)
    text(d, (300, y1 + 28), "受激吸收：吸收光子 hν", size=18, color=RED, anchor="ma")
    # 自发辐射（向下，虚线感）
    arrow(d, 450, y2 - 8, 450, y1 + 8, ORANGE, 3, 14)
    text(d, (450, y2 - 30), "自发辐射：光子随机", size=18, color=ORANGE, anchor="ma")
    # 受激辐射（向下）
    arrow(d, 590, y2 - 8, 590, y1 + 8, GREEN, 3, 14)
    text(d, (590, y1 + 28), "受激辐射：全同光子", size=18, color=GREEN, anchor="ma")
    save(img, "ch1-two-levels.png", OUT)

# ---------- ch1 粒子数反转示意 ----------
def fig_inversion():
    W, H = 900, 500
    img, d = new_canvas(W, H)
    title_bar(d, W, "粒子数反转示意图（原创绘制）", "热平衡 n₂/g₂ < n₁/g₁ 表现为吸收；泵浦后反转 n₂/g₂ > n₁/g₁ 表现为增益")
    # 左：热平衡
    text(d, (225, 90), "热平衡（吸收介质）", size=22, bold=True, anchor="ma", color=INK)
    # 柱：n1 高 n2 低
    d.rectangle([150, 300, 210, 400], fill=BLUE, outline=BLUE)
    d.rectangle([240, 360, 300, 400], fill=ORANGE, outline=ORANGE)
    text(d, (180, 420), "n₁", size=20, bold=True, color=BLUE, anchor="ma")
    text(d, (270, 420), "n₂", size=20, bold=True, color=ORANGE, anchor="ma")
    text(d, (225, 250), "n₁ >> n₂", size=20, anchor="ma", color=GRAY)
    text(d, (225, 150), "光通过 → 被吸收减弱", size=18, anchor="ma", color=RED)
    # 分隔
    d.line([450, 100, 450, 440], fill=LIGHT, width=3)
    # 右：反转
    text(d, (675, 90), "粒子数反转（增益介质）", size=22, bold=True, anchor="ma", color=INK)
    d.rectangle([600, 360, 660, 400], fill=BLUE, outline=BLUE)
    d.rectangle([690, 300, 750, 400], fill=ORANGE, outline=ORANGE)
    text(d, (630, 420), "n₁", size=20, bold=True, color=BLUE, anchor="ma")
    text(d, (720, 420), "n₂", size=20, bold=True, color=ORANGE, anchor="ma")
    text(d, (675, 250), "n₂ > n₁（按简并度折算）", size=20, anchor="ma", color=GRAY)
    text(d, (675, 150), "光通过 → 受激辐射放大", size=18, anchor="ma", color=GREEN)
    save(img, "ch1-inversion.png", OUT)

# ---------- ch1 光与物质相互作用总图 ----------
def fig_light_matter():
    W, H = 960, 480
    img, d = new_canvas(W, H)
    title_bar(d, W, "光与物质相互作用三过程总图（原创绘制）")
    cols = [
        ("自发辐射", ORANGE, "E₂ 原子无外场\n自发落到 E₁", "光子频率/相位/偏振/方向随机\n非相干光", "A₂₁"),
        ("受激辐射", GREEN, "外来光子 hν 诱发\nE₂ → E₁", "出射与入射全同光子\n一个进、两个出 → 放大", "B₂₁"),
        ("受激吸收", RED, "E₁ 原子吸收 hν\nE₁ → E₂", "光子被吃掉\n光强减弱", "B₁₂"),
    ]
    cw = 280
    for i, (name, col, p1, p2, coef) in enumerate(cols):
        cx = 60 + i * 300
        d.rectangle([cx, 110, cx + cw, 400], outline=col, width=3, fill="#f9fafb")
        text(d, (cx + cw // 2, 135), name, size=22, bold=True, color=col, anchor="ma")
        # 小能级
        hline(d, cx + 60, cx + cw - 60, 200, BLUE, 4)
        hline(d, cx + 60, cx + cw - 60, 290, BLUE, 4)
        text(d, (cx + cw - 50, 195), "E₂", size=16, color=BLUE)
        text(d, (cx + cw - 50, 285), "E₁", size=16, color=BLUE)
        if name == "自发辐射":
            arrow(d, cx + cw // 2, 205, cx + cw // 2, 285, col, 3, 12)
        elif name == "受激辐射":
            arrow(d, cx + cw // 2, 205, cx + cw // 2, 285, col, 3, 12)
        else:
            arrow(d, cx + cw // 2, 285, cx + cw // 2, 205, col, 3, 12)
        text(d, (cx + cw // 2, 330), p1, size=16, color=INK, anchor="ma")
        text(d, (cx + cw // 2, 370), p2, size=15, color=GRAY, anchor="ma")
        text(d, (cx + 24, 160), coef, size=18, bold=True, color=col)
    save(img, "ch1-light-matter.png", OUT)

fig_two_levels()
fig_inversion()
fig_light_matter()
