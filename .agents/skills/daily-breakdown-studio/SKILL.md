---
name: daily-breakdown-studio
description: 《一天拆解一个》全流程创作工坊：将参考视频拆解为深度/新手双版本公众号图文、强对比三件套封面、自包含单文件 HTML 排版、低算力 AI 视频复刻、四画幅宣发海报，并将拆解出的提示词公式反向沉淀升级至技能组。支持公众号与短视频合集合规文案、知乎手记式导语、关键帧即底座策略、自配音重定轨与抗锯齿花字工程。Use whenever creating a 《一天拆解一个》 episode end-to-end or any stage from video reverse-engineering to WeChat publishing, low-cost video remake, and skill feedback loops.
---

# 《一天拆解一个》全流程创作工坊 (Daily Breakdown Studio)

将一条优质参考视频（不限于特效——覆盖运镜调度、角色表演、光影物理、生图排版与自动化工作流）拆解转化成**「一鱼多吃」的图文 × 短片 × 宣发 × 技能进化**闭环产线。

---

## 一、全流程 6 阶段总控管线

按用户当前入口决定是**从头跑通全链路**，还是**切入指定阶段**（直接沿用上游已有产物）：

| 阶段 | 核心目标 | 协同技能 / 本技能资产 | 最低交付物 |
| :--- | :--- | :--- | :--- |
| **Stage 1 · 逆向拆解与结构提炼** | 逐镜拆解参考视频（1–3 条），提取旁白、镜头节奏、弹窗/口播提示词公式与跨片结构 | 调 `rea-video` 拆解 | 逐镜分镜表、原片旁白记录、提示词模板对照表 |
| **Stage 2 · 双版本文稿与视觉资产** | 生成深度拆解版与新手「散文实操」版文稿、知乎式导语、手绘信息卡与无字高清配图 | 调 `handdraw-style-prompter` + `vidu-skills`；规范见 [写作与合集合规库](./references/article-and-compliance.md) | `.md` 稿件、信息卡、无字高清重绘关键帧（`1080p`） |
| **Stage 3 · 强对比封面与单文件排版** | 生成 `2.35:1 + 1:1 + 无缝横排` 强对比封面，输出合规标签与简介；**在用户确认 `.md` 文章后再打包 Base64 单文件公众号 HTML** | 运行 [make_cinema_cover.py](./scripts/make_cinema_cover.py) 与 [md_to_wechat_html.py](./scripts/md_to_wechat_html.py) | 封面三件套 PNG、合规合集简介与 `3–5` 枚标签、定稿后自包含 `.html` |
| **Stage 4 · 低算力复刻与后期封装** | 采用「关键帧即底座」补全缺失帧，按 `Tier 0/1/2` 编译视频提示词，默认通过 `fish_tts.py` 合成旁白（或对齐用户自配音），并合成 2x 抗锯齿花字与字幕 | 调 `cinema-masterpiece-director` + `ai-vfx-prompter` + `vidu-skills` + [fish_tts.py](./scripts/fish_tts.py)；规范见 [复刻与技能反哺库](./references/remake-and-skill-loop.md) | `remake_project/` 工程、成品 MP4、四画幅宣发海报 |
| **Stage 5 · 技能反哺与评测闭环** | 将参考视频中验证有效的提示词公式、避坑规律与新场景模板沉淀回专业技能并补齐 `evals.json` | 回写 `ai-vfx-prompter` / `cinema-masterpiece-director` 等技能及源码仓库 | 新版引擎/分类文档、`evals.json`、版本提交 |

---

## 二、核心工作原则（已踩坑沉淀）

1. **先盘点、后执行，绝不重复造图**：复刻视频前，先统计已重绘的无字高清关键帧和已有角色/场景底座；采用**「关键帧即底座 + 多图锁角色」**，省去无用途三视图的算力开销。
2. **篇幅分档防崩坏**：调用 `ai-vfx-prompter` 与 `cinema-masterpiece-director` 时严格区分 **Tier 0（静帧去时间线）/ Tier 1（高频多镜快切 `<70` 词精简注入）/ Tier 2（单双镜攻坚完整物理光影与变速）**，不以具体模型（如 `HappyWan`）误作“短片段受限”判断。
3. **文稿去 AI 腔与合规红线**：
   - 新手教程优先采用**「散文式创作手记 × 轻量 AI 实操」**（具体画面动作开头、用感官细节代替空洞口号），摘要参考**知乎短篇小说导语**（悬念感 + 反直觉落差）。
   - 合集简介与标题提交前必过 [合规词库检查](./references/article-and-compliance.md#四合集合规简介与标签模板)：严禁出现「玄学」「爆款」「每天」「吃透」等易拒词，短字段禁用 `——`/`｜`/换行并严格卡控字数上限（`21 / 28 / 47 / 78` 字分档）。
4. **强对比电影感封面**：在暗调或实景高清帧上叠字时，禁止用中灰/浅棕匀色薄雾蒙版压低对比度；必须使用 `make_cinema_cover.py` 的**深空曜黑局部渐隐遮罩 + 白金双色粗黑体 + 2px 深黑描边投影 + 炽橙发光分割线**，且 `2.35:1` 与 `1:1` 等高无缝拼接。
5. **旁白默认走 `fish_tts`，自配音优先重定轨**：未提供真人录音时，默认调用 `.agents/skills/daily-breakdown-studio/scripts/fish_tts.py`（Fish Audio `s3-pro` + 锁定声线 `FISH_VOICE_ID`）按分句时间轴批量生成配音；当用户提供自录或定制旁白音频时，不重新盲生成视频凑时长，直接重算分段裁剪区间、重写匹配新文案的 2x 超采样抗锯齿胶囊花字与 `.ass` 字幕。
6. **`.md` 确认后再生成 Base64 HTML**：含 Base64 内联大图的自包含 `.html` 成品体积较大且面向最终排版发布，必须在 `.md` 文稿与配图经用户审阅确认后，再运行 `md_to_wechat_html.py` 生成最终 HTML，不在未确认前提前导出。
7. **跨技能产出严禁落入默认裸目录**：调用任何外部技能时必须显式覆盖其默认输出路径（禁止直接生成在根目录 `out/`、`output/` 或 `./results/`），一律按下方契约落入对应拆解库、共享库或期数工包。

---

## 三、跨技能交互与产出目录契约

所有协同技能在本工作区（`D:\workspace\韬知手记`）执行时，输入与产出严格按「拆解底座 / 共享资产 / 期数闭环」分层落盘：

| 协同技能 | 交互场景 | 必传输入 / 上游来源 | 约定产出目录与落盘规则 |
| :--- | :--- | :--- | :--- |
| **`rea-video`** | Stage 1 参考视频逆向拆解、看图复核、高光提取 | 原视频文件（如 `1.mp4`） | **必须显式指定 `-o 01-breakdown-sources/<NN-topic-slug>`**（例：`01-contact-dynamics`、`02-emissive-motionblur`）；跨片结构综合分析放 `01-breakdown-sources/内容结构综合分析.md` |
| **`handdraw-style-prompter`** | Stage 2 手绘信息卡、文章插图提示词（及可选生图） | `01-breakdown-sources/<NN-topic-slug>/` | 提示词写入对应期数文稿或配图清单；若实际出图（含 `original-request.txt`），落入 `03-episodes/<EPXX-主题>/03-images/`（中间草图放 `03-images/_tmp/`） |
| **`vidu-skills`** (`vidu-cli`) | 无字高清关键帧重绘、角色/场景底座图、复刻视频单元、四画幅宣发海报 | 提示词与锁定参考图 | **禁止使用默认 `--output ./results`**；文章配图/关键帧进 `03-episodes/<EPXX-主题>/03-images/`；复刻资产进 `04-remake-video/02_assets/`；分段视频单元进 `04-remake-video/99_renders/video_units/`；海报进 `04-remake-video/05_posters_and_marketing/` |
| **`cinema-masterpiece-director`** + **`ai-vfx-prompter`** | Stage 4 剧本、角色档案、故事板、Tier 0/1/2 视频提示词、宣发矩阵 | `01-breakdown-sources/<NN-topic-slug>/` + `03-images/` | 全部文案与工程文件按 7 子目录落入 `03-episodes/<EPXX-主题>/04-remake-video/`（`01_story_and_script/` → `06_post_production/` + `99_renders/`）；Stage 5 反哺回写对应技能目录与源码仓库 |
| **`video-shotcraft`** | 代码/Remotion 动效单镜头、产品宣传片、BGM 节拍分析或 Freesound SFX 选材对齐 | 当前期数时间轴 / 成片或产品源码 | 纯 SFX 候选搜索不下载媒体，选材结果记入 `04-remake-video/06_post_production/sfx_candidates.md`；已下载音效进 `04-remake-video/02_assets/sfx/`（跨期通用音效升入 `02-shared-assets/sfx/`）；Remotion 子工程放 `04-remake-video/07_shotcraft/`，成片输出至 `04-remake-video/99_renders/` |
| **`capsule-cinema`** | 可选替代复刻管线（基于 `VIDEO.md` 包自动规划与合成） | `01-breakdown-sources/<NN-topic-slug>/`（传 `--root 01-breakdown-sources`） | 工程产物与 `release/` 落入 `03-episodes/<EPXX-主题>/04-remake-video/08_capsule/`，成片统一汇入 `04-remake-video/99_renders/` |
| **本技能内置脚本** | 封面三件套、定稿转 HTML、`fish_tts` 配音 | 定稿 `.md`、无字关键帧、分句文本 | 封面进 `03-episodes/<EPXX-主题>/02-covers/`；HTML（确认 `.md` 后生成）进 `01-articles/`；配音进 `04-remake-video/02_assets/`（`fish_vo_clips/` + `fish_voiceover.mp3`） |

---

## 四、脚本快速调用指南

### 1. 生成单文件自包含公众号 HTML（零外部依赖）
```bash
python .agents/skills/daily-breakdown-studio/scripts/md_to_wechat_html.py path/to/article.md -o path/to/output.html
```
- **前置门禁**：先向用户呈报并确认 `.md` 文章内容与配图，确认后再运行本脚本生成成品 HTML。
- 自动嵌图（Base64 Data URI）、置顶「复制标题 / 复制摘要 / 复制排版正文」工具栏、为提示词卡片自动注入「复制这段」按钮、支持点击大图灯箱放大。

### 2. 生成强对比三件套封面（需 `Pillow` + `numpy`）
```bash
uv run --with pillow --with numpy python .agents/skills/daily-breakdown-studio/scripts/make_cinema_cover.py \
  --art path/to/text_free_keyframe.png \
  --kicker "一天拆解一个" \
  --title-p1 "只差" --title-p2 "这一寸落点" \
  --subtitle "扒完40镜，看懂AI打斗不发飘的秘密" \
  --outdir path/to/cover_dir
```
- 默认输出 `01-封面大图-2.35x1.png`（`1920×817`）、`02-封面缩略图-1x1.png`（`817×817`）与零间隙等高 `03-合并-横排.png`（`2737×817`），完成后务必用 `read_file` 人工视觉验收文字是否压脸或压关键道具。

### 3. 合成旁白解说音频（Fish Audio TTS，零外部依赖）
```bash
uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py tts --text-file script.txt --out out/vo.mp3
uv run python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py batch --input lines.json --out-dir out/vo_clips
```
- 自动读取环境变量或项目 `.env` 中的 `FISH_API_KEY` 与 `FISH_VOICE_ID`（默认回退预设声线 `ab5095ff9836466cb9615af7137ace99`，模型 `s3-pro`），支持 `--dry-run` 预检请求体及 `--ref-audio` / `--ref-text` 即时声音克隆。
