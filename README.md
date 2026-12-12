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

## 字体底本来源

- **PingFang SC（新版）**：macOS 27 提取版 22.0d5e2，可变字体 wght 100–900（九个命名实例），经由 [miku26/PingFangUI-VF](https://github.com/miku26/PingFangUI-VF) 项目获取；本仓库用 fontTools 实例化 Light/Regular/Semibold/Bold/Heavy 五档后与 SF Pro Text 合并
- **SF Pro Text**：Apple 官方 [developer.apple.com/fonts](https://developer.apple.com/fonts) 2026-12 下载的 dmg 提取静态 OTF
- **合并工具**：fontTools（cu2qu 曲线转换 + 原位字形替换：U+0020–U+2E7F 区间字形替换为 SF Pro Text，字形名保留以维持苹方 kerning/特性）

## 版权注意

SF Pro 与苹方均受 Apple Inc. 版权与授权协议约束，**仅限个人自用替换**，不得再分发或商用。本仓库仅提供工具产物（合并/改名后的派生文件），使用风险自负。
