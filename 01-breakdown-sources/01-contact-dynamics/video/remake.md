---
videomd: 1
part: remake
tokens: 11722
---

## 复刻方案

### 照着做

这条属于「AI 剧情短片」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照原片的 10 段顺序写自己的版本（叙事线在「内容与结构」）
2. **备素材**：跨多镜出场的角色各准备一张设定参考图锁住外观：银发狙击少女与米白机甲、黑发高马尾枪手少女、牛角重甲战士与古风剑客、棕发格纹裙巨剑少女、白发星仪少女、卫衣机械羽翼少女；商品、Logo 等参考图见「复刻要准备的参考素材」
3. **AI 生成**：10 次生成（共 47 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
5. **配音**：原片是 TTS 配音；自己录或用 TTS 配；语气照「表演与情绪」
6. **剪辑**：按分镜表的顺序和时长剪，原片 40 个镜头、平均 1.2 秒一刀；7 处转场在「剪辑」
7. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、黑描边、关键词黄色高亮；花字 21 处、标题 1 处、贴纸/动图 2 处；时间和样式在「剪辑包装层」
8. **音效**：34 处，按「声音」里的时间点从音效库找同类的放上
9. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

**AI 视频 40 镜 → 10 个生成单元、10 次 MiniMax H3 / H3 Max 调用**

### 生成单元

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–3.5s | 3.5s | 参考图 |
| G2 | #5–#8 | 3.5–9.1s | 5.5s | 参考图 |
| G3 | #9–#12 | 9.1–11.4s | 生成 4s，剪到 2.4s | 参考图 |
| G4 | #13–#16 | 11.4–14.7s | 生成 4s，剪到 3.2s | 参考图 |
| G5 | #17–#20 | 14.7–17.5s | 生成 4s，剪到 2.8s | 参考图 |
| G6 | #21–#24 | 17.5–21.2s | 3.7s | 参考图 |
| G7 | #25–#28 | 21.2–29.8s | 8.6s | 参考图 |
| G8 | #29–#32 | 29.8–35.4s | 5.7s | 参考图 |
| G9 | #33–#36 | 35.4–39.2s | 3.7s | 参考图 |
| G10 | #37–#40 | 39.2–47.4s | 生成 9s，剪到 8.3s | 参考图 |

**这样分段的原因**

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的标题、字幕、花字、文字标注、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

**先做的图（40 张）**

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 银发狙击少女与米白机甲 外观服饰）；`shots/shot_004_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 银发狙击少女与米白机甲 外观服饰）；`shots/shot_005_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_013_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_014_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_015_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #16 生成的首帧基准图（锁 黑发高马尾枪手少女 外观服饰）；`shots/shot_017_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #16 生成的首帧基准图（锁 黑发高马尾枪手少女 外观服饰）；`shots/shot_018_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #16 生成的首帧基准图（锁 黑发高马尾枪手少女 外观服饰）；`shots/shot_019_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #16 生成的首帧基准图（锁 黑发高马尾枪手少女 外观服饰）；`shots/shot_020_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #2 生成的首帧基准图（锁 银发狙击少女与米白机甲 外观服饰）；`shots/shot_021_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_024_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_025_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_026_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_027_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_028_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot028.png` |
| #29 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_029_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot029.png` |
| #30 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_030_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #7 生成的首帧基准图（锁 牛角重甲战士与古风剑客 外观服饰）；`shots/shot_031_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot031.png` |
| #32 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_032_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot032.png` |
| #33 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #32 生成的首帧基准图（锁 白发星仪少女 外观服饰）；`shots/shot_033_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #32 生成的首帧基准图（锁 白发星仪少女 外观服饰）；`shots/shot_034_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #32 生成的首帧基准图（锁 白发星仪少女 外观服饰）；`shots/shot_035_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #32 生成的首帧基准图（锁 白发星仪少女 外观服饰）；`shots/shot_036_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_037_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #23 生成的首帧基准图（锁 棕发格纹裙巨剑少女 外观服饰）；`shots/shot_038_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #21 生成的首帧基准图（锁 卫衣机械羽翼少女 外观服饰）；`shots/shot_039_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #21 生成的首帧基准图（锁 卫衣机械羽翼少女 外观服饰）；`shots/shot_040_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot040.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：近景贴地视角，阴沉灰雾笼罩的废弃工业铁轨与积水路面，远景高架桥与高压电塔剪影，无描边 3D CG 写实渲染，湿润泥土与锈蚀铁轨质感，冷灰阴天柔光漫射，前期大光圈失焦散景。
- **#2 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中景平视，米白色涂装人形重装甲机甲双手扣住灰色水泥墙沿，圆卵形无面头部微低，胸口亮起蓝白色核心光源，无描边 3D CG 硬表面光追渲染，装甲表面轻微磨损做旧，阴天冷调柔光。
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：远景平视，灰暗废土高架桥下方的积水混凝土场地上，机械节肢触手破水而出溅起白色水花，背景风力发电机与电塔林立，无描边 3D CG 渲染，冷灰阴沉高反差光影。
- **#4 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：低机位近景，右侧穿浅色卫衣和百褶裙、黑袜乐福鞋的动漫少女仅露下半身，双手握持散发冷蓝色光刃的科幻长剑抵住地面，左侧白色四足战斗机甲俯身逼近，无描边 3D CG 动漫渲染，潮湿地面反光，冷调阴天逆光。
- **#5 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：中近景侧面，银白色短发动漫少女穿深灰工装夹克与牛仔裤蹲在废墟高台，右眼贴近大型科幻狙击步枪瞄准镜瞄准，背后斜倒着巨型机甲残骸，3D CG 二次元厚涂光追渲染，强逆光轮廓高光勾勒发丝，浅景深散景。
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：低机位仰拍远景，灰暗阴沉天空与工业混凝土围墙、高压电塔剪影上方，一只翼展宽大的黑色乌鸦振翅俯冲，一道亮蓝白色激光束斜贯画面，3D CG 动漫写实渲染，冷调高对比。
- **#7 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中全景平视，云海之上古风石桥与飞檐牌楼前，穿白色银甲长袍的长发古风剑客手持金剑，与一团翻涌暗红黑烟雾的神秘对手交战，3D 国漫 CG 渲染，冷灰阴云强氛围光。
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：对称构图远景，废土铁轨尽头大桥中央垂直升起一道纤细明亮的蓝白色光柱直冲天际，两侧电网塔架林立，3D CG 科幻渲染，冷灰雾气氛围。
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：浓重灰白色高空云雾正中央贯穿一道笔直冷蓝色光柱，极简科幻电影氛围，3D CG 光效渲染。
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：平视高空云海之上，下方云层隐约露出城市摩天楼群尖顶，远方升起蔚蓝地球弧形地平线与大气层微光，3D CG 科幻电影大片质感，边缘柔光与大气散射。
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：太空俯视地球弧面，黑色深空背景中一座巨大的环形十字架机械空间站正对镜头，中央球体亮起蓝白色能量核心并接通垂直蓝光柱，3D CG 硬表面科幻渲染，高反差冷光。
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：特写巨型轨道空间站中央发光蓝白能量环，金属机械结构密布，3D CG 硬表面科幻渲染，高光耀斑强烈。
- **#13 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：全景仰拍，金色逆光穿透云巅宏伟中式飞檐石牌楼，广场上列阵站立数名黑色双角铠甲战士，左右两侧有蝠翼恶魔，3D CG 奇幻渲染，高反差金紫逆光剪影。
- **#14 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：微俯拍中景，两名穿黑铁尖角重甲、胸口亮红光的战士站在石板战场上，交叉的亮紫白色激光束在面前爆开火花，3D CG 暗黑奇幻渲染，强对比光影。
- **#15 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：仰拍中景，黄灰烟雾天空中一只张开巨大紫黑色蝠翼的恶魔悬浮，下方站着两名牛角黑甲战士剪影，3D CG 暗黑奇幻渲染，质感粗糙锐利。
- **#16 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中近景平视，黑发高马尾少女穿黑色战术服蹲在废墟水泥掩体后，紧握造型繁复的重型科幻狙击步枪，枪口喷出橙红火焰与红色瞄准激光，夕阳暖金强逆光勾勒发丝边缘，3D CG 动漫渲染，粒子火花飞溅。
- **#17 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #16 基准图完全一致的人物五官与服装：同 #16 少女持枪伏击构图，叠加高反差黑白线条冲击帧瞬间爆发强光。
- **#18 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #16 基准图完全一致的人物五官与服装：同 #16 构图，少女紧盯瞄具准备下一发猛烈射击，背景废墟逆光尘埃飘浮。
- **#19 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #16 基准图完全一致的人物五官与服装：同 #16 少女侧影被左侧爆发的炽烈橙白枪焰照亮，大量长条状金橙火星高速向右飞溅。
- **#20 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #16 基准图完全一致的人物五官与服装：同 #16 构图，枪焰火花散落间黑发少女重新稳住步枪瞄准，夕阳金光在枪械和发丝间形成柔美边缘散景。
- **#21 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #2 基准图完全一致的人物五官与服装：近景浅景深，前景左侧是一台米白色光滑圆头机甲的肩背（面罩带细蓝灯带），右侧失焦背景转为清晰的黑发齐刘海少女，身穿米色宽松连帽卫衣，3D CG 写实动漫渲染，冷灰阴天漫射柔光。
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：高空俯拍特写转全景，身穿黑衣与暗红披风的少女凌空手持炽白光剑向前方平滑屋顶斜劈，3D CG 动漫战斗渲染，强对比光影。
- **#23 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：中全景平视，废墟广场与远处残破摩天轮前，穿深色学院外套的动漫少女挥动巨型弯弧光刃，刀锋划出耀眼金白色圆形光弧与飞溅碎石，3D CG 动漫战斗渲染，强边缘辉光。
- **#24 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：黑白高对比剪影冲击帧，随后转回少女在废墟地面单膝压低完成大弧度光刃横扫，周边光环余晖未散，3D CG 动漫渲染。
- **#25 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：低角度仰拍近景，穿米白针织衫与格纹短裙的棕发少女双手握持巨型白色机械齿轮阔剑，剑身中空嵌着炽热金橙能量光束，背后是巨型废墟时钟齿轮塔，3D CG 动漫渲染，逆光发丝与强烈剑身辉光。
- **#26 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：放射状黑白冲击爆光随即转为金色交叉光束与剧烈飞溅火星，棕发少女架着发光机械巨剑奋力抵挡，3D CG 动漫高能战斗渲染，强烈耀斑与散景。
- **#27 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：延续 #26 棕发少女架住发光巨剑、金橙火花飞溅的 3D CG 动漫战斗画面作为虚化背景底图。
- **#28 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：高机位俯拍云端古风石柱圆形广场，数十名深色铠甲战士围着中央符文圆盘对峙，上方悬有石门与金光云层，3D CG 奇幻大场面渲染，冷暖对比强烈。
- **#29 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：中景平视，紫黑雕花轻甲长发青年剑士双手横握发光紫刃长剑站在广场中央，背景交错白色激光网格，3D CG 国漫奇幻渲染，冷紫氛围光。
- **#30 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：中景过肩构图，左右前景为两名深色重甲牛角战士背影，远方广场布满白紫激光网、地面裂开岩浆纹路、天空盘旋群魔，3D CG 暗黑奇幻渲染。
- **#31 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #7 基准图完全一致的人物五官与服装：黑夜中极亮白光球在广场中央聚能引爆，随即化作绚丽紫罗兰色能量气浪与橙红火星向四周冲刷，背景哥特废墟与白紫激光线交错，3D CG 奇幻特效渲染。
- **#32 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：斜角仰拍中景，白发长直发少女穿浅灰修身长裙、披黑色亮片短外套与黑漆皮长靴，斜坐于巨大银金色雕刻星仪圆环之上，右手持金色天体仪法杖，背后是高耸哥特教堂尖顶与星夜天空，3D CG 奇幻动漫渲染，冷暖对比强烈，Edge Bloom 辉光。
- **#33 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #32 基准图完全一致的人物五官与服装：同 #32 构图，闪光退去后白发少女坐在星仪上直视下方，发丝轻扬。
- **#34 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #32 基准图完全一致的人物五官与服装：近景侧面平视，银白发低丸子头少女穿深蓝星空薄纱露肩礼服，抬起左手望向掌心上方悬浮的微弱星光，前景虚化金色烛台与身后巨大金属星盘，3D CG 唯美奇幻渲染，大光圈虚化光斑，柔和暖冷双色光影。
- **#35 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #32 基准图完全一致的人物五官与服装：同 #34 构图，掌心光球爆发出炽亮星芒照亮少女侧脸与碎发。
- **#36 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #32 基准图完全一致的人物五官与服装：同 #34 构图，光球收敛后柔和暖光从右后方与前景烛台照亮白发少女颈部与手腕。
- **#37 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：近景仰拍，棕发少女穿米色开衫与格纹短裙双手将发光白色机械巨剑斜指前方，剑身内部亮起炽热金光与漂浮火星，背后是巨大钟表齿轮废墟，3D CG 动漫战斗渲染，强对比光影。
- **#38 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #23 基准图完全一致的人物五官与服装：同 #37 构图，爆光收敛后少女在金色火星与吹飞的发丝间前指发光巨剑。
- **#39 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #21 基准图完全一致的人物五官与服装：中景仰拍，机械废墟前穿米色宽松卫衣与黑短裙的黑发少女，背后展开一对巨型多层白色机械羽毛翅膀，双手持发光冷白细剑护于胸前，3D CG 奇幻动漫渲染，冷蓝金属光泽与零星闪电。
- **#40 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #21 基准图完全一致的人物五官与服装：中景，紫色月牙形光刃从画面上方剧烈劈落，废墟中穿米色卫衣的机械羽翼少女俯身下蹲将光剑插地，背后巨型白羽翼完全张开，3D CG 奇幻动漫渲染，高反差光效与火星。

**G1 · 镜头 #1–#4 · 3.5s**

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Low-angle tracking push-in forward along wet abandoned railway tracks in a foggy industrial wasteland, racking focus from soft bokeh to sharp rusty rails and distant power pylons. (composition: <Picture 1>)
[Shot 2] At 00:01.100, the camera cuts to: Medium shot pushing in smoothly on a cream-colored humanoid combat mech gripping a concrete ledge, chest core glowing cool white-blue under overcast light. (composition: <Picture 2>)
[Shot 3] At 00:02.133, the camera cuts to: Wide shot panning slightly left as segmented mechanical tentacles erupt from a flooded industrial ruin beneath an overpass while drones pass overhead. (composition: <Picture 3>)
[Shot 4] At 00:02.966, the camera cuts to: Low-angle shot tilting up with slight impact shake as an anime girl in a pleated skirt braces a glowing blue energy sword against a charging quadruped mech. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · 镜头 #5–#8 · 5.5s**

- 参考图：原片镜头 #5、#6、#7、#8 的画面（擦掉字幕）
- 表演 #5：专注（轻） · 右眼贴近瞄准镜，神情冷静嘴角微抿（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Medium close-up panning left and pushing in slightly on a silver-haired anime girl aiming a heavy sniper rifle in strong wind and bright backlight.Acting (very subtle, barely visible): focused expression squinting into the sniper scope, holding the rifle steady in strong wind (composition: <Picture 1>)
[Shot 2] At 00:02.300, the camera cuts to: Low-angle wide shot as a glowing blue beam fades and a dark raven flaps across a bleak industrial sky above power pylons. (composition: <Picture 2>)
[Shot 3] At 00:03.033, the camera cuts to: Medium-wide shot pulling back slowly as a white-robed martial artist duels a swirling crimson-black smoke opponent on a stone temple bridge above the clouds. (composition: <Picture 3>)
[Shot 4] At 00:04.933, the camera cuts to: Wide shot tilting rapidly upward along a vertical blue energy beam rising from ruined railway tracks into heavy grey mist. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · 镜头 #9–#12 · 2.4s**

- 参考图：原片镜头 #9、#10、#11、#12 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Continuous vertical ascent through dense grey fog centered on a glowing blue energy beam. (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: Fast aerial zoom-push breaking above thick cloud banks to reveal the curved blue horizon of Earth. (composition: <Picture 2>)
[Shot 3] At 00:00.933, the camera cuts to: Orbital shot of a massive cross-ring space station above Earth with a pulsing blue core receiving a vertical beam. (composition: <Picture 3>)
[Shot 4] At 00:01.433, the camera cuts to: Rapid pull-back from a blazing blue orbital core as the station unfolds into a four-petaled megastructure above Earth. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · 镜头 #13–#16 · 3.2s**

- 参考图：原片镜头 #13、#14、#15、#16 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Wide low-angle shot pulling back slightly as a horizontal purple laser sweeps across horned armored warriors standing before a golden temple gate. (composition: <Picture 1>)
[Shot 2] At 00:00.567, the camera cuts to: Slightly high-angle medium shot as intersecting purple-white lasers blast two horned warriors, one lunging into the camera lens at the end. (composition: <Picture 2>)
[Shot 3] At 00:02.000, the camera cuts to: Low-angle shot of a winged purple demon hovering in smoky skies as a vertical purple beam pierces straight through it. (composition: <Picture 3>)
[Shot 4] At 00:02.833, the camera cuts to: Medium close-up of a dark-haired ponytail girl firing a heavy sci-fi rifle from behind rubble in warm sunset backlight with muzzle flashes and sparks. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G5 · 镜头 #17–#20 · 2.8s**

- 参考图：原片镜头 #17、#18、#19、#20 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Continuation of the sniper firing shot with brief high-contrast black-and-white impact frames before returning to warm sparks. (composition: <Picture 1>)
[Shot 2] At 00:00.400, the camera cuts to: Continuation of the girl bracing her heavy rifle against sunset ruins with subtle hair motion. (composition: <Picture 2>)
[Shot 3] At 00:00.667, the camera cuts to: Explosive muzzle blast flooding the left frame with blinding orange sparks and recoil. (composition: <Picture 3>)
[Shot 4] At 00:00.800, the camera cuts to: Sparks trail off after the recoil as the dark-haired girl settles back onto the sniper scope in golden sunset light. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G6 · 镜头 #21–#24 · 3.7s**

- 参考图：原片镜头 #21、#22、#23、#24 的画面（擦掉字幕）
- 表演 #21：冷静（轻） · 直视镜头，眼神平静微冷，嘴唇轻闭（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Shallow-focus close-up with a smooth cream mech helmet in the left foreground while a dark-haired girl in a beige hoodie lowers her weapon and turns her gaze toward camera.Acting (very subtle, barely visible): calmly lowers her weapon and turns her face to look directly at the camera (composition: <Picture 1>)
[Shot 2] At 00:01.400, the camera cuts to: High-angle aerial shot pulling back rapidly as a black-clad fighter with a crimson cloak slashes downward, triggering B&W impact frames and a radial red-white shockwave. (composition: <Picture 2>)
[Shot 3] At 00:02.167, the camera cuts to: Medium-wide shot tilting down slightly as an anime girl in a dark uniform spins and sweeps a massive glowing curved blade through rubble in front of a ruined Ferris wheel. (composition: <Picture 3>)
[Shot 4] At 00:03.067, the camera cuts to: Impact frames clear into a wide shot of the girl settling her stance after a sweeping slash as dust and glowing sword trails dissipate. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G7 · 镜头 #25–#28 · 8.6s**

- 参考图：原片镜头 #25、#26、#27、#28 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Low-angle shot tilting up as a girl in a plaid skirt hoists and swings a massive mechanical broadsword blazing with golden fire in front of giant clockwork ruins, ending on a B&W impact frame. (composition: <Picture 1>)
[Shot 2] At 00:01.367, the camera cuts to: Radial starburst explosion erupts into golden sparks around the girl bracing her mechanical broadsword against a heavy clash. (composition: <Picture 2>)
[Shot 3] At 00:02.300, the camera cuts to: Slow-motion continuation of sparks drifting behind the girl holding her broadsword, serving as backdrop for the centered UI prompt popup. (composition: <Picture 3>)
[Shot 4] At 00:05.233, the camera cuts to: High-angle shot pulling way back over a circular stone arena as dozens of intersecting purple-white laser beams criss-cross above warriors and winged demons. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G8 · 镜头 #29–#32 · 5.7s**

- 参考图：原片镜头 #29、#30、#31、#32 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Medium shot pushing in on a dark-purple armored swordsman holding a glowing blade amidst crisscrossing laser beams. (composition: <Picture 1>)
[Shot 2] At 00:00.567, the camera cuts to: Over-the-shoulder shot of two horned warriors in a laser-grid arena erupting with purple lightning beneath hovering demons, ending in inverted B&W impact frames. (composition: <Picture 2>)
[Shot 3] At 00:02.267, the camera cuts to: A bright white energy core detonates in darkness into a massive purple shockwave sweeping across a cracked molten-floor laser arena. (composition: <Picture 3>)
[Shot 4] At 00:03.634, the camera cuts to: Tilted low-angle shot of a white-haired girl seated on a giant metallic astrolabe ring holding an armillary staff that flares brilliantly at the end. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G9 · 镜头 #33–#36 · 3.7s**

- 参考图：原片镜头 #33、#34、#35、#36 的画面（擦掉字幕）
- 表演 #34：期待（轻） · 仰面轻启双唇，眼神专注望向掌心上方光球（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Continuation as the bright flare subsides, leaving the white-haired girl seated on the astrolabe ring. (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: Close-up profile of a white-haired girl in a starry gown lifting her palm as a floating orb ignites and casts dynamic warm light across her face.Acting (very subtle, barely visible): looks up gently with slightly parted lips and raises her open palm toward the brightening orb (composition: <Picture 2>)
[Shot 3] At 00:02.400, the camera cuts to: Continuation of the close-up as the orb peaks in a bright flare and dims down, casting shifting reflections. (composition: <Picture 3>)
[Shot 4] At 00:03.000, the camera cuts to: Continuation of the close-up with soft golden rim light and subtle dynamic shadows across the girl's neck and raised hand. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G10 · 镜头 #37–#40 · 8.3s**

- 参考图：原片镜头 #37、#38、#39、#40 的画面（擦掉字幕）
- 表演 #39（看点）：坚定（中） · 齐刘海下双眼由暗渐亮泛出紫白光芒，神情冷峻（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] Low-angle close-up of the girl aiming a mechanical broadsword forward as golden fire erupts violently from the blade, illuminating her and the ruins. (composition: <Picture 1>)
[Shot 2] At 00:02.133, the camera cuts to: The bright golden flare recedes back into the broadsword as wind whips the girl's hair and sparks drift. (composition: <Picture 2>)
[Shot 3] At 00:02.400, the camera cuts to: Medium low-angle shot pulling back slowly as a hoodie-clad girl with giant mechanical feathered wings raises a glowing sword, ignites a magic circle and glowing eyes, then swings down.Acting (moderate, not exaggerated): raises her sword overhead to summon a magic circle as her eyes glow, then prepares a downward strike (composition: <Picture 3>)
[Shot 4] At 00:06.667, the camera cuts to: Medium shot pulling out slightly as a blazing purple slash sweeps down and the winged girl crouches forward with her sword planted, wings spread wide. (composition: <Picture 4>)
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

- **界面参考录屏**：镜头 #27，共 2.9s

### 表演与情绪

情绪写进提示词时用看得见的表情和动作，不写「开心」「难过」这类词，幅度宁小勿大（强情绪词容易出面具脸、假笑）；首帧图先把表情做到位；有台词的镜头先做有语气的配音，再让画面跟着声音演。AI 生成的镜头，下面的「表情」「动作」已经写进生成单元的提示词。

| 镜头 | 谁 | 情绪（强度） | 表情 | 动作 / 变化 | 语气 | 复刻怎么做 |
|---|---|---|---|---|---|---|
| #5 | A_银发狙击少女 | 专注（轻） | 右眼贴近瞄准镜，神情冷静嘴角微抿 | 蹲踞俯身双手稳握狙击步枪 | — | 首帧定表情 |
| #21 | F_卫衣羽翼少女 | 冷静（轻） | 直视镜头，眼神平静微冷，嘴唇轻闭 | 双手持握柄缓缓下移，肩部微转面向镜头；0.0s 低头持握武器；1.0s 抬头转向镜头直视 | — | 首帧定表情 |
| #34 | E_白发星环少女 | 期待（轻） | 仰面轻启双唇，眼神专注望向掌心上方光球 | 左臂轻抬，手掌向上微张接住光源；0.0s 低眉凝视指尖微光；1.8s 微仰脸庞迎接亮起的光球 | — | 首帧定表情 |
| #39 | F_卫衣羽翼少女 | 坚定（中） ★看点 | 齐刘海下双眼由暗渐亮泛出紫白光芒，神情冷峻 | 双手合十举剑过顶蓄力，随后蓄势挥劈下斩；0.0s 胸前持剑偏头蓄势；2.0s 举剑过顶开启法阵；3.5s 双眼发光蓄力准备下劈 | — | 首帧定表情 |

- **首帧定表情**：首帧图里先把表情做到位，提示词只写动作和变化
