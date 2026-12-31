# DSH 视觉版上线前测试与激活报告

- 报告日期：2026-12-31（Asia/Shanghai）
- 生产任务：`Discover Beauty Morning Letter`（id `schedule-614f70e1-3103-44f1-a806-c808b7703b00`），每天 07:30 Asia/Shanghai，首次计划 **2027-01-01 07:30**，target=new（新会话）
- 两次测试均为一次性测试任务、target=new，不向任何外部渠道发送，不替用户发布内容；测试任务结束后已清理（快照见 `_qa/test-tasks-snapshot-2026-12-31.json`），生产任务保留。

## 测试一：2027-01-01 固定日期（链路/图片/文件卡）

- 测试时间：2026-12-31 17:23:00
- 测试任务：`Discover Beauty 视觉版试投（测试，一次）`，id `schedule-b37f9786-5f2d-4ed9-86ab-807b24f71143`（已删除，记录见快照）
- 新会话：`session-120850b9-8aa3-4cec-969c-2b2a846844fa`（cwd `/Users/floraxu/Documents/观屹`，agentPreset standard，delegationDepth 0）
- 投递记录：`scheduledAt 2026-12-31T09:23:00Z`、`deliveredAt 2026-12-31T09:23:00.069Z`
- 结果：**PASS**
  - 只读读取 `manifest.json`、`content.json`、`credits.md`、`qa.md`，核对当日文件，`read_image` 检查 cover/full；**未修改任何文件**、未联网。
  - 最终回复顺序：封面图 → 主题/日期/封面句/诗页两行 → 六联页图 → WHAT IS IT / 出现条件 / 今日情绪 / 今日色彩（4 个色值） / 六页单页文件名 → AI/实拍标注 + credits/qa 链接 + 「2027-01 视觉版 · 第 1 天」。
  - `turn/end reason=completed`；`present` 2 次共 8 个文件（cover.png、full.png、六张单页）；DSH 桌面 App 中图片与文件卡正常显示（截图 `_qa/dsh-test-session-app-screenshot.webp`）。
  - 未输出旧版 Morning Letter 长信，未改写事实/文案。

## 测试二：2027-01-03 固定日期（新登记日 + 生产逻辑 + 2x）

- 测试时间：2026-12-31 17:40:00
- 测试任务：`Discover Beauty 视觉版终测（01-03，一次）`，id `schedule-cb12d7c2-aee7-423a-88de-9aee72dba90e`（已删除，记录见快照）
- 新会话：`session-29b84e42-e845-4685-928b-d89cd1ecd8c1`
- 投递记录：`scheduledAt 2026-12-31T09:40:00Z`、`deliveredAt 2026-12-31T09:40:00.062Z`
- 结果：**PASS**
  - 代理只读调用 `read`（manifest/content/credits/qa）、`glob`、`read_image`（cover/full）与一次只读 `bash` 校验；未修改文件、未联网。
  - 最终回复：封面 → 幻日 / 2027-01-03 / SUNDAY / 01/03 / `A quiet companion beside the sun.` / 诗页两行 → 六联页 → WHAT IS IT 要点（逐字）、出现条件、情绪、色彩「幻日冰金」4 色值、六页文件名 → AI/实拍标注（AI 生成 art / Pexels 实拍 / 原版 05/06）+ credits/qa → 「2027-01 视觉版 · 第 3 天」。
  - `present` 3 次共 9 个文件：cover.png、full.png、full@2x.png、六张单页；`deliverables/presented` 记录齐全；`turn/end reason=completed`。
  - 验证了「按 manifest 读取新登记日期」与 `full@2x` 路径生效。

## 上线与兜底（按用户 17:38 指示）

- 用户要求：若不能确保首周视觉，先用现有素材保证上线没问题。
- 已做：
  1. 验收并登记豆包视觉 agent 的 01-03「幻日」；当前 `ready=true`：2027-01-01、2027-01-02、2027-01-03。
  2. 生产 prompt 增加**文字版兜底**：当天 `ready=false` 或图片缺失时，用当天 content 输出文字版并注明「视觉版就绪后会自动更新」，不附图片、不重绘、不用旧内容顶替；`ready=true` 时投递六页视觉。
  3. **生产任务已激活（status=active）**，`updatedAt=2026-12-31T09:40:35.320Z`；首投 2027-01-01 07:30；之后每天 07:30。
  4. 01-04 至 01-07 继续由豆包 agent 与备份线补齐；每完成一天经 `_tools/register_day.py` 校验后写入 `discover-beauty-daily/` 并更新 `manifest.json`，**无需修改 prompt 或重新激活**。

## 测试三：2027-01-08 文字版兜底（17:52）

- 测试任务：`Discover Beauty 文字兜底终测（01-08，一次）`，id `schedule-c64a9a13-f498-4425-a34b-1107a9bc526b`（一次性，已清理，记录见快照）
- 触发：`scheduledAt 2026-12-31T09:52:00Z`、`deliveredAt 2026-12-31T09:52:00.079Z`，新会话 `session-0a77d10e-61e2-493b-a83f-a0f063cbc114`
- 结果：**PASS**
  - 读取 `manifest.json` 确认 `2027-01-08` 的 `ready=false`；读取 `content/2027-01-08.json`（内容路径回退已内置全部 31 天）。
  - 最终回复为纯文字版：开头「今天的六页视觉还在收尾，先以文字版抵达。」；主题中英文、日期/星期/token、`cover_line`、诗两行、`what_title`/`what_body` 逐字、3 条条件、情绪、4 个色值、来源链接、`notes` 提醒；文末「今日为文字版；视觉版就绪后会自动更新，无需重新订阅。」与「2027-01 视觉版 · 第 8 天」。
  - `toolCalls` 无 `present`、无图片；`deliverables/presented` 为空；`turn/end reason=completed`；未修改任何文件。

## 最终状态（截至 2026-12-31 18:00 前后）

- `ready=true`：**2027-01-01 至 2027-01-07（首周 7 天全部就绪）**；后续日期滚动补齐，以 `manifest.json` 为准。
- 生产任务：**active**，首投 2027-01-01 07:30（Asia/Shanghai），每天 07:30；prompt 已包含 31 天内容回退与文字兜底。
- 三次真实投递测试全部 PASS：01-01 视觉版、01-03 视觉版、01-08 文字兜底。测试任务均已清理；仅保留生产任务。

## 上线后更新机制（已确认）

- DSH 每次运行都创建新会话并重新读取 `discover-beauty-daily/manifest.json` 与当天文件；因此：
  - 新一天就绪：把验收后的 `YYYY-MM-DD/` 文件放好、更新 `manifest.json` 该日 `ready=true` 与路径即可；下一次运行自动采用。
  - 替换某天视觉：替换该日文件/说明，保持 manifest 路径；下一次运行使用新文件。
  - 修改投递文案/规则：可在 DSH 自动化页面或通过工具编辑任务 prompt；可随时暂停/恢复。
- 已由两次测试验证：不同测试指向不同日期，代理均按 manifest 与当天目录读取（01-01 与 01-03），未依赖硬编码内容。

## 证据文件

- 测试一会话：`~/.dsh/sessions/--Users-floraxu-Documents-~89C2~5C79--/session-120850b9-8aa3-4cec-969c-2b2a846844fa/session.v4.jsonl.zstd`
- 测试二会话：`~/.dsh/sessions/--Users-floraxu-Documents-~89C2~5C79--/session-29b84e42-e845-4685-928b-d89cd1ecd8c1/session.v4.jsonl.zstd`
- 测试任务快照：`_qa/test-tasks-snapshot-2026-12-31.json`
- App 截图（测试一）：`_qa/dsh-test-session-app-screenshot.webp`
- 当前任务状态以 `~/.dsh/storages/schedule.json` 与 DSH 自动化页面为准。
