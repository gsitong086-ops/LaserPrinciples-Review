# -*- coding: utf-8 -*-
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from draw_lib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")

# ---------- ch4 声光调制原理 ----------
def fig_acousto():
    W, H = 900, 420
    img, d = new_canvas(W, H)
    title_bar(d, W, "声光调制原理图（原创绘制）", "超声波在声光晶体中形成折射率光栅，入射光发生衍射，衍射光强受超声信号调制")
    # 声光晶体
    d.rectangle([260, 140, 620, 280], fill=FILL, outline=BLUE, width=3)
    text(d, (440, 210), "声光晶体", size=20, bold=True, color=BLUE, anchor="ma")
    # 超声栅（条纹）
    for x in range(280, 610, 24):
        d.line([x, 150, x, 270], fill=LIGHT, width=2)
    # 超声波换能器
    d.rectangle([200, 160, 250, 260], outline=ORANGE, width=3)
    text(d, (225, 290), "超声换能器", size=15, color=ORANGE, anchor="ma")
    arrow(d, 250, 210, 280, 210, ORANGE, 3, 10)
    # 入射光
    arrow(d, 60, 210, 258, 210, RED, 3, 12)
    text(d, (120, 180), "入射光", size=17, color=RED, anchor="ma")
    # 衍射光（0 级 + 1 级）
    arrow(d, 622, 210, 840, 160, GREEN, 3, 12)
    arrow(d, 622, 210, 840, 260, GREEN, 3, 12)
    text(d, (760, 130), "衍射光（被调制）", size=17, color=GREEN, anchor="ma")
    text(d, (440, 340), "超声信号强弱 → 折射率光栅强弱 → 衍射光强随之变化", size=16, color=GRAY, anchor="ma")
    save(img, "ch4-acousto-modulation.png", OUT)

# ---------- ch4 主动 vs 被动调Q对比 ----------
def fig_active_passive():
    W, H = 940, 430
    img, d = new_canvas(W, H)
    title_bar(d, W, "主动调Q与被动调Q对比图（原创绘制）")
    # 左：主动调Q
    d.rectangle([50, 110, 430, 360], outline=BLUE, width=3, fill="#f9fafb")
    text(d, (240, 135), "主动调Q", size=21, bold=True, color=BLUE, anchor="ma")
    text(d, (240, 180), "外部主动控制 Q 值", size=16, color=INK, anchor="ma")
    # 主动器件：电光/声光/转镜
    d.rectangle([120, 215, 360, 260], outline=ORANGE, width=2)
    text(d, (240, 237), "电光 / 声光 / 转镜开关", size=16, color=ORANGE, anchor="ma")
    text(d, (240, 300), "由外部电信号同步控制开关时刻", size=15, color=GRAY, anchor="ma")
    text(d, (240, 335), "重复频率可控，脉冲稳定", size=15, color=GREEN, anchor="ma")
    # 分隔
    d.line([470, 110, 470, 360], fill=LIGHT, width=3)
    # 右：被动调Q
    d.rectangle([510, 110, 890, 360], outline=RED, width=3, fill="#f9fafb")
    text(d, (700, 135), "被动调Q", size=21, bold=True, color=RED, anchor="ma")
    text(d, (700, 180), "腔内插入可饱和吸收体", size=16, color=INK, anchor="ma")
    d.rectangle([580, 215, 820, 260], outline=ORANGE, width=2)
    text(d, (700, 237), "可饱和吸收体（染料/晶体）", size=16, color=ORANGE, anchor="ma")
    text(d, (700, 300), "光强达到阈值后自动漂白通透", size=15, color=GRAY, anchor="ma")
    text(d, (700, 335), "结构简单，无需外部驱动", size=15, color=GREEN, anchor="ma")
    save(img, "ch4-active-passive-q.png", OUT)

# ---------- ch4 连续 vs 脉冲波形 ----------
def fig_cw_pulse():
    W, H = 900, 460
    img, d = new_canvas(W, H)
    title_bar(d, W, "连续激光与脉冲激光波形对比图（原创绘制）", "纵轴：光强；横轴：时间 t")
    # 上图 连续
    text(d, (90, 120), "光强", size=15, color=GRAY)
    axis(d, 120, 130, 820, 130, GRAY, 2)
    text(d, (820, 155), "t", size=16, color=GRAY, anchor="ma")
    # 连续近似水平直线
    d.line([140, 110, 800, 110], fill=BLUE, width=3)
    text(d, (470, 80), "连续激光：光强近似恒定", size=17, color=BLUE, anchor="ma")
    # 下图 脉冲串
    axis(d, 120, 330, 820, 330, GRAY, 2)
    text(d, (820, 355), "t", size=16, color=GRAY, anchor="ma")
    text(d, (90, 320), "光强", size=15, color=GRAY)
    for px in range(180, 800, 120):
        d.polygon([(px, 330), (px-14, 330), (px, 250), (px+14, 330)], fill=RED)
    text(d, (470, 230), "脉冲激光：一系列间隔脉冲", size=17, color=RED, anchor="ma")
    save(img, "ch4-cw-pulse-waveform.png", OUT)

# ---------- ch4 脉冲重复频率示意 ----------
def fig_repetition():
    W, H = 880, 320
    img, d = new_canvas(W, H)
    title_bar(d, W, "脉冲重复频率示意图（原创绘制）", "相邻脉冲周期 T；重复频率 f = 1/T（Hz）")
    axis(d, 100, 220, 820, 220, GRAY, 2)
    text(d, (820, 245), "t", size=16, color=GRAY, anchor="ma")
    centers = [180, 320, 460, 600, 740]
    for px in centers:
        d.polygon([(px, 220), (px-14, 220), (px, 140), (px+14, 220)], fill=RED)
    # 周期标注
    d.line([180, 260, 320, 260], fill=GREEN, width=2)
    d.line([180, 252, 180, 268], fill=GREEN, width=2)
    d.line([320, 252, 320, 268], fill=GREEN, width=2)
    text(d, (250, 282), "周期 T", size=16, color=GREEN, anchor="ma")
    text(d, (600, 160), "f = 1/T", size=18, bold=True, color=INK, anchor="ma")
    save(img, "ch4-repetition-rate.png", OUT)

fig_acousto()
fig_active_passive()
fig_cw_pulse()
fig_repetition()
