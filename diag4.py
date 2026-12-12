#!/usr/bin/env python3
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
import os

MODE_CMAP = os.environ.get('WITH_CMAP', '1') == '1'

pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
sfg = sf.getGlyphSet(); pfg = pf.getGlyphSet()
glyf = pf['glyf']; hmtx = pf['hmtx']
sf_cmap = sf.getBestCmap(); pf_cmap = pf.getBestCmap()
order_set = set(pf.getGlyphOrder())

for cp, sf_name in sorted(sf_cmap.items()):
    if cp >= 0x2E80:
        continue
    pen = TTGlyphPen(pfg)
    cu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
    try:
        sfg[sf_name].draw(cu)
        g = pen.glyph()
    except Exception:
        continue
    adv, lsb = sf['hmtx'][sf_name]
    pf_name = pf_cmap.get(cp)
    if pf_name is not None:
        glyf[pf_name] = g
        hmtx[pf_name] = (adv, lsb)
    else:
        nn = 'sf.' + sf_name
        if nn in order_set:
            nn = f'sf.c{cp:04X}'
        glyf[nn] = g
        hmtx[nn] = (adv, lsb)
        order_set.add(nn)
        if MODE_CMAP:
            for table in pf['cmap'].tables:
                if table.isUnicode():
                    table.cmap[cp] = nn

pf["maxp"].numGlyphs = len(pf.getGlyphOrder())
import sys
print('cmap mode:', MODE_CMAP)
out = f'/tmp/fakefont/build/merged/diag-{"cmap" if MODE_CMAP else "nocmap"}.ttf'
pf.save(out, reorderTables=None)
print('SAVED', os.path.getsize(out)//1024//1024, 'MB')
