#!/usr/bin/env python3
"""合并并保存 v3：断 reader + deepcopy，根治旧表复活"""
import copy
import os
import sys

from fontTools.ttLib import TTFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

weight = sys.argv[1] if len(sys.argv) > 1 else 'Regular'
pf = TTFont(f'/tmp/fakefont/build/pf/PingFang-SC-{weight}.ttf')
sf = TTFont(f'/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-{weight}.otf')
sfg = sf.getGlyphSet()
pfg = pf.getGlyphSet()
glyf = pf['glyf']
hmtx = pf['hmtx']
sf_cmap = sf.getBestCmap()
pf_cmap = pf.getBestCmap()
order_set = set(pf.getGlyphOrder())

replaced = added = 0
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
        replaced += 1
    else:
        nn = 'sf.' + sf_name
        if nn in order_set:
            nn = f'sf.c{cp:04X}'
        glyf[nn] = g
        hmtx[nn] = (adv, lsb)
        order_set.add(nn)
        for t in pf['cmap'].tables:
            if t.isUnicode():
                t.cmap[cp] = nn
        added += 1

pf['maxp'].numGlyphs = len(pf.getGlyphOrder())
print(f'[{weight}] replaced={replaced} added={added}; detaching reader...')

# 关键：深拷贝到独立对象并断开 reader，杜绍“旧表复活”
# 全量加载所有表，防止断 reader 后 keys() 丢表
for _tag in pf.keys():
    pf[_tag]
pf.reader = None
out = copy.deepcopy(pf)
for t in ('vmtx', 'vhea', 'VVAR', 'VORG', 'HVAR', 'MVAR'):
    if t in out:
        del out[t]
out.save(f'/tmp/fakefont/build/merged/merged-{weight}.ttf', reorderTables=None)
print(f'[{weight}] SAVED', os.path.getsize(f'/tmp/fakefont/build/merged/merged-{weight}.ttf')//1024//1024, 'MB')
