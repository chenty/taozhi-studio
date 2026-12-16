---
videomd: 1
part: remake
tokens: 11523
---

## 复刻方案

### 照着做

这条属于「AI 商品广告」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照原片的 9 段顺序写自己的版本（叙事线在「内容与结构」）
2. **备素材**：跨多镜出场的角色各准备一张设定参考图锁住外观：古风持金剑黑发少女与白衣女剑士、赛博白发粉霓虹战士与蓝甲巨汉、暴雨蓝甲剑士与荒漠重甲战士、异瞳银发狐耳天使少女；商品、Logo 等参考图见「复刻要准备的参考素材」
3. **AI 生成**：12 次生成（共 39 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
5. **配音**：原片是 TTS 配音；自己录或用 TTS 配；语气照「表演与情绪」
6. **剪辑**：按分镜表的顺序和时长剪，原片 44 个镜头、平均 0.9 秒一刀；10 处转场在「剪辑」
7. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、黑描边；花字 24 处、标题 3 处、贴纸/动图 3 处；时间和样式在「剪辑包装层」
8. **音效**：29 处，按「声音」里的时间点从音效库找同类的放上
9. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

**AI 视频 44 镜 → 12 个生成单元、12 次 MiniMax H3 / H3 Max 调用**

### 生成单元

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–3.6s | 3.6s | 参考图 |
| G2 | #5–#7 | 3.6–6.1s | 生成 4s，剪到 2.5s | 参考图 |
| G3 | #8–#11 | 6.1–7.6s | 生成 4s，剪到 1.5s | 参考图 |
| G4 | #12–#15 | 7.6–11.1s | 生成 4s，剪到 3.4s | 参考图 |
| G5 | #16–#18 | 11.1–14.1s | 生成 4s，剪到 3.0s | 参考图 |
| G6 | #19–#22 | 14.1–18.8s | 4.7s | 参考图 |
| G7 | #23–#25 | 18.8–22.4s | 3.6s | 参考图 |
| G8 | #26–#29 | 22.4–26.4s | 生成 5s，剪到 4.0s | 参考图 |
| G9 | #30–#33 | 26.4–28.7s | 生成 4s，剪到 2.3s | 参考图 |
| G10 | #34–#37 | 28.7–32.1s | 生成 4s，剪到 3.4s | 参考图 |
| G11 | #38–#41 | 32.1–35.4s | 生成 4s，剪到 3.2s | 参考图 |
| G12 | #42–#44 | 35.4–39.3s | 4.0s | 参考图 |

**这样分段的原因**

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的标题、字幕、花字、文字标注、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

**先做的图（44 张）**

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_002_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_003_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_004_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_005_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #9 生成的首帧基准图（锁 赛博白发粉霓虹战士与蓝甲巨汉 外观服饰）；`shots/shot_010_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_011_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_012_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_013_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_014_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_015_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_018_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_019_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_020_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_021_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #9 生成的首帧基准图（锁 赛博白发粉霓虹战士与蓝甲巨汉 外观服饰）；`shots/shot_022_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_023_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 古风持金剑黑发少女与白衣女剑士 外观服饰）；`shots/shot_024_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_026_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_027_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #29 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_029_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot029.png` |
| #30 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_030_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_031_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot031.png` |
| #32 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_032_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot032.png` |
| #33 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #8 生成的首帧基准图（锁 暴雨蓝甲剑士与荒漠重甲战士 外观服饰）；`shots/shot_033_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #34 生成的首帧基准图（锁 异瞳银发狐耳天使少女 外观服饰）；`shots/shot_035_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #9 生成的首帧基准图（锁 赛博白发粉霓虹战士与蓝甲巨汉 外观服饰）；`shots/shot_037_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #9 生成的首帧基准图（锁 赛博白发粉霓虹战士与蓝甲巨汉 外观服饰）；`shots/shot_038_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #42 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_042_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot042.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #44 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_044_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot044.png` |

- **#1 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：特写平视，黑长直古风少女双眼微凝，双手将刻有繁复浮雕的黄金长剑横举于下颌前，3D CG 仙侠动漫质感，柔美皮肤与金属高光。
- **#2 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：同 #01 特写构图，画面右侧斜切入高对比黑白闪电特效遮罩。
- **#3 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：同 #01 特写构图，暖金色光辉照亮少女下颌与金雕剑身。
- **#4 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中全景平视，沙尘弥漫的战场上，白衣飘飘的女剑士旋身挥出巨大金色环形剑气光环，右侧站着暗黑重甲战士，3D 仙侠 CG 渲染，暖橙高对比。
- **#5 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：延续 #04 场景，一条由金色发光粒子构成的火龙在白衣剑士身后咆哮盘旋，火星飞溅。
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：斜角近景，暗蓝哥特钟楼背景前一只精致银色怀表悬空漂浮，表盘中央迸发刺目冷白能量光晕，3D CG 奇幻渲染。
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：俯拍旋转魔法旋涡，黑底上红黑玫瑰花瓣与冰蓝粒子沿着螺旋气流向中心急旋，中心绽放耀眼紫白光，3D CG 奇幻特效。
- **#8 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中全景平视，雨雾荒漠战场中多名铁甲战士列阵交锋，空中一名武者挥出金色剑气，雨丝与泥尘飞溅，3D CG 战争电影渲染。
- **#9 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：近景斜拍，白短发穿黑粉霓虹战甲的赛博战士抬手发射炽亮洋红色能量波，3D CG 科幻渲染。
- **#10 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #9 基准图完全一致的人物五官与服装：中景，废墟街道上白发赛博战士单手放出多层洋红色圆环冲击波，空气中漂浮冷蓝色碎片与光粒，3D CG 科幻渲染。
- **#11 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：中全景平视，阴云暴雨浅滩中一名敏捷蓝黑甲剑士踏水跃起迎战前方数只巨型蓝黑怪兽，刀锋拖出双道亮白蓝光剑弧与飞溅水花，3D CG 奇幻渲染。
- **#12 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：延续 #11 浅滩暴雨战场，剑士跃至空中挥舞亮蓝光剑，下方巨兽咆哮溅起大片水雾。
- **#13 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中景平视，黑夜旋涡天幕下穿蓝黑古装长袍的高马尾青年剑客腾空转身拔剑，衣袂飞扬，3D 国漫奇幻渲染，冷蓝月光。
- **#14 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：延续 #13 场景，黑衣古风剑客单手举剑直指苍穹，头顶乌云漩涡亮起强烈蓝白光环与闪电。
- **#15 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：全景对称构图，暗红火星弥漫的黑夜中一名白衣古风仙子凌空静立，一道极亮白光垂直贯通画面正中，3D 仙侠 CG 渲染。
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：暗红火星翻腾的黑夜背景中央矗立一道无比粗壮刺眼的金白色垂直能量天柱，3D 奇幻特效渲染。
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：延续 #16 金白垂直光柱与火星背景底图。
- **#18 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中景平视，阴暗雷云背景下头戴金冠、身穿黑金绣纹长袍的威严中年男法师张开双臂蓄势，3D 玄幻 CG 渲染，暖冷对比。
- **#19 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：侧面中景对峙，左侧白蓝长裙女剑士刺出亮蓝白色能量光剑，右侧黑金男法师单手召唤巨大旋转金色立体符文罗盘法阵格挡，撞击中心迸发强白光，3D 仙侠 CG 渲染。
- **#20 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中景，乌云风暴下穿白蓝长裙的冷艳女剑士双手持剑蓄势，剑身包裹耀眼蓝白色等离子流光并横扫而出，3D 仙侠 CG 渲染。
- **#21 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：延续 #20 蓝衣女剑士立于乌云中，画面下方被翻滚的亮白冰蓝剑气波浪覆盖。
- **#22 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #9 基准图完全一致的人物五官与服装：中景平视，科幻金属废墟中一名粉红霓虹光纹赛博战士与蓝光重型机械战士近身搏击，拳掌带出粉蓝粒子光芒，3D CG 科幻渲染。
- **#23 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：中景逆光，荒漠尘暴中一名高大古铜重甲战士侧身面向迎战对手，3D CG 奇幻战争渲染。
- **#24 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：中全景强暖逆光，沙尘战场中穿白金飘逸战裙的女剑士凌空飞跃起舞挥剑，身周黑金碎屑与火星四散飞溅，3D 仙侠 CG 渲染，强烈运动模糊拖影。
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：暗蓝暴雨海面战场与沙漠飞跃底图（供 UI 弹窗叠加）。
- **#26 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：中全景平视，雷雨暴风浅滩上庞然大物般的黑蓝锯齿巨兽昂首咆哮，胸口聚起刺眼冰蓝雷电光球，前方持剑小人蓄势待发，3D CG 暗黑奇幻渲染。
- **#27 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：全景平视，黑云闪电海面上升起一座气势磅礴的巨大旋转冰蓝水龙卷，海浪向中心卷涌，3D CG 灾难奇幻特效。
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：同 #27 水龙卷构图，水柱旋转速度加快、内芯泛出亮白水雾。
- **#29 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：全景，灰白水雾爆散后的海天之间漂浮着成百上千块黑色碎石残骸，冷调阴沉奇幻大片质感，3D CG 特效。
- **#30 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：中景，暖黄逆光荒漠战场，右侧高大铜甲战士高举重斧迎击左侧持剑女武者，沙尘滚滚，3D CG 战争奇幻渲染。
- **#31 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：延续 #30 荒漠近战画面，女剑士大幅回旋挥剑划出耀眼宽阔的弧形金色运动模糊拖影光带。
- **#32 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：延续 #31 动作，女剑士侧身收剑，无数金色细碎光粒与火星如流沙般在身后弥漫。
- **#33 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #8 基准图完全一致的人物五官与服装：延续 #32 沙漠激战，黄沙漫天中金色光粒逐步散尽。
- **#34 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：近景正脸，银白长发红蓝异色瞳孔动漫少女戴蓝白花饰，左手持精致银色星盘指针短杖，3D 二次元高精 CG 渲染，冷蓝星光微粒。
- **#35 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #34 基准图完全一致的人物五官与服装：对称全景，哥特钟楼巨型白银罗马数字钟盘前，黑狐耳银发天使少女展开三层华丽雪白羽翼凌空悬浮，3D 二次元唯美奇幻渲染，冷银色调。
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：仰拍全景，昏黄战场天幕上盘踞一条由金白高光能量和漫天火星构成的巨型中国火龙，下方战士剪影仰望，3D 玄幻 CG 特效。
- **#37 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #9 基准图完全一致的人物五官与服装：中景平视，灰白破损混凝土平台，左侧穿黑粉霓虹紧身甲的白发战士高速突刺挥出洋红光剑，右侧强壮蓝光重甲战士举臂格挡，3D 科幻 CG 战斗渲染。
- **#38 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #9 基准图完全一致的人物五官与服装：近景，白发粉霓虹战士与蓝甲肌肉战士近身重拳相撞，拳锋交点爆开耀眼粉白冲击波光晕，碎石飞扬，3D 科幻 CG 渲染。
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：全景，乌云滚滚形成巨大蓝黑旋涡，一名黑衣战士跃向空中，旋涡中心陡然射出一道亮蓝色垂直能量光柱直插大地，3D 奇幻 CG 渲染。
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：宏大远景，暗黑乌云与远方古堡剪影前站满密密麻麻的黑色大军，画面正中垂直蓝光柱轰击大地爆出白色冲击波环，3D 奇幻电影大场面渲染。
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：延续 #40 大军与垂直蓝光柱构图，强烈白蓝光爆退去后留下纤细蓝光柱与翻滚的灰白冲击波尘云。
- **#42 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：暗夜悬崖与风暴云层间，一道白蓝流星光束斜向飞驰撞向右上角燃烧陨石球，3D 奇幻特效渲染。
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：暗蓝雷暴天空下悬浮着古风亭台巨石残骸，一道蓝白闪电能量束斜穿过画面，3D 奇幻空镜背景。
- **#44 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：延续 #43 暗黑风暴云海与悬空古亭巨石背景。

**G1 · 镜头 #1–#4 · 3.6s**

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Close-up push-in on a dark-haired fantasy girl holding an ornate golden sword horizontally across her lower face. (composition: <Picture 1>)
[Shot 2] At 00:00.400, the camera cuts to: Continuation of the sword girl close-up overlaid with a diagonal B&W lightning split effect. (composition: <Picture 2>)
[Shot 3] At 00:01.467, the camera cuts to: Close-up of the girl lowering her gaze slightly as warm golden sword glow shimmers. (composition: <Picture 3>)
[Shot 4] At 00:02.634, the camera cuts to: Medium-wide shot of a white-robed swordswoman spinning to sweep a blazing golden ring arc against a dark armored warrior. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · 镜头 #5–#7 · 2.5s**

- 参考图：原片镜头 #5、#6、#7 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] A roaring golden particle dragon swirls beside the swordswoman in a shower of glowing embers. (composition: <Picture 1>)
[Shot 2] At 00:01.367, the camera cuts to: Close-up of a floating silver pocket watch before a gothic clock tower erupting with blinding white light. (composition: <Picture 2>)
[Shot 3] At 00:02.000, the camera cuts to: White flash clears into a swirling red-and-blue magic vortex pulling crimson petals and glowing particles inward. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · 镜头 #8–#11 · 1.5s**

- 参考图：原片镜头 #8、#9、#10、#11 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Medium-wide shot in a rainy dusty battlefield as armored warriors clash beneath a golden sword slash. (composition: <Picture 1>)
[Shot 2] At 00:00.433, the camera cuts to: Cyber fighter fires a blazing magenta energy blast that flashes white across the frame. (composition: <Picture 2>)
[Shot 3] At 00:00.633, the camera cuts to: Medium shot of the cyber fighter projecting pulsing magenta shockwaves through icy blue debris. (composition: <Picture 3>)
[Shot 4] At 00:01.066, the camera cuts to: Medium-wide shot of a dark-blue armored swordsman dashing across stormy shallow water, slicing twin glowing blue arcs toward giant horned beasts. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · 镜头 #12–#15 · 3.4s**

- 参考图：原片镜头 #12、#13、#14、#15 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Continuation as the swordsman leaps mid-air slashing a glowing blue blade above roaring beasts in stormy spray. (composition: <Picture 1>)
[Shot 2] At 00:01.333, the camera cuts to: Medium shot of a ponytail martial artist spinning mid-air beneath a swirling storm vortex with a glowing blue blade. (composition: <Picture 2>)
[Shot 3] At 00:01.766, the camera cuts to: The swordsman raises his blade skyward as the storm vortex above ignites into a blazing blue energy ring and lightning. (composition: <Picture 3>)
[Shot 4] At 00:02.399, the camera cuts to: Symmetrical shot of a floating white-robed figure in red embers as a thin vertical light line splits down the center. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · 镜头 #16–#18 · 3.0s**

- 参考图：原片镜头 #16、#17、#18 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] A massive blazing golden-white vertical energy pillar roars skyward amidst rising embers. (composition: <Picture 1>)
[Shot 2] At 00:00.567, the camera cuts to: Steady glowing golden-white pillar with rising embers serving as backdrop for a centered UI prompt card. (composition: <Picture 2>)
[Shot 3] At 00:01.734, the camera cuts to: Medium shot as the golden beam fades, revealing a regal black-and-gold armored mage spreading his arms under storm clouds. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · 镜头 #19–#22 · 4.7s**

- 参考图：原片镜头 #19、#20、#21、#22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Side shot of a blue-white sword beam clashing against a rotating golden rune mandala shield, cutting to a wide shot of the warrior charging a blue aura. (composition: <Picture 1>)
[Shot 2] At 00:01.800, the camera cuts to: The blue aura burst resolves into a medium shot of the swordswoman sweeping a horizontal glowing blue-white energy blade. (composition: <Picture 2>)
[Shot 3] At 00:02.933, the camera cuts to: Continuation as the glowing blue-white shockwave rolls across the lower frame beneath lightning clouds. (composition: <Picture 3>)
[Shot 4] At 00:03.266, the camera cuts to: Medium shot of a pink-neon cyber fighter and a heavy blue mech warrior clashing in close combat with glowing sparks. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · 镜头 #23–#25 · 3.6s**

- 参考图：原片镜头 #23、#24、#25 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Brief cut of a heavy bronze-armored warrior bracing in sunlit desert dust. (composition: <Picture 1>)
[Shot 2] At 00:00.167, the camera cuts to: Medium-wide shot in golden dust as a swordswoman in a flowing white-gold gown leaps high out of shattering dark embers with motion-blurred sword trails. (composition: <Picture 2>)
[Shot 3] At 00:02.034, the camera cuts to: Atmospheric battle backdrop behind a centered dark UI prompt input overlay. (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · 镜头 #26–#29 · 4.0s**

- 参考图：原片镜头 #26、#27、#28、#29 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Medium-wide shot of a towering dark-blue sea monster roaring in lightning as its chest erupts with blinding blue plasma. (composition: <Picture 1>)
[Shot 2] At 00:01.167, the camera cuts to: Wide shot transitioning from blue lightning into a massive swirling blue water tornado over stormy seas. (composition: <Picture 2>)
[Shot 3] At 00:02.134, the camera cuts to: The massive water vortex spins faster and brightens at its core while pulling out slightly. (composition: <Picture 3>)
[Shot 4] At 00:03.101, the camera cuts to: Blinding white vortex detonation shatters into hundreds of suspended dark rock fragments as the camera pushes in. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · 镜头 #30–#33 · 2.3s**

- 参考图：原片镜头 #30、#31、#32、#33 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Medium shot pulling back rapidly as a swordswoman charges a bronze-armored giant raising a heavy battleaxe in golden desert dust. (composition: <Picture 1>)
[Shot 2] At 00:00.633, the camera cuts to: Continuation as the swordswoman sweeps a wide, motion-blurred golden light arc past the armored warrior. (composition: <Picture 2>)
[Shot 3] At 00:01.200, the camera cuts to: The golden sword trail dissolves into a dense cloud of drifting glowing ember particles. (composition: <Picture 3>)
[Shot 4] At 00:01.633, the camera cuts to: Closing beat of the desert clash as the fighter dashes left and golden embers disperse in dust. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · 镜头 #34–#37 · 3.4s**

- 参考图：原片镜头 #34、#35、#36、#37 的画面（擦掉字幕）
- 表演 #34：神秘（轻） · 红蓝异瞳冷艳凝视，轻闭双唇（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Rapid pull-out from a heterochromia silver-haired anime girl holding a clockwork wand to reveal giant white feathered wings and a massive gothic clock face.Acting (very subtle, barely visible): calmly gazes forward with heterochromatic eyes while holding an ornate clockwork wand (composition: <Picture 1>)
[Shot 2] At 00:01.000, the camera cuts to: Symmetrical wide shot pulling out slowly as the winged silver-haired girl hovers centered before the giant gothic clock face. (composition: <Picture 2>)
[Shot 3] At 00:02.067, the camera cuts to: Low-angle wide shot panning right as a blazing golden particle dragon surges across the sky and bursts into golden rain. (composition: <Picture 3>)
[Shot 4] At 00:03.034, the camera cuts to: Medium shot of a pink-neon cyber warrior lunging with a glowing magenta blade against a heavy blue-armored fighter. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G11 · 镜头 #38–#41 · 3.2s**

- 参考图：原片镜头 #38、#39、#40、#41 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Close-up of the pink-neon fighter and heavy blue warrior colliding fists with a bright pink-white energy flash. (composition: <Picture 1>)
[Shot 2] At 00:00.633, the camera cuts to: Wide shot pulling back as a silhouetted warrior leaps toward a storm vortex and triggers a massive vertical blue energy pillar striking the ground. (composition: <Picture 2>)
[Shot 3] At 00:01.266, the camera cuts to: Epic wide shot of a vast dark army before a vertical blue beam that suddenly widens and illuminates the ground in shockwaves. (composition: <Picture 3>)
[Shot 4] At 00:01.766, the camera cuts to: Continuation as the blazing white pillar narrows back into a crisp blue beam while shockwave mist rolls outward. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G12 · 镜头 #42–#44 · 4.0s**

- 参考图：原片镜头 #42、#43、#44 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; soft frontal light, cool tones, background clearly blurred.
[Shot 1] Fast push-in on a glowing blue-white meteor streaking across dark storm cliffs toward a fiery orb. (composition: <Picture 1>)
[Shot 2] At 00:00.233, the camera cuts to: Dark storm clouds and floating ruin rocks split by diagonal blue-white lightning bolts (backdrop for centered M Skill icon). (composition: <Picture 2>)
[Shot 3] At 00:01.333, the camera cuts to: Storm clouds and floating rock cliffs simmer gently with distant lightning behind the centered Skill card. (composition: <Picture 3>)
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

### 复刻要准备的参考素材

这些镜头的画面是生成或拍摄出来的，下面是画面里出现、复刻时应作为参考图 / 道具准备的东西（不是嵌入的真实像素）：

- **界面参考录屏**：镜头 #17、#25，共 2.8s
- **Logo/品牌参考**：镜头 #43、#44，共 3.7s

### 表演与情绪

情绪写进提示词时用看得见的表情和动作，不写「开心」「难过」这类词，幅度宁小勿大（强情绪词容易出面具脸、假笑）；首帧图先把表情做到位；有台词的镜头先做有语气的配音，再让画面跟着声音演。AI 生成的镜头，下面的「表情」「动作」已经写进生成单元的提示词。

| 镜头 | 谁 | 情绪（强度） | 表情 | 动作 / 变化 | 语气 | 复刻怎么做 |
|---|---|---|---|---|---|---|
| #34 | A2_异瞳星钟少女 | 神秘（轻） | 红蓝异瞳冷艳凝视，轻闭双唇 | 右手轻托银色指针星钟法器，随拉镜自然展臂悬停 | — | 首帧定表情 |

- **首帧定表情**：首帧图里先把表情做到位，提示词只写动作和变化
