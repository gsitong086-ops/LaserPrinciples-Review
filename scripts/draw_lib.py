# -*- coding: utf-8 -*-
"""激光原理复习站原创示意图绘图公共库（PIL，离线可用）。"""
from PIL import Image, ImageDraw, ImageFont
import os

FONT = "C:/Windows/Fonts/msyh.ttc"
FONT_B = "C:/Windows/Fonts/msyhbd.ttc"

# 配色
INK = "#1f2937"
BLUE = "#1d4ed8"
RED = "#dc2626"
GREEN = "#16a34a"
ORANGE = "#ea580c"
GRAY = "#6b7280"
LIGHT = "#e5e7eb"
FILL = "#eff6ff"

def font(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)

_SUB = {"₀":"0","₁":"1","₂":"2","₃":"3","₄":"4","₅":"5","₆":"6","₇":"7","₈":"8","₉":"9",
        "⁰":"0","¹":"1","²":"2","³":"3","⁴":"4","⁵":"5","⁶":"6","⁷":"7","⁸":"8","⁹":"9"}
def _norm(s):
    return "".join(_SUB.get(c, c) for c in str(s))

def new_canvas(w, h, bg="#ffffff"):
    img = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(img)
    return img, d

def text(d, xy, s, size=20, color=INK, bold=False, anchor="la"):
    d.text(xy, _norm(s), font=font(size, bold), fill=color, anchor=anchor)

def hline(d, x1, x2, y, color=BLUE, w=4):
    d.line([x1, y, x2, y], fill=color, width=w)

def arrow(d, x1, y1, x2, y2, color=RED, w=3, head=12):
    d.line([x1, y1, x2, y2], fill=color, width=w)
    # 三角箭头
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (math.radians(150), math.radians(-150)):
        d.line([x2, y2, x2 + head * math.cos(ang + da), y2 + head * math.sin(ang + da)], fill=color, width=w)

def axis(d, x1, y1, x2, y2, color=GRAY, w=2):
    d.line([x1, y1, x2, y2], fill=color, width=w)
    # 端点箭头
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (math.radians(150), math.radians(-150)):
        d.line([x2, y2, x2 + 10 * math.cos(ang + da), y2 + 10 * math.sin(ang + da)], fill=color, width=w)

def title_bar(d, w, title, subtitle=None):
    text(d, (w // 2, 18), title, size=26, color=INK, bold=True, anchor="ma")
    if subtitle:
        text(d, (w // 2, 52), subtitle, size=16, color=GRAY, anchor="ma")

def save(img, name, outdir):
    os.makedirs(outdir, exist_ok=True)
    p = os.path.join(outdir, name)
    img.save(p, "PNG")
    print("saved", p)
