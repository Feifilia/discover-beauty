# Discover Beauty · 2027 年 1 月视觉版安装包

**A little wonder, every morning.**  
2027-01 每日六页视觉 · DSH 每日 07:30 投递 · 31 天内容完整，视觉按日滚动补齐。

- 打包日期：2026-12-31（Asia/Shanghai）
- 版本：`2027-01-install-v1.0`
- 当前已就绪视觉：**见 [`STATUS.json`](STATUS.json)**（`visual_ready_days`）；未就绪日期在 DSH 中自动以当天文字版兜底，不会空投。
- 生产任务：DSH `Discover Beauty Morning Letter`，每天 07:30（Asia/Shanghai），首投 **2027-01-01 07:30**。

## 一键安装（推荐，适用于本包或仓库 `visual-edition/`）

```bash
cd visual-edition            # 或解压后的安装包目录
./install.sh ~/Documents/DiscoverBeauty
```

脚本会复制 `daily/` 与 `production-kit/` 到目标目录，并生成路径已填好的 `dsh-task-prompt.txt`；按提示在 DSH 新建每天 07:30、目标为新会话的定时任务并粘贴即可。加 `--link` 可用符号链接方式安装（适合 git clone 用户：之后 `git pull` 即可更新文件，但**仍不会自动升级**，需要你手动 pull）。详见 [`INSTALL.md`](INSTALL.md) 与 [`UPDATE.md`](UPDATE.md)。

> **安装后默认体验：** 仓库同时提供 Skill 入口。当安装包包含 `visual-edition/` 且宿主能显示本地图片时，`SKILL.md` 会优先走 **2027-01 视觉版**；不支持本地图片的宿主回退到 Morning Letter 文字体验。DSH 的每日投递是已经实测的完整视觉体验。

---

## 包里有什么

```text
discover-beauty-2027-01-install/
├── README.md             ← 本文件
├── INSTALL.md            ← 在 DSH（或兼容 Agent）上安装每日视觉投递
├── UPDATE.md             ← 上线后如何补日 / 替换 / 暂停 / 改期
├── STATUS.json           ← 当前 ready 日期、任务状态、包内版本（机器可读）
├── daily/                ← 【直接使用】DSH 每日投递目录
│   ├── manifest.json               31 天清单；ready=true 才投递六页视觉
│   ├── DSH_VISUAL_EDITION_PROMPT.md  生产 prompt + 两个测试 prompt
│   ├── YYYY-MM-DD/                 cover / full / pages / content / credits / qa
│   ├── _tools/register_day.py      验收后登记脚本（校验尺寸/六页/日期/credits 后置 ready）
│   ├── _qa/                        DSH 上线前测试与激活报告
│   └── README.md
└── production-kit/       ← 【生产剩余日期】31 天交接包（Day 1/2 基准 + 模板 + 规范）
    ├── VISUAL_SYSTEM_SPEC.md       31 天视觉规范（版式、日期、05/06、留白、影像、QA）
    ├── DOUBAO_AGENT_BRIEF.md       可交给设计 Agent 的任务摘要
    ├── content/                    31 天完整内容（01–07 定稿；08–31 待复核稿）
    ├── reference/                  原版锚点、Day 1 / Day 2 基准成品与来源
    ├── templates/                  Day 2 HTML/CSS 母版 + 05/06 工具
    ├── qa/                         QA 清单与内容校验
    └── credits/                    种子来源与首两日来源许可
```

> `production-kit/` 与 `daily/` 是配套的：`daily/` 是“已经可以按天投递的成品”；`production-kit/` 是“把尚未就绪的日期做出来的规范与母版”。

---

## 现在能做什么

| 场景 | 看哪里 |
|---|---|
| 直接看 2027-01 已完成的每日视觉 | `daily/YYYY-MM-DD/full.png`、`cover.png`、`pages/` |
| 在本机 DSH 上启用/检查每日投递 | [`INSTALL.md`](INSTALL.md)（本机已激活，首投 2027-01-01 07:30） |
| 在另一台机器/另一个 DSH 上安装 | [`INSTALL.md`](INSTALL.md)「全新安装」 |
| 上线后补 01-05、替换某天、暂停/改期 | [`UPDATE.md`](UPDATE.md) |
| 继续制作尚未就绪日期（当前 01-13 至 01-31）的视觉 | `production-kit/VISUAL_SYSTEM_SPEC.md` 与 `DOUBAO_AGENT_BRIEF.md` |
| 查某天图片作者/许可/AI 标注 | `daily/YYYY-MM-DD/credits.md`；种子来源 `production-kit/credits/SEED_SOURCES.md` |
| 查内容事实来源 | `production-kit/content/days/YYYY-MM-DD.json` 的 `source_refs`；`daily/YYYY-MM-DD/content.json` |
| 查上线前测试结果 | `daily/_qa/DSH_TEST_REPORT_2026-12-31.md`、`daily/_qa/INSTALL_TEST_REPORT_2026-12-31.md` |

---

## 当前状态（诚实口径）

- **31 天内容：全部齐备**（`production-kit/content/31-day-content.json`；01–07 定稿，08–31 为基于已审校种子库的待复核稿）。
- **31 天视觉：按日滚动补齐。** 已验收并 `ready=true` 的日期见 [`STATUS.json`](STATUS.json)；未完成日期在 `manifest.json` 为 `ready=false`，**不会**被当成完成品。
- **DSH 投递：已上线并激活。** 每天 07:30 创建新会话：当天 ready → 投递六页视觉；未 ready → 用当天内容发简短文字版并注明会更新；不附旧图、不重绘、不伪造。
- **全新安装用户体验：已实测。** 安装包复制安装、`git clone` + `install.sh` 安装、以及新装后仅加载 Skill 的默认请求，三条路径都交付了 2027-01 视觉版；详见 `daily/_qa/INSTALL_TEST_REPORT_2026-12-31.md`。旧版本不会自动升级（见 `UPGRADING.md` / `UPDATE.md`）。
- **上线后仍可更新：** 每次运行都重新读取 `manifest.json` 与当天文件；新增/替换某天视觉无需改 prompt 或重新激活。
- **GitHub 仓库同步：** 本地 `discover-beauty` 仓库已同步 `visual-edition/`（与本包同源，v0.3.0）；**尚未推送/打 tag**——当前环境未配置 GitHub 写凭据，需用户授权或提供凭据后推送。本包本身也可作为独立分发安装包。
- **字体：** 当前使用 macOS 自带 Didot / Baskerville / Songti SC；**商用授权仍待确认**（与视觉规范一致）。若要公开/商业分发，请先确认或替换为已授权字体。
- **来源与 AI 标注：** 每张图片的作者、页面、许可、裁切调色与 AI/实拍性质见各日 `credits.md`；AI 生成画面均明确标注、不冒充纪实；03/06 为氛围图；05 为原版 AI 页；06 文字/结构来自原版 AI 页。
- **日期是内容排期，不是天象发生日期**；不写「今晚可见」「本日发生」等，安全与条件性表述以当天内容 `where_note`/`notes` 为准。

---

## 包内版本与校验

- 生成 `STATUS.json` 时记录了 ready 日期、内容版本、任务状态与打包时间。
- 每日目录内 `qa.md` 为当天逐项验收；`production-kit/HASHES.sha256` 可校验生产交接包文件。
- 建议分发前在接收方机器上重新核对 `daily/manifest.json` 的 `ready` 与文件完整性（`_tools/register_day.py` 可做格式校验）。
