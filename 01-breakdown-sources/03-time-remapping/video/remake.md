---
videomd: 1
part: remake
tokens: 14586
---

## 复刻方案

### 照着做

这条属于「AI 剧情短片」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照原片的 13 段顺序写自己的版本（叙事线在「内容与结构」）
2. **备素材**：跨多镜出场的角色各准备一张设定参考图锁住外观：白发银甲少女、冰晶白狮巨兽、黑衣剑士、古代战场骑兵与步兵
3. **AI 生成**：14 次生成（共 40 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
5. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
6. **配音**：原片是 TTS 配音；自己录或用 TTS 配
7. **剪辑**：按分镜表的顺序和时长剪，原片 56 个镜头、平均 0.7 秒一刀；4 处转场在「剪辑」
8. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、黑描边、关键词黄色高亮；花字 12 处、标题 7 处、贴纸/动图 2 处；时间和样式在「剪辑包装层」
9. **音效**：28 处，按「声音」里的时间点从音效库找同类的放上
10. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

**AI 视频 55 镜 → 14 个生成单元、14 次 MiniMax H3 / H3 Max 调用；代码渲染/录屏 1 镜 → 1 个代码工程**

### 生成单元

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–2.2s | 生成 4s，剪到 2.2s | 参考图 |
| G2 | #5–#8 | 2.2–5.6s | 生成 4s，剪到 3.4s | 参考图 |
| G3 | #9–#12 | 5.6–7.4s | 生成 4s，剪到 1.8s | 参考图 |
| G4 | #13–#16 | 7.4–9.7s | 生成 4s，剪到 2.3s | 参考图 |
| G5 | #17、#18、#20 | 9.7–10.4s、10.5–10.8s | 生成 4s，剪到 1.0s | 参考图 |
| G6 | #21–#24 | 10.8–13.2s | 生成 4s，剪到 2.5s | 参考图 |
| G7 | #25–#28 | 13.2–15.5s | 生成 4s，剪到 2.2s | 参考图 |
| G8 | #29–#32 | 15.5–17.1s | 生成 4s，剪到 1.6s | 参考图 |
| G9 | #33–#36 | 17.1–21.3s | 生成 5s，剪到 4.2s | 参考图 |
| G10 | #37–#40 | 21.3–25.5s | 生成 5s，剪到 4.2s | 参考图 |
| G11 | #41–#44 | 25.5–31.0s | 5.6s | 参考图 |
| G12 | #45–#48 | 31.0–32.9s | 生成 4s，剪到 1.9s | 参考图 |
| G13 | #49–#52 | 32.9–36.7s | 3.8s | 参考图 |
| G14 | #53–#56 | 36.7–39.9s | 生成 4s，剪到 3.1s | 参考图 |

**这样分段的原因**

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的标题、文字标注、字幕、花字、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

**先做的图（55 张）**

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_002_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_003_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_004_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_005_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_006_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_007_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_011_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_012_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_013_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_014_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_015_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #10 生成的首帧基准图（锁 古代战场骑兵与步兵 外观服饰）；`shots/shot_016_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_017_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_018_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot018.png` |
| #20 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_020_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_021_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_022_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_023_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_028_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot028.png` |
| #29 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_029_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot029.png` |
| #30 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_030_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_031_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot031.png` |
| #32 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_032_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot032.png` |
| #33 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_033_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_035_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_038_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_039_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_040_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_041_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot041.png` |
| #42 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_042_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot042.png` |
| #43 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #37 生成的首帧基准图（锁 黑衣剑士 外观服饰）；`shots/shot_043_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot043.png` |
| #44 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_044_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot044.png` |
| #45 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_045_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot045.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #47 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_047_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot047.png` |
| #48 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_048_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot048.png` |
| #49 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_049_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot049.png` |
| #50 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_050_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot050.png` |
| #51 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_051_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot051.png` |
| #52 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_052_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot052.png` |
| #53 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 白发银甲少女 外观服饰）；`shots/shot_053_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot053.png` |
| #54 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_054_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot054.png` |
| #55 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_055_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot055.png` |
| #56 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 冰晶白狮巨兽 外观服饰）；`shots/shot_056_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot056.png` |

- **#1 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：近景平视，白发银甲少女居画面中央正面微仰首，无描边3D CG光追硬表面与次表面散射渲染，金属甲胄雕花与柔和肤质细节丰富，高反差暖金光效与冷雾背景对比，边缘伴随柔焦辉光Bloom
- **#2 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：近景特写转中全景，居中构图，3D CG写实奇幻渲染质感，兽毛与火焰火星微观肌理分明，冷蓝阴云与橙红火光强冷暖反差，前景火光带浅景深散景
- **#3 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：正面近景特写，白狮居画面中上部，3D CG写实奇幻渲染，冰晶般毛发与角质纹理清晰，暗夜橙红火光底亮逆光，运动边缘微泛辉光
- **#4 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：远景全景平视，白狮居左下方跃起、少女与光盾居右上方，3D CG渲染，岩石屋瓦与云雾质感细腻，冷灰阴天光影反差中等，大气透视明显
- **#5 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：近景平视偏右，白发少女侧颜微仰，3D CG光追渲染，银白发丝纤毫毕现与丝绸衣褶柔和，背景冷灰云层与暖橙光点虚化形成柔和散景
- **#6 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：面部与手中羽扇近景特写，3D CG写实级渲染，雕花金属羽毛与宝石晶莹剔透，暖金高光与暗调背景形成高反差，大光圈散景光斑显著
- **#7 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中近景平视双人对称构图，白狮居左咆哮、少女居右抵挡，3D CG写实奇幻渲染，毛发雪雾与光波材质细密，强背光与刺眼碰撞中心光反差极高
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：全景略仰拍，光柱居中贯通天地，3D CG渲染，熔岩火星与碎石流体细节丰富，黑夜暗调配炽白橙黄强曝光对比
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：大远景略仰拍对称构图，天空环形云涡居中，3D CG写实风格，云层体积感强、下方火海翻涌，冷灰天穹与底部橙焰反差鲜明
- **#10 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中景略俯拍，黑红铠甲骑兵居左向前劈砍，写实CG/AI影视风，皮革金属铠甲磨损纹理可见，整体暗灰低反差照明，边缘轻微模糊
- **#11 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中全景平视，骑马武士居左上方、倒地步兵居右下，写实古代战场风格，泥土尘烟与铠甲暗沉，阴天漫射低对比度光影
- **#12 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中景平视，骑兵居画面中右挥戟，写实AI影视渲染，服饰厚重但光效浮于表面，暗灰阴天打光反差偏弱
- **#13 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中全景平视，沙场持矛武将居正中带领群兵前冲，写实战争风，飞扬尘土与金属盾牌质地粗糙，漫射灰暗色调
- **#14 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中全景微俯拍，凌空士兵居画面偏右，写实AI战争质感，烟雾浓重遮蔽细节，灰黄低饱和低反差光影
- **#15 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中近景平视偏左，武将勒马持矛向右，写实历史战将风格，铠甲质感较硬、人物神态微僵，阴天柔光漫射反差平淡
- **#16 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #10 基准图完全一致的人物五官与服装：中景平视，左骑兵右步兵对峙，写实历史战甲风，金属兵器纹理略显平滑，低反差灰暗色调
- **#17 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：远景正平视对称构图，巨兽居中矗立于石桥后方，3D CG史诗奇幻渲染，石桥砖石与巨兽毛发清晰，冷云与拱门下暖火反差强烈
- **#18 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中全景侧面平视，巨兽与巨爪占左上方、白衣女子居右下，3D CG渲染，毛发纤细与木岩材质逼真，暗背景强主光聚于爪部
- **#20 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：近景动态构图，白雾与强光占据视野，3D CG渲染，半透明气流与粒子扩散丰富，高曝光白光反差
- **#21 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：近景略仰拍，巨兽居上、下方火光漫天，3D CG暗调渲染，灰蓝烟雾与亮橙火星纹理分明，高反差冷暖碰撞
- **#22 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：中景正视居中构图，火焰气旋环绕中心白狮，3D CG流体粒子渲染，火舌卷曲光影细腻，炽热高饱和橙红对比深邃暗角
- **#23 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：近景转中景略俯视，少女居火焰旋涡中心，3D CG动画质感，白纱飞扬如流体丝带，强烈暖橙与冷白双色高反差
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：超近景特写，羽扇居中微偏左占满画面，3D CG写实硬表面与宝石折射渲染，金属雕花繁复晶莹，高光星芒与烈焰背景反差强烈
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：全景正仰拍，魔兽居中凌空爆发，3D CG奇幻大场面，金属碎片与尘浪体积感强，强金十字光刺穿阴暗苍穹
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：远景正面仰拍对称构图，魔兽居中心光点，3D CG渲染，高频放射状光线与气浪质感清晰，极高反差蓝白眩光
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：近景特写漫天火花碎片，3D CG粒子破碎模拟，火焰火星边缘锐利与暗灰岩屑混杂，超高反差暗底亮火
- **#28 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：全景正面平视，少女居左、白狮居右呈力量对抗三角构图，3D CG写实奇幻风，崖石白狮毛发肌理生动，暖金碰撞点与冷灰岩石高反差
- **#29 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：全景侧面平视，光盾弧线居中闪耀，3D CG光效，气浪辐射条纹清晰，高反差亮金碰撞点
- **#30 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：中近景平视，白狮居画面右侧偏中，3D CG精细毛发与冰晶粒子渲染，蓝白冷调为主配底部微橙火花，反差鲜明
- **#31 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中景平视动态斜构图，少女自左飞扑向右、光柱垂直贯穿画面，3D CG奇幻渲染，少女长发白裙飘逸与冰狮鳞毛细腻，刺目白金光柱高反差
- **#32 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：近景特写，白狮头部居右侧张嘴面向左上方，3D CG渲染，毛发根根分明，冷白冰雪主调伴微弱橙点
- **#33 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：正面近景特写，白狮居中扑面而来，3D CG高精度毛发与闪电特效，红橙电弧刺破蓝黑寒雾形成极致冷暖高反差
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：近景特写转中景俯拍地面火纹，3D CG材质破碎渲染，焦黑裂纹岩石与亮橙熔岩火花对比强烈
- **#35 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：全景仰拍转UI覆盖画面，少女居中立于岩巅，3D CG奇幻暗黑基调，后半由深灰磨砂AI工具对话框遮盖中央区域
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：居中UI弹窗特写，底层为燃烧废墟动态火光，上层为深灰半透明矢量界面框配白字提示词与底部工具栏（Skill/模板/设置/手动）
- **#37 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中景动态追拍略低角度，黑衣剑士居左拖曳长剑斜冲向右，3D CG写实动作渲染，黑袍布料与大理石碎屑飞扬，高反差日光逆光边缘高光
- **#38 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：中全景平视，左黑右白双人对冲构图，3D CG动作电影级渲染，光斑眩光Lens Flare与空气波纹明显，明暗对比强烈
- **#39 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：中景平视偏右，烟尘模糊转清后现出黑衣剑士侧面，3D CG渲染，烟雾质感浓厚，灰白冷调日光
- **#40 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：中全景微仰拍，黑衣剑士居中腾空，3D CG写实动漫动作渲染，漆黑半透明水墨能量带与粒子外溢细腻，晴空高明度下黑紫特效反差极强
- **#41 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：中景追拍，动态模糊与长条橙光弧贯穿画面，3D CG高速运动模糊特效，明亮白昼废墟背景配高饱和橙红光刃
- **#42 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：中全景平视，黑衣剪影居画面中央偏右，3D CG动作渲染，蓝黑能量束与白石神殿形成高饱和冷色调反差
- **#43 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #37 基准图完全一致的人物五官与服装：全景平视，拱门居中、橙烟爆发后转为双人空中对峙，3D CG动作场面，光效烟尘层次丰富，温暖晴日光照
- **#44 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：大远景平视开阔构图，左黑衣剑士右发光少女分立云海两侧，3D CG史诗动漫风格，云海巨塔体积感强，阳光通透高动态范围
- **#45 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：中近景平视双人侧面交锋，写实电影感武侠风格（AI仿影视实拍质感），粗布汉服衣褶、竹林丁达尔光束与冷蓝薄雾逼真，明暗光比鲜明
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：远景仰拍，渺小身影居下、巨型光翼冲天，3D CG玄幻史诗渲染，气浪尘烟颗粒浓重，炽橙落日与黑影形成极高反差
- **#47 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中近景动态侧拍，女战士持双剑居中偏右，3D CG玄幻渲染，银发发丝、双剑冷光与纯白羽翼细节细腻，高调强光辉光Bloom显著
- **#48 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：中景略俯拍，重型黑红机甲占左中、白发敏捷战士居右，3D CG硬表面科幻机甲渲染，金属装甲磨砂接缝与喷射器热浪细节极精，冷灰金属场地配高饱和橙火
- **#49 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：远景对称构图，左暗影能力者右发光少女分立巨月前，3D CG超能力奇幻渲染，黑紫触须与雪白云海月影对比极强
- **#50 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：远景平视居中构图，黑月与白色云塔作背板，3D CG大场面特效，金色螺旋能量环与紫白闪光层次分明，强冷暖对撞
- **#51 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：远景平视，居中巨型球状强光吞没视野，3D CG过曝强光特效，冲击波外圈呈现环形云雾压痕，高光过曝高反差
- **#52 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：大远景略仰拍，烈阳火球居画面中上部，3D CG视觉奇观渲染，云层受光层次与金色放射光束华丽，高反差金褐主调
- **#53 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：近景偏左侧拍，少女居左前面向右看，3D CG渲染背景配后期白色圆角贴纸叠加，暖熔岩与冷白发丝反差
- **#54 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：正面中近景特写，白狮居中直视画面，3D CG高精度毛发肌理，灰蓝阴云与底部微弱暖火反差，叠加白色贴纸与大号白字
- **#55 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：远景仰拍，黑剪影建筑群上白狮面向居中发光天环，3D CG史诗渲染，高光云涡与暗红火底对比强烈
- **#56 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：远景正面仰拍对称构图，天际漩涡居中、火海中白狮居下方中央，3D CG渲染，橙焰黑烟与冷白漩涡形成史诗感终幕

**G1 · 镜头 #1–#4 · 2.2s**

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 近景平视推拉，白发银甲少女保持施法核心姿态，长发与裙摆随气流轻微飘动，金色法阵光晕向外扩散，镜头匀速平稳后拉约10% (composition: <Picture 1>)
[Shot 2] At 00:00.733, the camera cuts to: Cinematic AI action VFX shot: 画面由白发少女光环特写硬切至燃烧古建上方的白狮巨兽，白狮低伏咆哮毛发翻飞，镜头微晃快速前冲 (composition: <Picture 2>)
[Shot 3] At 00:01.333, the camera cuts to: Cinematic AI action VFX shot: 白狮巨兽维持张口咆哮姿态，口鼻气浪与周身火焰火星向四周迸溅，镜头保持稳定微震 (composition: <Picture 3>)
[Shot 4] At 00:01.400, the camera cuts to: Cinematic AI action VFX shot: 白色角狮从左侧屋檐腾空扑向右侧光环中的少女，裙摆与披风随风剧烈摆动，镜头同步略微拉远 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · 镜头 #5–#8 · 3.4s**

- 参考图：原片镜头 #5、#6、#7、#8 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 白发少女保持回眸站姿，发丝与金扇微颤，背景火光粒子飘浮，镜头平稳向前推近 (composition: <Picture 1>)
[Shot 2] At 00:00.500, the camera cuts to: Cinematic AI action VFX shot: 少女轻持金色法扇，扇面高光随微动流转，镜头缓慢向前推近聚焦面部与法扇 (composition: <Picture 2>)
[Shot 3] At 00:01.633, the camera cuts to: Cinematic AI action VFX shot: 白狮扑咬与少女光盾交锋迸发强白光，气浪向四周扩散，镜头快速向后拉出 (composition: <Picture 3>)
[Shot 4] At 00:02.200, the camera cuts to: Cinematic AI action VFX shot: 爆炸能量柱冲天而起，下方火花碎石四散飞溅，镜头保持稳态展现全景爆发 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · 镜头 #9–#12 · 1.8s**

- 参考图：原片镜头 #9、#10、#11、#12 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 天际云层环形漩涡缓缓旋转，地面火光摇曳，镜头平稳拉远 (composition: <Picture 1>)
[Shot 2] At 00:01.000, the camera cuts to: Cinematic AI action VFX shot: 骑兵策马向左前方挥刀下劈，被砍士兵微倾，动作连贯但缺少命中顿挫与镜头震动 (composition: <Picture 2>)
[Shot 3] At 00:01.167, the camera cuts to: Cinematic AI action VFX shot: 骑兵手持兵器向前突进，前方士兵倒地翻滚，镜头缓慢前推 (composition: <Picture 3>)
[Shot 4] At 00:01.434, the camera cuts to: Cinematic AI action VFX shot: 长戟划出光弧掠过前方，步兵向后跌落，镜头略微拉远 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · 镜头 #13–#16 · 2.3s**

- 参考图：原片镜头 #13、#14、#15、#16 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 居中武将举矛喊杀向前奔跑，四周士兵跟随突进，沙尘弥漫，镜头匀速后拉 (composition: <Picture 1>)
[Shot 2] At 00:01.300, the camera cuts to: Cinematic AI action VFX shot: 士兵被无形力量抛向空中翻滚，沙尘向两侧滚涌，镜头微幅下摇 (composition: <Picture 2>)
[Shot 3] At 00:01.600, the camera cuts to: Cinematic AI action VFX shot: 武将保持持矛前指姿态随马匹颠簸前进，背景尘烟轻动 (composition: <Picture 3>)
[Shot 4] At 00:01.967, the camera cuts to: Cinematic AI action VFX shot: 两人挥矛对刺交错而过，动作速度均匀缺乏加速与停顿反差，镜头向右平移 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · 镜头 #17、#18、#20 · 1.0s**

- 参考图：原片镜头 #17、#18、#20 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 巨兽在石桥后方喘息低吼，拱门内火焰跳动，镜头几乎静止微缩 (composition: <Picture 1>)
[Shot 2] At 00:00.400, the camera cuts to: Cinematic AI action VFX shot: 巨兽探身俯视下方少女并下压巨爪，裙摆微摆，镜头微向下俯摇 (composition: <Picture 2>)
[Shot 3] At 00:00.733, the camera cuts to: Cinematic AI action VFX shot: 能量白雾迅速炸开遮蔽局部主体，镜头静止承接冲击波 (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · 镜头 #21–#24 · 2.5s**

- 参考图：原片镜头 #21、#22、#23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 巨兽迈步前压并挥动前爪，地面火星飞溅，画面动作明显 (composition: <Picture 1>)
[Shot 2] At 00:00.833, the camera cuts to: Cinematic AI action VFX shot: 炽热火焰漩涡绕中心剧烈旋转收缩，中心白狮蓄势冲出 (composition: <Picture 2>)
[Shot 3] At 00:01.666, the camera cuts to: Cinematic AI action VFX shot: 少女在螺旋气浪中高速旋转舒展双臂，镜头迅速后拉约21%展现全涡 (composition: <Picture 3>)
[Shot 4] At 00:02.099, the camera cuts to: Cinematic AI action VFX shot: 羽扇晶石绽放璀璨星芒高光，背景火星飘过，镜头平稳推进约6% (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · 镜头 #25–#28 · 2.2s**

- 参考图：原片镜头 #25、#26、#27、#28 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 魔兽张开双臂瞬间炸裂出交叉金色光束，镜头轻微前推 (composition: <Picture 1>)
[Shot 2] At 00:00.367, the camera cuts to: Cinematic AI action VFX shot: 交叉能量光束剧烈扩张闪烁，气浪压向地面，镜头微收 (composition: <Picture 2>)
[Shot 3] At 00:00.634, the camera cuts to: Cinematic AI action VFX shot: 能量对撞瞬间引爆剧烈物质破碎，炽热火星向镜头四周喷射飞溅 (composition: <Picture 3>)
[Shot 4] At 00:01.834, the camera cuts to: Cinematic AI action VFX shot: 白狮巨爪猛扑撞上少女金色光盾，交点炸开刺目强光，镜头微动 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · 镜头 #29–#32 · 1.6s**

- 参考图：原片镜头 #29、#30、#31、#32 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 双方肢体在命中瞬间停顿蓄压，光波与火星轻微震颤向外推开 (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: Cinematic AI action VFX shot: 白狮头部猛然向后偏转怒吼，周身冰屑与蓝白能量粒子飞散 (composition: <Picture 2>)
[Shot 3] At 00:00.933, the camera cuts to: Cinematic AI action VFX shot: 少女凌空前冲挥出垂直能量光柱，击中点冰晶火花瞬间炸飞，镜头略推 (composition: <Picture 3>)
[Shot 4] At 00:01.466, the camera cuts to: Cinematic AI action VFX shot: 白狮受创猛烈甩头嘶吼，伴随短促高频镜头震动强化痛感 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · 镜头 #33–#36 · 4.2s**

- 参考图：原片镜头 #33、#34、#35、#36 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 白狮巨口大张怒吼前压，多道赤红闪电在两侧炸响，画面剧烈震颤 (composition: <Picture 1>)
[Shot 2] At 00:00.167, the camera cuts to: Cinematic AI action VFX shot: 咆哮余波化作地面龟裂喷火，滚烫火球与火星呈放射状弹射飞舞 (composition: <Picture 2>)
[Shot 3] At 00:01.800, the camera cuts to: Cinematic AI action VFX shot: 少女在废墟顶峰张开圣翼后，画面迅速切换并叠加出深色AI提示词输入界面 (composition: <Picture 3>)
[Shot 4] At 00:03.267, the camera cuts to: Cinematic AI action VFX shot: 底层火光熔岩持续微弱升腾闪烁，弹窗内完整提示词文字静止展示以便观众截屏/暂停阅读 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · 镜头 #37–#40 · 4.2s**

- 参考图：原片镜头 #37、#38、#39、#40 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 剑士低身贴地滑步高速突进，脚下气浪尘烟翻滚，镜头同步高速平推 (composition: <Picture 1>)
[Shot 2] At 00:01.033, the camera cuts to: Cinematic AI action VFX shot: 剑士疾刺碰撞瞬间画面呈现先急后缓的变速定格张力，强光从交锋点炸开 (composition: <Picture 2>)
[Shot 3] At 00:02.000, the camera cuts to: Cinematic AI action VFX shot: 镜头在运动模糊与烟尘中迅速清焦，黑衣剑士向前俯冲挥剑 (composition: <Picture 3>)
[Shot 4] At 00:02.667, the camera cuts to: Cinematic AI action VFX shot: 剑士凌空翻转身体带动长剑劈出巨大黑紫弧形能量波，分层粒子与气浪向后拖曳扩散 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G11 · 镜头 #41–#44 · 5.6s**

- 参考图：原片镜头 #41、#42、#43、#44 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 剑士以极快速度掠过画面中心留下剧烈残影与橙光剑弧，镜头随势快摇 (composition: <Picture 1>)
[Shot 2] At 00:00.200, the camera cuts to: Cinematic AI action VFX shot: 剑士凌空穿梭折返，长剑划出蓝黑色能量尾迹，镜头横向跟移 (composition: <Picture 2>)
[Shot 3] At 00:01.367, the camera cuts to: Cinematic AI action VFX shot: 中心碰撞能量炸出烟雾球后散开，黑衣剑士借力跃向高空 (composition: <Picture 3>)
[Shot 4] At 00:02.500, the camera cuts to: Cinematic AI action VFX shot: 双方保持高空悬停对峙姿态，画面中心先浮现金色节奏刻度与气浪，随后能量波纹逐层向外爆发扩散 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G12 · 镜头 #45–#48 · 1.9s**

- 参考图：原片镜头 #45、#46、#47、#48 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 左侧黑衣剑客向前挺剑刺出，右侧灰袍剑客双手举剑格挡后倾，衣袂随动作微扬 (composition: <Picture 1>)
[Shot 2] At 00:00.733, the camera cuts to: Cinematic AI action VFX shot: 巨型双翼能量冲击波自地面向上翻卷喷薄而出 (composition: <Picture 2>)
[Shot 3] At 00:00.833, the camera cuts to: Cinematic AI action VFX shot: 女战士双翼振展持双剑斜向上方突刺，气浪白雾沿周身向后掠过 (composition: <Picture 3>)
[Shot 4] At 00:01.266, the camera cuts to: Cinematic AI action VFX shot: 重型机甲与高速闪避的白发战士空中近战交火，机甲火炮喷出橙红火花与光束 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G13 · 镜头 #49–#52 · 3.8s**

- 参考图：原片镜头 #49、#50、#51、#52 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 黑衣战士身后骤然喷涌数十条黑色暗影触须蓄势扑向右侧，随后伴随强白光闪烁过渡 (composition: <Picture 1>)
[Shot 2] At 00:01.633, the camera cuts to: Cinematic AI action VFX shot: 黑白两股身影高速冲撞于中心交汇点，螺旋金光能量环骤然炸裂扩张 (composition: <Picture 2>)
[Shot 3] At 00:02.633, the camera cuts to: Cinematic AI action VFX shot: 中心白色能量球急剧膨胀吞噬周围场景，冲击环带向外迅速推压 (composition: <Picture 3>)
[Shot 4] At 00:03.133, the camera cuts to: Cinematic AI action VFX shot: 爆炸火球达到峰值光芒万丈，金色射线穿过厚重云层向外扩散 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G14 · 镜头 #53–#56 · 3.1s**

- 参考图：原片镜头 #53、#54、#55、#56 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Cinematic AI action VFX shot: 少女轻摇羽扇长发微飘，镜头微收，左下角弹出Skill文档贴纸提示已打包技能 (composition: <Picture 1>)
[Shot 2] At 00:01.367, the camera cuts to: Cinematic AI action VFX shot: 白狮压低身躯喘息嘶吼，浮石碎块在身侧悬浮慢动，镜头平稳 (composition: <Picture 2>)
[Shot 3] At 00:01.967, the camera cuts to: Cinematic AI action VFX shot: 白狮向上跃起面向空中白环，底部烈焰滚涌，画面稳定 (composition: <Picture 3>)
[Shot 4] At 00:02.267, the camera cuts to: Cinematic AI action VFX shot: 地面火舌持续猛烈窜升，白狮保持昂首姿态，天际能量环稳定发光结束全片 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**MiniMax H3 / H3 Max 的提示词写法**

- **结构**：分字段写：integrated_multimodal_description:（画面和动作）→ overall_soundscape:（环境声和音效，1–4 句）→ non_diegetic_music:（配乐的乐器和速度，1–3 句，没有写 N/A）。两个声音字段不要留空，留空容易出多余的人声
- **语言**：提示词用英文；台词和画面文字保留原语言
- **长度**：7000 字符以内
- **多镜头和时间**：「[Shot 1] …」不带时间；后面的镜头写「[Shot 2] At 00:03.500, the camera cuts to...」，用单个递增的时间点，不用时间段。叠化和淡入淡出只在需要时写
- **参考素材怎么指代**：标记 <Subject N>（可复用的人和物）、<Picture N>（关键帧 / 分镜锚点）、<Video N>（整段编辑、续写或照它的结构）、<Audio N>，视频和音频各自编号；summary 开头用方括号写任务类型（reference generation、video editing、video continuation、audio reference 等，多个用 " + " 连接），每个参考只给一个用途并写明，比如只管运镜和切点；参考生成的提示词分六段：subject_definitions、summary、retention_analysis、detailed_description、overall_soundscape、non_diegetic_music，并标明保留程度（fully_preserved / partially_preserved / attribute_transfer / weak_reference）。托管 API 也收白话写法（"following the motion in reference video 1"）
- **台词和声音**：说话人编号 (S1)、(S2)，全片不变，台词放在 <d>[English] I get off at the next station.</d> 里，语气和动作写在标签外；旁白写 "says in an off-screen voiceover" 并说明嘴闭着。台词跨切镜用 <scenetrans>，被片尾截断用 <cutoff>。台词里不要用省略号。英文双引号表示画面上的文字，原文照抄、不翻译
- **不想要的内容**：没有负面字段；列禁止项会把这些概念带进画面，用正面描述
- **运镜**：自然语言写运动类型、幅度和速度（"slow push-in with small amplitude"），中等幅度、正常速度不用写；只改景别或角度时优先写运镜，不另切一刀。第三方指南测到只写 "slow dolly-in" 推得很小，写清起幅和落幅（从全景推到特写）更明显；它还建议一个镜头一个主运动，不用 then 串动作
- **首帧 / 首尾帧模式下写什么**：第一行写对齐句，再空一行：图生视频 "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."；首尾帧把 <Picture N> 对到具体秒数。帧模式和参考模式不能混用
- **帧图和参考图**：图片边长 256–5760 px，宽高比 0.4–2.5，30 MB 以内；参考最多 9 图、3 段视频（共 15 秒）、3 段音频
- **自动改写**：只有 H3 Max 有 prompt_expansion_mode（disabled / balanced / quality），要精确控制就设 disabled
- **注意**：
  - 带音频参考时容易说错人，把台词绑到看得见的动作上
  - 参考模式细节容易漂：同一个标签不重新定义，但每个镜头用同样的话重写一遍要保持的外观（发型、衣服、道具）；每个镜头留够时长，5 秒切三刀每镜不到两秒（第三方指南）
  - 时间点只是计划：第三方实测切镜只晚零点一秒左右，台词却可能晚两秒多；台词卡点要求严时把时间点写早、前面的动作写短
  - 参考生成的 detailed_description 通常 350–500 个英文词；台词多时以装下完整台词时间线为准，不硬凑字数

### 代码合成

让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）写代码重做成一个工程，可以参考 HyperFrames、Remotion 这类 HTML 视频框架：切点、转场和每镜关键帧照「节奏与关键帧」，版式、配色和元素照下面的场景；文字、界面 100% 可控，改文案只改数据。

- 段1：镜头 #19（10.4–10.5s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 文字动效：逐词/逐字 spring() 进场（位移+缩放+透明度），强调词加色块；字体、字号、行距按画面量

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #19 | 10.4–10.5s | 文字动效 | 白狮巨爪将白衣少女死死按在木台上（画面短暂停留形成定格感） | 固定 | 底 #1f2024 · #43444a #35353a #61595d #7c7377 · 前景 #807d81 #baaea7 #151418 #f8f7f8 | 核心差距： |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #19 | 10.4–10.5s | #030401 | #c9c4be，中心 (0.58, 0.48)，半径 0.17 | #f7f2ec #b6aaa0 #6a635e | 71 | 0.11 0.01 0.79 0.77 | — |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

**动效 #19 10.4–10.5s · 0 个**

- 背景 #1f2024；其他主色 #43444a #35353a #61595d #7c7377；前景（画上去的那层）#807d81 #baaea7 #151418 #f8f7f8
- 没有测到元素运动（静止画面或只有细微变化）
