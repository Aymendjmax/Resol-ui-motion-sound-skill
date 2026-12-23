综合指南：UI 广告与动态图形音效设计及制作

现代产品音效设计 · UI 动态图形 · 音频制作

版本：1.0
语言：阿拉伯语
目标：从零开始学习音效设计与制作，而不是只下载现成音效。

---

目录

1. 我们要学习什么领域？
2. 理解画面与声音之间的关系
3. 必须理解的声音基础知识
4. 音效类别
5. 声音制作方法
6. 通过电子合成 Synthesis 制作声音
7. 通过 Foley 与 Field Recording 录制制作声音
8. 通过 Sound Layering 分层构建声音
9. Audio Processing 音频处理
10. Whoosh & Sweep 动态音效设计
11. UI Sound Design 用户界面音效设计
12. 产品声音标识设计
13. Animation Sync 动画同步
14. 工具与软件
15. 免费音源
16. 许可与使用权
17. 音效库管理
18. 广告制作完整工作流程
19. 分步实操
20. 混音与导出
21. 常见错误
22. 从零开始的训练计划
23. 实践练习
24. 结果评估标准
25. 术语表
26. 最终检查清单
27. 参考资料

---

1. 我们要学习什么领域？

本指南涉及的领域融合了多个专业方向：

- Sound Design：声音设计与声音标识塑造。
- UI Sound Design：界面交互音效设计。
- Product Sound Design：设计能够体现数字产品个性的声音。
- Motion Graphics Sound Design：设计伴随运动、转场和动画元素的声音。
- Foley：录制真实声音，并将其用于制作新的音效。
- Sound Synthesis：从零生成电子声音。
- Audio Post-production：处理、混合声音，并将其制作成最终视频所需的格式。

这些专业方向并不完全相同，但在专业数字广告的制作过程中会彼此交叉。

1.1 我们希望达到什么效果？

想象一则应用广告：

- 应用图标出现。
- 一张卡片从屏幕一侧滑入。
- 用户按下一个按钮。
- 一个新窗口出现。
- 统计数字快速变化。
- 按钮状态从 OFF 变为 ON。
- 成功消息出现。
- 广告最后显示图标。

要求并不是为所有这些事件各添加一个声音。

要求是设计一组协调一致的声音，每个声音都有自己的作用、个性和合适的时机。

例如：

可见事件| 音效构想
图标出现| 独特的品牌短音效
卡片出现| 带有运动感的柔和 Pop
按下按钮| 精确的 Click 或 Tap
Toggle 激活| Tick 或 Switch
窗口出现| 轻柔的 Whoosh 加 Pop
计数器滚动| Digital Ticks 或 Data Blips
操作成功| Confirmation Tone
场景切换| Sweep 或 Transition
元素消失| Reverse 或 Soft Tail

这些只是示例；没有规定说每个按钮都必须发出声音。

1.2 什么样的声音才算好？

在这一领域，好的声音应该：

1. 清晰：无需大幅提高音量就能辨认。
2. 合适：能反映我们看到的动作性质。
3. 协调：属于同一种声音标识。
4. 需要时足够短：不会喧宾夺主。
5. 时机准确：在正确的时刻发生。
6. 不刺耳：重复播放时不会令人疲倦。
7. 干净：没有杂音或意外削波。

Apple 的音效设计指南强调，声音应符合产品美学、清晰且不刺耳，并且应适度使用。指南还指出，静默是设计的重要组成部分，而不只是声音的缺失。

---

2. 理解画面与声音之间的关系

在制作任何声音之前，必须理解画面中发生了什么。

2.1 声音不是装饰

声音可以发挥不同作用：

作用一：Feedback

告知观众某个事件已经发生。

示例：按下按钮后出现 Click 声。

作用二：Emphasis

强调重要的视觉事件。

示例：主要卡片出现后跟随一个轻柔的 Pop。

作用三：Movement

让运动呈现速度感或方向感。

示例：窗口从左向右移动时，跟随一个短促的 Sweep。

作用四：Personality

赋予产品声音个性。

示例：金融应用可能使用干净、精准的声音，而创意应用可能使用更活泼的声音。

作用五：Hierarchy

体现元素的重要性。

小按钮出现的声音不应与公司图标出现的声音一样突出。

2.2 从分析运动开始

观看广告时，问问自己：

- 哪个元素在运动？
- 它是突然出现还是逐渐出现？
- 它移动得快还是慢？
- 它是突然停止还是逐渐停下？
- 是否发生碰撞或接触？
- 元素是沉重还是轻盈？
- 这个运动是主要的还是次要的？
- 我们真的需要声音吗？

示例：

一张卡片从下方出现，并停在屏幕中央。

分析：

1. 动作开始：需要体现启动感。
2. 动作过程中：可能需要柔和的 Whoosh。
3. 停止瞬间：可能需要轻微的 Pop 或 Tap。
4. 停止之后：可以添加一个极短的 Tail。

不必总是使用这四个音层。

2.3 Sound Map

声音地图是一张将可见事件与声音联系起来的表格。

示例：

时间| 事件| 声音| 优先级
00:00| 图标出现| Logo Sound| 高
00:01| 标题出现| Soft Pop| 中
00:02| 屏幕转场| Whoosh| 中
00:03| 按下按钮| Click| 高
00:04| 卡片出现| Pop + Tick| 中
00:06| 数字变化| Data Blips| 低
00:08| 成功消息| Confirmation| 高
00:10| 广告结束| Logo Sound| 高

这张地图能避免随意添加声音，并帮助合理分配音效。

---

3. 必须理解的声音基础知识

开始之前，你不需要学习学术性的声学工程，但有一些基础概念会直接影响作品质量。

3.1 Frequency — 频率

频率是声波每秒振动的次数，单位为 Hertz 或 Hz。

简单来说：

- 低频：声音低沉。
- 中频：声音更清晰、更突出。
- 高频：声音尖锐或明亮。

大致示例：

范围| 常见听感
20–100 Hz| 极低沉
100–300 Hz| 厚实、饱满
300–2000 Hz| 许多声音清晰度的重要组成部分
2000–6000 Hz| 细节与存在感
6000–12000 Hz| 明亮感与尖锐细节
12000 Hz 以上| 空气感与高频细节

这些划分只是大致范围，并非适用于所有声音的固定界限。

在 UI 音效中，中高频可能对呈现细节很重要，而低频不一定总有用，尤其是通过小型手机扬声器收听时。

3.2 Amplitude — 振幅

振幅与音频信号的强度有关。

振幅越高，信号电平越高，但这并不意味着声音一定更好听。

声音过响可能令人不适，或导致 Clipping。

3.3 Decibel — 分贝

dB 用于表示音量或音量变化。

在数字音频软件中，你通常会看到 dBFS，它是相对于数字上限的信号电平度量。

- 0 dBFS 是上限。
- 负值表示较低的电平。
- 超过数字上限会导致 Clipping。

3.4 Waveform — 波形

波形是信号随时间变化的视觉表示。

基本波形包括：

- Sine Wave：平滑而简单的波形。
- Square Wave：富含谐波，呈现数字感或尖锐感。
- Sawtooth Wave：富含谐波。
- Triangle Wave：类似正弦波，但谐波成分不同。
- Noise：非周期性信号，包含宽广的频率成分。

这些波形在生成电子声音时很重要。

3.5 Envelope — 音量包络

包络描述声音电平如何随时间变化。

其中最著名的模型是 ADSR：

- Attack：声音达到峰值所需的时间。
- Decay：从峰值下降到持续电平的过程。
- Sustain：事件持续期间的声音电平。
- Release：事件结束后声音消失所需的时间。

示例：

短促的 Click 可能具有极快的 Attack 和较短的 Release。

电子窗口音效则可能具有快速的 Attack 和略长一些的 Release。

3.6 Transient — 瞬态

Transient 是声音开头快速出现的部分，通常有助于确定声音发生的时刻。

例如：

- 点击的开头。
- 轻微敲击。
- 轻微碰撞。
- 按键声的开头。

如果声音太柔和，没有明显的 Transient，听起来可能会缺乏明确感。

如果声音过于尖锐，则可能令人不适。

3.7 Timbre — 音色

音色能让两个声音即使频率和电平大致相同，听起来仍然不同。

声音可以是：

- 金属质感。
- 玻璃质感。
- 塑料质感。
- 柔和。
- 数字感。
- 空气感。
- 木质感。
- 机械感。

音色选择是塑造产品声音标识最重要的要素之一。

3.8 Pitch — 音高

Pitch 是声音高低的听觉感受。

提高 Pitch 可能让声音更小巧、更轻或更尖锐；降低 Pitch 则可能让声音更低沉或更厚重。

不过，具体效果取决于原始素材和处理方式。

3.9 Duration — 时长

时长是音效标识的关键要素。

同一个声音可能听起来：

- 短促时显得快速直接。
- 稍长时显得柔和。
- 带有较长尾音时显得厚重。
- 逐渐升高后突然中断时显得紧张。

没有适用于所有音效的统一时长。

---

4. 音效类别

以下是软件、应用和动态图形广告中最常用的音效类别。

4.1 Click / Tap / Tick

非常短促的声音，用来表示交互或接触。

用途：

- 按下按钮。
- 点击元素。
- 激活选项。
- 选择元素。
- 确认较小的选择。

可能的特征：

- 时长短。
- 开头清晰。
- 声音主体小。
- 尾音很短或没有尾音。

大致区别：

- Click：点击声。
- Tap：更柔和的触碰声。
- Tick：类似细小机械运动的精准声音。

4.2 Pop

短促的声音，带来某物出现或展开的感觉。

用途：

- 卡片出现。
- 窗口出现。
- 元素从按钮中弹出。
- 通知出现。
- 元素移动到位。

Pop 可以是：

- 柔和的。
- 塑料质感的。
- 数字感的。
- 空气感的。
- 略带低沉感的。

4.3 Confirmation Sounds

用于确认事件成功或完成的声音。

用途：

- 操作成功。
- 文件已保存。
- 上传完成。
- 设置已激活。
- 登录成功。

声音可以是一个音符，也可以是两个短音符。

重要的是要让它足够清晰，并与常规导航声音有所区别。

4.4 Whoosh / Sweep

表现运动和转场的声音。

用途：

- 场景转场。
- 卡片移动。
- 元素从屏幕侧边进入。
- 元素离开。
- 镜头移动。
- 标题快速移动。

声音可以是：

- Air Whoosh。
- Digital Sweep。
- Soft Sweep。
- Reverse Sweep。
- Short Transition。

4.5 Mechanical / Detent / Latch

营造机械结构存在感的声音。

用途：

- Toggle。
- Slider。
- Switch。
- 卡片卡入到位。
- 元素锁定或解锁。
- 具有科技感的界面运动。

可以使用录制的声音或合成音层来制作。

4.6 Digital Blips

短促的电子声音。

用途：

- 数字变化。
- 数据。
- 统计信息。
- 信息出现。
- 人工智能界面。
- 加载。
- 指示器运动。

可以是一个短音，也可以是一组连续音符。

4.7 Data / Count-up

伴随数字变化的声音。

示例：

计数器从 0 变化到 1000。

可以使用一组 Ticks 或 Blips，并在运动过程中改变其速度或音高。

不必让每个数字都发出声音，否则可能变成噪声。

4.8 Air / Texture

增添运动感或空间感的轻柔音层。

例如：

- Air。
- Soft Hiss。
- Subtle Noise。
- Texture。
- Light Rumble。

应非常谨慎地使用，通常音量较低。

4.9 Reverse Sounds

听起来像是将动作拉向某个特定时刻的声音。

有时用于以下事件之前：

- 图标出现。
- 重要转场。
- 元素揭示。
- 视觉碰撞。
- 场景开始。

可以通过反转其他声音来制作，也可以用 Noise 和 Volume Envelope 生成。

4.10 Logo Stings

代表品牌的短音效。

它不只是一次强烈的声音冲击，而是可以被辨认出来的声音标识。

可能由以下元素组成：

- 音符。
- Pop。
- Digital Blip。
- 空气感音层。
- 短促的频率变化。

---

5. 声音制作方法

有四种主要方法需要学习。

5.1 Synthesis — 合成

使用声音合成器从零创建电子声音。

适用于：

- Clicks。
- Blips。
- Tones。
- Digital Pops。
- Sweeps。
- Rises。
- 某些运动音效。

5.2 Foley — 实录

录制真实物体发出的声音，然后进行修改。

例如：

- 按下按钮。
- 触摸塑料。
- 打开盒子。
- 移动纸张。
- 轻微撞击物体。
- 触摸玻璃。
- 移动钥匙。

一开始，普通物体的录音可能听起来不合适，但经过剪辑、修改和处理后，它们可以成为非常出色的数字音效。

5.3 Sampling — 采样

使用已有录音，然后进行修改。

音源可能来自：

- 免费音效库。
- 你自己的录音。
- 获得许可的采样。
- 之前生成的声音。

5.4 Layering — 分层

将多个声音融合，构成新的声音。

例如：

Click + Plastic Tap + Digital Tone = 复合 UI Click。

这种方法非常重要，因为它可以让你制作定制声音，而不是原样使用现成音频文件。

---

6. 通过电子合成 Synthesis 制作声音

本阶段将教你在没有现成音频文件的情况下制作声音。

6.1 基础工具

可以使用 Audacity 生成：

- Tone。
- Noise。
- Chirp。
- Silence。
- Rhythm。
- Pluck。
- 通过 Plugins 生成某些类型的附加效果。

请参阅 Audacity 官方生成器列表：

https://www.audacityteam.org/manual/generators/

6.2 制作 Digital Blip

目标：短促的数字音调。

步骤：

1. 打开 Audacity。
2. 新建项目。
3. 打开 Generate，然后选择 Tone。
4. 先选择 Sine。
5. 选择合适的频率。
6. 将时长设得较短。
7. 生成声音。
8. 如有需要，剪掉开头和结尾。
9. 使用较短的 Fade Out。
10. 尝试改变频率，直到找到合适的个性。

你也可以使用 Square 或 Triangle，但它们可能更尖锐。

不要把某一个频率值当作固定配方；以听觉判断为准。

6.3 制作电子 Click

目标：数字点击声。

简易方法：

1. 生成一段非常短的 Noise。
2. 缩短时长。
3. 让开头快速出现。
4. 使用快速 Fade Out。
5. 尝试使用 High-pass Filter 去除不需要的低频部分。
6. 如果想要数字感，可以添加一个极短的音调。
7. 降低电平，避免声音过于尖锐。

最终效果取决于时长、频谱和包络形状。

6.4 制作 Pop

可以从两个音层开始：

第一层：Body

- 短促的低频或中频音调。
- 为声音提供主体。

第二层：Transient

- 短促的 Click 或 Noise。
- 清晰呈现元素出现的瞬间。

然后：

1. 让尖锐的音层先开始。
2. 让主体紧随其后或与其同时出现。
3. 剪短尾音。
4. 调整 Pitch。
5. 使用 EQ。
6. 尝试改变各音层的电平。

6.5 制作 Sweep

可以通过 Noise 或频率变化的 Tone 来构建 Sweep。

一般方法：

1. 生成 Noise 或 Tone。
2. 如果可以使用 Change Frequency �
https://www.audacityteam.org/ https://www.reaper.fm/ https://www.blackmagicdesign.com/products/davinciresolve https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://kenney.nl/ https://freesound.org/ https://pixabay.com/sound-effects/ https://developer.apple.com/videos/play/wwdc2017/803/ https://www.acoustics.asn.au/conference_proceedings/AAS2025/papers/p125.pdf https://onlinelibrary.wiley.com/doi/10.1155/hbe2/5925146 https://pub.dega-akustik.de/ICA2019/data/articles/000354.pdf https://m2.material.io/design/sound/about-sound.html https://design.samsung.com/global/contents/one-ui/download/oneui_design_guide_eng.pdf https://www.audacityteam.org/manual/generators/ https://www.audacityteam.org/manual/menu-bar/generate/ https://www.audacityteam.org/manual/effects/noise-removal-and-repair/noise-reduction/ https://support.audacityteam.org/audio-editing/reducing-dynamic-range-compressor-limiter https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://freesound.org/ https://freesound.org/help/faq/ https://pixabay.com/sound-effects/