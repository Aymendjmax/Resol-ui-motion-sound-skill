
# 变更日志
本项目所有值得注意的变更均记录于此。格式：[Keep a Changelog](https://keepachangelog.com/)，版本遵循 [SemVer](https://semver.org/)。

## 未发布
- 技能：新的 `references/craft.md`（客户理解、收尾）和 `references/sources.md`；阿拉伯语理论指南已移至 `docs/guides/`。
- 文档按类型分组（`start/`、`guides/`、`project/`），`docs/i18n/` 下每种语言各有一个文件夹；入门内容已翻译成所有语言。
- 网站重建为预渲染静态页面：首次绘制更快，背景随滚动自适应且不使用模糊滤镜，前后对比播放器无缝衔接，文档侧边栏分组显示，代码高亮。
- `analyze_video.py`：运动处理阶段从 `ffmpeg` 流式传输帧，而不是缓冲片段，因此峰值内存
  无论片段多长都保持稳定（约 220 MB）：过去一个 2 分钟的片段会因内存不足而被终止。现在无法读取的视频 `ffprobe`
  会显示清晰的提示后退出，而不是显示 `KeyError`。

## [1.0.0] — 2026-12-21
### 新增
- **Resolui** 品牌：logo（浅色/深色，SVG + PNG，描边文字）、标志、应用图标、社交媒体预览图、品牌规范页。
- 仓库已围绕可安装的技能文件夹 `resolui/`（`SKILL.md`、`references/`、`palettes/`、`scripts/`）重新构建。
- 多语言 README（13 种语言）由同一模板生成（`tools/build_readmes.py`）。
- 示例：无声源视频 + 带声音的结果 + 声音映射 + 事件表 + 原始脚本。
- “示例制作过程”说明文档（英语、阿拉伯语）、入门指南、架构、品牌指南。
- 冒烟测试和 GitHub Actions CI；issue/PR 模板；贡献、安全和行为规范文档。

### 引擎（来自预发布原型）
- 带有 5 种身份调色板、深度层、铺底音垫和生成器的事件表渲染器 (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`)。
- 工具：`analyze_video`、`draft_events`、`render`、`master_mux`（LUFS + limiter + mux）、`verify`（频谱、同步偏移、标志）。
