# Discover Beauty · 每日视觉投递目录（DSH）

用途：DSH 定时任务「Discover Beauty Morning Letter」每天 07:30（Asia/Shanghai）读取 `manifest.json` 的当天条目；`ready=true` 才投递当天六页视觉，缺图/未就绪时用当天内容投递文字版兜底（不附图片、不重绘、不用旧内容顶替）。

## 当前状态

- `2027-01-01` 贝母云：**ready**（原版 AI 调整版；删封面序号、`01/01`；06 原版）
- `2027-01-02` 荧光海岸：**ready**（原版版式重建；真实摄影；06 原版叠层 + 新背景）
- `2027-01-03` 幻日：**ready**（豆包视觉设计 agent 交付；AI 生成艺术视觉已逐张标注 + Pexels 实拍材质；16/16 QA PASS）
- `2027-01-04` 月虹：**ready**（豆包视觉设计 agent 交付；QA 14/14 PASS）
- `2027-01-05` 钻石尘：**ready**（豆包视觉设计 agent 交付；封面/黑带/署名归属经主编辑复核修正；AI 画面逐张标注 + Pexels 实拍霜晶）
- `2027-01-06` 22 度日晕：**ready**（豆包视觉设计 agent 交付；QA 14/14 PASS）
- `2027-01-07` 环地平弧：**ready**（豆包视觉设计 agent 交付；05 页眉留白/06 下带经修正；QA 14/14 PASS）
- `2027-01-08` 虹彩云、`2027-01-09` 布罗肯幽灵、`2027-01-10` 乳状云、`2027-01-11` 火山闪电、`2027-01-12` 熔岩湖：**ready**（豆包视觉设计 agent 交付；逐日 QA 通过；AI 生成画面逐张标注）
- `2027-01-13` 冰川蓝冰、`2027-01-14` 冰泡湖：**ready**（豆包视觉设计 agent 交付；QA 通过）
- `2027-01-15` 至 `2027-01-31`：制作/验收中（`ready=false`）

> 以 `manifest.json` 的 `ready` 字段为准（当前 **14/31 天 ready：01-01 至 01-14**）。每次登记新一天请用 `_tools/register_day.py`（校验尺寸、六页、content 日期与 credits 后才写入并置 `ready=true`）。全部 31 天内容已内置在 `content/YYYY-MM-DD.json`，未就绪日期的文字版兜底直接读取它。

## 上线状态：**已激活（ACTIVE）**

- 生产任务 `Discover Beauty Morning Letter`（`schedule-614f70e1-3103-44f1-a806-c808b7703b00`）：**active**，每天 07:30（Asia/Shanghai），首投 **2027-01-01 07:30**；`updatedAt=2026-12-31T09:40:35.320Z`。
- 已做三次真实投递测试，均 PASS：01-01 视觉版（17:23，`session-120850b9…`）、01-03 视觉版（17:40，`session-29b84e42…`）、01-08 文字兜底（17:52，`session-0a77d10e…`）；详见 `_qa/DSH_TEST_REPORT_2026-12-31.md`。测试任务为一次性，已清理（快照 `_qa/test-tasks-snapshot-2026-12-31.json`）。
- **兜底（用户 17:38 指示）**：若某天视觉未就绪，DSH 用当天 `content/YYYY-MM-DD.json` 投递简短文字版并注明「视觉版就绪后会自动更新」，不附图片、不重绘、不用旧内容顶替；就绪时投递六页视觉。
- **上线后仍可更新**：每次运行创建新会话并重新读取 `manifest.json` 与当天文件；新增/替换某天视觉只需更新文件与 manifest，无需改 prompt 或重新激活。修改任务 prompt/规则可在 DSH 自动化页面操作，也可暂停/恢复。

## 每天目录结构

```
YYYY-MM-DD/
  cover.png        # 423×635 外层封面（第一屏只放它）
  full.png         # 1254×1254 六联页
  full@2x.png      # 可选 2508×2508
  pages/01-cover.png ... 06-brand-notes.png
  pages-2x/        # 可选
  content.json     # 当天内容（逐字）
  credits.md       # 图源/许可/AI 标注
  qa.md            # 当天 QA 摘要
```

## 新增/更新某天（上线后仍可滚动更新）

1. 把验收过的视觉文件放进 `YYYY-MM-DD/`（结构同上），补 `content.json`、`credits.md`、`qa.md`。
2. 修改 `manifest.json` 该日条目：`ready=true`，填 `cover`/`full`/`pages`/`content`/`credits`/`qa` 相对路径，更新 `ai_label`。
3. 不需要改 DSH 定时任务 prompt——它每次运行都重新读取 manifest 与当天文件；因此**上线后仍可更新/替换/补日**。
4. 未就绪的日期保持 `ready=false`；DSH 用当天内容投递文字版兜底（见上），不附图片、不拿旧内容或 AI 重绘顶替。

## 监管

- 视觉资产与来源以 `discover-beauty-handoff-31days/` 的规范/内容/QA 为准；01–02 完成件见 `discover-beauty-launch-2027-01-01_02/`。
- DSH prompt 备份：`DSH_VISUAL_EDITION_PROMPT.md`；任务为 `Discover Beauty Morning Letter`（id `schedule-614f70e1-3103-44f1-a806-c808b7703b00`），每天 07:30，首次 2027-01-01 07:30；**已激活（active）**。
