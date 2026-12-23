
# Etkinlik kataloğu (`scripts/soundkit/render.py`)

Tüm etkinlikler: `{"t": seconds, "fx": "...", "db": level, ...}`. Yaygın isteğe bağlı alanlar:
`pan` (−1 sol … +1 sağ, ya da sesin uzunluğu boyunca taramak için `[from,to]`) · `rv` uzun yankı gönderimi (0–1) ·
`rs` kısa oda gönderimi (0–1) · `layer` `"main"|"depth"` · `reverse:true` (ses zaman içinde tersten çalınır ve `t` noktasında **biter**) ·
`skip:true` · `_c` yorumu · nota adları bilimsel perde gösterimindedir (`D5`, `F#4`, `Bb3`) veya ham Hz değeridir.
Palet `transpose` tüm nota adlarını (ve `gliss` içindeki Hz değerlerini) birlikte taşır.

## Perdeli / dokunsal (ana katman)
| fx | Parametreler | Ses | Tipik db |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | yumuşak hassas dişli tıkırtısı: ahşap vuruş + akortlu çınlama + hava | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | cam çan, stereo mikro detone | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | bir araya getirilmiş birkaç çan (kabarmalı, `reverse` olduğunda ters yönde parıltı) | −29…−22 |
| `plink` | `note`, `dur`(.7) | öğeler/karo için kısa, camımsı pluk | −29…−22 |
| `pop` | `note`, `dur`(.25) | yuvarlak baloncuk patlaması (yukarı doğru kayma) | −27…−19 |
| `keytick` | `note`, `vel` | küçük, yumuşak klavye tıkırtısı | −29…−24 |
| `paper` | `dur` | yumuşak kâğıt hışırtısı (3-4 patlama) | −30…−26 |

## Hareket
| fx | Parametreler | Ses | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(0–1 en yüksek noktanın konumu), `q`(.8) | kayan bir bant geçiren filtreden geçen gürültü = hava süpürmesi. Bir kesimden önce yukarı süpürme (tepe .8–.95), sonrasında aşağı süpürme (tepe .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz veya nota), `dur`, `peak`, `vib` | tonal kayma (parıltılı yükseliş, manyetik çekim) | −34…−28 |

## Derinlik (düşük, sıcak; ≥ ~90 Hz değerini koruyun) — `"layer":"depth"`
| fx | Parametreler | Ses | db |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | yumuşak yastık darbesi, 260 Hz'de alçak geçiren filtre uygulanmış | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | sıcak, yuvarlak ahşap gövde | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | yavaşça yükselen alçak ton (yükseliş / logo altında nefes) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` or `times[]`, `pool[]`, `dur`, `pan[]` | art arda gelen tıkırtılar | −37 |

## Üreteçler (çok sayıda ses oluşturacak şekilde genişletin)
| fx | Parametreler | Kullanım |
|----|-----------|-----|
| `typed` | `times[]` veya `t_start,t_end,count`, `pool[]` (notlar), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | yazılan tek bir sözcük: yumuşak tıklar + yükselen "kilit" mandalı ve zil |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | hızlı yazılmış bir cümle; boşluklarda daha pes, daha tok bir tık duyulur |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | yavaşlayıp tam `end_t` (logo kilidi) üzerinde son bulan tıklar |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; veya `voice:"tock"`, `base_note`, `rise` | GERÇEK sayaç eğrisini izleyerek her N % için bir tık: çubuk hızlandıkça hızlanır |

## Ped yatak (üst düzey `pad`)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = akor başına 0..1 zarf noktaları (akorlar çapraz geçiş yapar); `level` = genel yükselme eğrisi (geçişlerde ve logoda zirve).
Palette `pad_db`, fonun olaylara kıyasla ses düzeyini belirler (varsayılan −23).

# Zamanlama kuralları
- `t`, saniye cinsinden video zaman çizelgesidir. 30 fps'de 1 kare = 33 ms. Darbeleri varış karesine denk getirin (±1 kare).
- Beklenti sesleri (yükselen ses, ters çevrilmiş akor) 0.3–0.6 s önce başlar ve darbe anında BİTER; `reverse:true` ile `t` = darbe zamanını kullanın.
- Yazma işleminden sonraki kilit/aksan sesleri, son harfi bilerek 20–40 ms gecikmeyle takip edebilir.
- Tek bir darbeye ait katmanlı sesleri 5–40 ms aralıklarla kademelendirin (detent → akor → ışıltı); böylece tek bir ses yığınına dönüşmezler.
