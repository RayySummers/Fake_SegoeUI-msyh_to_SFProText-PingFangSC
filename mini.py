#!/usr/bin/env python3
"""最小复现：给 PF 加一个字形后保存，看哪一步让 glyphOrder/glyphs 失衡"""
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
sfg = sf.getGlyphSet()
pfg = pf.getGlyphSet()

glyf = pf['glyf']
pen = TTGlyphPen(pfg)
cu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
sfg['A'].draw(cu)
g = pen.glyph()

glyf['sf.A'] = g
pf['hmtx']['sf.A'] = sf['hmtx']['A']
order = pf.getGlyphOrder() + ['sf.A']
pf.setGlyphOrder(order)
pf['maxp'].numGlyphs = len(order)

print('font order len:', len(pf.getGlyphOrder()))
print('glyf.glyphs len:', len(glyf.glyphs))
print('glyf.glyphOrder attr type:', type(getattr(glyf, 'glyphOrder', None)))
try:
    n = len(glyf)
    print('len(glyf):', n)
except AssertionError:
    print('len(glyf) ASSERT FAIL')
    print('  len(glyf.glyphOrder):', len(glyf.glyphOrder))
    print('  len(glyf.glyphs):', len(glyf.glyphs))

pf.save('/tmp/fakefont/test-mini.ttf')
print('SAVED OK', __import__('os').path.getsize('/tmp/fakefont/test-mini.ttf')//1024//1024, 'MB')
