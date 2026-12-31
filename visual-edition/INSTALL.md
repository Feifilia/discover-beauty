# 安装：在 DSH 上启用每日 07:30 视觉投递

> 本机（`/Users/floraxu/Documents/观屹`）已完成安装并激活，**无需重复安装**。  
> 下面是「全新机器 / 另一份 DSH / 其他人安装」的步骤，以及本机核对方法。

## 最快路径：一键安装

```bash
cd visual-edition            # 或解压后的安装包目录
./install.sh ~/Documents/DiscoverBeauty
```

- 脚本会复制 `daily/` 与 `production-kit/`，并生成 `~/Documents/DiscoverBeauty/dsh-task-prompt.txt`（路径已替换好）。
- 之后直接跳到第 4 步：在 DSH 新建每天 07:30、首投 2027-01-01 07:30、目标为新会话的定时任务，粘贴 `dsh-task-prompt.txt` 并激活。
- 需要不复制、随 `git pull` 更新的安装方式：`./install.sh ~/Documents/DiscoverBeauty --link`（仍是手动 `git pull`，不是自动升级）。
- 已有同名目录时会报错；加 `--force` 覆盖。不要用 `--force` 覆盖你手工改过的目录。

## 0. 先决条件

- 一个支持**定时任务（Automation / Schedule）**且能创建新会话的 DSH（DeepSeek Harness）工作区。
- 把本安装包解压到某个工作区目录，例如：
  `/Users/你的名字/Documents/DiscoverBeauty/`
- 安装后目录应包含：
  - `discover-beauty-daily/`（即本包 `daily/` 改名或保持 `daily/` 均可）
  - `discover-beauty-handoff-31days/`（即 `production-kit/`；文字版兜底与内容回退需要）
- 不需要 API Key、数据库或服务器；DSH 运行时本地读取图片与 JSON 即可。**投递本身不联网**。

## 1. 把文件放到工作区

```bash
# 示例：假设解压在本目录
cd /Users/你的名字/Documents/DiscoverBeauty
mkdir -p discover-beauty-daily discover-beauty-handoff-31days
cp -R daily/. discover-beauty-daily/
cp -R production-kit/. discover-beauty-handoff-31days/
```

> 也可以保留 `daily/` 与 `production-kit/` 原名，但**必须同步修改生产 prompt 里的绝对路径**（见第 3 步）。
>
> 全部 31 天内容已内置在 `daily/content/YYYY-MM-DD.json`（未就绪日的文字版兜底直接读取它），所以即使不复制 `production-kit/`，文字兜底也能工作；`production-kit/` 用于继续制作尚未就绪日期（当前 01-13 至 01-31）的视觉。

## 2. 核对 ready 与内容

```bash
python3 - <<'PY'
import json
m=json.load(open('discover-beauty-daily/manifest.json'))
print('ready:', [k for k,v in m['days'].items() if v.get('ready')])
print('pending:', [k for k,v in m['days'].items() if not v.get('ready')])
PY
```

- `manifest.json` 的 `ready=true` 日期应具备 `cover.png`、`full.png`、`pages/01-cover.png…06-brand-notes.png`、`content.json`、`credits.md`、`qa.md`。
- 不 `ready` 的日期保持 `ready=false`；DSH 会用当天内容发文字版，不会附旧图或重绘。

## 3. 准备生产 prompt

打开 `discover-beauty-daily/DSH_VISUAL_EDITION_PROMPT.md`，复制 **「生产 prompt」** 代码块。

**若安装路径不是 `/Users/floraxu/Documents/观屹/`，请替换 prompt 中所有绝对路径：**

- `/Users/floraxu/Documents/观屹/discover-beauty-daily` → 你的 `.../discover-beauty-daily`
- `/Users/floraxu/Documents/观屹/discover-beauty-handoff-31days` → 你的 `.../discover-beauty-handoff-31days`（文字版兜底 fallback；若只保留 `daily/`，把 fallback 路径改为 `.../discover-beauty-daily/YYYY-MM-DD/content.json` 已存在，可不依赖 handoff）

> 也可以把 `daily/` 与 `production-kit/` 放成原来的两个目录名，即可不改 prompt。

## 4. 在 DSH 新建定时任务

1. 打开 DSH → **自动化 / Automation** → **新建任务**。
2. 标题：`Discover Beauty Morning Letter`
3. 计划：`每天 07:30`，时区 `Asia/Shanghai`；**首次运行 2027-01-01 07:30**。
   - 自定义 rrule：
     ```text
     DTSTART;TZID=Asia/Shanghai:20270101T073000
     RRULE:FREQ=DAILY
     ```
   - 若只发 1 月 31 天，可在 2027-02-01 前手动暂停/删除，或把 `RRULE` 改为 `FREQ=DAILY;UNTIL=20270131T233000Z`（按需）。
4. 目标：**新会话（new）**；工作区选你的工作区；Agent 预设选 `standard`（或等价的通用预设）。
5. Prompt：粘贴第 3 步的生产 prompt。
6. 保存并**激活**。

> 提示：任务每次运行都新建会话并重新读取 `manifest.json`；不要把它设成固定旧会话，否则会失去“每天按日期读取”的效果。

## 5. 上线前自检（可选但建议）

**方式 A：等首次运行（2027-01-01 07:30）**  
检查新会话是否按顺序出现：封面 → 主题/日期/封面句/诗句 → 六联页 → 要点/条件/情绪/四色 → 单页文件名 → AI/实拍标注 + credits/qa。

**方式 B：立即做一次固定日期测试（不污染生产任务）**

1. 新建一个**一次性**任务，计划设为「现在 + 1 分钟」，目标新会话。
2. 粘贴 `DSH_VISUAL_EDITION_PROMPT.md` 里的「上线前试投 prompt（固定 2027-01-03）」，或把日期改成你要测的 ready 日期。
3. 运行后检查：`read` 只读、`read_image`、最终回复顺序与标注、`present` 文件卡。
4. 测试完成后删除该一次性任务（或保留记录）。
5. 本机已有两次 PASS 记录，见 `daily/_qa/DSH_TEST_REPORT_2026-12-31.md`。

## 6. 本机核对（已安装）

```bash
# 查看生产任务状态（应为 active；首次 2027-01-01 07:30）
python3 - <<'PY'
import json
d=json.load(open('/Users/floraxu/.dsh/storages/schedule.json'))
for tid,it in d['tables']['tasks'].items():
    r=it.get('record',{})
    if 'Discover Beauty' in r.get('title',''):
        print(tid, '|', r.get('title'), '|', it.get('status'), '|', r.get('scheduledAtLocal'))
PY

# 查看 ready 日期
python3 - <<'PY'
import json
m=json.load(open('/Users/floraxu/Documents/观屹/discover-beauty-daily/manifest.json'))
print([k for k,v in m['days'].items() if v.get('ready')])
PY
```

## 常见问题

- **今天没有按时收到？** 检查任务是否 active、工作区路径、以及 `TZ=Asia/Shanghai date +%F` 是否为当天；若是当天但视觉未就绪，应收到文字版。
- **图片不显示？** 确认 prompt 中的绝对路径与安装目录一致，且 `daily/YYYY-MM-DD/` 下文件齐全；DSH 用本地 Markdown 图片路径。
- **想用自己的素材/字体？** 先确认许可；替换视觉时保持 1254×1254 六页网格与规范，或一并更新规范与 QA。
- **想调整发布时间/时区？** 在 DSH 自动化任务里编辑 rrule；prompt 用 `TZ=Asia/Shanghai` 取日期，若改时区请同步修改 prompt 的日期命令与工作日语义。
