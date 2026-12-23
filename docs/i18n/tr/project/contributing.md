
# Resolui'ye Katkıda Bulunma

Videonun görüntüsü kadar iyi ses vermesine yardımcı olduğunuz için teşekkürler. Başlangıç için katkı önerileri:

| Katkı | Nerede |
|---|---|
| Yeni bir **kimlik paleti** (örn. `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + `resolui/references/identity-recipes.md` içinde bir satır |
| Yeni bir **ses** (ses kaynağı) | `resolui/scripts/soundkit/voices.py` + `render.py` içinde yönlendirme + `event-catalog.md` içinde bir kayıt |
| Bir **uygulamalı örnek** (başka bir sessiz video → olaylar → sonuç) | `examples/<name>/` (kaynak, sonuç, `events.json`, `sound_map.md`) — yalnızca sahibi olduğunuz veya paylaşma izniniz bulunan medyalar |
| **Çeviri** | `tools/readme_strings.py` içine bir blok ekleyin, `python tools/build_readmes.py` komutunu çalıştırın |
| Röportaj soruları / metaforlar | `resolui/references/interview-question-bank.md` |
| Hata bildirimleri, zamanlama/ses yüksekliği sorunları | şablonu kullanarak bir sorun açın |

## Kurulum
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# Temel kurallar
1. **Her şey prosedürel kalır** — örnek yok, üçüncü taraf ses yok. Depoyu lisans açısından temiz tutun.
2. **Varsayılan olarak yumuşak.** Yeni seslerin saldırı süresi ≥ 1 ms olmalı, alçak geçiren filtreden geçirilmeli (< ~9 kHz) ve 4–12 kHz bandında düşük seviyede kalmalı.
3. **Ölçün.** Değiştirdiğiniz tüm örneklerde `verify.py` çalıştırın; ses yüksekliği / bayrakları PR'a yapıştırın.
4. **Belgeler kodu izler.** Etkinlik türleri veya alanlar eklediğinizde `SKILL.md` / `event-catalog.md` dosyalarını güncelleyin.
5. **Asla gizli bilgileri commit etmeyin** (token'lar, anahtarlar). Özel medya eklemeyin.
6. PR'ları odaklı tutun; yeni tariflerde *videonun ne yaptığını* ve *sesin ne yaptığını* açıklayın.

Katkıda bulunarak çalışmanızın MIT lisansı altında yayımlanmasını kabul etmiş olursunuz.
