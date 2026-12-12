# Fake SegoeUI & msyh to SF Pro Text & PingFangSC（新版 · 全字重）

使用 **SF Pro Text + PingFang SC** 伪装替换 Windows 的 **微软雅黑（Microsoft YaHei）** 与 **Segoe UI** 的字体包。

本仓库 fork 自 [NEORUAA/Fake_SegoeUI-msyh_to_SFProText-PingFangSC](https://github.com/NEORUAA/Fake_SegoeUI-msyh_to_SFProText-PingFangSC)，感谢原作者。结构与槽位设计完全沿用原仓库；本次更新了字体底本与字重覆盖。

## 本版更新（2026-12）

| 项目 | 原仓库 | 本仓库 |
|---|---|---|
| 苹方版本 | 21.0d1e1（6 字重，Semibold 封顶） | **22.0d5e2（macOS 27 提取，9 字重 100–900）** |
| SF Pro Text | 21.0d4e1 | **官方 dmg 2026-12 版** |
| msyhbd（Bold 槽） | 苹方 Semibold（600） | **苹方 Bold（700，真粗体）** |
| msyhm（Semibold 槽） | 苹方 Medium（500） | **苹方 Semibold（600）** |
| msyhbl（Heavy 槽） | 苹方 Semibold（600） | **苹方 Heavy（800）** |
| original merged | 6 档 | 5 档（Light/Regular/Semibold/Bold/Heavy） |

## v1.1 修复说明（2026-12-12）

> 初版合并未处理 UPM 差异：SF Pro Text 为 2048 upm、苹方为 1000 upm，1:1 搬运导致西文放大 2.048 倍。v1.1 起所有轮廓与字宽按 0.48828125 缩放，GDI 渲染比例正常。

## v1.2 hinting 策略（2026-12-12）

> 实测结论：**hint 只作用于西文、CJK 保持无 hint**。
>
> - ttfautohint 对 CJK 无专业支持（`-D hani` 直接报 Unknown script tag，只按拉丁蓝区逐字取整）——给 CJK 硬加 hint 会在小字号引入 **0.49px 字顶/字底抖动 + 曲线台阶**，比不加更差
> - 苹方设计即无 hint（苹果哲学：Retina + 高质量 AA）；无 hint 时其字顶/字底天然对齐（实测抖动 0.28→0.0 @16px），轮廓与上游苹果静态版**逐点一致（0/300 差异）**
> - 因此 v1.2 用 ttfautohint 生成的字节码**只保留在非 CJK 字形**（cmap ≥ 0x2E80 的字形指令清空），西文获得 hint 的间距/一致性收益，CJK 保持苹果曲线原件
> - 渲染引擎吃 hint 情况：GDI（微信/PowerPoint）✓、FreeType（Telegram 64Gram 实验开关）✓、DirectWrite（Firefox/Chromium 默认）✗ 忽略——DWrite 环境下的 CJK 毛糙属于 Windows 低 DPI 物理极限

## v1.3 修复（2026-12-12 深夜）——STAT 表移除

> **苹果 STAT 表会让 Windows 把字重读成 1**（WPF GlyphTypeface 探针实测：带 STAT 时 400/700/800 全部报 Weight=1，Chromium 系因此把整个家族当单一面孔、所有加粗变合成膨胀）。静态实例不需要 STAT——v1.3 起全部字重移除 STAT 表，并把 OS/2 升到 v4、补全码页范围（GB2312 等）、fsType 归 0。
>
> 修复后验证：Edge canvas 同串字宽 400→286 / 700→307 / 800→317（真字重递增）；DSH/Chromium 全家真粗体。此坑对一切从苹果提取的苹方字体成立（含上游静态 dump）。

## v1.4 修复（2026-12-12 深夜）——里程碑：补回 SF kerning

> **苹方源文件不带拉丁 kern**（它的拉丁本来就只是 107 个基本字符的 fallback），所以 v1.3 之前「T+o」「A+V」这类依赖 kern 的组合全部裸奔——深色 UI 里尤其显眼（衬线感/松散感）。
>
> v1.4 从官方 `SF-Pro-Text-*.otf` 提取全部 GPOS kern 对（逐对型 format 1 + class 型 format 2 展开），按码点映射进合并字体，并将单位从 2048 缩放至 1000：
> - **GPOS `kern` 特性**：每档 ~6000 个码点对（DirectWrite/浏览器/现代应用）。
> - **传统 `kern` 表**：同数据格式 0（GDI 老路径）。
> - harfbuzz 实测：`Token` −122 units、`AV` −63、`To` −98 —— 收紧感与苹果原版一致。
>
> 教训：**合并字体时 GPOS 不会跟着字形自动搬家**，“只搬轮廓不搬 kern = kern 全丢”。

## 字体底本来源

- **PingFang SC（新版）**：macOS 27 提取版 22.0d5e2，可变字体 wght 100–900（九个命名实例），经由 [miku26/PingFangUI-VF](https://github.com/miku26/PingFangUI-VF) 项目获取；本仓库用 fontTools 实例化 Light/Regular/Semibold/Bold/Heavy 五档后与 SF Pro Text 合并
- **SF Pro Text**：Apple 官方 [developer.apple.com/fonts](https://developer.apple.com/fonts) 2026-12 下载的 dmg 提取静态 OTF
- **合并工具**：fontTools（cu2qu 曲线转换 + 原位字形替换：U+0020–U+2E7F 区间字形替换为 SF Pro Text，字形名保留以维持苹方 kerning/特性）

## 版权注意

SF Pro 与苹方均受 Apple Inc. 版权与授权协议约束，**仅限个人自用替换**，不得再分发或商用。本仓库仅提供工具产物（合并/改名后的派生文件），使用风险自负。
