#!/usr/bin/env python3
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
sfg = sf.getGlyphSet(); pfg = pf.getGlyphSet()
glyf = pf['glyf']; hmtx = pf['hmtx']
sf_cmap = sf.getBestCmap(); pf_cmap = pf.getBestCmap()
order_set = set(pf.getGlyphOrder())

bad = []
for cp, sf_name in sorted(sf_cmap.items()):
    if cp >= 0x2E80:
        continue
    pen = TTGlyphPen(pfg)
    cu = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
    try:
        sfg[sf_name].draw(cu)
        g = pen.glyph()
    except Exception as e:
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
        if nn not in hmtx.metrics:
            bad.append(('immediately-missing', cp, nn))

order = pf.getGlyphOrder()
missing = [n for n in order if n not in hmtx.metrics]
print('order len:', len(order), '| metrics len:', len(hmtx.metrics))
print('missing from metrics:', len(missing), missing[:10])
print('immediate-missing events:', bad[:10])
print('sf.nonbreakingspace in order:', 'sf.nonbreakingspace' in order, '| in metrics:', 'sf.nonbreakingspace' in hmtx.metrics)
# 重复名检查
from collections import Counter
dup = [n for n, c in Counter(order).items() if c > 1]
print('dups in order:', len(dup), dup[:10])
