
# Resoluiへの貢献

動画の見た目と同じくらい音も良くするため、ご協力ありがとうございます。初めての貢献に適した例：

| 貢献内容 | 場所 |
|---|---|
| 新しい**アイデンティティパレット**（例：`wellness_calm`、`game_hud`） | `resolui/palettes/*.json` + `resolui/references/identity-recipes.md` の1行 |
| 新しい**ボイス**（音源） | `resolui/scripts/soundkit/voices.py` + `render.py` でのディスパッチ + `event-catalog.md` へのエントリー |
| **作成済みの例**（別の無音動画 → イベント → 結果） | `examples/<name>/`（ソース、結果、`events.json`、`sound_map.md`）— 自分が所有している、または共有を許可されているメディアのみ |
| **翻訳** | `tools/readme_strings.py` にブロックを追加し、`python tools/build_readmes.py` を実行 |
| インタビューの質問／比喩表現 | `resolui/references/interview-question-bank.md` |
| バグ報告、タイミング／音量の問題 | テンプレートを使って Issue を作成 |

## セットアップ
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# 基本ルール
1. **すべて手続き的に生成します** — サンプル音源やサードパーティ製の音声は使いません。リポジトリのライセンスをクリーンに保ってください。
2. **デフォルトではソフトに。** 新しい音声には 1 ms 以上のアタックを設け、ローパスフィルターを適用し（< ~9 kHz）、4–12 kHz 帯域の音量を抑えてください。
3. **測定してください。** 変更した例に対して `verify.py` を実行し、ラウドネス / フラグを PR に貼り付けてください。
4. **ドキュメントはコードに追随させます。** イベントタイプやフィールドを追加したときは `SKILL.md` / `event-catalog.md` を更新してください。
5. **シークレット（トークン、キー）は絶対にコミットしないでください。** プライベートなメディアも含めないでください。
6. PR の範囲を絞り、新しいレシピについては *動画がどのような動作をするか* と *音がどのような動作をするか* を説明してください。

貢献することで、あなたの成果物が MIT ライセンスの下で公開されることに同意したものとみなされます。
