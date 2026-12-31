# 31 天内容文件说明

| 文件 | 用途 |
|---|---|
| [`31-day-content.json`](31-day-content.json) | **主文件**：31 天完整结构化内容（每天一个对象，字段见下） |
| [`31_DAY_BRIEFS.md`](31_DAY_BRIEFS.md) | 可读版：31 天逐日简报（便于设计 agent 阅读） |
| [`days/2027-01-DD.json`](days/) | 单日 JSON（与主文件对应；方便逐日分发） |
| [`month-2027-01-order.json`](month-2027-01-order.json) | 31 天顺序/日期/星期/token/主题/种子条目 |
| [`week-2027-01-01_2027-01-07.json`](week-2027-01-01_2027-01-07.json) | 首周 7 天定稿结构（含出处与图片方向） |
| [`seed-extract.json`](seed-extract.json) | 31 条种子原文（科学解释/观赏提示/浪漫句/来源入口） |

## 成熟度

- **Day 01–07：定稿**（`content_status: "final"`）。Day 01–02 已出图并锁定；Day 03–07 已由豆包 agent 交付并验收（首周 7/7 ready）；最新 ready 以 `../../discover-beauty-daily/manifest.json` 为准。
- **Day 08–31：待复核稿**（`content_status: "draft_for_review"`）。其中 `seed_science_full`、`seed_romance`、`where_note` 为已审校种子库原文；`what_body`、`where_items`、`feeling`、`poem_lines`、`cover_line`、`caption_en`、`color_title`、`color_swatches`、`image_directions`、`notes` 为按规则整理的初稿。正式发布前需主编辑复核。
- `source_refs.title` 为来源页/论文主题描述（种子库原条目主要是机构名 + URL）；URL 按种子原样；发布前可按需核对原题。

## 每天字段

| 字段 | 用途 / 约束 |
|---|---|
| `day` / `date` / `weekday` / `token` / `date_en` | 日期；token 固定 `MM/DD`；星期按 Asia/Shanghai |
| `seed_entry` / `seed_number` / `seed_name` / `category` | 种子来源信息 |
| `theme_zh` / `theme_en` / `cover_title` | 主题显示名（封面用 `cover_title`；长种子名已缩短，如 Day 21 海底冰指、Day 24 马尾瀑布） |
| `cover_line` | 封面英文斜体句（≤36 字符） |
| `what_title` / `what_body` | 发现页标题与正文（正文 45–68 字符，最多 4 行；科学事实来自种子） |
| `where_items` | 3 条短条件（每条建议 4–8 字符、≤9 字符；右栏每行一条） |
| `where_note` | 完整观赏提示/安全提示（不印在页面上；供视觉选择与文案核对） |
| `feeling` | 3 个情绪词（每天 3 个二字词；Day 1 为原版四字“珍珠虹彩”） |
| `caption_en` | 发现页英文斜体图注（≤42 字符，Day 1/5 为原版语境可略长） |
| `poem_lines` | 诗页两行（第 1 行 ≤12 字符、第 2 行 ≤13 字符；一般取自种子浪漫句） |
| `color_title` | 4 个汉字 |
| `color_swatches` | 4 枚：`name`（2–4 汉字）+ `approx`（#RRGGBB） |
| `color_body` | 固定：`大自然的调色盘，每天都有新的颜色。` |
| `image_directions` | 6 个图意：`cover` / `discovery_big` / `discovery_small` / `poem_bg` / `color_texture` / `brand_notes_bg` |
| `source_refs` | 来源：`publisher` / `title` / `url` |
| `notes` | 安全、误认、图片限制、日期≠观赏窗口等提醒 |
| `content_status` / `science_source` | 成熟度与科学来源说明 |

## 版式适配（已实测）

用模板的真实字体（Songti SC / Didot）按 1254 画布测量过 31 天：

- 发现页正文全部 ≤4 行；标题全部在左栏内；右栏 3 条条件 + 情绪行全部不超右缘（右留白约 24px；Day 1 为原版锚点，不适用重建页坐标）。
- 封面英文句、诗页两行、图注（≤2 行）均在安全宽度内（个别为贴边余量小、已调整：Day 6 条件、Day 12/23 诗句）。
- 仍请在出图后按 `qa/QA_CHECKLIST.md` 复核；不同字体/浏览器渲染会有 1–3px 差异。

## 使用方式

- 设计 agent 每天读取 `content/days/YYYY-MM-DD.json` 或主文件对应对象；文字逐字使用。
- 不修改 `seed_science_full` / `where_note` 的科学与安全表述；如对创意字段有更好写法，先交主编辑确认，不要直接改事实。
- **日期是排期，不是事件发生日**；不要写「今晚可见」等。
