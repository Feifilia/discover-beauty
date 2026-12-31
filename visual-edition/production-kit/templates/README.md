# 模板与工具

## 1. `day-02-reference/` — Day 2 的 HTML/CSS 母版样例

这是 2027-01-02 荧光海岸的完整可渲染工作样例（`build/` + 处理后的图片素材 + 脚本），用于让设计 agent 看清「原版版式重建」的结构与数值。

- `build/index.html`：六页结构、文案、图片引用。
- `build/styles.css`：全部版式数值（页面网格、封面刊头、02/03/04、06 固定页等）。
- `assets/processed/`：Day 2 的裁切/调色成品素材（cover、p2 大/小图、p3、p4 纹理、p5、p6、p6 背景审计图、paper）。
- `scripts/`：`render.js`（Playwright 渲染）、`export.py`、`compare.py`、`qa.py`、`prepare_assets.py`、`make_brand_notes.py`。

**用法：** 复制 `build/` 与 `assets/processed/` 到新的一天；按当天内容替换文字、图片、色卡与日期；渲染后对照 `reference/days/` 与 QA 清单检查。  
**注意：** 这套脚本的原始路径按主工作区布局（`../discover-beauty-visual-system/`、`../discover-beauty-day-02/`）编写；在本交接包中使用时，需把 `reference` 路径指向 `reference/original-neutral-sixpage.png`，或直接使用 `templates/tools/` 里的可移植工具（见下）。`render.js` 需要 Playwright/Chromium（也可换成任意浏览器渲染/截图）。

**哪些东西可以换：**
- 当天主题、正文、诗、图注、色名、4 个色值、图片（01–04 与 06 背景）。
**哪些不能换：**
- 页面网格、固定文案、05 原版、06 文字结构、日期规则、字号/位置关系、留白。

## 2. `tools/` — 可直接运行的工具

需要 Python 3 + Pillow + numpy。

### 2.1 生成某天的 05（及封面日期）`apply_calendar_to_anchor.py`

```bash
cd discover-beauty-handoff-31days
python templates/tools/apply_calendar_to_anchor.py --date 2027-01-03 --outdir /tmp/2027-01-03-date
```

- 从 `reference/original-neutral-sixpage.png` 出发，删除封面序号、替换封面右上 `· 01/03`、左下日期、P2/P4/P5 页眉 `01/03`；其他像素保持。
- 输出 `calendar-corrected-full.png`、`cover-corrected.png`、`change-report.json`。
- 本项目每天只取它生成的 **05 区域**（(431,642)-(833,1254)）；01–04 用你自己的重建页；06 用下面的工具。

### 2.2 生成某天的 06 Brand Notes `make_brand_notes.py`

```bash
python templates/tools/make_brand_notes.py \
  --background /path/to/licensed-bg.jpg \
  --out /path/to/2027-01-03/p06.png
```

- 原版 06 的文字/线条（`DISCOVER BEAUTY`、slogan、`与美好，不期而遇。`、细竖线、短横线）以像素叠层保留；只替换背景。
- 自动裁切 412×612、冷调校色、顶部轻雾，并打印亮度检查：上方需亮（建议 ≥140，目标 160+），下方 y≈405–455 需暗（≤110，目标约 50–70）；不满足会警告，请换背景。
- 背景必须是**授权真实摄影**（或经批准素材）；氛围图，不是当天现象现场；记录作者/来源/许可/处理。

### 2.3 建议的每日流程

1. 读 `content/31-day-content.json` 对应日（`content/31_DAY_BRIEFS.md` 可读版）。
2. 为 01 封面、02 大图/小图、03 诗页、04 材质图、06 背景选图并记录来源（真实摄影优先；03/06 氛围图）。
3. 复制 `templates/day-02-reference/build/` + `assets/processed/` 为新一天，替换文字/图片/色值；**保持网格与固定元素**。
4. 用 `apply_calendar_to_anchor.py --date …` 生成 05，替换当天 `05-shared-wonders.png`。
5. 用 `make_brand_notes.py --background … --out …` 生成 06。
6. 渲染 1254×1254（可 2508 2x）；裁出六页单页。
7. 对照 `reference/days/…/qa/` 与 `qa/QA_CHECKLIST.md` 自检；修正后交付。
8. 交付：主图、封面、六页、content.json、credits、qa-report。

---

*字体：模板使用 macOS 自带 Didot / Baskerville / Songti SC；如运行环境没有，请换已授权同气质字体并在交付里列替换；详见 `VISUAL_SYSTEM_SPEC.md` §3。*
