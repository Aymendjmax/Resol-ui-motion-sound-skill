
# Craft: istemciyi anlama ve sesi tamamlama

Bunu görüşmeden önce ve teslimattan önce tekrar okuyun. Köşeli parantez içindeki sayılar `sources.md`'e işaret eder.
Numara içermeyen satırlar Resolui'nin kendi çalışma uygulamasıdır.

## 1. İstemciyi anlayın

Belirsiz bir brief, yaratıcı özgürlük demek değildir [2]. Bir ses seçmeden önce müşterinin aslında ne istediğini öğrenin.

**Öğrenin (önce videodan, sonra yalnızca eksik kalanları sorun; en fazla 3 soru):**
- Öz: Ürün tek cümleyle ne hakkında? [1]
- Duygu: İzleyici ne hissetmeli? [1]
- Estetik: Görüntüyle hangi sesler uyumlu olur (çizgi film, minimalist, teknik)? [1][2]
- Sesin rolü: İçeriği ses mi taşıyor, yoksa müziği ve konuşmayı mı destekliyor? [2]
- Hedef: Nerede ve hangi hoparlörlerde oynatılacak? [1][3]
- Referanslar: Varsa, 2-3 tane; her birinde neyi beğendiklerini de sorun [3].

**Kelimeler yetmediğinde:** En önemli 3-4 saniyeyi birbirinden belirgin şekilde farklı iki yaklaşımla hazırlayın ve
müşterinin seçim yapmasını sağlayın. Görüntü üzerinde farklı stilleri denemek, ortak bir stil kılavuzu oluşturmanın yoludur [2].

**Kelime seçimine değil, geri bildirimin özüne odaklanın.** "Fazla çocukça" ifadesi anlatım biçimi ve parlaklıkla ilgilidir; "boş" ifadesi derinlikle ya da yoğunlukla ilgili olabilir. Her versiyonda tek bir şeyi değiştirin ve neyi değiştirdiğinizi belirtin.

Belirsizlik varsa, uzun bir render almadan önce brief'i **kısa bir paragrafla yeniden ifade edin**.

## 2. Bu belirli videonun sesine hâkim olun

**Kilit anı bulun.** Yerine oturması gereken tek bir ana karar verin (logo, sonuç, ana eylem). Diğer tüm sesler
onun altında kalmalı.

**Sessizlik tasarımın bir parçasıdır** [1]. Sesi ölçülü kullanın [1]. Görsel stil, çalışmanın ne kadar ayrıntıya
ihtiyaç duyduğunu belirler: sade ve minimal görüntüler seyrek bir ses bandı gerektirir; fazla ayrıntı ise ses
maskelemesine yol açar [2]. Müziğin zaten bastıracağı sesleri kullanmayın [2].

**Bir hareketi, harekete benzer biçimde seslendirin.** Geçiş; derinlik ve hareket hissi vermeli, yanından
geçen bir şeyinki gibi bir zarfı olmalı; ileri ve geri hareketler birbirinden ayırt edilebilmelidir [1].

**Tekrara dayanıklı olsun.** Tekrarlanan sesler kulağı yormamalı [1]. Hızlı yazma sırasında her tuş sesini
biraz kısın [1].

**Senkronizasyon.** İzleyiciler erken gelen sesi, geç gelenden daha çabuk fark eder: yayın testlerinde algılama
eşiği yaklaşık 45 ms erken ve 125 ms geç; kabul edilebilirlik eşiği ise 90 ms erken ve 185 ms geç olarak
belirlendi [4]. Bunlar yayın sınırlarıdır, tasarım hedefi değil. Varış karesini hedefleyin, kaymaları +/-50 ms
içinde tutun ve emin olmadığınızda erken yerine bir kare geç kalın. Küçük kaymalar bir etkileşimin nasıl
hissedildiğini değiştirebilir; bu yüzden deneyin [1].

**Küçük hoparlörler.** Telefon hoparlörleri düşük frekansları iyi veremez; bu nedenle duyulamayan frekansları
filtreleyin ve hedef cihazda test edin [1].

**Ses yüksekliği.** Varsayılan değer (-16.5 LUFS, -1.5 dBTP), kısa biçimli çevrimiçi içerikler için verilen
-1 dBTP ile en fazla -16 LUFS değerlerine yakındır [5]. Platform veya müşteri belirtimleri her zaman önceliklidir.

**Üst düzey kalite, ölçülülük demektir.** Daha az olay ve kontrollü ses kuyrukları kullanın. Uzun bir yankı,
yalnızca kuyruk bir sonraki olaydan önce sönmüşse önemli bir anda uygundur.

## 3. Teslimattan önce öz değerlendirme
- Her ses, "ekranda buna ne sebep oldu?" sorusunu yanıtlar.
- Kahraman anı, göze batmadan açıkça en güçlü andır.
- Herhangi bir katmanı sessize almak bir şeylerin kaybolmasına yol açar; aksi durumda o katmanı silin.
- Kuyruklar sonraki olayı belirsizleştirmez.
- Art arda üç kez dinlendiğinde hiçbir şey sert gelmez (kullanıcıdan kontrol etmesini isteyin: ölçümü siz yaparsınız, dinleyen onlardır).
- Seviyeler ve ofsetler `verify.py` koşulunu karşılar.

Bunları kesinleştirmeden önce müşteriden tekrarlanan arayüz veya bildirim seslerini bir süre kullanmasını isteyin [1].
