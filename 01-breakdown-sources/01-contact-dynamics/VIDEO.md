---
videomd: 1
name: '1'
description: AI 视频提示词教学与 Skill 引流短片：用高燃 3D CG 动漫战斗成片对比，拆解「Contact Dynamics 接触动力学」与「Lighting Interaction 动态光源交互」两大写法，并在结尾引导评论领取同名 Skill 文档。 制作方式（推断）：AI 生成视频 100%
source:
  file: 1.mp4
  sha256: 5f025fa24609fcf547576c912daaef313af60c67e4a55cf2ab0dd981cd919dae
  duration: 47.433
  size: 1024x576
  fps: 30.0
  aspect: '16:9'
shots: 40
lang: zh
made_mix:
  ai_video: 1.0
confidence: 0.794
readers:
- tools
- agent
open_questions: 1
generator:
  name: rea-video
  version: 0.1.0
---

# 1.mp4

**结论**（推断）：混合制作：AI 生成视频 100%；叠加层：动态贴纸/GIF、花字、文字标注、图形贴片、静态贴纸、字幕（代码/剪辑软件合成）；复刻需准备参考：界面参考录屏（1 镜）；声音：人声 + 可能的音效 34 处（信号候选，待确认）；剪辑包装：字幕 13 句、花字 21 处、标题 1 处、文字标注 18 处、贴纸/动图 2 处、可能有 25 个音效卡在文字/贴纸出现上（待确认）
**讲什么**：AI 视频提示词教学与 Skill 引流短片：用高燃 3D CG 动漫战斗成片对比，拆解「Contact Dynamics 接触动力学」与「Lighting Interaction 动态光源交互」两大写法，并在结尾引导评论领取同名 Skill 文档。
**叙事线**：#01-04 抓注意 → #05-06 给证据 → #07 转折 → #08-21 补信息 → #22-25 给证据 → #26 补信息 → #27 给结论 → #28-36 补信息 → #37 给证据 → #38-40 引导行动
**制作方式**（推断，按时长）：AI 生成视频 100%
**复刻**：AI 视频 40 镜 → 10 个生成单元、10 次 MiniMax H3 / H3 Max 调用

## 下一步

- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 4447 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 671 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 952 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 1170 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 1461 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/packaging.md | 2530 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 11734 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/shots/*.md | 626 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 174067 | 完整原始数据 · 程序读取；模型一般不用打开
shots/ | - | 每镜的联系表和首尾帧 · 看图核实
storyboard.jpg | - | 全片故事板 · 一眼看全片
sfx/ | - | 每处音效的试听片段 · 找同款音效
packaging/ | - | 字幕文件、包装时间轴、贴纸截图 · 复刻字幕和包装
audio.png | - | 声音波形和节拍图 · 看节奏
```

## 读法

- 每行一个镜头：`#编号 起-止(秒) | 键 值 | …`。键后带 `~` 的是工具推断，不带的是画面里看得到或直接测得的。
- `story` 在叙事里的作用和讲的点 · `seen` 画面里看到的 · `act` 表演（情绪、强度、表情）· `camera` 运镜 · `overlay` 叠加层 · `made~` 制作方式（推断）· `material~` 素材来源（推断）· `remake` 复刻路线 · `flag` 需要复核
- 某一镜的全部细节在 `video/shots/编号.md`（如 `video/shots/07.md`）。
- 「看到的」可以对着截图核实；「推断」是工具和看图模型的判断，依据写在每镜文件的「判断依据」里，两者对不上时以截图为准。
