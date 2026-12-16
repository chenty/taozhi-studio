# 全片资产注册表 (`00_asset_registry.md`)

> 项目代号：`AI-STRIKE-1MP4`（`1.mp4` 电影级全流程复刻工程）  
> 风格体系：`sci-fi-fantasy` × 无描边高精 3D CG 动漫战斗覆写  
> 画幅与成片规格：`16:9` · `47.433s`（`@0`–`@1422` 帧，`30fps`）· `40` 镜 / `10` 个生成单元（`G1`–`G10`）  
> 媒体路由：关键帧补全 `Vidu 全能 image-2.6 (3.2_image_2_6_pro, 1080p)`；视频生成 `Vidu HappyWan (happywan, 720p)`；后期合成 `Python + FFmpeg`

---

## 1. 角色与核心主体资产（`CHR-01` – `CHR-07`）

> 说明：采用「**关键帧即底座**」策略，不额外生成无用途的三视图；已验收的 9 张高清无字图直接锁定核心角色外观，缺失的 `CHR-02`（机甲）与 `CHR-04b/c`（牛角战士/紫翼恶魔）随 `shot_002`、`shot_014`、`shot_015` 产出即刻升级为「素材已验收」。

| 资产 ID | 中文名称 | 英文映射 | 底座/参考图文件（`99_renders/keyframes/`） | 用途（出场镜号） | 状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHR-01` | 银发狙击少女 | Silver-Haired Sniper Girl | `shot_005.png`（来自 `images/keyframes_hd/kf_01_hook_sniper.png`） | 开场立标杆特写（`#05`） | **素材已验收** |
| `CHR-02` | 米白圆头战斗机甲 | Cream Humanoid Combat Mech | `shot_002.png`（`99_renders/keyframes/shot_002.png`） | 攀墙与前景转焦双镜角色锁（`#02, #21`） | **素材已验收** |
| `CHR-03` | 黑发高马尾枪手少女 | Dark Ponytail Riflewoman | `shot_016.png`（来自 `images/keyframes_hd/kf_04_recoil_gun.png`） | 掩体步枪后坐力 5 连镜唯一锁（`#16–#20`） | **素材已验收** |
| `CHR-04a` | 白衣银甲古风剑客 | White-Armored Wuxia Swordsman | `shot_007.png`（来自 `images/keyframes_hd/kf_02_bad_float.png`） | 痛点反例与古风对峙画风基准（`#07`） | **素材已验收** |
| `CHR-04b` | 牛角黑甲重装战士 | Horned Obsidian Heavy Warrior | `shot_014.png`（`99_renders/keyframes/shot_014.png`） | 激光受击与群战战士外观锁（`#13, #14, #28, #30`） | **素材已验收** |
| `CHR-04c` | 紫翼魔族与紫甲剑士 | Violet-Winged Demon & Swordsman | `shot_015.png`、`shot_029.png`（`99_renders/keyframes/`） | 空中贯体与网格广场特写外观锁（`#15, #28–#30`） | **素材已验收** |
| `CHR-05` | 棕发格纹裙巨剑少女 | Brown-Haired Broadsword Girl | `shot_026.png`（来自 `images/keyframes_hd/kf_06_prompt_ui.png`） | 机械巨剑对撞/烈焰爆闪全段锁（`#25–#27, #37, #38`） | **素材已验收** |
| `CHR-06` | 白发星仪少女 | White-Haired Astrolabe Maiden | `shot_035.png`（来自 `images/keyframes_hd/kf_07_lighting_orb.png`） | 动态光源交互全段锁（`#32–#36`） | **素材已验收** |
| `CHR-07` | 卫衣机械羽翼少女 | Hoodie Winged Swordswoman | `shot_039.png` / `shot_040.png`（来自 `kf_08` / `kf_09`） | 开场对峙、切焦回眸与终局开阵（`#04, #21, #39, #40`） | **素材已验收** |

---

## 2. 场景资产（`LOC-01` – `LOC-05`）

| 资产 ID | 场景中文名称 | 英文映射 | 关键环境锚点（对应镜号） | 主导色调与布光（60/30/10） | 状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `LOC-01` | 阴沉废土铁轨与电塔区 | Overcast Wasteland Railway & Pylons | `shot_001.png`, `shot_003.png`, `shot_006.png`, `shot_008.png` | 60% 湿冷灰泥雾 / 30% 锈铁深褐 / 10% 冷蓝光束（`#01–#06, #08–#09`） | **素材已验收** |
| `LOC-02` | 云海近地轨道空间站 | Low-Earth Orbit Ring Station | `shot_010.png`, `shot_011.png` | 60% 深空曜黑 / 30% 蔚蓝地球云海 / 10% 电弧白蓝核心（`#10–#12`） | **素材已验收** |
| `LOC-03` | 云端古风牌楼与激光广场 | Cloudtop Stone Arch & Laser Arena | `shot_007.png`, `shot_013.png`, `shot_028.png`, `shot_030.png` | 60% 暗灰石板夜空 / 30% 暗金黄昏雾 / 10% 紫白激光与熔岩裂纹（`#07, #13–#15, #28–#31`） | **素材已验收** |
| `LOC-04` | 摩天轮与巨型齿轮钟塔废墟 | Clockwork & Ferris Wheel Ruins | `shot_016.png`, `shot_023.png`, `shot_025.png`, `shot_037.png`, `shot_039.png` | 60% 逆光灰岩废墟 / 30% 暮色金雾 / 10% 炽橙火星与紫电（`#16–#27, #37–#40`） | **素材已验收** |
| `LOC-05` | 暗夜哥特尖塔星仪平台 | Gothic Spire Astrolabe Terrace | `shot_032.png`, `shot_035.png` | 60% 夜空玄黑 / 30% 冷银蓝金属 / 10% 烛台暖金星芒（`#32–#36`） | **素材已验收** |

---

## 3. 道具与特效资产（`PRP-01` – `PRP-06`）

| 资产 ID | 道具/特效名称 | 英文映射 | 绑定主体与镜号 | 状态 |
| :--- | :--- | :--- | :--- | :--- |
| `PRP-01` | 精密重型狙击步枪（含激光瞄具） | Heavy Sci-Fi Sniper Rifle | `CHR-01` (`#05`)、`CHR-03` (`#16–#20`) | **素材已验收**（`kf_01`, `kf_04`） |
| `PRP-02` | 炽热金橙机械齿轮巨剑 | Glowing Mechanical Gear Broadsword | `CHR-05` (`#25–#27, #37–#38`) | **素材已验收**（`kf_06`） |
| `PRP-03` | 金色星仪法杖与掌心光球 | Armillary Staff & Golden Light Orb | `CHR-06` (`#32–#36`) | **素材已验收**（`kf_07`） |
| `PRP-04` | 白色多层机械羽翼与紫白细剑 | Articulated White Mecha Wings & Energy Rapier | `CHR-07` (`#39–#40`) | **素材已验收**（`kf_08`, `kf_09`） |
| `PRP-05` | 蓝光长剑与四足机甲（开场对峙） | Cyan Energy Sword & Quadruped Mech | `CHR-07` (`#04`, `shot_004.png`) | **素材已验收** |
| `PRP-06` | 暗色 AI 提示词 UI 弹窗与紫色 M 贴纸 | Dark Prompt UI Popup & Purple M Skill Badge | 后期叠层（`#27` `23.60–26.30s`、`#39–#40` `45.10–47.43s`） | **待合成**（参考 `out/1/ui_1.jpg` 与 `out/1/packaging/sticker_01.jpg`） |

---

## 4. 固定旁白声线（Locked Voice Prompt）

> `"A crisp, energetic 25-year-old Mandarin Chinese male AI-filmmaking creator. Clean mid-baritone studio voiceover, brisk instructional pace around 4.5 syllables per second; shifts from sharp, eyebrow-raising critique on failed clips to calm, authoritative technical precision when revealing prompt architecture, closing with a cool, clipped call-to-action."`

---

## 5. `99_renders/keyframes/` 全量 `27` 帧绑定追踪（对应 `40` 镜精简方案）

| 编号 | 目标文件（`99_renders/keyframes/`） | 覆盖镜号 | 绑定资产 ID | 来源 / 状态 |
| :---: | :--- | :--- | :--- | :--- |
| 01 | `shot_001.png` | `#01` | `LOC-01` | **已验收**（1920×1088 无字重绘） |
| 02 | `shot_002.png` | `#02` | `CHR-02`, `LOC-01` | **已验收**（1920×1088 无字重绘，**兼 `CHR-02` 底座**） |
| 03 | `shot_003.png` | `#03` | `LOC-01` | **已验收**（1920×1088 无字重绘） |
| 04 | `shot_004.png` | `#04` | `CHR-07`, `PRP-05`, `LOC-01` | **已验收**（1920×1088，多图锁 `CHR-07`） |
| 05 | `shot_005.png` | `#05` | `CHR-01`, `PRP-01`, `LOC-01` | **已验收**（`kf_01_hook_sniper.png`） |
| 06 | `shot_006.png` | `#06` | `LOC-01` | **已验收**（1920×1088 无字重绘） |
| 07 | `shot_007.png` | `#07` | `CHR-04a`, `LOC-03` | **已验收**（`kf_02_bad_float.png`） |
| 08 | `shot_008.png` | `#08–#09` | `LOC-01` | **已验收**（1920×1088 无字重绘） |
| 09 | `shot_010.png` | `#10` | `LOC-02` | **已验收**（1920×1088 无字重绘） |
| 10 | `shot_011.png` | `#11–#12` | `LOC-02` | **已验收**（`kf_03_space_turn.png`） |
| 11 | `shot_013.png` | `#13` | `CHR-04b`, `LOC-03` | **已验收**（1920×1088，多图锁 `CHR-04b`） |
| 12 | `shot_014.png` | `#14` | `CHR-04b`, `LOC-03` | **已验收**（1920×1088 无字重绘，**兼 `CHR-04b` 底座**） |
| 13 | `shot_015.png` | `#15` | `CHR-04c`, `LOC-03` | **已验收**（1920×1088 无字重绘，**兼 `CHR-04c` 底座**） |
| 14 | `shot_016.png` | `#16–#20` | `CHR-03`, `PRP-01`, `LOC-04` | **已验收**（`kf_04_recoil_gun.png`） |
| 15 | `shot_021.png` | `#21` | `CHR-02`, `CHR-07`, `LOC-04` | **已验收**（1920×1088，多图锁 `CHR-02+CHR-07`） |
| 16 | `shot_022.png` | `#22` | `LOC-04` | **已验收**（`kf_05_impact_wave.png`） |
| 17 | `shot_023.png` | `#23–#24` | `LOC-04` | **已验收**（1920×1088 无字重绘） |
| 18 | `shot_025.png` | `#25` | `CHR-05`, `PRP-02`, `LOC-04` | **已验收**（1920×1088，多图锁 `CHR-05`） |
| 19 | `shot_026.png` | `#26–#27` | `CHR-05`, `PRP-02`, `LOC-04` | **已验收**（`kf_06_prompt_ui.png`） |
| 20 | `shot_028.png` | `#28` | `CHR-04b`, `CHR-04c`, `LOC-03` | **已验收**（1920×1088，多图锁 `CHR-04b/c`） |
| 21 | `shot_029.png` | `#29` | `CHR-04c`, `LOC-03` | **已验收**（1920×1088 无字重绘） |
| 22 | `shot_030.png` | `#30`（`#31` 后期爆白特效接续） | `CHR-04b`, `CHR-04c`, `LOC-03` | **已验收**（1920×1088，多图锁 `CHR-04b/c`） |
| 23 | `shot_032.png` | `#32–#33` | `CHR-06`, `PRP-03`, `LOC-05` | **已验收**（1920×1088，多图锁 `CHR-06`） |
| 24 | `shot_035.png` | `#34–#36` | `CHR-06`, `PRP-03`, `LOC-05` | **已验收**（`kf_07_lighting_orb.png`） |
| 25 | `shot_037.png` | `#37–#38` | `CHR-05`, `PRP-02`, `LOC-04` | **已验收**（1920×1088，多图锁 `CHR-05`） |
| 26 | `shot_039.png` | `#39` | `CHR-07`, `PRP-04`, `LOC-04` | **已验收**（`kf_08_wings_climax.png`） |
| 27 | `shot_040.png` | `#40` | `CHR-07`, `PRP-04`, `LOC-04` | **已验收**（`kf_09_skill_cta.png`） |
