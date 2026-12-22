<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### どんな無音動画にも、フレームに同期したやわらかなサウンドデザインを — AIスキルとして。

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · **日本語** · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** は、サウンドデザイナーの仕事をAIに教えます。フレームからブランドを理解し、音がどんな*感覚*であるべきかを尋ね、フレーム精度のイベントシートを書き、すべての音をゼロから合成し（サンプルもライセンスも不要）、結果を測定して、音付きの動画を納品します。

- 🎬 **映像を読む** — UI・プロダクト・モーション動画の動きのピーク、シーン、アイデンティティを抽出。
- 🗣️ **仕様ではなく感覚を尋ねる** — 「新品の完璧な歯車を回すような」だけで十分。
- 🎹 **すべて合成** — やわらかいクリック、ガラスのベル、空気のスウッシュ、あたたかい低域。キーは一つ、余韻は重なり合う。
- 📏 **納品前に測定** — LUFS、トゥルーピーク、スペクトル、同期のずれを検証。

## 🎧 違いを聴く

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Before — 無音のソース"></a><br>
<b>Before — 無音のソース</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ 無音のソースを見る</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="After — Resolui v2"></a><br>
<b>After — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ 音付きで見る</a>
</td>
</tr>
</table>

同じ映像ストリーム、新しい音声：−16.5 LUFS、キーは一つ（Dメジャー・ペンタトニック）、110のサウンドイベント。完全なサウンドマップ： [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 仕組み

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

ヒアリング → 解析 → イベントシート → レンダリング → マスタリング → 検証。詳細： [アーキテクチャ](../../../docs/project/architecture.md)

## 🚀 クイックスタート

Python 3.9+ と `ffmpeg` が必要です。

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [はじめに](../../../docs/i18n/ja/start/getting-started.md)

## 🧩 AIスキルとして使う

`resolui/` フォルダは自己完結型のスキルです。エントリーポイントが、ユーザーへのヒアリング、動画解析、パレット選択、納品の手順をAIに伝えます： [`resolui/SKILL.md`](../../../resolui/SKILL.md)

```bash
# Claude Code (project: .claude/skills)
cp -r resolui ~/.claude/skills/resolui-motion-sound
# create the parent folder first: mkdir -p <skills folder>
# Codex (project: .agents/skills)
cp -r resolui ~/.agents/skills/resolui-motion-sound
# Antigravity (project: .agents/skills)
cp -r resolui ~/.gemini/config/skills/resolui-motion-sound
# Cursor
cp -r resolui ~/.cursor/skills/resolui-motion-sound
# Other agents / claude.ai: zip the `resolui/` folder (or point the agent at resolui/SKILL.md)
```

> *“Add soft, premium sound to this video — like turning a new, perfect gear.”*

## 🎛️ アイデンティティ・パレット

| パレット | 雰囲気 |
|---|---|
| `soft_gear` | やわらかく丸い「新品の完璧な歯車」：木のクリック、ガラスのベル、あたたかい低域レイヤー（デフォルト） |
| `glass_minimal` | 軽やかでクリーン、Apple風：ガラス感が多く、長くやさしい余韻 |
| `playful_pop` | 弾むようで親しみやすい：高く明るく、短く歯切れのよい余韻 |
| `premium_dark` | 低くあたたかくシネマティック：控えめ、長い余韻、深い奥行き |
| `mechanical_tech` | 引き締まった触感、ドライな空間：開発ツール、ハードウェア、自動化 |

## 🗂️ リポジトリ構成

```text
Resol-ui-motion-sound-skill/
├── resolui/                  # ← the skill (install this folder)
│   ├── SKILL.md              #   AI operating manual (entry point)
│   ├── references/           #   interview bank · identity recipes · event catalog · theory guide
│   ├── palettes/             #   soft_gear · glass_minimal · playful_pop · premium_dark · mechanical_tech
│   ├── scripts/              #   analyze_video · draft_events · render · master_mux · verify · soundkit/
│   └── requirements.txt
├── examples/clyro/           # silent source · result v2 · events.json · sound_map · original scripts
├── docs/                     # start/ · guides/ · project/ · i18n/<lang>/
├── assets/                   # brand logos (light/dark, SVG + PNG) · media posters
├── tests/                    # smoke tests (CI)
├── tools/                    # brand-asset and README generators
└── .github/                  # CI, issue and PR templates
```

## 📚 ドキュメント

| | |
|---|---|
| 🤖 [AI運用マニュアル](../../../resolui/SKILL.md) | 🚀 [はじめに](../../../docs/i18n/ja/start/getting-started.md) |
| 🎤 [ヒアリング質問集](../../../resolui/references/interview-question-bank.md) | 🏗️ [アーキテクチャ](../../../docs/project/architecture.md) |
| 🎨 [アイデンティティ・レシピ](../../../resolui/references/identity-recipes.md) | 📖 [サンプルの作り方](../../../docs/guides/how-we-built-it.md) |
| 🧾 [イベントカタログ](../../../resolui/references/event-catalog.md) | 🖼️ [ブランドガイドライン](../../../docs/project/brand.md) |
| 🎓 [サウンドデザイン理論ガイド（アラビア語）](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ サンプルの作り方（要約）

1. 長いサウンドデザインガイドと一つの比喩から出発：「新品の完璧な歯車を回すように、やわらかく軽く」。
2. 音を一つ選ぶ前に、動画をフレーム単位で読み込み（動きのピーク、ズームモンタージュ）。
3. レンダリングして測定し、リバーブが直接音より大きいことを発見して修正。その後、一言のフィードバックから低域の*深みレイヤー*を追加。
4. 使い捨てスクリプトを、イベントシートエンジン＋パレット＋ヒアリングに発展させ、どんな動画も同じ手順で処理できるように。

**[ストーリー全文を読む →](../../../docs/guides/how-we-built-it.md)**

## 🎨 ブランド

Resolui のマークは *Re · Sol · Do*：待っている二つの中空の音符と、落ち着いた一つの塗りつぶしの音符。ロゴはライト／ダークテーマに適応します。 [ブランドガイドライン](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 コントリビュート

新しいパレット、イベントレシピ、翻訳、バグ報告を歓迎します — 参照： [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 ライセンス

MIT © Resolui contributors。ロゴの文字は Google Sans（SIL OFL）をアウトライン化したものです。

<div align="center">

<sub>見た目と同じくらい良い音を動画に求める人のために、心を込めて。</sub>

</div>
