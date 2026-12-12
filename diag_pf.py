#!/usr/bin/env python3
from fontTools.ttLib import TTFont
pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
cm = pf.getBestCmap()
print('best cmap entries:', len(cm))
for cp in [0x41, 0x42, 0x61, 0x31, 0x2C, 0x2E, 0x2019, 0x20AC]:
    print(f'U+{cp:04X}:', cm.get(cp))
tables = pf['cmap'].tables
print('cmap subtables:', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in tables])
glyf = pf['glyf']
print('glyphOrder len:', len(pf.getGlyphOrder()))
# 触发 glyf 解压后看 glyphs 数
g = pf['glyf']
print('glyf.glyphs len:', len(g.glyphs))
print('glyf.glyphOrder len:', len(g.glyphOrder))
missing = set(pf.getGlyphOrder()) - set(g.glyphs.keys())
extra = set(g.glyphs.keys()) - set(pf.getGlyphOrder())
print('order-not-in-glyphs:', len(missing), list(missing)[:5])
print('glyphs-not-in-order:', len(extra), list(extra)[:5])
