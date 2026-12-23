
# Katalog event (`scripts/soundkit/render.py`)

Semua event: `{"t": seconds, "fx": "...", "db": level, ...}`. Kolom opsional umum:
`pan` (−1 kiri … +1 kanan, atau `[from,to]` untuk menyapu sepanjang durasi suara) · `rv` kiriman reverb panjang (0–1) ·
`rs` kiriman ruang pendek (0–1) · `layer` `"main"|"depth"` · `reverse:true` (suara dibalik waktunya dan **berakhir** di `t`) ·
`skip:true` · `_c` komentar · nama not menggunakan nada ilmiah (`D5`, `F#4`, `Bb3`) atau Hz mentah.
Palet `transpose` menggeser semua nama not (dan Hz dalam `gliss`) secara bersamaan.

## Bernada / taktil (lapisan utama)
| fx | Parameter | Suara | db Umum |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | klik roda gigi presisi yang lembut: ketukan kayu + dengungan bernada + udara | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | lonceng kaca, detune mikro stereo | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | beberapa lonceng dijumlahkan (mekar, kilau terbalik saat `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | petikan pendek bernuansa kaca untuk item/ubin | −29…−22 |
| `pop` | `note`, `dur`(.25) | letupan gelembung bulat (luncuran ke atas) | −27…−19 |
| `keytick` | `note`, `vel` | bunyi ketuk papan ketik yang kecil dan lembut | −29…−24 |
| `paper` | `dur` | gemerisik kertas yang lembut (3-4 semburan) | −30…−26 |

## Gerakan
| fx | Parameter | Suara | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(posisi titik paling keras 0–1), `q`(.8) | noise melalui band-pass yang meluncur = sapuan udara. Sapuan naik sebelum cut (puncak .8–.95), sapuan turun sesudahnya (puncak .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz atau nada), `dur`, `peak`, `vib` | luncuran tonal (riser berkilau, tarikan magnetis) | −34…−28 |

## Kedalaman (rendah, hangat; pertahankan ≥ ~90 Hz) — gunakan `"layer":"depth"`
| efek | Parameter | Suara | db |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | benturan bantal lembut, low-pass pada 260 Hz | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | bodi kayu bulat yang hangat | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | nada rendah yang mengembang perlahan (napas di bawah nada naik / logo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` atau `times[]`, `pool[]`, `dur`, `pan[]` | rangkaian bunyi tok | −37 |

## Generator (berkembang menjadi banyak suara)
| fx | Parameter | Penggunaan |
|----|-----------|-----|
| `typed` | `times[]` atau `t_start,t_end,count`, `pool[]` (catatan), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | satu kata yang diketik: detak lembut + detent "lock" yang meninggi & lonceng |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | satu kalimat yang diketik cepat; spasi menghasilkan detak yang lebih rendah dan tegas |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | bunyi klik yang melambat dan tepat berhenti di `end_t` (logo lock) |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; atau `voice:"tock"`, `base_note`, `rise` | satu detak setiap N % mengikuti kurva penghitung REAL: lajunya meningkat seiring batang bergerak makin cepat |

## Alas pad (`pad` tingkat teratas)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = titik envelope 0..1 per akor (akor crossfade); `level` = kurva swell keseluruhan (puncak saat transisi dan logo).
Palette `pad_db` mengatur seberapa keras bed dibandingkan dengan event (default −23).

# Konvensi Waktu
- `t` adalah linimasa video dalam detik. 1 frame pada 30 fps = 33 ms. Tempatkan hit pada frame kedatangan (±1 frame).
- Suara antisipasi (riser, reverse chord) dimulai 0.3–0.6 s sebelumnya dan BERAKHIR saat hit; gunakan `reverse:true` dengan `t` = waktu hit.
- Suara kunci/aksen setelah pengetikan boleh terdengar 20–40 ms setelah huruf terakhir secara sengaja.
- Beri jeda 5–40 ms pada suara-suara berlapis dari satu hit (detent → chord → sparkle) agar tidak melebur menjadi satu gumpalan.
