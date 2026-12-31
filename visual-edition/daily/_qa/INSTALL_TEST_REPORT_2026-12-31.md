# 全新安装用户体验测试报告（2026-12-31）

测试目标：验证“用户拿到最新仓库/安装包 → 按说明安装 → 在 DSH 运行”的真实路径，以及“旧版本是否会自己升级”。

## 结论

- **最新安装路径可用**：从安装包复制安装、从 `git clone` 后用 `install.sh` 安装、以及只加载 Skill 的默认体验，三种路径都交付了 **2027 视觉版**（不是旧 Morning Letter 文本）。
- **不会自动升级**：安装在用户本地的副本是独立文件；GitHub 更新不会自动覆盖；DSH 任务只读本地文件、不联网、不执行 git。升级需要用户手动 `git pull` 或重新运行安装脚本/重新上传 Skill。
- **前提**：以上测试用的是本地 commit `07d31ca`（v0.3.0）。截至测试时 GitHub 远端仍是旧 `83dedc2`；远端更新需推送后，外部用户才能拿到新版。

## 测试 A：安装包复制安装 → DSH 定时投递（2027-01-12）

- 安装：从 `discover-beauty-2027-01-install/` 执行 `./install.sh /Users/.../_fresh_install_test/install`。
  - 生成了 `discover-beauty-daily/`、`discover-beauty-handoff-31days/`、`dsh-task-prompt.txt`、`INSTALLED_README.md`。
  - 生成 prompt 中所有路径均已改为安装副本路径（4 处）；旧开发路径 0 处。
- 投递测试：一次性 DSH 任务，固定 2027-01-12，target=new。
  - 会话 `session-b612954e-15a1-4d0c-a837-5819d7fc5226`，`turn/end reason=completed`。
  - 读取：manifest、当天 `content.json`、`credits.md`、`qa.md`、cover/full/六张单页（`read`/`read_image` 等）。
  - 最终回复顺序：封面 → 主题/日期/封面句/诗页 → 六联页 → WHAT IS IT/条件/情绪/四色/单页 → AI 标注/署名/来源 → 「2027-01 视觉版 · 第 12 天」→ 安装自检行。
  - `present` 3 次，共 **9 个文件**：cover.png、full.png、full@2x.png、6 张单页；路径均为安装副本。
  - 路径核对：安装副本路径出现 **161** 次；开发目录 `discover-beauty-daily` 出现 **0** 次。
  - 结论：**PASS**。

## 测试 B：git clone + install.sh → DSH 定时投递（2027-01-12）

- 安装：`git clone /Users/.../discover-beauty repo_clone`（HEAD `07d31ca`）→ `./visual-edition/install.sh .../repo_install`。
- 投递测试：一次性 DSH 任务，固定 2027-01-12，target=new。
  - 会话 `session-a76a1551-268f-438e-9349-6d4d3b647e72`，`turn/end reason=completed`。
  - 代理先读取安装副本的 `INSTALLED_README.md` 与 `dsh-task-prompt.txt`，再按生产 prompt 执行；读取了 manifest/content/credits/qa 与全部图像。
  - 最终回复完整，`present` 9 个文件，路径均为 `repo_install/` 副本。
  - 路径核对：安装副本路径 **234** 次；开发目录 `discover-beauty-daily` 仅出现在测试提示的“禁止读取”文字中（2 次，均为提示文本，不是读取）。
  - 结论：**PASS**。

## 测试 C：新装 v0.3.0 的 Skill 默认体验（“Give me today's little wonder.”）

- 环境：`repo_clone`（clone 自 v0.3.0；含 `SKILL.md` 与 `visual-edition/`）；假设日期 2027-01-12。
- 用户话术：“Give me today's little wonder.”（不额外说“视觉版”）。
- 结果（会话 `session-1a9bdcc3-7c89-4bfa-9ec2-c7886b874a9c`，PASS）：
  - 代理读取了该副本的 `SKILL.md`，最终回复直接选择 **视觉版**（封面 → 六联页 → 要点/条件/情绪/四色/单页 → 来源/标注 → 「2027-01 视觉版 · 第 12 天」）。
  - `present` 9 个文件；全部路径为 `repo_clone/visual-edition/daily/...`。
  - 文末明确说明依据：`SKILL.md` 的「Core experience」第 0 条与「Visual edition (2027-01 — default when bundled)」；因为 `visual-edition/daily/manifest.json` 存在、当天 `ready=true`、文件可读、宿主可显示本地图片。
  - 结论：**安装 v0.3.0 后，默认请求即走最新视觉版**（在可显示本地图片的宿主上）；无法显示图片的宿主会回退到文字 Morning Letter（SKILL.md 已写明）。

## 测试 D：--link 安装方式

- 在 clone 上执行 `./visual-edition/install.sh .../link_install --link`。
- `discover-beauty-daily` 与 `discover-beauty-handoff-31days` 均为指向 clone 内 `visual-edition/` 的符号链接；生成的 prompt 路径正确。
- 更新方式：在 clone 中手动 `git pull --ff-only` 后，链接内容更新；**仍需用户手动 pull**，不是自动升级。结论：**结构验证 PASS**（未再跑一次 DSH 投递，因与 A/B 读取同一份链接内容）。

## 旧版本会自动升级吗？

**不会。** 具体：

1. **GitHub clone / ZIP 下载**：用户得到的是本地副本；远端更新不会自动覆盖。需要 `git pull --ff-only`（clone）或重新下载/运行 `install.sh --force`（ZIP/安装包）。
2. **DSH 定时任务**：只读本地 `manifest.json` 与当天文件；不联网、不执行 git。这样保证离线可用、避免上游改动/网络故障影响每日投递。
3. **旧 v0.2.x（纯文字 Morning Letter Skill）**：没有任何自动迁移；必须重新安装/重新上传 v0.3.0，并替换/移除旧 Skill 副本（若宿主同时识别新旧，可能仍加载旧副本）。
4. **ChatGPT / Claude 等 Skill 上传**：宿主不会自动升级已上传的 Skill；需要重新上传新 ZIP。
5. **我们这台机器**：Skill 通过 `.dsh/skills/discover-beauty -> ../../discover-beauty` 符号链接使用仓库，因此该机的 Skill 随仓库更新；这是本机安装方式，不代表外部用户会自动更新。DSH 投递目录 `discover-beauty-daily` 是独立目录，由我们手动登记更新。

## 自动升级选项（可选，默认关闭）

- 用 `--link` 安装 + 用户自己的定时器/提醒执行 `git pull --ff-only`；或自行用脚本定期重跑安装器。
- 不建议把 `git pull` 写进每日投递 prompt：网络失败、合并冲突或未审核的上游变更会影响晨间交付；且当前 DSH 任务设计为只读、离线。
- 详见 `UPGRADING.md`、`visual-edition/UPDATE.md` 与 `visual-edition/INSTALLED_README.md`。

## 证据

- 测试会话：`~/.dsh/sessions/--Users-floraxu-Documents-~89C2~5C79--/session-b612954e-15a1-4d0c-a837-5819d7fc5226/session.v4.jsonl.zstd`（A）、`session-a76a1551-268f-438e-9349-6d4d3b647e72`（B）、`session-1a9bdcc3-7c89-4bfa-9ec2-c7886b874a9c`（C）。
- 安装副本：`/Users/floraxu/Documents/观屹/_fresh_install_test/`（`install/`、`repo_install/`、`repo_clone/`、`link_install/`）。
- 测试日期：2026-12-31（Asia/Shanghai）。
