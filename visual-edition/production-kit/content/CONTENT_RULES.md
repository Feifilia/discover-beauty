# 31 天内容补全规则（给内容子任务）

读取：
- 种子事实来源（唯一）：`/Users/floraxu/Documents/观屹/discover-beauty-handoff-31days/_work/seed_extract.json`（由 `discover-beauty/references/wonders-library.md` 解析；科学解释、观赏提示、浪漫句、来源链接均已审校）
- 格式参考（已定稿的 1–7 天）：`/Users/floraxu/Documents/观屹/discover-beauty-visual-system/content/week-2027-01-01_2027-01-07.json`
- 31 天顺序：`/Users/floraxu/Documents/观屹/discover-beauty-visual-system/content/month-2027-01-order.json`

只负责分配给你的日期范围（见任务），把结果写成一个 JSON 数组文件（路径由任务指定）。不要修改其他文件。

## 硬规则

1. **科学事实与观赏提示只能来自种子条目**；可以精简、改写语序，但不得新增数字、机制、地点、保证性说法。不要把“可能”写成“一定”。
2. **危险/不可达主题**（火山闪电、熔岩湖、海底盐水池、海雪、海底冰指、冰洞/冰泡湖冰面、雷暴、日食眼睛安全等）：观赏提示照种子保留；`image_directions` 必须写“仅用官方/科研影像风格、不出现游客接近危险区”，不要设计摆拍游客冒险的画面。日食不得出现裸眼直视太阳。
3. **不要混淆常见误认**：
   - 22 度日晕 ≠ 幻日（光环 vs 两侧亮斑）；
   - 环地平弧 ≠ 火 ≠ 普通彩虹；
   - 钻石尘 ≠ 普通降雪；
   - 乳状云不意味着龙卷风；
   - 火体虫不是水母；
   - 海雪不是冰雪；
   - 同步萤火虫不是所有萤火虫；
   - 仙女圈机制仍有争论；月虹肉眼多近白、长曝光才显色。
4. **字段长度必须遵守**（为了套进已量测的版式，超出会溢出）：
   - `what_body`：**45–68 个字符**（含标点、英文、数字；目标 50–64）。中文为主；若有英文名，控制在 ≤60 字符。可先写成 1–2 句，再逐字检查。
   - `where_items`：**恰好 3 条**，每条 **4–8 个字符**（含标点/数字；避免用「·」串联长列表；不要超过 8 个字）。必须来自 `观赏提示`。
   - `feeling`：**恰好 3 个词，每个恰好 2 个汉字**。例：`["清冷","惊喜","微光"]`。
   - `caption_en`：≤ **42 个字符**，一句诗性英文，不作事实断言。
   - `cover_line`：≤ **36 个字符**，一句诗性英文，不作事实断言。
   - `poem_lines`：**恰好 2 行**；第 1 行 ≤ 12 个字符、第 2 行 ≤ 13 个字符；从种子 `浪漫句` 改写/分行而来，尽量保留原词与意象，不加新事实。
   - `color_title`：**4 个汉字**（如 `虹彩薄云`）。
   - `color_swatches`：**恰好 4 个**，每项 `{"name":"2–4 个汉字","approx":"#RRGGBB"}`；颜色从主题自然色彩里选，低饱和为主，可按主题保留一个清亮主色（如极光绿/熔岩橙）；不要整组霓虹。
   - `where_note`：`观赏提示` 原文（可保留全部安全提醒）。
   - `image_directions`：6 个字段 `cover / discovery_big / discovery_small / poem_bg / color_texture / brand_notes_bg`，每个 1–2 句中文；具体、可执行、有“避免什么”。`brand_notes_bg` 必须保证原版 06 文字可读：**上方约 65% 明亮（承托深色字标/slogan/竖线），下方约 y≈400–455 偏暗（承托白色中文「与美好，不期而遇。」）**，并写“仅换背景、不改文字与结构；使用授权实拍/调色；氛围图，不是该现象现场”。
5. `what_title` 用「什么是{显示主题}？」；`what_body` 不要与标题重复、不要写“本文将…”。
6. 来源 `source_refs`：用种子 `sources_parsed` 的 `name` + `url`；`publisher`=name，`title` 可写该来源页主题（不确定时写 `来源页`），`url` 原样。≥1 条即可（有几个写几个）。
7. `notes`：写 1–3 句：安全/误认/图片限制提醒。
8. 每条记录都要有 `"content_status": "draft_for_review"` 和 `"science_source": "discover-beauty/references/wonders-library.md（种子库已审校）+ 来源入口"`。

## 输出 JSON 结构（数组，每天一个对象）

```json
{
  "day": 8,
  "date": "2027-01-08",
  "weekday": "FRIDAY",
  "token": "01/08",
  "date_en": "JANUARY 8, 2027",
  "seed_entry": "08. 虹彩云",
  "seed_number": 8,
  "seed_name": "虹彩云",
  "category": "天空与大气",
  "theme_zh": "虹彩云",
  "theme_en": "Iridescent Clouds",
  "cover_title": "虹彩云",
  "cover_line": "Clouds wearing a thin shell of colour.",
  "what_title": "什么是虹彩云？",
  "what_body": "虹彩云的颜色来自云中微小水滴或冰晶对光的衍射，常呈柔和的粉绿等色彩，多出现在太阳附近的薄云中。",
  "seed_science_full": "（种子条目的科学解释原文）",
  "seed_romance": "（种子条目的浪漫句原文）",
  "where_items": ["薄云微滴均匀", "靠近太阳视角", "用建筑遮挡太阳"],
  "where_note": "（种子条目的观赏提示原文）",
  "feeling": ["轻盈", "幻彩", "温柔"],
  "caption_en": "A shell of colour, worn by the cloud.",
  "poem_lines": ["云边缘有时，", "像一层薄薄的贝壳。"],
  "color_title": "虹彩薄云",
  "color_swatches": [
    {"name": "云母粉", "approx": "#D8BFC4"},
    {"name": "薄云绿", "approx": "#B9CDBF"},
    {"name": "天光蓝", "approx": "#A9C1D2"},
    {"name": "暮云灰", "approx": "#7F8C96"}
  ],
  "color_body": "大自然的调色盘，每天都有新的颜色。",
  "image_directions": {
    "cover": "……",
    "discovery_big": "……",
    "discovery_small": "……",
    "poem_bg": "……",
    "color_texture": "……",
    "brand_notes_bg": "……"
  },
  "source_refs": [
    {"publisher": "Hong Kong Observatory", "title": "Iridescent cloud", "url": "https://www.weather.gov.hk/en/education/weather/clouds/00467-iridescent-cloud.html"}
  ],
  "notes": "……",
  "content_status": "draft_for_review",
  "science_source": "discover-beauty/references/wonders-library.md（种子库已审校）+ 来源入口"
}
```

上例仅为格式示意；**事实上以种子条目为准**（上例的 where_items/feeling 等是创意字段，可自行改写）。

## 显示名（cover 用的主题名）与 31 天日期映射

`theme_zh` 用下面显示名（过长的种子名已缩短）；`seed_entry` 保留种子全名。`theme_en` 用括号里的英文。`cover_title`=`theme_zh`。

| 天 | 日期 | 星期 | token | seed | 显示主题（英文） |
|---|---|---|---|---|---|
| 08 | 2027-01-08 | FRIDAY | 01/08 | 08 虹彩云 | 虹彩云（Iridescent Clouds） |
| 09 | 2027-01-09 | SATURDAY | 01/09 | 09 布罗肯幽灵 | 布罗肯幽灵（Brocken Spectre） |
| 10 | 2027-01-10 | SUNDAY | 01/10 | 10 乳状云 | 乳状云（Mammatus Clouds） |
| 11 | 2027-01-11 | MONDAY | 01/11 | 11 火山闪电 | 火山闪电（Volcanic Lightning） |
| 12 | 2027-01-12 | TUESDAY | 01/12 | 12 熔岩湖 | 熔岩湖（Lava Lake） |
| 13 | 2027-01-13 | WEDNESDAY | 01/13 | 13 冰川蓝冰 | 冰川蓝冰（Glacier Blue Ice） |
| 14 | 2027-01-14 | THURSDAY | 01/14 | 14 冰泡湖 | 冰泡湖（Ice Bubbles Lake） |
| 15 | 2027-01-15 | FRIDAY | 01/15 | 15 冰花 | 冰花（Frost Flowers） |
| 16 | 2027-01-16 | SATURDAY | 01/16 | 16 雪卷 | 雪卷（Snow Rollers） |
| 17 | 2027-01-17 | SUNDAY | 01/17 | 02 夜光云 | 夜光云（Noctilucent Clouds） |
| 18 | 2027-01-18 | MONDAY | 01/18 | 18 火体虫发光 | 火体虫发光（Pyrosome Bioluminescence） |
| 19 | 2027-01-19 | TUESDAY | 01/19 | 19 海底盐水池 | 海底盐水池（Brine Pool） |
| 20 | 2027-01-20 | WEDNESDAY | 01/20 | 20 海雪 | 海雪（Marine Snow） |
| 21 | 2027-01-21 | THURSDAY | 01/21 | 21 冰柱（海底冰指 / Brinicle） | 海底冰指（Brinicle） |
| 22 | 2027-01-22 | FRIDAY | 01/22 | 22 同步萤火虫 | 同步萤火虫（Synchronous Fireflies） |
| 23 | 2027-01-23 | SATURDAY | 01/23 | 23 帝王蝶迁徙 | 帝王蝶迁徙（Monarch Migration） |
| 24 | 2027-01-24 | SUNDAY | 01/24 | 24 马尾瀑布日落辉光（Horsetail Fall） | 马尾瀑布（Horsetail Fall） |
| 25 | 2027-01-25 | MONDAY | 01/25 | 25 蘑菇生物发光 | 蘑菇生物发光（Bioluminescent Mushrooms） |
| 26 | 2027-01-26 | TUESDAY | 01/26 | 26 仙女圈 | 仙女圈（Fairy Circles） |
| 27 | 2027-01-27 | WEDNESDAY | 01/27 | 27 卡塔通博闪电 | 卡塔通博闪电（Catatumbo Lightning） |
| 28 | 2027-01-28 | THURSDAY | 01/28 | 28 极光 | 极光（Aurora） |
| 29 | 2027-01-29 | FRIDAY | 01/29 | 29 日全食 | 日全食（Total Solar Eclipse） |
| 30 | 2027-01-30 | SATURDAY | 01/30 | 30 流星雨 | 流星雨（Meteor Shower） |
| 31 | 2027-01-31 | SUNDAY | 01/31 | 31 月食 | 月食（Lunar Eclipse） |

## 已备好的 Day 17（夜光云）参考内容（可直接采用/微调）

- theme_zh 夜光云；theme_en Noctilucent Clouds；cover_line `The highest clouds keep the evening blue.`
- what_title `什么是夜光云？`
- what_body `夜光云位于中间层顶部、距地面约 76–85 公里，由微小冰晶反射暮光中的阳光形成，常在夏季高纬度暮色中出现在地平线上。`
- where_items `["高纬度地区","晚春至夏季","暮色时分"]`；where_note 用种子原文。
- feeling `["幽蓝","静谧","遥远"]`
- caption_en `At the edge of space, the evening keeps its last light.`
- poem_lines `["当天空已经睡去，","最高处的云还留着一点蓝。"]`
- color_title `夜光幽蓝`；四个色卡：夜光蓝 `#5E7F9F`、雾霭青 `#86A3AC`、月光银 `#D7DDE0`、深海蓝 `#3E5A78`。
- 来源：NASA Earth Observatory / NASA（见种子 02 的 sources_parsed）。
- image_directions 参考旧版：cover 深蓝极地暮光天空、地平线上方细薄银蓝夜光云波纹、下方暗色山脊或海面剪影；discovery_big 高纬度暮色中横向铺开的夜光云；discovery_small 暗色湖面/海面映出微亮天空与远山；poem_bg 冷蓝灰暮色与细薄夜光云、大面积留白；color_texture 透光蓝白冰晶或薄云微距；brand_notes_bg 写符合“上亮下暗”的暮色天空+暗色远山/海面实拍方向。
