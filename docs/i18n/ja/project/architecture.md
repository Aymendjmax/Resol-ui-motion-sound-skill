
# アーキテクチャ

```mermaid
flowchart LR
  V[silent video] --> A[analyze_video.py<br/>motion energy · peaks · contact sheets]
  A --> L[AI looks at frames<br/>identity + scene list]
  I[interview<br/>metaphor · density · depth] --> P[palette JSON]
  L --> E[events.json<br/>what happens when]
  P --> R
  E --> R[render.py<br/>soundkit engine]
  R --> M[master_mux.py<br/>LUFS · limiter · mux]
  M --> Q[verify.py<br/>spectrum · offsets · flags]
  Q -- fix --> E
  Q --> O[video with sound + WAV]
```

| モジュール | 責務 |
|---|---|
| `soundkit/voices.py` | あらゆる音源: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (バス、パンニング、リバーブセンド)、イベントディスパッチ、ジェネレーター (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`)、パッドベッド、マスターフィルター |
| `soundkit/notes.py` | 音名 → 半音単位の移調を適用した Hz |
| `palettes/*.json` | アイデンティティ: 移調、ボイスタイム、リバーブ、パッド、マスターターゲット |
| `scripts/*.py` | エンジン関連のコマンドラインツール |

**設計上の選択**
- *イベントシートはデータです。* AI (または人間) が JSON を編集し、エンジンは決定論的に動作します (`meta.seed`)。
- *すべてプロシージャルです。* サンプルはありません。ライセンスの問題がなく、リポジトリは小さく、すべてのパラメーターを説明できます。
- *2つのレイヤー。* `main` (チューニング済み、高音域) と `depth` (温かみがあり、≥ 90 Hz) はパレットごとに切り替えられます。
- *推測せず、測定する。* `master_mux.py` と `verify.py` により、ラウドネス、帯域バランス、同期が明確になります。
