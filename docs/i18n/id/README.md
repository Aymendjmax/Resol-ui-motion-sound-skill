<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Desain suara yang lembut dan sinkron per-frame untuk video bisu apa pun — sebagai skill AI.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · **Bahasa Indonesia**

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** mengajari AI melakukan pekerjaan seorang sound designer: memahami merek dari frame-nya, menanyakan bagaimana suara itu harus *terasa*, menulis lembar peristiwa yang akurat per frame, mensintesis setiap suara dari nol (tanpa sampel, tanpa lisensi), mengukur hasilnya, lalu menyerahkan video lengkap dengan suara.

- 🎬 **Membaca gambar** — puncak gerakan, adegan, dan identitas dari video UI, produk, atau motion yang bisu.
- 🗣️ **Menanyakan rasa, bukan spesifikasi** — “seperti memutar gir baru yang sempurna” sudah cukup.
- 🎹 **Mensintesis semuanya** — klik lembut, lonceng kaca, desir udara, kedalaman hangat; satu nada dasar, gema yang saling bertumpuk.
- 📏 **Mengukur sebelum menyerahkan** — LUFS, true-peak, spektrum, dan selisih sinkron, semuanya diverifikasi.

## 🎧 Dengarkan bedanya

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Sebelum — sumber bisu"></a><br>
<b>Sebelum — sumber bisu</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Tonton sumber bisu</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Sesudah — Resolui v2"></a><br>
<b>Sesudah — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Tonton dengan suara</a>
</td>
</tr>
</table>

Aliran video sama, audio baru: −16,5 LUFS, satu nada dasar (pentatonik D mayor), 110 peristiwa suara. Peta suara lengkap: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Cara kerja

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Wawancara → analisis → lembar peristiwa → render → mastering → verifikasi. Detail: [Arsitektur](../../../docs/project/architecture.md)

## 🚀 Mulai cepat

Membutuhkan Python 3.9+ dan `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Memulai](../../../docs/i18n/id/start/getting-started.md)

## 🧩 Gunakan sebagai skill AI

Folder `resolui/` adalah skill yang berdiri sendiri. Titik masuknya memberi tahu AI cara mewawancarai pengguna, menganalisis video, memilih palet, dan menyerahkan hasil: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Palet identitas

| Palet | Nuansa |
|---|---|
| `soft_gear` | Lembut, bulat, “gir baru yang sempurna”: klik kayu, lonceng kaca, lapisan bawah yang hangat (bawaan) |
| `glass_minimal` | Ringan dan bersih ala Apple: lebih banyak kaca, ekor panjang yang lembut |
| `playful_pop` | Riang dan ramah: lebih tinggi dan cerah, ekor pendek yang tegas |
| `premium_dark` | Rendah, hangat, sinematik: tertahan, ekor panjang, kedalaman kuat |
| `mechanical_tech` | Rapat, taktil, ruang kering: alat developer, perangkat keras, otomasi |

## 🗂️ Peta repositori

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

## 📚 Dokumentasi

| | |
|---|---|
| 🤖 [Panduan operasi untuk AI](../../../resolui/SKILL.md) | 🚀 [Memulai](../../../docs/i18n/id/start/getting-started.md) |
| 🎤 [Bank pertanyaan wawancara](../../../resolui/references/interview-question-bank.md) | 🏗️ [Arsitektur](../../../docs/project/architecture.md) |
| 🎨 [Resep identitas](../../../resolui/references/identity-recipes.md) | 📖 [Bagaimana contoh ini dibuat](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Katalog peristiwa](../../../resolui/references/event-catalog.md) | 🖼️ [Pedoman merek](../../../docs/project/brand.md) |
| 🎓 [Panduan teori desain suara (Arab)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Bagaimana contoh ini dibuat (ringkasan)

1. Dimulai dari panduan desain suara yang panjang dan satu metafora: “seperti memutar gir baru yang sempurna — lembut dan ringan”.
2. Membaca video frame demi frame (puncak gerakan, montase zoom) sebelum memilih satu suara pun.
3. Render, ukur, ternyata reverb lebih keras daripada suara langsung, lalu diperbaiki — kemudian menambah *lapisan kedalaman* rendah setelah satu kalimat umpan balik.
4. Skrip sekali pakai menjadi mesin lembar peristiwa + palet + wawancara, agar video apa pun bisa mengikuti jalur yang sama.

**[Baca kisah lengkapnya →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Merek

Lambang Resolui adalah *Re · Sol · Do*: dua not kosong yang menunggu dan satu not penuh yang sudah menetap. Logo menyesuaikan tema terang dan gelap. [Pedoman merek](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Berkontribusi

Palet baru, resep peristiwa, terjemahan, dan laporan bug sangat diterima — lihat [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Lisensi

MIT © kontributor Resolui. Teks logo memakai Google Sans (SIL OFL), diubah menjadi kurva.

<div align="center">

<sub>Dibuat dengan sepenuh hati untuk mereka yang ingin video terdengar sebaik tampilannya.</sub>

</div>
