#!/usr/bin/env python3
"""重建 fake Segoe UI 全套：SF Pro Text → Segoe UI 槽位（含 OTF→TTF 转换）"""
import os

from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

SF_DIR = '/mnt/d/Downloads/SF-Windows/SF-Pro'
OUT = '/tmp/fakefont/build/final/SegoeUI'
os.makedirs(OUT, exist_ok=True)


def otf_to_ttf(src_path):
    font = TTFont(src_path)
    glyphset = font.getGlyphSet()
    order = font.getGlyphOrder()
    glyf = newTable('glyf')
    glyf.glyphOrder = []
    glyf.glyphs = {}
    for name in order:
        pen = TTGlyphPen(None)
        cu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
        glyphset[name].draw(cu)
        g = pen.glyph()
        glyf.glyphs[name] = g
        glyf.glyphOrder.append(name)
    font['glyf'] = glyf
    font['loca'] = newTable('loca')
    for tag in ('CFF ', 'VORG', 'CFF2'):
        if tag in font:
            del font[tag]
    font.sfntVersion = '\x00\x01\x00\x00'
    font['maxp'].numGlyphs = len(order)
    font['post'].formatType = 3.0
    return font


def set_names(f, family, style, weight, italic=False):
    name = f['name']
    full = f'{family} {style}' if style not in ('Regular',) else family
    ps = f'{family.replace(" ", "")}-{style}'
    for nid, val in [(1, family), (2, style), (4, full), (6, ps), (16, family), (17, style)]:
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    os2 = f['OS/2']
    os2.usWeightClass = weight
    mac = 0
    if weight >= 700:
        mac |= 0x1
    if italic:
        mac |= 0x2
    f['head'].macStyle = mac
    fs = 0
    if italic:
        fs |= 0x1
    if weight >= 700:
        fs |= 0x20
    if not italic and weight < 700:
        fs |= 0x40
    os2.fsSelection = fs


# (输出文件名, SF 源, family, style, weight, italic)
SLOTS = [
    ('segoeui.ttf',   'Regular',        'Segoe UI',          'Regular',    400, False),
    ('segoeuib.ttf',  'Bold',           'Segoe UI',          'Bold',       700, False),
    ('segoeuii.ttf',  'RegularItalic',  'Segoe UI',          'Italic',     400, True),
    ('segoeuiz.ttf',  'BoldItalic',     'Segoe UI',          'Bold Italic', 700, True),
    ('segoeuil.ttf',  'Light',          'Segoe UI Light',    'Regular',    300, False),
    ('seguili.ttf',   'LightItalic',    'Segoe UI Light',    'Italic',     300, True),
    ('segoeuisl.ttf', 'Regular',        'Segoe UI Semilight', 'Regular',   400, False),
    ('seguisli.ttf',  'RegularItalic',  'Segoe UI Semilight', 'Italic',    400, True),
    ('seguisb.ttf',   'Semibold',       'Segoe UI Semibold', 'Regular',    600, False),
    ('seguisbi.ttf',  'SemiboldItalic', 'Segoe UI Semibold', 'Italic',     600, True),
    ('seguibl.ttf',   'Black',          'Segoe UI Black',    'Regular',    900, False),
    ('seguibli.ttf',  'BlackItalic',    'Segoe UI Black',    'Italic',     900, True),
]

for fname, sfname, family, style, weight, italic in SLOTS:
    src = f'{SF_DIR}/SF-Pro-Text-{sfname}.otf'
    f = otf_to_ttf(src)
    set_names(f, family, style, weight, italic)
    f.save(f'{OUT}/{fname}')
    print(f'{fname} <- SF-Pro-Text-{sfname}.otf ({os.path.getsize(f"/{OUT}/{fname}") if False else os.path.getsize(f"{OUT}/{fname}")//1024}KB)')

print('SEGOE DONE')
