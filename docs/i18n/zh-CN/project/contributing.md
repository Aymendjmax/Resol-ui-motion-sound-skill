
# 为 Resolui 做贡献

感谢您帮助视频在声音上也同样出色。适合作为首次贡献的内容：

| 贡献 | 位置 |
|---|---|
| 新的 **身份调色板**（例如 `wellness_calm`、`game_hud`） | `resolui/palettes/*.json` + `resolui/references/identity-recipes.md` 中的一行 |
| 新的 **声音**（声音来源） | `resolui/scripts/soundkit/voices.py` + `render.py` 中的分发逻辑 + `event-catalog.md` 中的条目 |
| 一个 **完整示例**（另一个无声视频 → 事件 → 结果） | `examples/<name>/`（来源、结果、`events.json`、`sound_map.md`）—仅限您拥有或可以分享的媒体 |
| **翻译** | 在 `tools/readme_strings.py` 中添加一个区块，运行 `python tools/build_readmes.py` |
| 采访问题 / 隐喻 | `resolui/references/interview-question-bank.md` |
| Bug 报告、时序 / 响度问题 | 使用模板提交 issue |

## 设置
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# 基本规则
1. **一切保持程序化** — 不使用示例素材或第三方音频。确保仓库符合许可证要求。
2. **默认柔和。** 新声音必须有 ≥ 1 ms 的起音，经过低通滤波（< ~9 kHz），并在 4–12 kHz 频段保持较低音量。
3. **进行测量。** 对你修改的任何示例运行 `verify.py`；在 PR 中粘贴响度 / 标志信息。
4. **文档应与代码同步。** 添加事件类型或字段时，更新 `SKILL.md` / `event-catalog.md`。
5. **绝不提交机密信息**（令牌、密钥）。绝不包含私人媒体。
6. 让 PR 聚焦；为新配方说明*视频的作用*和*声音的作用*。

贡献即表示你同意以 MIT 许可证发布你的作品。
