# 低算力视频复刻、后期封装与技能反哺规范

## 一、低算力「关键帧即底座」复刻路线

为避免盲目重绘大量无用设定图浪费算力，复刻短片严格按以下顺序统筹：

1. **先盘点已有无字帧**：如果 Stage 2 已产出一批无字高清图（如 `9` 张文章关键帧），直接纳入复刻资产池，仅补全缺失的高辨识度角色首帧底座与必须转场镜（例：`40` 镜短片精简到 `27` 帧物理底图即可覆盖全部生成单元）。
2. **多图锁角色而非全员三视图**：同一角色在后续镜头复用已有已验收高清关键帧作 `--image` 主锁，不额外跑消耗算力的三视图。
3. **动态篇幅分档挂载特效（调用 `ai-vfx-prompter` + `cinema-masterpiece-director`）**：
   * **Tier 0 静帧底座**：剥离时间线词，锁死爆发峰值、材质破坏与 `Color Spill` 颜色溢出；
   * **Tier 1 精简注入版（`<70` 词）**：多镜快切单元（如 `3.2s` 内切 `4` 镜）或群战单元，只保留 `1` 个主特效引擎 + `1` 个环境光照联动，防止稀释构图与人脸；
   * **Tier 2 工程完整版（`120–220` 字）**：单/双镜核心高燃戏，完整注入 `Contact Dynamics`、`Lighting Interaction`、`Emissive` 纹路锚定 + `Motion Blur`、分级 `Hitstop` 与 `Time Remapping`。
4. **结构化自动化校验**：视频生成前必须跑类似 `validate_project.py` 的断言检查——逐镜表时码连续无缝、生成单元局部时码均从 `0.000s` 起算、全部参考图宽高一致且无文字残留。
5. **标准工包与协同技能落盘位置**：
   * 复刻工程根目录固定为 `03-episodes/<EPXX-主题>/04-remake-video/`，内部分为 `01_story_and_script/`、`02_assets/`、`03_storyboard/`、`04_video_prompts/`、`05_posters_and_marketing/`、`06_post_production/`、`99_renders/`。
   * 调用 **`vidu-skills`** 时必须显式指定 `--output`：底座图进 `02_assets/`，分段生成视频进 `99_renders/video_units/`，四画幅海报进 `05_posters_and_marketing/`，禁止使用默认 `./results`。
   * 调用 **`video-shotcraft`** 补音效或制作 Remotion 单镜头时：候选记录放 `06_post_production/sfx_candidates.md`，下载音效放 `02_assets/sfx/`（跨期复用升入 `02-shared-assets/sfx/`），Remotion 子工程放 `07_shotcraft/`，成片输出至 `99_renders/`。
   * 调用 **`capsule-cinema`** 复刻时：传入 `--root 01-breakdown-sources` 复用 `rea-video` 产出的 `VIDEO.md` 拆解包，并将生成工程与发布清单收敛至 `08_capsule/`，禁止在仓库根目录生成 `output/`。

---

## 二、旁白合成（`fish_tts`）、自配音重定轨与高定包装准则

1. **标准旁白合成路由（Fish Audio TTS）**：
   * 未提供真人自配音时，一律优先使用 `.agents/skills/daily-breakdown-studio/scripts/fish_tts.py`（基于 Fish Audio `POST /v1/tts`，默认模型 `s3-pro`，自动查找进程环境变量或逐级向上查找 `.env` 中的 `FISH_API_KEY` 与 `FISH_VOICE_ID`）。
   * **单段成稿**：`python .agents/skills/daily-breakdown-studio/scripts/fish_tts.py tts --text-file script.txt --out out/vo.mp3`；**分镜精准卡点**：按 `[{id, text, speed?, reference_id?}]` 格式用 `batch` 子命令逐句生成 WAV/MP3，再结合 FFmpeg 与 `total_duration_s` 对齐静音间隙和局部 `atempo`。
   * 生成前可用 `--dry-run` 预览完整 JSON 载荷（脱敏检查参考音频与声线 ID），确认无误再发起真实扣费调用。
2. **用户自配音重定轨（不重跑视频）**：
   * 当用户提供自录或定制旁白音频时，以实际音频句读与总时长反推各生成单元（`G1..Gn`）裁剪区间（可配合极小幅度变速微调对齐节点），绝不浪费算力重新生成视频素材。
3. **2x 超采样抗锯齿花字与卡片**：
   * 禁止使用廉价粗糙的默认描边贴纸或低分辨率字体；
   * 使用 Pillow 以 `2x` 分辨率渲染磨砂暗调胶囊标签、主题主标题卡、还原 UI 弹窗卡片与右下角品牌角标，再双三次缩放叠入视频，确保 720p/1080p 成片边缘锐利无锯齿。
4. **音画同步验收**：人声响度统一标准化（如 `-14 LUFS`），搭配精准的 `.ass` 底部字幕与动作卡点拟音。
5. **剪映专业版草稿导出（可选二次精剪）**：需要进剪映手工调校画面/特效/花字时，基于同源时间轴复用 `pyJianYingDraft` 生成多轨草稿（视频主轨静音裁剪拼接 + 自动分轨非重叠透明 PNG 花字 + Fish Audio 旁白 + 淡入淡出 BGM + `.ass` 转 `.srt` 字幕导入）；注：新版剪映（`v6.x+`）若启用了加密草稿校验，需用剪映 `v5.x` 打开或手工拖入导出素材。

---

## 三、四画幅宣发海报套件

成片验收后，调用 `cinema-masterpiece-director` 模块五规范与 Vidu `reference2image`（`1080p`），直接绑定已验收的主角关键帧与场景关键帧输出四套适配不同渠道的海报：
* `16:9` 横版（左文右图）→ B站 / YouTube / 公众号头图备份
* `4:3` 经典构图（左上文字）→ 社群预览 / 专栏展示
* `3:4` 竖版主海报（上三分之一留白排版）→ 小红书主图
* `9:16` 竖屏全屏（黄金分割下部人物 + 上部竖排标题）→ 视频号 / 抖音封面

---

## 四、模板反哺技能进化闭环（Stage 5）

每完成 1–3 期视频拆解与复刻后，必须做一次**技能反哺复盘**：
1. **对比缺口**：将参考视频中出现、但现有技能缺失的核心控制维度列出（例如从 `1.mp4–3.mp4` 中分别抽出 `Contact Dynamics + Lighting Interaction`、`Emissive 分层 + Motion Blur 流派适配`、`分级碰撞 + Time Remapping + Layered VFX`）。
2. **增量升级而非推倒重写**：在保持既有分类编号与上游导演管线接口兼容的前提下，新增模块化通用引擎、排障诊断表与篇幅分档路由。
3. **补齐 `evals/evals.json` 与源码同步**：为新能力编写端到端期望验证用例（含症状修复、流派泛化、篇幅分档选型与转场衔接），同步更新已安装技能目录与源码仓库（如 `D:\projects\cinema-masterpiece`）并提交版本记录。
