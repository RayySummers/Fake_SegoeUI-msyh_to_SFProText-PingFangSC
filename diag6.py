#!/usr/bin/env python3
from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
import fontTools.ttLib.tables._h_m_t_x as hm

orig_compile = hm.table__h_m_t_x.compile


def patched(self, ttFont):
    print('[hmtx.compile] id:', id(self), '| metrics:', len(self.metrics),
          '| has sf.nonbreakingspace:', 'sf.nonbreakingspace' in self.metrics,
          '| font order:', len(ttFont.getGlyphOrder()))
    return orig_compile(self, ttFont)


hm.table__h_m_t_x.compile = patched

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
        for table in pf['cmap'].tables:
            if table.isUnicode():
                table.cmap[cp] = nn

print('PRE-SAVE: metrics', len(hmtx.metrics), '| order', len(pf.getGlyphOrder()),
      '| sf.nonbreakingspace in metrics:', 'sf.nonbreakingspace' in hmtx.metrics)
print('id(pf hmtx):', id(hmtx), '| id(pf.tables[hmtx]):', id(pf.tables['hmtx']))
try:
    pf.save('/tmp/fakefont/build/merged/save-test.ttf')
    print('SAVE OK')
except Exception as e:
    print('SAVE FAIL:', type(e).__name__, e)
