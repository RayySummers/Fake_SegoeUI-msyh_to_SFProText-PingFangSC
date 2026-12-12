#!/usr/bin/env python3
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
sfg = sf.getGlyphSet(); pfg = pf.getGlyphSet()
glyf = pf['glyf']; hmtx = pf['hmtx']

sf_name = 'nonbreakingspace'
print('sf glyph:', sf_name, '| in sf order:', sf_name in sf.getGlyphOrder())
pen = TTGlyphPen(pfg)
cu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
sfg[sf_name].draw(cu)
g = pen.glyph()
nn = 'sf.' + sf_name
glyf[nn] = g
print('after glyf set, in order:', nn in pf.getGlyphOrder())
hmtx[nn] = sf['hmtx'][sf_name]
print('after hmtx set, in metrics:', nn in hmtx.metrics, '| count:', len(hmtx.metrics))
print('order count:', len(pf.getGlyphOrder()), '| glyf len:', len(glyf.glyphs))
m = hmtx.metrics
print('probe missing from metrics:', [n for n in pf.getGlyphOrder()[-5:] if n not in m])
