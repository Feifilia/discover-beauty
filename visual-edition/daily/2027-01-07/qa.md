# QA · 2027-01-07 · 环地平弧 / Circumhorizontal Arc

canvas 1254 主图 / 2508 @2x；六页切图按规范坐标。

| 检查项 | 实测 | 结果 |
| --- | --- | --- |
| 主图 1254×1254 | (1254, 1254) | PASS |
| 2× 主图 2508×2508 | (2508, 2508) | PASS |
| 六页尺寸与坐标 | 01-cover:423×635, 02-discovery:402×635, 03-poem:412×635, 04-color-collection:423×612, 05-shared-wonders:402×612, 06-brand-notes:412×612 | PASS |
| 05 页眉墨迹右缘 | x=378（右侧留白 24px） | PASS |
| 04 色卡 4 枚 · 中心色值 | #A9C0D4; #B8CDBF; #D7C59E; #E5E2DB | PASS |
| 02 正文左起 | x=23px（规范 21–24，无压边） | PASS |
| 02 右栏右缘 | x=359px（≤378） | PASS |
| 逐字文案核对 content.json | 缺失 无 | PASS |
| 无 001 / 无 MM.DD | 001=False; MM.DD=False | PASS |
| 日期 token 01/07 | 出现 4 次 | PASS |
| 06 字标层与基准重合度（上区 IoU） | 0.807 | PASS |
| 06 上带亮度（深字可读） | 221（≥140） | PASS |
| 06 下带亮度（白字可读） | 83（≤110） | PASS |
| 03 诗页背景均值（承托深字） | 205（120–225） | PASS |

**结论：14/14 PASS**
