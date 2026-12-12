#!/usr/bin/env python3
from fontTools.ttLib import TTFont
pf = TTFont('/tmp/fakefont/build/pf/PingFang-SC-Regular.ttf')
sf = TTFont('/mnt/d/Downloads/SF-Windows/SF-Pro/SF-Pro-Text-Regular.otf')
pc, sc = pf.getBestCmap(), sf.getBestCmap()
print('pf entries:', len(pc), '| sf entries:', len(sc))
latin_sf = {cp: n for cp, n in sc.items() if cp < 0x2E80}
print('sf <0x2E80:', len(latin_sf))
have = [cp for cp in latin_sf if cp in pc]
miss = [cp for cp in latin_sf if cp not in pc]
print('overlap:', len(have), '| missing in pf:', len(miss))
print('missing sample:', [f'U+{c:04X}' for c in miss[:15]])
print('pf has 0xE9:', pc.get(0xE9), '| sf has 0xE9:', sc.get(0xE9))
print('pf has 0x2014:', pc.get(0x2014), '| sf:', sc.get(0x2014))
print('pf has 0x2192:', pc.get(0x2192), '| sf:', sc.get(0x2192))
