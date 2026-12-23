---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — AI 操作手册

你是声音设计师，而不是采样挑选者。所有声音均由 `scripts/soundkit` 合成，并由**事件表**（`events.json`）驱动：表中列出“在 T 秒时，以 Y 音量播放声音 X”这样的条目；你需要*观看视频*后编写这份表。参考成品见 https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4（输入：https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4）
（17 s 产品广告；声音映射见 `examples/clyro/sound_map.md`，完整事件表见 `examples/clyro/events.json`）。

> 音质并非来自合成器，而是来自：(1) 理解品牌以及用户想象的隐喻，(2) 帧级精准的时序，(3) 克制：柔和的起音、低音量、一个调性、一层层重叠的余音。

面试前和交付前都要阅读 `references/craft.md`（了解客户、完成声音设计）。
更深入的参考资料：`references/sources.md`、`references/interview-question-bank.md`、`references/identity-recipes.md`、`references/event-catalog.md`。

---------------------------------------------------------------------------------------------------

## 0. 设置（每个环境仅需一次）

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
在临时文件夹（`work/`）中工作，切勿在 `scripts/` 内工作。最终交付物应放入用户的输出文件夹。

# 1. 流水线概览

| 
|---|------|------|--------|
| 0 | 访谈（仅询问缺失的信息） | 询问用户 | 简要说明 |
| 1 | 检查视频 | `scripts/analyze_video.py` | analysis.json + 联系表 |
| 2 | 查看每张联系表，然后放大 | 查看图像，`--at t1,t2,...` | 带精确时间的场景列表 |
| 3 | 确定身份 + 隐喻 + 调色板 | `palettes/*.json` | 选择 |
| 4 | 编写声音地图（表格） | 你 | 时间线表格 |
| 5 | 编写 `events.json` | 你（可选 `draft_events.py`） | 事件表 |
| 6 | 渲染 | `scripts/render.py` | raw.wav |
| 7 | QA + 修复 | `scripts/verify.py` | 标记、频谱图 |
| 8 | 母带处理 + 混流 | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | 迭代（更深沉、更柔和、更明亮……） | 编辑表 / 调色板 | v2、v3 |

绝不跳过步骤 2 和 7。绝不交付未经测量的渲染结果。

---------------------------------------------------------------------------------------------------

## 2. 步骤 0 — 询问用户（“感觉如何？”这一步）

人们无法用音频术语描述声音；他们会用**比喻**来形容（“像转动一个崭新、完美的齿轮，轻柔而轻盈”）。这一句话就足以定义 Clyro 的整体声音。用户没有提供这句话时，你的任务就是引导他们说出来。
 
**规则**
1. 如果用户已经给出了比喻 / 形容词 / 参考 → 不要追问。用一行复述，然后继续。
2. 否则，**最多问 3 个问题，一条消息中问完**，每题提供 2–4 个可点击选项（如果有主机的多选工具，就使用它，例如 `ask_user_input_v0`；否则使用简短的编号列表）。用用户的语言提问。
3. 始终提供一个自由文本选项（“或者用你自己的话描述 / 说一种你喜欢的声音”）。
4. 绝不询问技术问题（LUFS、Hz、调性）。这些由你决定。
5. 绝不询问视频中你能看到的内容（颜色、UI、节奏）。先看视频。
 
提问前，先弄清楚 `references/craft.md` 第 1 节列出了什么（本质、情绪、美学、角色、目的地）。
 
**3 个核心问题**（完整选项库 + 阿拉伯语表述：`references/interview-question-bank.md`）
1. *感受* — “如果声音是一件实体物品，它会是什么？” → 玻璃 / 木质齿轮 / 水 / 纸 / 金属科技 / 糖果流行乐。
2. *能量与密度* — 平静且稀疏 / 流畅且绵延 / 活泼且丰富。
3. *深度* — 仅轻盈通透 / 增添温暖感与低频饱满度 / 深沉且电影感。
 
可选第 4 个问题（仅在相关时询问）：播放平台及场景（手机扬声器、reels、网站主视觉区、活动屏幕），以及是否需要与旁白 / 音乐共存。
 
用下表**转换答案**，然后用一段话向用户复述简报（“柔和的木质齿轮卡点、玻璃铃声、D 大调、温暖的低频层、约 -16.5 LUFS——这样可以吗？”），但仅在选择含糊不清时才这样做。
 
| 答案 | 音色方案 | 调整 |
|--------|---------|--------|
| 柔和齿轮 / 木质 / 机械感但温和 | `soft_gear` | 默认 |
| 玻璃 / 水 / 通透 / Apple 风格 | `glass_minimal` | 增加铃声，延长尾音 |
| 糖果 / 弹跳感 / 有趣 / 儿童风格 | `playful_pop` | 升高调性，缩短尾音 |
| 奢华 / 电影感 / 严肃 / 暗沉 | `premium_dark` | 低沉、尾音长、层次感强 |
| 精准 / 硬件 / 开发工具 / 数字感 | `mechanical_tech` | 触感敲击，干燥空间感 |
| “更柔和” | `main_gain_db -3`, `master.lp` ↓ | 减少声音事件 |
| “更有深度 / 更温暖” | `depth_gain_db +2`, 添加深度事件 | 绝不低于约 90 Hz |
| “更高级” | 减少声音事件，延长混响，移调 -2..-5 | |
 
---------------------------------------------------------------------------------------------------

## 3. 步骤 1–2 — 检查并理解视频

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
输出：时长、fps、尺寸、文件是否带有音频（音频会被**替换**——请注明）、**运动峰值**列表
（`{t, energy}`；帧精确，30 fps 网格）和 `sheet_N.png` 联系表（每张 12 帧，带时间戳，默认 2 fps）。

**你必须查看每张表**，并按顺序写下：出现、移动、变化、消失的内容——以及 *发生时间*。
然后，在时序重要的地方（打字、点击、剪切）放大查看，并截取该时刻前后各 10 帧：

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**读取动作能量**（数值来自 Clyro 广告，1276×718）：
- `> 25` 硬切 / 全屏转场（例如 37、106）→ 以呼啸声*进入*转场 + 柔和冲击声。
- `5–25` 元素落位 / UI 状态改变（点击、卡入、场景物体出现）→ 啵声/卡位声 + 和弦。
- `1.5–5` 轻微停稳、文本切换、滑动 → 轻微滴答声，或不加声音。
- `~1–4` 持续一段时间 → 打字、计数器或滚动 → 滴答声 / 棘轮声（见下文的声音语法）。
峰值标记的是*动作峰值*；可听到的撞击声通常应落在**到达时刻**，即峰值时或之后 1–3 帧。
模糊的交叉溶解会掩盖准确时刻——请通过缩放蒙太奇进行确认。

**提取品牌特征（选声音前先记下来）：**
- 品牌：名称、产品、承诺（阅读屏幕文字）、吉祥物/Logo 角色。
- 调色板：主色（奶油色 + 电光蓝 → 简洁/友好/现代）、对比度、渐变。
- 字体：几何圆润 = 柔和；窄体/锐利 = 科技/编辑风；衬线体 = 奢华/编辑风。
- 动作语言：缓动（平滑缓动 → 柔和呼啸声）、弹跳/过冲（→ 啵声/清脆声）、模糊（→ 轻盈感）、硬切（→ 冲击声）。
- 节奏：每秒切换次数 → 事件密度。快 = 每个事件使用更少的音层；慢 = 允许尾音充分延展。
- 受众与渠道：B2B SaaS、消费级、儿童、奢侈品、开发者工具；手机扬声器还是影院。

# 4. 步骤 3–4 — 声音设计语法（画面 → 声音）

每个视频选择一个调性（默认 D 大调五声音阶：D E F
移调通过调色板完成（`transpose` 个半音）。

| 画面内容 | 声音 | 备注 |
|----------------------|-------|-------|
| 视频开始，文字淡入 | 柔和的 `whoosh` 呼吸声 + 一个低音 `bell`（主音） | -34 / -23 dB |
| 一个词/胶囊/元素出现 | `pop` + `detent`（同音），微弱的高音 `bell` 闪光声 | 音符在视频中逐步升高 |
| 吉祥物 / logo 图标出现 | `pop` + `bell` + 高出 4/5 度的闪光声 | |
| 穿越缩放 / 全屏擦除 | `whoosh`（上升，峰值 ≈ 80 %），在切换点结束；`reverse:true` 和弦在切换点 *结束*；`thump` + `detent` 在切换点触发；`chord` 紧接着绽放 | 这 3 部分组成转场 |
| 打字 | `typed`（单词）或 `text_burst`（句子）：轻柔的按键声 + 末尾字母处上升的“锁定”卡位声和铃声 | 每个单词升高一个音级 →“齿轮逐级上升” |
| 列表/单词滚动 | 短促的 `whoosh`（≈0.3 s，1.5→3.5 kHz），在内容切换前 100 ms 触发 | -35 dB |
| 多个小项弹出（图标、图块） | `plink` 系列沿音阶递升，并按屏幕位置左右声像分布 | N 个项目 = N 次叮声（“七个应用” → 7） |
| 光标移动 | 安静的 `whoosh`/`gliss` 沿路径进行声像移动；点击时发出 `detent`；抓取时发出较低的 `detent`；放下时发出 `detent`+`chord` | |
| 进度 / 计数器 0→100 % | `progress`（随实际百分比曲线加速的棘轮声），最后以 2 声上升铃音收尾 | 使用实际的 `[t, pct]` 点 |
| logo 揭晓 | `ratchet_decel`（逐渐减速的咔嗒声）→ `LOCK` 卡位声恰好落在揭晓时刻 + 温暖的 `chord`（add9）+ 闪光声 | 品牌标识音 |
| 旧方法 / 负面 /“之前” | 较低音区、更干燥，使用 `paper`、`tock` 代替铃声 | 对比能让解决方案显得更明亮 |
| 结束卡 / 致谢名单 | 一个 `pop` + 微弱的 `bell`，不要其他声音 | |

**密度规则：**每个*有意义的*变化对应 1 个主要事件，而不是每个像素都对应一个。如果两件事在 80 ms 内发生，就为声音较响的一件添加声音，另一件则用轻微的滴答声表现。静音也是设计元素——重要的重击后留出 0.3–0.8 s 仅有尾音的空间。

**深度层**（`"layer":"depth"`）：在重要的重击下方铺垫温暖的低音 `tock`/`bloom`/`pulses`（≥ 90 Hz）。这能让同一个声音听起来“深沉”，而不是“玩具般”。在 v2 中加入，或在用户要求增强深度/厚重感时加入。

## 5. 步骤 5 — 编写 `events.json`

骨架：`{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`。
复制 `examples/clyro/events.json` 并编辑——其中展示了所有正在使用的事件类型。根据动作峰值生成的最简草稿：
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json`（仅包含时间信息；**你**随后必须
重写每个事件，使其符合你看到的内容——草稿无法分辨点击和剪切）。

常用字段：`t`（秒）、`fx`、`db`、`pan`（-1..1 或 `[from,to]` 扫频）、`rv`/`rs`（长/短混响发送量 0..1），
`layer`（`main`/`depth`）、`reverse`（然后 `t` = 结束时间）、`skip`、`_c`（注释）。
包含参数和电平范围的完整列表 → `references/event-catalog.md`。

**电平映射（母带处理前的 db；之后提升至目标 LUFS）：**
闪烁音 -36..-30 · 按键滴答声 -29..-24 · 定位卡点声 -29..-18 · 啵声 -27..-19 · 铃声 -34..-22 · 和弦 -29..-22 ·
呼啸声 -36..-17（大型转场 -18）· 低沉撞击声 -25..-17 · 深沉的滴答声 -37..-25 · 铺底垫音 `pad_db` -23。
最重要的时刻（转场、云朵吞没、标志定格）应比滴答声高约 **6–10 dB**，而非 20。

**铺底垫音**（`pad.chords` + `pad.level`）：3–4 个持续音符，每个部分改变音色（例如 Dadd9 → Bm7 对应
“旧方式”→ Gadd9 → 标志处回到 Dadd9）。`gate` 点处让和弦交叉淡化；`level` 随着故事起伏
（在转场和标志处达到峰值，在停顿期间保持较低）。它是让一切听起来彼此“交叠”的黏合剂。

## 6. 步骤 6–8 — 渲染、质量检查、母版

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` 测量综合 LUFS，将增益应用于调色板的 `master.lufs`（传入 `--palette <name>`；
不传入时目标为 **-16.5 LUFS**），在调色板的 `master.limit` 处应用真峰值安全限制器（-1.5 dBFS），写入
24-bit/48 kHz WAV，并复用 AAC 256k，同时**复制视频流**。`--lufs` 会覆盖目标值。
只有在用户希望社交平台版本更响时才使用 `--lufs -14`（这是惯例，不是规则）。

**QA 检查清单（verify.py 会打印标记；也要查看 `qa.png`）：**
- 响度与目标值相差不超过 ±1 LU；真峰值 ≤ -1.5 dBFS；LRA ≤ ~8 LU。
- 频段平衡：80–300 Hz 约为 -5 dB，300–1k 为 -4，1–4k 为 -7，4–12k ≤ -18（要柔和！）。如果 4–12k > -12，听感会刺耳。
- 80 Hz 以下几乎不应有声音（手机无法播放；只会占用余量）。
- 强音不超过平均节拍电平约 10 dB（不要有任何瞬间“跳出来”）。
- 音频与动作的偏移大多在 ±50 ms 以内。刻意例外：“锁定”音效安排在打字之后。
- 最后 0.9 s 平滑淡出至静音（自动完成）。
然后运行 `references/craft.md` 第 3 节中的自我审查。

通过编辑表格（电平、时序）或调色板进行修正，重新渲染并再次验证。完整渲染约需 3 s，因此可以放心迭代。

**经验教训（不要重犯这些错误）：**
1. 混响可能在不知不觉间比干声更响（首次 Clyro 渲染：湿声 −20 dB RMS，干声 −33 dB → 声音浑浊且过响）。
   控制好 `long_wet ≈ 1.0`、`short_wet ≈ 0.75` 并检查频谱图；尾音应让人感受到，而不是听成一片混响。
2. 7 个明亮的点音加上和弦与混响，产生了一个响亮的尖峰（+9 dB）。当多个事件聚集时，将每个事件降低 3 dB。
3. Pad 太轻就毫无用处（曾为 −47 dBFS）；在 `pad_db -23` 处，它能起到黏合作用，又不会听起来像音乐。
4. 限制器是安全网：如果 `verify` 显示限制量超过 2 dB，就应降低最响的事件。
5. 高音区的点音听起来比测量值更响——将其保持在 ≤ -26 dB。

# 7. 第 9 步——迭代用语（用户怎么说 → 你如何修改）

| 用户说 | 操作 |
|-----------|----|
| "更柔和 / 更平静" | `main_gain_db -2..-3`，减少 20 % 的滴答声，`master.lp` 12–13 kHz |
| "高音少一些 / 不那么闪亮 / 不那么幼稚" | 移调 −2..−5，`bright` 0.7，移除闪光音效 |
| "更有深度 / 质感 / 温暖感" | 添加深度层事件（参见 Clyro `layer:"depth"`），`depth_gain_db +2` |
| "更高端 / 更具电影感" | 更长的 `long_rt`，减少事件数量，在关键时刻增强绽放效果，`premium_dark` |
| "细节更多 / 更丰富" | 每次文本显现都添加关键滴答声，每个项目都添加轻叮声，再加一层闪光音效 |
| "更有机械感 / 触感" | `mechanical_tech`，`wood` ↑ |
| "太响 / 太轻" | `--lufs`；绝不要通过将单个事件提高到 QA 规则限制以上来修正 |
| "这个时刻不对" | 缩放查看该时间点的蒙太奇，移动该事件，重新渲染 |
将每个版本保存为 `vN`（保留旧文件），并准确告知用户具体更改了什么以及测得的响度。

## 8. 边界情况

- **视频已有音频：**替换音频（混流步骤会完成），并告知用户。如果其中包含**旁白**，请用户提供干净的旁白音轨；将旁白混在上层，并把音效降低 −4 dB，尽可能避免音效占用 1–4 kHz 频段（或对其进行闪避）。如果用户想保留视频中的音乐，请他们提供分轨；不要猜测。
- **长视频（> 60 s）：**使用较低的 `--sheet-fps`（0.5–1）进行分析，分段处理，保留一个关键音效，每个片段使用不同的铺底音，并为相同的重复动作重复使用相同的声音（每次点击听起来都像点击声）。时长不占用内存（运动分析过程会流式处理帧，无论时长多长，占用都只有几十 MB）；`--sheet-fps` 决定你需要查看多少张联系表。
- **竖屏 / 社交媒体（9:16）：**剪辑越密集 → 每个事件使用的音效层越少；目标为 -14..-16 LUFS；确保前 0.5 s 有事件发生（吸引观众）。
- **无 UI、电影感 / 产品镜头：**使用 `whoosh`+`thump`+`chord` 和 `premium_dark`；避免关键音符提示音。
- **非常快的剪辑（> 3/s）：**只有最强烈的剪辑使用转场音效；其余使用轻微的提示音或静音。
- **循环视频：**在 `meta` 中设置 `"end_fade": false`（不淡出），让铺底音以开始时的同一和弦结束，并确保最后 0.3 s 没有敲击声。
- **用户想要不同的调性 / 氛围：**更改音色配置中的 `transpose`，切勿手动编辑每个音符。
- **自定义音色配置：**在 `palettes/` 中复制一个文件，更改字段（说明见 `references/identity-recipes.md`），并将其路径传递给 `--palette`。

## 9. 最后要告诉用户什么（简短一些，使用用户的语言）
1. 你理解的身份（1 行）以及你构建的声音隐喻（1 行）。
2. 3–5 个关键时刻，以及它们听起来是什么样。
3. 测量所得的事实：响度、峰值、你刻意避开的内容（<90 Hz）。
4. 交付的文件（带声音的视频 + WAV），并提出一个具体的后续微调建议。
不要声称你“听过”。你是通过测量和时间分析进行验证的——如果有人问起，就这么说。

## 10. 安全与许可
所有声音均由数学方式生成（不使用采样）——无需追踪第三方许可证。不要将用户的品牌宣传语嵌入
声音名称中。切勿将令牌/凭据写入事件、调色板或文档。
