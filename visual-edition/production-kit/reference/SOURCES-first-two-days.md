# 前两日 · 来源、许可与 AI 标注

本文件覆盖 2027-01-01 贝母云 与 2027-01-02 荧光海岸。公开使用时请保留相应说明。

---

## 一、2027-01-01 贝母云

**性质：整张为原版 AI 生成艺术视觉的调整稿。** 不包含真实摄影。

| 项 | 内容 |
|---|---|
| 原始文件 | ChatGPT 生成，原文件名 `贝母云：每日发现美好(1).png`；本包主图 `2027-01-01/day-01-nacreous-clouds.png` |
| 生成 | ChatGPT / gpt-image，2026-12-31 11:19:04 Asia/Shanghai；C2PA `created` 2026-12-31T03:19:04Z |
| C2PA | `digitalSourceType = trainedAlgorithmicMedia`；`claim_generator = OpenAI Media Service API` |
| 原对话 | https://chatgpt.com/c/6b35c71c-bc58-83e8-9317-557e72eaca16（《开发开源美感Skill (1)》，视觉方向 v1.2 中性通透） |
| 本版改动 | 删除封面主题上方 `001 —`；封面右上 `· 001 → · 01/01`；封面左下 `DECEMBER 31, 2026 → JANUARY 1, 2027`；P2/P4/P5 页眉 `001 → 01/01`（P5 页眉整块左移 12px，右侧留白约 24px）；其余像素保持原版。共 6,872 像素变化，全部在允许区域内，区域外 0。 |
| 06 Brand Notes | 本张为原稿基准日，**06 保持原版**（雾山、文字、结构、位置未改）。 |
| 署名/引用建议 | `Discover Beauty · 2027-01-01 贝母云（AI 生成艺术视觉，基于用户确认的原版视觉样张调整日期）` |
| AI 标注 | **必须标注为 AI 生成艺术视觉，不得描述为真实贝母云摄影或纪实。** 本调整稿未携带原 C2PA 签名；来源以原始文件与 `2027-01-01/qa/change-report.json` 为准。 |
| 锚点 SHA-256 | `ff8eacb87dbcc79ccc21c21e31f981a2362b0642c289af7e68745ca5e7a21d38`（原版文件，未修改） |

---

## 二、2027-01-02 荧光海岸

**性质：01–04 为 Pexels 授权真实摄影（03 经调色）+ 本版排版；05 为原版 AI 页；06 文字/结构来自原版 AI 页（叠层），背景为 Pexels 授权真实摄影（调色）。** 不是 ChatGPT 原图生成。

### A. 真实摄影（Pexels License）

许可：**Pexels License** — https://www.pexels.com/license/ （免费使用、含商用；无需署名但建议署名；可修改；不得转售未修改原图、不得暗示 Pexels 或摄影师为产品背书等；完整条款以官网为准。）

| 用在哪 | 摄影师 | Pexels 页面 | 处理 |
|---|---|---|---|
| 01 封面、02 发现页大图 | **Chasing Lyu** | [Blue Lights over Rocks on Sea Coast #26794597](https://www.pexels.com/photo/blue-lights-over-rocks-on-sea-coast-26794597/)（[主页](https://www.pexels.com/@lyulog)） | 裁切为 2:3 竖幅封面（轻微降饱和）与 377:236 横幅大图 |
| 02 发现页小图 | **Maldives Local Adventure** | [Mer sombre lac rive #17272605](https://www.pexels.com/photo/17272605/)（Rasdhoo, Maldives） | 436:216 横幅，近岸受扰动的蓝色光点 |
| 03 诗页底图 | **Magda Ehlers** | [Peaceful Sunset over Calm Ocean Waters #38943010](https://www.pexels.com/photo/peaceful-sunset-over-calm-ocean-waters-38943010/) | 412:635 竖幅；冷调校色（饱和度约 0.45、轻微偏蓝、暗部 +3%）；**氛围图，不是荧光海现场** |
| 04 色彩页材质图 | **Chasing Lyu** | [View of Illuminated Blue Water #26794598](https://www.pexels.com/photo/view-of-illuminated-blue-water-26794598/) | 237:457 竖幅，选无人物的一侧 |
| **06 Brand Notes 背景** | **Atahan Demir** | [Silhouette of Mountain during Sunset #11623802](https://www.pexels.com/photo/silhouette-of-mountain-during-sunset-11623802/) | 412:612 竖幅；冷调校色（饱和度 0.50、R×0.94 / G×0.99 / B×1.08、暗部 +5%、gamma 0.90）+ 顶部最高 30% 浅蓝灰雾渐隐至 y=400；**氛围图，不是荧光海现场** |

说明：
- 01/02/04 为真实海洋生物发光现象摄影（具体拍摄地/时间以 Pexels 页面为准）；03、06 为真实暮色/海岸氛围摄影，**不是**生物发光现场，不作现象证据。
- 色卡为编辑选色，不是像素取样。
- 完整审计（文件哈希、处理参数、未采用候选）见 `../discover-beauty-day-02/SOURCES.md`；本包 `credits/SOURCES-2027-01-02-full.md` 为副本。

### B. 原版锚点（AI 生成）

| 项 | 内容 |
|---|---|
| 文件/规格 | 原版中性六联页，1254×1254；SHA-256 `ff8eacb87dbcc79ccc21c21e31f981a2362b0642c289af7e68745ca5e7a21d38` |
| 生成 | ChatGPT / gpt-image，2026-12-31 11:19:04 Asia/Shanghai；C2PA `trainedAlgorithmicMedia` |
| 本版用途 | 版式视觉基准；**05 Shared Wonders** 整页沿用原版（仅页眉 `001 → 01/02` 且右侧留白约 24px）；**06 Brand Notes** 的文字/线条（`DISCOVER BEAUTY` 字标、`A little wonder, every morning.`、`与美好，不期而遇。`、细竖线、短横线）作为像素叠加层原样保留，仅替换背景图 |
| AI 标注 | **05 是 AI 生成页；06 的文字/结构来自 AI 生成原版。** 06 的新背景为真实摄影（调色）。请分别标注，不混称。 |

### C. 事实与文案来源

| 来源 | 用途 | 链接 / 记录 |
|---|---|---|
| Smithsonian Ocean, *Six Ways to See Ocean Bioluminescence*（2015-06） | 种子库主来源入口（甲藻等受扰动发光） | https://ocean.si.edu/ocean-life/six-ways-see-ocean-ocean-bioluminescence （本次直接访问遇 403 验证；沿用上游 `source-audit.md` 第 17 行已核对记录） |
| NOAA Ocean Exploration, *What is bioluminescence?* | 生物发光是生物化学反应；通常为蓝色；不同物种机制不同 | https://oceanexplorer.noaa.gov/ocean-fact/bioluminescence/ （2026-12-31 访问） |
| NPS Point Reyes National Seashore, *Other Life Forms*（*Dinoflagellates and Bioluminescence*） | 近岸甲藻发光与地方性观测提示 | https://www.nps.gov/pore/learn/nature/otherlifeforms.htm （2026-12-31 访问） |
| 上游 `discover-beauty/references/wonders-library.md` 第 17 条 | 主题定义、浪漫句、观赏提示 | 诗页两行取自该条「浪漫句」原文 |
| 上游 `source-audit.md` / `viewing-audit.md` 第 17 行 | 事实与观赏条件审校 | 没有全球通用季节；取决于当地种群、水温、海况；加州 Point Reyes/Tomales Bay 夏秋、无月或月亮未升起的暗夜较有利；不要涉入不明藻华水体 |

页面口径：正文不写具体物种、不承诺可见；出现条件写成「海湾或海岸 / 水温与海况合适 / 无月或月亮未升起」；加州「夏秋」案例只保留在 JSON 的 `where_note` 与来源说明里。

### D. 字体

Didot（英文标题/标签）、Baskerville（日期/品牌句）、Songti SC（中文）——均为 macOS 自带字体，用于 Day 2 的 01–04 重建；06 沿用原版文字叠层（字形原样）。原版字形由 AI 生成，不是标准字库。字体文件未随包分发；商业发布前需确认授权或替换。

---

## 三、AI / 实拍标注建议（可直接放在配文或图注）

- **2027-01-01 贝母云**：`AI 生成艺术视觉；基于 ChatGPT 原版视觉样张调整日期与封面版式。非纪实摄影。`
- **2027-01-02 荧光海岸**：`01–04 为 Pexels 授权真实摄影（03 经调色）；05 沿用原版 AI 生成视觉；06 文字结构来自原版 AI 视觉、背景为 Pexels 授权真实摄影（经调色）。封面/发现/色彩页为荧光海真实摄影；诗页与结尾页背景为氛围图，非现场记录。`
- 摄影署名（建议保留）：Chasing Lyu、Maldives Local Adventure、Magda Ehlers、Atahan Demir（均 via Pexels，Pexels License）。

---

## 四、边界

- 未修改上游 `discover-beauty` 仓库（MIT + CC BY 4.0）。
- 未发布到任何平台；未启用或修改 DSH 定时任务（`Discover Beauty Morning Letter` 仍为 paused）。
- 未使用未授权图片或用户个人照片。
