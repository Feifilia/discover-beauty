# Credits · 2027-01-03 · 幻日 / Sun Dogs

## 真实摄影（授权可商用）

| 用途 | 文件 | 来源 | 许可 | 调色 |
| --- | --- | --- | --- | --- |
| 02 小图（结霜/冰晶特写）、04 材质图 | `assets/sources/pexels-18003397.jpg` → `assets/processed/p2-small.jpg`、`p4-texture.jpg` | Pexels photo #18003397，https://www.pexels.com/photo/18003397/（摄影师署名：Jean-Paul Wettstein，**交付前请以图源页复核拼写**） | Pexels License（免费商用，无需署名，署名仍保留） | 降饱和至 0.40–0.42、提亮与轻微冷调，未改变主体结构 |

## AI 生成（非纪实，已按规范明确标注）

| 用途 | 文件 | 说明 |
| --- | --- | --- |
| 01 封面底图 | `assets/sources/ai_sundogs_vertical.png` → `assets/processed/cover.jpg` | AI 生成：低太阳 + 两侧幻日 + 淡 22° 晕弧 + 雪原与暗树线；不是当日实拍 |
| 02 大图 | `assets/sources/ai_sundogs_wide.png` → `assets/processed/p2-big.jpg` | AI 生成：同题材宽幅；不是当日实拍 |
| 03 诗页底图 | `assets/sources/ai_pale_sky.png` → `assets/processed/p3.jpg` | AI 生成：淡冷天空薄卷云与柔光；仅作氛围底，不是现象现场 |
| 06 背景 | `assets/sources/ai_dusk_pines.png` → `assets/processed/p6.png` | AI 生成：上亮下暗冬日暮色雪林；仅换背景，文字层沿用原版 |

生成工具：Doubao 图像生成（模型 `seedream_5.5`），2026-12-31。按 VISUAL_SYSTEM_SPEC §6.1 第 3 条，AI 图须标注且不得冒充纪实——本日 01/02/03/06 均如此标注。

## 原版锚点素材（沿用，未重画）

- 05 Shared Wonders：原版 2×2 图格页（AI 生成，含 C2PA `trainedAlgorithmicMedia`），仅把页眉日期同步为 `— COMMUNITY · 01/03`、右侧留白 24px，其它像素不变（`templates/tools/apply_calendar_to_anchor.py` 报告 changed_pixels_outside_allowed_regions=0）。
- 06 Brand Notes：文字 / 字标 / 细竖线 / 中文 / 短横线全部来自原版叠层（`templates/tools/make_brand_notes.py`），本日只替换背景。

## 事实与文字来源

- Hong Kong Observatory《Sun Dogs》：https://www.weather.gov.hk/en/education/earth-science/optical-phenomena/00140-sun-dogs.html
- Met Office《Optical effects》：https://weather.metoffice.gov.uk/learn-about/weather/optical-effects
- 文案：`content/days/2027-01-03.json`，逐字使用，未改写。

## 字体

Didot / Baskerville / Songti SC（macOS 系统字体）。**商用授权仍待主编辑确认**，与交接包 README 的待确认项一致。
