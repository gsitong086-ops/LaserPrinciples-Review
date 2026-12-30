# -*- coding: utf-8 -*-
"""根据 output/_data.json 生成两份可编辑 DOCX：完整复习知识库、A4 双面考场资料。
核心公式生成为 Word 原生可编辑公式对象（OMML）；其余条目以 Unicode 上下标纯文本给出，清晰可读。"""
import json, os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import latex2mathml.converter as _l2m
from lxml import etree as _etree

_XSLT = None
def _omml_xslt():
    global _XSLT
    if _XSLT is None:
        xsl = r'C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL'
        _XSLT = _etree.XSLT(_etree.parse(xsl))
    return _XSLT

def latex_to_omml(latex):
    m = _l2m.convert(latex)
    omml = _omml_xslt()(_etree.fromstring(m.encode('utf-8')))
    return omml.getroot()

OMML_OK = 0
OMML_FAIL = []
def add_omml_paragraph(doc, latex, expr_fallback='', size=10.5, space_after=4):
    """插入 Word 原生可编辑公式（OMML）；转换失败回退纯文本表达式。"""
    global OMML_OK
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if latex:
        try:
            p._p.append(latex_to_omml(latex))
            OMML_OK += 1
            return p
        except Exception as e:
            OMML_FAIL.append(str(e)[:60])
    if expr_fallback:
        r = p.add_run(expr_fallback); r.font.size = Pt(size); set_cn(r)
    return p

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output')
IMG = os.path.join(ROOT, 'assets', 'img')
data = json.load(open(os.path.join(OUT, '_data.json'), encoding='utf-8'))

CN_FONT = '微软雅黑'
BODY_FONT = '宋体'

def set_cn(run, font=BODY_FONT):
    run.font.name = font
    r = run._element.rPr.rFonts
    r.set(qn('w:eastAsia'), font)

def add_para(doc, text='', size=10.5, bold=False, font=BODY_FONT, color=None, align=None, space_after=4):
    p = doc.add_paragraph()
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.0
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size); r.bold = bold; set_cn(r, font)
        if color: r.font.color.rgb = RGBColor(*color)
    return p

def add_bullet(doc, text, size=10.5):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(text); r.font.size = Pt(size); set_cn(r)
    return p

def style_headings(doc):
    for i, sz in enumerate([16, 13, 11.5], start=1):
        st = doc.styles['Heading %d' % i]
        st.font.name = CN_FONT; st.font.size = Pt(sz)
        st._element.rPr.rFonts.set(qn('w:eastAsia'), CN_FONT)
        st.font.color.rgb = RGBColor(0x1e, 0x40, 0xaf)

def enable_update_fields(doc):
    """打开文档时自动刷新目录/页码等域。"""
    settings = doc.settings.element
    uf = OxmlElement('w:updateFields'); uf.set(qn('w:val'), 'true')
    settings.append(uf)

def add_footer_page_number(doc):
    """页脚居中插入 PAGE 域页码。"""
    for section in doc.sections:
        p = section.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
        r = OxmlElement('w:r'); t = OxmlElement('w:t'); t.text = '1'; r.append(t)
        fld.append(r); p._p.append(fld)

def add_toc(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'TOC \\o "1-3" \\h \\z \\u')
    r2 = OxmlElement('w:r'); t = OxmlElement('w:t')
    t.text = '（打开文档后右键“更新域”即可生成目录）'
    r2.append(t); fld.append(r2); p._p.append(fld)

def source_label(s):
    t = s.get('type', '')
    return {'大纲': '课程大纲', '教材': '教材', '课件': '课件', '录音': '课堂录音',
            '整理': '笔记归纳（辅助·待核对）', 'note': '备注'}.get(t, t)

def rel_text(r):
    if isinstance(r, dict):
        return r.get('label') or r.get('id') or ''
    return str(r)

def add_figure(doc, fig):
    img_path = os.path.join(IMG, os.path.basename(fig['src']))
    if os.path.exists(img_path):
        try:
            doc.add_picture(img_path, width=Cm(12.5))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        except Exception as e:
            add_para(doc, '［图片缺失：%s］' % fig.get('title', ''), size=9, color=(180, 0, 0))
    else:
        add_para(doc, '［图片缺失：%s］' % fig.get('title', ''), size=9, color=(180, 0, 0))
    cap = add_para(doc, fig.get('title', ''), size=10, bold=True, font=CN_FONT, space_after=2)
    if fig.get('caption'):
        add_para(doc, fig['caption'], size=9.5, space_after=2)
    if fig.get('source'):
        add_para(doc, '来源：' + fig['source'], size=9, color=(90, 90, 90), space_after=6)

# ============ 文档 1：完整复习知识库 ============
def build_knowledge():
    doc = Document()
    enable_update_fields(doc)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.2)
    sec.top_margin = sec.bottom_margin = Cm(2.2)
    add_footer_page_number(doc)
    style_headings(doc)

    add_para(doc, '激光原理及应用 · 完整复习知识库', size=22, bold=True, font=CN_FONT,
             align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    add_para(doc, '第 1—5 章知识点 · 概念原理 · 公式 · 例题 · 重点易错点 · 题库 · 课堂作业',
             size=11, align=WD_ALIGN_PARAGRAPH.CENTER, color=(90, 90, 90), space_after=4)
    add_para(doc, '依据课程大纲、老师课件与教材整理；笔记归纳内容已标注“辅助·待核对”。核心公式为 Word 原生可编辑公式对象。',
             size=9, align=WD_ALIGN_PARAGRAPH.CENTER, color=(120, 120, 120), space_after=12)
    doc.add_page_break()
    add_para(doc, '目录', size=14, bold=True, font=CN_FONT)
    add_toc(doc)
    doc.add_page_break()

    # 章节知识库
    for ch in data['chapters']:
        doc.add_heading('第%d章 %s' % (ch['no'], ch['title']), level=1)
        if ch.get('objective'):
            add_para(doc, '教学要求：' + ch['objective'], size=10, color=(60, 60, 60))
        for fig in ch.get('figures', []):
            add_figure(doc, fig)
        for s in ch.get('sections', []):
            doc.add_heading(s['title'] + ('（%s）' % s['level'] if s.get('level') else ''), level=2)
            for pnt in s.get('points', []):
                doc.add_heading(pnt['title'] + ('（%s）' % pnt.get('level', '') if pnt.get('level') else ''), level=3)
                if pnt.get('definition'):
                    add_para(doc, pnt['definition'], size=10.5)
                for b in pnt.get('bullets', []):
                    add_bullet(doc, b)
                for r in pnt.get('relations', []):
                    add_para(doc, '关联：' + rel_text(r), size=9.5, color=(60, 60, 60))
                for pf in pnt.get('pitfalls', []):
                    add_para(doc, '⚠ 易错：' + pf, size=9.5, color=(150, 40, 40))
                srcs = pnt.get('sources', [])
                if srcs:
                    add_para(doc, '依据：' + '；'.join('%s %s' % (source_label(x), x.get('loc', '')) for x in srcs),
                             size=9, color=(90, 90, 90))

    # 公式速查
    doc.add_page_break()
    doc.add_heading('公式速查', level=1)
    for f in data['formulas']:
        doc.add_heading(f['name'], level=2)
        add_para(doc, '表达式：', size=10.5, bold=True)
        add_omml_paragraph(doc, f.get('latex', ''), f.get('expr', ''), size=10.5)
        if f.get('condition'): add_para(doc, '适用条件：' + f['condition'], size=9.5)
        if f.get('meaning'): add_para(doc, '含义：' + f['meaning'], size=9.5)
        for sy in f.get('symbols', []):
            add_bullet(doc, '%s：%s' % (sy['s'], sy['m']), size=9.5)
        if f.get('application'): add_para(doc, '应用：' + f['application'], size=9.5)

    # 名词解释
    doc.add_page_break()
    doc.add_heading('核心概念（名词解释）', level=1)
    for g in data['glossary']:
        p = doc.add_paragraph()
        r = p.add_run(g['term']); r.bold = True; r.font.size = Pt(10.5); set_cn(r)
        r2 = p.add_run('：' + g['def']); r2.font.size = Pt(10.5); set_cn(r2)

    # 题库
    doc.add_page_break()
    doc.add_heading('练习题（含答案与解析）', level=1)
    by_type = {}
    for q in data['quiz']:
        by_type.setdefault(q['type'], []).append(q)
    for t in ['单项选择题', '多项选择题', '填空题', '名词解释', '简答题', '计算题', '综合分析题']:
        if t not in by_type: continue
        doc.add_heading(t + '（%d 题）' % len(by_type[t]), level=2)
        for i, q in enumerate(by_type[t], 1):
            doc.add_heading('%s %d｜%s' % (t, i, q.get('topic', '')), level=3)
            add_para(doc, '【题目】' + q['question'], size=10.5)
            for o in q.get('options', []) or []:
                add_bullet(doc, o, size=10)
            add_para(doc, '【答案】' + q.get('answer', ''), size=10.5)
            if q.get('keyPoints'):
                add_para(doc, '答题要点：' + '、'.join(q['keyPoints']), size=9.5)
            if q.get('analysis'): add_para(doc, '解析：' + q['analysis'], size=9.5)
            if q.get('ref'): add_para(doc, '依据：' + q['ref'], size=9, color=(90, 90, 90))
            if q.get('note'): add_para(doc, '备注：' + q['note'], size=9, color=(120, 120, 120))

    # 课堂作业
    doc.add_page_break()
    doc.add_heading('课堂作业（1—6 次，含参考解答）', level=1)
    for h in data['homework']['items']:
        doc.add_heading('作业 %d｜%s（%s）' % (h['no'], h.get('topic', ''), h['type']), level=2)
        add_para(doc, '【题目】' + h['question'], size=10.5)
        add_para(doc, '状态：' + h.get('status', ''), size=9.5, color=(90, 90, 90))
        for fig in h.get('figures', []):
            add_figure(doc, fig)
        add_para(doc, '【参考解答】' + h.get('answer', ''), size=10.5)
        if h.get('keyPoints'):
            add_para(doc, '答题要点：' + '、'.join(h['keyPoints']), size=9.5)
        if h.get('analysis'): add_para(doc, '解析：' + h['analysis'], size=9.5)
        if h.get('ref'): add_para(doc, '依据：' + h['ref'], size=9, color=(90, 90, 90))
        if h.get('note'): add_para(doc, '备注：' + h['note'], size=9, color=(120, 120, 120))

    note = ('说明：核心公式已生成为 Word 原生可编辑公式对象（OMML）；其余条目以 Unicode 上下标纯文本给出，可直接编辑。'
            '标注“笔记归纳（辅助·待核对）”的条目请对照课件/教材原件核对。')
    add_para(doc, note, size=9, color=(120, 120, 120), space_after=2)

    out = os.path.join(OUT, '激光原理及应用完整复习知识库.docx')
    doc.save(out)
    print('saved', out)


def set_columns(section, num=2):
    sectPr = section._sectPr
    cols = sectPr.find(qn('w:cols'))
    if cols is None:
        cols = OxmlElement('w:cols'); sectPr.append(cols)
    cols.set(qn('w:num'), str(num))
    cols.set(qn('w:space'), '280')

# ============ 文档 2：A4 双面考场资料（严格两页） ============
def build_a4():
    global OMML_OK, OMML_FAIL
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.0)
    sec.top_margin = sec.bottom_margin = Cm(1.0)
    style_headings(doc)
    a4 = data['a4']
    fmap = {f['id']: f for f in data['formulas']}

    # ---- 正面 ----
    set_columns(sec, 2)
    add_para(doc, a4['meta']['title'] + '（正面）', size=12, bold=True, font=CN_FONT, space_after=4)
    for ch in a4['front']:
        add_para(doc, ch['chapter'], size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
        for b in ch['blocks']:
            add_para(doc, '· ' + b['label'], size=9, bold=True, space_after=1)
            for line in b['lines']:
                add_para(doc, line, size=8.5, space_after=1)

    # ---- 反面（新节、新页） ----
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.page_width, sec2.page_height = Cm(21.0), Cm(29.7)
    sec2.left_margin = sec2.right_margin = Cm(1.0)
    sec2.top_margin = sec2.bottom_margin = Cm(1.0)
    set_columns(sec2, 2)
    back = a4['back']
    add_para(doc, a4['meta']['title'] + '（反面）', size=12, bold=True, font=CN_FONT, space_after=4)

    add_para(doc, '必背公式', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
    for fid in back['formulaIds']:
        f = fmap.get(fid)
        if not f: continue
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        rn = p.add_run('▪ ' + f['name']); rn.bold = True; rn.font.size = Pt(8.5); set_cn(rn)
        if f.get('latex'):
            try:
                p._p.append(latex_to_omml(f['latex']))
                OMML_OK += 1
            except Exception as e:
                OMML_FAIL.append(str(e)[:60])
                if f.get('expr'):
                    re = p.add_run('  ' + f['expr']); re.font.size = Pt(8.5); set_cn(re)
        elif f.get('expr'):
            re = p.add_run('  ' + f['expr']); re.font.size = Pt(8.5); set_cn(re)

    if back.get('glossary'):
        add_para(doc, '名词解释', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
        for x in back['glossary']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    add_para(doc, '计算方法', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
    for x in back['calcMethods']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    if back.get('frameworks'):
        add_para(doc, '答题框架', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
        for x in back['frameworks']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    if back.get('links'):
        add_para(doc, '章节知识联系', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
        for x in back['links']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    add_para(doc, '易错点', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
    for x in back['pitfalls']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    add_para(doc, '答题关键词', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
    for x in back['keywords']: add_para(doc, '· ' + x, size=8.5, space_after=1)
    if back.get('index'):
        add_para(doc, '教材/课件页码索引', size=10, bold=True, font=CN_FONT, color=(0x1e, 0x40, 0xaf), space_after=2)
        for x in back['index']: add_para(doc, '· ' + x, size=8.5, space_after=1)

    out = os.path.join(OUT, '激光原理及应用A4双面考场资料.docx')
    doc.save(out)
    print('saved', out)

if __name__ == '__main__':
    build_knowledge()
    build_a4()
    print('OMML 公式对象：成功 %d，失败 %d' % (OMML_OK, len(OMML_FAIL)))
    for e in OMML_FAIL:
        print('  OMML 失败:', e)
