<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Her sessiz video için yumuşak, kareyle senkronlu ses tasarımı — bir yapay zekâ becerisi olarak.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · **Türkçe** · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui**, yapay zekâya ses tasarımcısının işini öğretir: bir markayı karelerinden anlamak, sesin nasıl *hissettirmesi* gerektiğini sormak, kare doğruluğunda bir olay çizelgesi yazmak, her sesi sıfırdan sentezlemek (örnek yok, lisans derdi yok), sonucu ölçmek ve videoyu sesli teslim etmek.

- 🎬 **Görüntüyü okur** — sessiz bir arayüz, ürün ya da hareketli grafik videosundan hareket zirvelerini, sahneleri ve kimliği çıkarır.
- 🗣️ **Teknik özellik değil, his sorar** — “yepyeni, kusursuz bir dişliyi çevirmek gibi” yeter.
- 🎹 **Her şeyi sentezler** — yumuşak tıklamalar, cam çanlar, hava vuruşları, sıcak derinlik; tek bir tonalite, üst üste binen yankılar.
- 📏 **Teslimden önce ölçer** — LUFS, gerçek tepe, spektrum ve senkron sapmaları doğrulanır.

## 🎧 Farkı dinleyin

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Önce — sessiz kaynak"></a><br>
<b>Önce — sessiz kaynak</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Sessiz kaynağı izle</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Sonra — Resolui v2"></a><br>
<b>Sonra — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Sesli izle</a>
</td>
</tr>
</table>

Aynı video akışı, yeni ses: −16,5 LUFS, tek tonalite (Re majör pentatonik), 110 ses olayı. Tam ses haritası: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Nasıl çalışır

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Görüşme → analiz → olay çizelgesi → render → mastering → doğrulama. Ayrıntılar: [Mimari](../../../docs/project/architecture.md)

## 🚀 Hızlı başlangıç

Python 3.9+ ve `ffmpeg` gerekir.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Başlarken](../../../docs/i18n/tr/start/getting-started.md)

## 🧩 Yapay zekâ becerisi olarak kullanın

`resolui/` klasörü kendi kendine yeten bir beceridir. Giriş noktası, yapay zekâya kullanıcıyla nasıl görüşeceğini, videoyu nasıl analiz edeceğini, palet seçip nasıl teslim edeceğini anlatır: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Kimlik paletleri

| Palet | His |
|---|---|
| `soft_gear` | Yumuşak, yuvarlak, “kusursuz yeni bir dişli”: ahşap tıklamalar, cam çanlar, sıcak bas katman (varsayılan) |
| `glass_minimal` | Havadar ve temiz, Apple tarzı: daha çok cam, uzun ve nazik yankı |
| `playful_pop` | Zıplayan ve samimi: daha tiz ve parlak, kısa ve net yankı |
| `premium_dark` | Alçak, sıcak, sinematik: ölçülü, uzun yankı, güçlü derinlik |
| `mechanical_tech` | Sıkı, dokunsal, kuru oda: geliştirici araçları, donanım, otomasyon |

## 🗂️ Depo haritası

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

## 📚 Dokümantasyon

| | |
|---|---|
| 🤖 [Yapay zekâ işletim kılavuzu](../../../resolui/SKILL.md) | 🚀 [Başlarken](../../../docs/i18n/tr/start/getting-started.md) |
| 🎤 [Görüşme soru bankası](../../../resolui/references/interview-question-bank.md) | 🏗️ [Mimari](../../../docs/project/architecture.md) |
| 🎨 [Kimlik tarifleri](../../../resolui/references/identity-recipes.md) | 📖 [Örnek nasıl yapıldı](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Olay kataloğu](../../../resolui/references/event-catalog.md) | 🖼️ [Marka rehberi](../../../docs/project/brand.md) |
| 🎓 [Ses tasarımı teori rehberi (Arapça)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Örnek nasıl yapıldı (özet)

1. Uzun bir ses tasarımı rehberi ve tek bir mecazla başladık: “yepyeni, kusursuz bir dişliyi çevirmek gibi — yumuşak ve hafif”.
2. Tek bir ses seçmeden önce videoyu kare kare okuduk (hareket zirveleri, yakınlaştırılmış montajlar).
3. Render aldık, ölçtük, yankının doğrudan sesten yüksek olduğunu görüp düzelttik — sonra tek cümlelik geri bildirimle alçak bir *derinlik katmanı* ekledik.
4. Tek seferlik betiği olay çizelgesi motoru + paletler + görüşmeye dönüştürdük; böylece her video aynı yolu izleyebilir.

**[Hikâyenin tamamını oku →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Marka

Resolui'nin işareti *Re · Sol · Do*: bekleyen iki boş nota ve yerine oturmuş bir dolu nota. Logolar açık ve koyu temaya uyum sağlar. [Marka rehberi](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Katkıda bulunun

Yeni paletler, olay tarifleri, çeviriler ve hata bildirimleri memnuniyetle karşılanır — bkz. [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Lisans

MIT © Resolui katkıda bulunanları. Logo yazısı Google Sans (SIL OFL) ile yazılmış ve eğrilere dönüştürülmüştür.

<div align="center">

<sub>Videonun göründüğü kadar iyi ses çıkarmasını isteyenler için özenle yapıldı.</sub>

</div>
