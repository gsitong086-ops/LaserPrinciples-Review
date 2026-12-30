# -*- coding: utf-8 -*-
"""作业辅助示意图（原创绘制，公共仓库使用）。与老师/课件原图区分标注。"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *
import math

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- 作业4：输出功率随输出镜透射率变化（最佳透射率） ----------
def fig_hw4_power_trans():
    W, H = 900, 470
    img, d = new_canvas(W, H)
    title_bar(d, W, "作业4 辅助示意图：输出功率随输出镜透射率 T 的变化（原创绘制）",
              "T 过小有用输出少；T 过大反馈变弱、损耗上升；峰值处为最佳透射率 T_opt")
    # 坐标轴
    ox, oy = 130, 380
    axis(d, ox, oy, 820, oy, INK, 2)   # x 轴 T
    axis(d, ox, oy, ox, 90, INK, 2)    # y 轴 P
    text(d, (830, 395), "T（透射率）", size=18, color=INK, anchor="la")
    text(d, (ox-6, 70), "P（输出功率）", size=18, color=INK, anchor="la")
    # 定性隆起曲线：P(T) ∝ (T/Topt)·exp(1−T/Topt)，T=0 时为 0，峰值在 T=Topt
    Topt = 0.28
    Peak = 1.0
    def P(T):
        if T <= 0: return 0
        return Peak * (T/Topt) * math.exp(1 - T/Topt)
    pts = []
    for i in range(0, 71):
        T = i/100
        pts.append((ox + T*1000, oy - P(T)*230))
    d.line(pts, fill=BLUE, width=4)
    # 峰值点
    px, py = ox + Topt*1000, oy - Peak*230
    d.ellipse([px-8, py-8, px+8, py+8], fill=RED)
    d.line([px, py, px, oy], fill=RED, width=2)
    d.line([ox, py, px, py], fill=RED, width=2)
    text(d, (px, oy+22), "T_opt", size=18, bold=True, color=RED, anchor="ma")
    text(d, (ox-12, py-6), "P_max", size=16, bold=True, color=RED, anchor="ra")
    text(d, (ox+20, oy-50), "T→0：腔内光强高但有用输出少", size=14, color=GRAY)
    text(d, (px+130, py+70), "T 过大：损耗上升、反馈变弱", size=14, color=GRAY)
    text(d, (ox, 425), "辅助示意图：依据输出功率随耦合透射率先增后减的规律定性绘制，非老师原图", size=13, color=GRAY)
    save(img, "hw4-power-transmittance.png", OUT)

# ---------- 作业6：高斯光束经薄透镜 ABCD 传输几何 ----------
def fig_hw6_lens_abcd():
    W, H = 980, 460
    img, d = new_canvas(W, H)
    title_bar(d, W, "作业6 辅助示意图：高斯光束经薄透镜系统的传输几何（原创绘制）",
              "束腰 w₀ 在透镜前 z 处；经焦距 f 薄透镜后继续传播 L；q 参数按 ABCD 矩阵传输")
    # 光轴
    axis(d, 90, 230, 900, 230, GRAY, 2)
    # 束腰（左）
    wx = 230
    d.line([wx, 170, wx, 290], fill=BLUE, width=3)
    text(d, (wx, 150), "束腰 w₀", size=17, bold=True, color=BLUE, anchor="ma")
    # 透镜（中）
    lx = 520
    d.line([lx, 150, lx, 310], fill=INK, width=5)
    text(d, (lx, 130), "薄透镜 f=100 mm", size=17, bold=True, color=INK, anchor="ma")
    # 右端输出截面
    rx = 800
    d.line([rx, 180, rx, 280], fill=GREEN, width=3)
    text(d, (rx, 160), "输出端 w₂, R₂", size=17, bold=True, color=GREEN, anchor="ma")
    # 距离标注 z（束腰→透镜）
    d.line([wx, 330, lx, 330], fill=ORANGE, width=2)
    arrow(d, wx, 330, lx, 330, ORANGE, 2, 8); arrow(d, lx, 330, wx, 330, ORANGE, 2, 8)
    text(d, ((wx+lx)/2, 345), "z=200 mm", size=16, color=ORANGE, anchor="ma")
    # 距离 L（透镜→输出）
    d.line([lx, 360, rx, 360], fill=ORANGE, width=2)
    arrow(d, lx, 360, rx, 360, ORANGE, 2, 8); arrow(d, rx, 360, lx, 360, ORANGE, 2, 8)
    text(d, ((lx+rx)/2, 375), "L=150 mm", size=16, color=ORANGE, anchor="ma")
    # 光束包络（左：发散；透镜后会聚再发散）
    d.line([wx, 195, lx, 180, rx, 200], fill=BLUE, width=2)
    d.line([wx, 265, lx, 280, rx, 260], fill=BLUE, width=2)
    text(d, (150, 210), "q₁", size=16, color=BLUE)
    text(d, (650, 205), "q₂", size=16, color=GREEN)
    text(d, (90, 415), "辅助示意图：几何关系按题干参数定性绘制；q₂=(Aq₁+B)/(Cq₁+D)，非老师原图", size=13, color=GRAY)
    save(img, "hw6-lens-abcd.png", OUT)

fig_hw4_power_trans()
fig_hw6_lens_abcd()
