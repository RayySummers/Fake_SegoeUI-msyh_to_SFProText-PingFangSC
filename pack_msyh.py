#!/usr/bin/env python3
"""封装 fake msyh TTC（5 槽）+ original merged 命名"""
import os
from fontTools.ttLib import TTFont, TTCollection

MERGED = '/tmp/fakefont/build/merged'
OUT_MSYH = '/tmp/fakefont/build/final/msyh'
OUT_ORIG = '/tmp/fakefont/build/final/original merged'
os.makedirs(OUT_MSYH, exist_ok=True)
os.makedirs(OUT_ORIG, exist_ok=True)


def set_names(f, family, style, weight, cjk_latin=None):
    name = f['name']
    full = f'{family} {style}' if style != 'Regular' else family
    ps = f'{family.replace(" ", "")}-{style}'
    for nid, val in [(1, family), (2, style), (4, full), (6, ps), (16, family), (17, style)]:
        name.setName(val, nid, 3, 1, 0x409)
        name.setName(val, nid, 1, 0, 0)
        name.setName(val, nid, 3, 1, 0x804)  # zh-CN
        name.setName(val, nid, 1, 0, 0x804) if False else None
    os2 = f['OS/2']
    os2.usWeightClass = weight
    if weight >= 700:
        f['head'].macStyle |= 0x1
        os2.fsSelection = (os2.fsSelection & ~0x40) | 0x20
    else:
        f['head'].macStyle &= ~0x1
        os2.fsSelection = (os2.fsSelection & ~0x20) | 0x40


# 槽位表: 文件名, 苹方字重, 槽内家族名, 槽内 style, 权重值
SLOTS = [
    ('msyhl.ttc',  'Light',    'Microsoft YaHei Light', 'Regular', 300),
    ('msyh.ttc',   'Regular',  'Microsoft YaHei',       'Regular', 400),
    ('msyhm.ttc',  'Semibold', 'Microsoft YaHei Semibold', 'Regular', 600),
    ('msyhbd.ttc', 'Bold',     'Microsoft YaHei',       'Bold',    700),
    ('msyhbl.ttc', 'Heavy',    'Microsoft YaHei Heavy', 'Regular', 800),
]

for fname, wname, family, style, wclass in SLOTS:
    src = f'{MERGED}/merged-{wname}.ttf'
    if not os.path.exists(src):
        print(f'!! missing {src}, skip {fname}')
        continue
    f1 = TTFont(src)
    set_names(f1, family, style, wclass)
    f2 = TTFont(src)
    set_names(f2, family.replace('Microsoft YaHei', 'Microsoft YaHei UI', 1) if family.startswith('Microsoft YaHei') and family != 'Microsoft YaHei UI' else family + ' UI', style, wclass)
    # 修正 UI 家族名
    ui_family = family.replace('Microsoft YaHei', 'Microsoft YaHei UI')
    set_names(f2, ui_family, style, wclass)
    c = TTCollection()
    c.fonts = [f1, f2]
    c.save(f'{OUT_MSYH}/{fname}')
    print(f'{fname} -> {os.path.getsize(f"{OUT_MSYH}/{fname}")//1024//1024}MB (from {wname})')

# original merged：家族名 "SF Pro Text + PingFang SC <Weight>"
for wname, wclass in [('Light', 300), ('Regular', 400), ('Semibold', 600), ('Bold', 700), ('Heavy', 800)]:
    src = f'{MERGED}/merged-{wname}.ttf'
    if not os.path.exists(src):
        continue
    f = TTFont(src)
    set_names(f, f'SF Pro Text + PingFang SC {wname}', 'Regular', wclass)
    f.save(f'{OUT_ORIG}/{wname.lower()}.ttf')
    print(f'original merged/{wname.lower()}.ttf done')

print('PACKAGING DONE')
