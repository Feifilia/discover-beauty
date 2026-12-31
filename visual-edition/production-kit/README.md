# Discover Beauty · 31 天视觉系统交接包（给豆包视觉设计 agent）

**版本：** v1.1 · 2026-12-31（晚间状态更新）  
**目标：** 把 2027 年 1 月 **完整 31 天的视觉系统规范、内容、基准样例、模板与 QA** 一次性交清，让豆包视觉设计 agent 可以**并行生产 01-03 至 01-31**；01-01 与 01-02 已完成并锁定，作为审美与版式标准。  
**交接人：** 主编辑（本会话）；**接手人：** 豆包视觉设计 agent。

> **重要边界（v1.1）：** 本包最初生成时只有 01-01、01-02 两天成品；截至 2026-12-31 晚间，**首周 01-01 至 01-07 已全部交付并验收**，01-08 至 01-14 也已交付验收（共 14 天 ready）；01-15 至 01-31 仍在滚动制作/验收中。**当前已就绪日期以 `../discover-beauty-daily/manifest.json` 的 `ready=true` 为准**；本包内 `reference/days/` 仍只保留 01-01、01-02 两天基准。31 天内容中，01–07 为定稿，08–31 为基于已审校种子库的待复核稿。请勿把「31 天内容已齐」误读为「31 天视觉已完成」。

## 先读这三份

1. **[`VISUAL_SYSTEM_SPEC.md`](VISUAL_SYSTEM_SPEC.md)** — 唯一视觉规范：画布/六页网格、逐页坐标与字号、日期规则、封面无序号、05 固定、06 只换背景、4 枚色卡、文字留白、影像与 AI 标注、生产路线、QA。  
2. **[`DOUBAO_AGENT_BRIEF.md`](DOUBAO_AGENT_BRIEF.md)** — 可直接粘贴给豆包视觉设计 agent 的任务摘要（含首批 01-03、分批节奏、输出命名）。  
3. **[`content/31-day-content.json`](content/31-day-content.json)** — 31 天完整结构化内容；可读版 [`content/31_DAY_BRIEFS.md`](content/31_DAY_BRIEFS.md)；顺序 [`content/month-2027-01-order.json`](content/month-2027-01-order.json)。

## 包里有什么

```text
discover-beauty-handoff-31days/
├── README.md                         # 本文件
├── VISUAL_SYSTEM_SPEC.md             # 31 天视觉规范（核心）
├── DOUBAO_AGENT_BRIEF.md             # 给豆包 agent 的交接摘要（可直接粘贴）
├── content/
│   ├── 31-day-content.json           # 31 天结构化内容（01–07 定稿；08–31 待复核稿）
│   ├── 31_DAY_BRIEFS.md              # 31 天逐日可读简报
│   ├── week-2027-01-01_2027-01-07.json  # 首周 7 天定稿内容（含图片方向/来源/规则）
│   ├── month-2027-01-order.json      # 31 天日期/星期/token/主题顺序
│   └── seed-extract.json             # 31 条种子原文（科学/观赏/浪漫句/来源）
├── reference/
│   ├── original-neutral-sixpage.png  # 原版锚点（1254×1254，AI 生成）
│   ├── original-source.json          # 锚点元数据/C2PA
│   ├── days/2027-01-01/              # Day 1 成品（主图/封面/单页/对照/QA）
│   ├── days/2027-01-02/              # Day 2 成品（主图/@2x/封面/单页/2x 单页/对照/QA）
│   ├── QA_REPORT-first-two-days.md   # 前两日验收报告
│   └── SOURCES-first-two-days.md     # 前两日来源、许可、AI 标注
├── templates/
│   ├── README.md                     # 模板/工具用法
│   ├── day-02-reference/             # Day 2 HTML/CSS 母版样例 + 处理素材 + 脚本
│   └── tools/
│       ├── apply_calendar_to_anchor.py  # 生成任意日期的 05（及封面日期页）
│       ├── make_brand_notes.py          # 06：原版文字/结构叠层 + 当天新背景
│       └── README.md
├── credits/
│   ├── SOURCES-first-two-days.md     # 参考日完整来源/许可/AI 标注
│   ├── SEED_SOURCES.md               # 31 天种子来源入口
│   └── ...
└── qa/
    └── QA_CHECKLIST.md               # 每天交付前逐项验收
```

## 当前进度

| 范围 | 视觉成品 | 内容 | 说明 |
|---|---|---|---|
| 2027-01-01 贝母云 | ✅ 完成（锁定） | ✅ 定稿 | 原版 AI 视觉调整版；删封面序号、`· 01/01`、页眉 `01/01`、05 页眉留白；06 原版 |
| 2027-01-02 荧光海岸 | ✅ 完成（锁定） | ✅ 定稿 | 原版版式重建；真实摄影 + 06 原版叠层/新背景；文字留白 ≈24px |
| 2027-01-03 幻日 | ✅ 已交付并验收（豆包 agent；QA 16/16） | ✅ 定稿 | AI 生成艺术视觉（封面/02 大图/03/06，逐张标注）+ Pexels 实拍冰晶材质（02 小图/04）；已登记 daily |
| 2027-01-04 月虹 | ✅ 已交付并验收（豆包 agent；QA 14/14） | ✅ 定稿 | AI 生成现象主图（逐张标注）；04 材质/06 背景为 Pexels 实拍（复用现有素材并调色）；已登记 daily |
| 2027-01-05 钻石尘 | ✅ 已交付并验收（豆包 agent） | ✅ 定稿 | AI 生成主画面（逐张标注）+ Pexels 实拍霜晶；封面/黑带/署名归属经主编辑复核修正；已登记 daily |
| 2027-01-06 22 度日晕 | ✅ 已交付并验收（豆包 agent；QA 14/14） | ✅ 定稿 | AI 生成主画面（逐张标注）+ Pexels 实拍霜晶；已登记 daily |
| 2027-01-07 环地平弧 | ✅ 已交付并验收（豆包 agent；QA 14/14） | ✅ 定稿 | AI 生成艺术视觉（逐张标注），本日无真实摄影；05 页眉留白/06 下带修正后 PASS；已登记 daily |
| 2027-01-08 至 01-12 | ✅ 已交付并验收（豆包 agent；逐日 QA 通过） | 🟡 待复核稿 | 虹彩云、布罗肯幽灵、乳状云、火山闪电、熔岩湖；AI 生成画面逐张标注，无真实摄影；已登记 daily |
| 2027-01-13 至 01-14 | ✅ 已交付并验收（豆包 agent；逐日 QA 通过） | 🟡 待复核稿 | 冰川蓝冰、冰泡湖；AI 生成画面逐张标注；已登记 daily |
| 2027-01-15 至 01-31 | ⏳ 制作/验收中（按日滚动） | 🟡 待复核稿 | 科学/观赏提示来自已审校种子库；创意字段（英文句、诗、色名、色卡、图意）为初稿，使用前请复核 |

## 给豆包 agent 的最小规则（速查；完整见规范）

1. **1254×1254 六联页**；六页顺序固定；不删/不加/不换位。
2. **日期 `MM/DD`**（如 `01/03`）；**封面主题上方无序号**；右上三行 `DAILY` / `WONDERS` / `· 01/03`；封面左下 `JANUARY 3, 2027`；P2/P4/P5 页眉 `01/03`；06 无日期；全图无 `001`、无 `01.03` 点号。
3. **05 Shared Wonders 原版固定**（只同步页眉日期、右侧留白约 24px）；**06 Brand Notes 原版文字/结构固定，每天只换背景**（上方亮承托深色字、下方 y≈400–455 暗承托白色中文），不重打字、不改位置/颜色。
4. **04 色卡恰好 4 枚**；色值用当天 `color_swatches`。
5. **文字左右留白约 24px**（≥20px），不压边、不溢出；图片与文本不得互相遮挡。
6. **逐字使用当天内容**；不改写、不新增事实；条件性表述与安全提示保留；发现疑点先报告。
7. **影像真实、标注清楚**：01–04 优先授权真实摄影；03/06 是氛围图；危险/不可达主题只用官方/科研/授权影像，不摆拍冒险；AI 生成/插画必须明确标注，不冒充纪实；不把 05 原版 AI 页说成当日实拍。
8. **每天交付**：主图 1254（+2x 如有）、cover、六页单页、content.json、credits、qa-report、对照/哈希；缺一不可。
9. **批次**：先 01-03 → 通过后 01-04 至 01-07 → 01-08 起按周分批；不要一次铺开 29 天。
10. **字体**：macOS Didot / Baskerville / Songti SC（授权待确认）；其他环境请用已授权同气质字体并记录替换。

## 已完成的基准

- **Day 1 对照**：`reference/days/2027-01-01/qa/compare-cover.png`（封面）、`compare-cover-detail.png`（删序号/右上日期）、`compare-headers.png`（页眉）、`compare-full.png`；主图 `day-01-nacreous-clouds.png`。
- **Day 2 对照**：`reference/days/2027-01-02/qa/compare-anchor-vs-day02.png`、`compare-p1..p4.png`；主图 `day-02-fluorescent-coast.png`。
- **前两日验收**：`reference/QA_REPORT-first-two-days.md`；**来源/许可**：`reference/SOURCES-first-two-days.md`。
- **完整工作项目**（在交接包之外的主工作区）：`../discover-beauty-visual-system/`、`../discover-beauty-day-02/`、`../discover-beauty-launch-2027-01-01_02/`。

## 上线/发布边界（再次提醒）

- 2027-01-01 是 **AI 生成艺术视觉的调整稿**；2027-01-02 的 05 是原版 AI 页、06 文字/结构来自原版 AI 页（背景及 01–04 为真实摄影，03/06 背景经调色）。对外发布须明确标注。
- 字体授权需在正式商用前确认。
- DSH 定时任务 `Discover Beauty Morning Letter` **已激活（2026-12-31 17:40）**，每天 07:30、首投 2027-01-01 07:30；01-01 与 01-03 两次真实投递测试 PASS；未就绪日以当天文字版兜底。投递目录与 prompt 见 `../discover-beauty-daily/`，上线/更新/安装说明见 `../discover-beauty-2027-01-install/`。
- **上游 GitHub 仓库未改动、未推送**；本交接包与安装包不包含公开推送配置。
- 01-06 至 01-31 的视觉与 08–31 内容复核是下一步；豆包 agent 与主编辑/备份线可并行；每日以 `discover-beauty-daily/manifest.json` 的 `ready` 与 `credits.md` 为准。

---

*版本与变更：v1.0（2026-12-31）首次交接；v1.1（2026-12-31 晚）更新进度与 DSH 上线状态。后续每日验收结果以 `discover-beauty-daily/` 为准，本包模板/规范保持稳定。*
