# 上线后如何更新（补日 / 替换 / 暂停 / 改期）

DSH 每次运行都会**新建会话**并重新读取 `discover-beauty-daily/manifest.json` 与当天文件。因此上线后可以随时更新，**不需要改 prompt、也不需要重新创建任务**。

## 0. 升级到新版本（以及会不会自动升级）

**不会自动升级。** DSH 任务只读本地文件；GitHub 仓库更新不会自动覆盖你机器上的副本。不同的安装方式对应不同的升级动作：

| 安装方式 | 如何拿到新版本 |
|---|---|
| 本安装包 / ZIP 复制安装 | 重新下载新版安装包，重新运行 `./install.sh <目标> --force`（或手动覆盖 `discover-beauty-daily/` 与 `discover-beauty-handoff-31days/`） |
| `git clone` 仓库 + `--link` 安装 | 在仓库目录执行 `git pull --ff-only`；链接的 daily/ 文件随之更新（**需手动 pull**，可自行设提醒/定时） |
| `git clone` 仓库 + 复制安装 | `git pull --ff-only` 后重新运行 `visual-edition/install.sh <目标> --force` |
| ChatGPT / Claude 等 Skill 上传 | 重新上传新版 ZIP（宿主不会自动升级已安装的 Skill） |
| 旧版 v0.2.x（Morning Letter 文本 Skill） | 按上面任一方式安装 v0.3.0；旧版不会自动变成新版；若宿主里同时存在旧副本，请替换/移除旧副本后再启用 |

升级后：DSH 任务若路径未变，prompt 通常无需修改、无需重新激活；下一次 07:30 运行即读取新文件。`SKILL.md` 版本号见 frontmatter（当前 `0.3.0`）；可用 `git -C discover-beauty log -1` 或 `visual-edition/STATUS.json` 的 `built_at` 核对。

> 想更接近“自动更新”：`git clone` + `--link` 安装后，你可以在自己的定时器/脚本里定期 `git pull --ff-only`；这仍是你主动配置的更新，不是本任务内置行为。为保证离线可用与内容安全，DSH 投递 prompt **不执行 git / 不联网拉取**。

## 1. 补新的一天（最常见）

以补 2027-01-05 为例：

1. 按视觉规范完成当天视觉，并验收（QA 清单见 `production-kit/qa/QA_CHECKLIST.md`）。
2. 把当天目录放到 `discover-beauty-daily/2027-01-05/`，至少包含：
   - `cover.png`（423×635）
   - `full.png`（1254×1254）、可选 `full@2x.png`（2508×2508）
   - `pages/01-cover.png` … `06-brand-notes.png`
   - 可选 `pages-2x/`
   - `content.json`（当天内容，逐字）
   - `credits.md`（作者/页面/许可/AI 标注/来源）
   - `qa.md`（当天 QA）
3. 登记并置 `ready=true`（推荐用脚本，自动校验尺寸/六页/日期/credits）：
   ```bash
   cd discover-beauty-daily
   python3 _tools/register_day.py \
     --date 2027-01-05 \
     --src /path/to/2027-01-05-output \
     --ai-label "当天 AI/实拍性质一句话"
   ```
   - `--src` 可识别 `full.png`/`day-*.png`、`full@2x.png`/`day-*@2x.png`、`cover.png`、`pages/`、`pages-2x/`、`content.json`、`credits.md`、`qa.md`（或 `qa/qa-report.md`）。
   - 若不使用脚本：手动复制文件，并把 `manifest.json` 中该日条目的 `ready` 改为 `true`，补齐 `cover/full/pages/content/credits/qa` 路径与 `ai_label`。
4. 下一次 07:30 运行会自动使用新视觉。若当天尚未到 07:30，无需重启任务。

> 未 ready 的日期：保持 `ready=false`，DSH 会用当天 content 发文字版兜底（不附图片、不重绘、不用旧内容顶替）。

## 2. 替换/修订某一天的视觉

- 直接替换 `discover-beauty-daily/YYYY-MM-DD/` 下对应文件（保持文件名与尺寸）；同步更新 `credits.md`、`qa.md`，如 `ai_label` 改变也更新 `manifest.json`。
- 不需要改 prompt 或重跑任务。下一次运行读取到新文件。

## 3. 修改 `ai_label` / 文案

- `ai_label`：改 `manifest.json` 当天条目；DSH 会用它生成文末标注。
- 文案：改当天 `content.json`（须与视觉图上的文字一致；若图已定稿，不要只改 JSON 造成不一致）。
- 不要改 `content.json` 中的日期/token/`day` 与文件日期不匹配。

## 4. 暂停 / 恢复 / 删除任务

- 在 DSH → **自动化** → `Discover Beauty Morning Letter`：暂停 / 恢复 / 删除。
- 恢复后仍按 rrule 运行；首投/下一次以任务计划为准。
- 本机任务 id：`schedule-614f70e1-3103-44f1-a806-c808b7703b00`（`active`，每天 07:30 Asia/Shanghai，首投 2027-01-01 07:30）。

## 5. 改时间 / 时区 / 结束日期

- 在 DSH 自动化编辑任务计划（rrule）。
- 生产 prompt 用 `TZ=Asia/Shanghai date +%F` 取当天日期；若改时区，需同步改 prompt 里的时区命令与“当天”的定义。
- 2027-01 结束后：1 月 31 日最后一封后，任务会因超出 `2027-01-01..2027-01-31` 只回「不在本期范围」；可在 2 月 1 日前暂停/删除，或修改 prompt 与 manifest 继续下一期。

## 6. 修改投递规则/口吻

- 在 DSH 自动化任务编辑 prompt（或从 `DSH_VISUAL_EDITION_PROMPT.md` 复制新版）。
- 修改后建议先建一次性固定日期测试任务验证，再让生产任务下一次运行生效。

## 7. 安装到另一台机器/另一个工作区

见 [`INSTALL.md`](INSTALL.md)。核心：复制 `daily/` 与 `production-kit/`、改 prompt 里的绝对路径、新建同计划任务并激活。

## 8. 已知边界

- GitHub 仓库同步：本地 `discover-beauty` 仓库已同步 `visual-edition/`（与本包同源，v0.3.0）；推送/tag 需要仓库写权限（当前环境未配置 GitHub 凭据，待用户授权后推送）。本包本身也可作为独立可分发安装包。
- 字体 Didot / Baskerville / Songti SC 的商用授权仍待确认；公开/商业分发前请确认或替换。
- 08–31 内容为待复核稿（科学/安全表述来自已审校种子库，创意字段为初稿）；正式发布前建议复核。日期是排期不是天象发生日。
