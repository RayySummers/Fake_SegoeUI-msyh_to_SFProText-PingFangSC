#!/usr/bin/env python3
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
import os

pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
sfg = sf.getGlyphSet(); pfg = pf.getGlyphSet()
glyf = pf['glyf']; hmtx = pf['hmtx']
sf_cmap = sf.getBestCmap(); pf_cmap = pf.getBestCmap()
order_set = set(pf.getGlyphOrder())

snapshots = []
for cp, sf_name in sorted(sf_cmap.items()):
    if cp >= 0x2E80:
        continue
    if cp == 0xA0:
        snapshots.append(('BEFORE-0xA0', 'sf.nonbreakingspace' in hmtx.metrics, len(hmtx.metrics), len(pf.getGlyphOrder())))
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
        if nn == 'sf.nonbreakingspace':
            snapshots.append(('JUST-ADDED', nn in hmtx.metrics, len(hmtx.metrics), len(pf.getGlyphOrder())))
        for table in pf['cmap'].tables:
            if table.isUnicode():
                table.cmap[cp] = nn

pre_save_missing = [n for n in pf.getGlyphOrder() if n not in hmtx.metrics]
print('snapshots:', snapshots)
print('pre-save missing:', len(pre_save_missing), pre_save_missing[:8])
print('hmtx.metrics has sf.nonbreakingspace:', 'sf.nonbreakingspace' in hmtx.metrics)
