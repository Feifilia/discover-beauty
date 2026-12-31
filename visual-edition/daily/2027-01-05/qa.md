# QA · 2027-01-05 · 钻石尘 / Diamond Dust

canvas 1254 主图 / 2508 @2x；六页切图按规范坐标。

| 检查项 | 实测 | 结果 |
| --- | --- | --- |
| 主图 1254×1254 | (1254, 1254) | PASS |
| 2× 主图 2508×2508 | (2508, 2508) | PASS |
| 六页尺寸与坐标 | 01-cover:423×635, 02-discovery:402×635, 03-poem:412×635, 04-color-collection:423×612, 05-shared-wonders:402×612, 06-brand-notes:412×612 | PASS |
| 05 页眉墨迹右缘 | x=378（右侧留白 24px） | PASS |
| 04 色卡 4 枚 · 中心色值 | #E2E5E4; #8EA7BD; #BFC6C9; #D4C6AA | PASS |
| 02 正文左起 | x=23px（规范 21–24，无压边） | PASS |
| 02 右栏右缘 | x=369px（≤378） | PASS |
| 逐字文案核对 content.json | 缺失 无 | PASS |
| 无 001 / 无 MM.DD | 001=False; MM.DD=False | PASS |
| 日期 token 01/05 | 出现 4 次 | PASS |
| 06 字标层与基准重合度（上区 IoU） | 0.852 | PASS |
| 06 上带亮度（深字可读） | 201（≥140） | PASS |
| 06 下带亮度（白字可读） | 90（≤110） | PASS |
| 03 诗页背景均值（承托深字） | 215（120–225） | PASS |

**结论：14/14 PASS**

## 主编辑复核补充（2026-12-31 17:47）

- 目检发现并已要求/确认修正：P2 大图底部黑带与残留鸟 → 已重新裁切（底行亮度 0.86，无黑带）；封面压暗后标题可读；P6 下带压暗至约 90（白字可读）。
- **署名归属核对**：当前 `pages/02-discovery.png` 的 02 小图为 AI 生成雪林光斑图；`04-color-collection.png` 材质为 Pexels #18003397（Jean-Paul Wettstein）实拍霜晶。`_daily` 的 `credits.md` 已按实际画面更正；源项目 `credits.md/json` 以豆包 agent 后续修订为准。
- 计入主编辑复核：通过，可投递。
