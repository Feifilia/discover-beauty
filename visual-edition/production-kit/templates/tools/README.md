# 工具说明

需要 Python 3 + Pillow + numpy（macOS 自带 Python 无 numpy 时，请用带科学计算库的 Python 环境）。

## apply_calendar_to_anchor.py — 生成 05（及封面日期页）

```bash
cd discover-beauty-handoff-31days
python templates/tools/apply_calendar_to_anchor.py --date 2027-01-03 --outdir /tmp/2027-01-03-date
```

- 以 `reference/original-neutral-sixpage.png` 为底，删封面序号、替换封面右上 `· 01/03`、封面左下 `JANUARY 3, 2027`、P2/P4/P5 页眉 `01/03`；其余像素保持。
- 输出 `calendar-corrected-full.png`、`cover-corrected.png`、`change-report.json`。
- **每天只取生成的 05 区域**：`(431, 642, 833, 1254)` → 402×612 的 `05-shared-wonders.png`；01–04 用你自己的重建页；06 用下面的工具。
- 说明：脚本的 `ROOT` 指向交接包根；锚点放在 `reference/original-neutral-sixpage.png`。`samples/<date>/` 为默认输出目录。

## make_brand_notes.py — 生成 06（原版文字/结构 + 新背景）

```bash
python templates/tools/make_brand_notes.py \
  --background /path/to/licensed-bg.jpg \
  --out /path/to/2027-01-03/06-brand-notes.png
```

- 从锚点 06 提取原版文字/线条叠层（`DISCOVER BEAUTY` 字标、`A little wonder, every morning.`、`与美好，不期而遇。`、细竖线、短横线），只替换背景。
- 自动居中裁切 412×612、冷调校色、顶部轻雾；打印亮度检查：
  - 上方（y 100–200）目标 ≥140（建议 160+）才能承托原版深色字标；
  - 下方（y 405–455）目标 ≤110（建议 50–70）才能承托原版白色中文。
  - 不满足会警告；请换背景或调整图片，**不要改文字**。
- 背景必须是授权真实摄影（或经批准素材）；氛围图，不是当天现象现场；在 credits 记录作者/页面/许可/调色。
- 测试：用 Day 2 的背景（`pexels-11623802.jpg`）运行，输出与 `reference/days/2027-01-02/pages/06-brand-notes.png` 视觉一致（处理层一致；最终渲染图可能有 1px 级差异）。

## 关于 `templates/day-02-reference/scripts/`

这是 Day 2 完整工作样例的脚本（`render.js`、`export.py`、`compare.py`、`qa.py`、`prepare_assets.py`、`make_brand_notes.py`），用于参考/复用；原始路径按主工作区布局编写（`../discover-beauty-visual-system/`）。在交接包中直接使用时，请改 `ANCHOR`/`ROOT` 或在主工作区运行；`apply_calendar_to_anchor.py` 与 `make_brand_notes.py` 已提供适配交接包路径的版本在本目录。

## 字体

模板使用 macOS 自带 Didot / Baskerville / Songti SC；如运行环境没有，请换已授权同气质字体并在交付里列替换；字体授权需在商用发布前确认。
