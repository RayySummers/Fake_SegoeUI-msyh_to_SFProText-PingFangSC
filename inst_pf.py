#!/usr/bin/env python3
"""PingFang VF 实例化 v2：不依赖 STAT，手动设置名字表"""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

src = '/tmp/pfui-sc-vf.ttf'
outdir = '/tmp/fakefont/build/pf'

WEIGHTS = [('Light', 300), ('Regular', 400), ('Semibold', 600), ('Bold', 700), ('Heavy', 800)]


def set_names(f, family, style, weight):
    name = f['name']
    full = f'{family} {style}' if style != 'Regular' else family
    ps = f'{family.replace(" ", "")}-{style}'
    for nid, val in [(1, family), (2, style), (4, full), (6, ps), (16, family), (17, style)]:
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
    os2 = f['OS/2']
    os2.usWeightClass = weight
    if weight >= 700:
        f['head'].macStyle |= 0x1
        os2.fsSelection = (os2.fsSelection & ~0x40) | 0x20
    else:
        f['head'].macStyle &= ~0x1
        os2.fsSelection = (os2.fsSelection & ~0x20) | 0x40


for style, w in WEIGHTS:
    print(f'instancing {style} ({w})...', end=' ', flush=True)
    f = TTFont(src)
    instantiateVariableFont(f, {'wght': w}, inplace=True)
    set_names(f, 'PingFang SC', style, w)
    f.save(f'{outdir}/PingFang-SC-{style}.ttf')
    print('done')
print('ALL PF OK')
