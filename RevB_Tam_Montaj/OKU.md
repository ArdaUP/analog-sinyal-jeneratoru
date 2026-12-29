# Rev B • Kart ve panel montajı

**Hızlı başlangıç** — ZIP’i bir klasöre çıkar. [Montaj_3D.html](Montaj_3D.html) dosyasını güncel Edge veya Chrome ile aç. Dosya yerel çalışır ve internet bağlantısı gerektirmez.

- **Kablolar** listesinden bir grup seç. Tek bir bağlantıya tıkladığında uçlar sarı noktalarla işaretlenir. **Diğer yüzü göster** ile seçimini koruyarak arkasını görebilirsin.
- **Panel arkası** ile bütün panel uçlarını gör. **Ön yüzü gizle** panel sacını ve düğmeleri kaldırır. Fareyle sürükleyerek döndür, tekerlekle yakınlaş ve sağ tuşla kaydır.
- **Kart parçaları** sekmesinde bir referans seç. Örneğin D14’ü seçince diyotun konumu ve bant yönü gösterilir. Yön açıklamaları kartın parça yüzü yukarıda, J3 üstte ve J_IN1 soldayken geçerlidir.
- [Tam_Montaj.kicad_pcb](Tam_Montaj.kicad_pcb) dosyasını KiCad PCB Düzenleyici’de aç ve **Alt + 3** tuşlarına bas. KiCad ilk açılışta karta odaklanabilir. Paneli görmek için fare tekerleğiyle birkaç kademe uzaklaş ve görünümü yukarı kaydır. 3D klasörünü kartın yanında tut.
- [Tam_Montaj.glb](Tam_Montaj.glb) bağımsız 3B modeldir. [Tam_Montaj.png](Tam_Montaj.png) KiCad önizlemesidir. [Panel_Baglantilari.csv](Panel_Baglantilari.csv) 20 tel ve kısa köprü bağlantısını listeler.

## Lehimden önce

Bu açık montajda panel kartın yanına yatırıldı. Panel şekli, yükseklikler, tel uzunlukları ve bacak yerleri örnektir. Kesim ve delik şablonu olarak kullanma. Harici adaptör ile BNC’ye sonradan takılan ölçüm kablosu gösterilmedi. 12 V giriş jakı ve BNC şase soketi gösterildi.

- **Frekans** — A ve B, çift 50 kΩ potun iki kanalı. Her kanalda sürgüyü CCW dış ucuna köprüle. A’nın CW ucu B’nin CCW ucuna bağlanır. J4.1 A’nın CCW ucuna, J4.2 B’nin CW ucuna gider. Karttan ayırıp ölçtüğünde toplam direnç saat yönünde azalmalı.
- **Kademe** — J3.1 ortak uca gider. J3.2, J3.3 ve J3.4 sırasıyla 470 nF, 47 nF ve 4,7 nF kontaklarıdır. Dördüncü konum açık kalır. C12 sürekli bağlıdır.
- **Dalga ve genlik** — J5.1 kare, J5.2 üçgen, J5.3 sinüs. Komütatörün ortak ucu doğrudan 10 kΩ genlik potunun CW ucuna gider. CCW ucu J6.1’e ve sürgü J6.2’ye gider.
- **Çıkış** — J7.2 üst vida BNC merkezine, J7.1 alt vida koaksiyel ekrana ve BNC gövdesine gider. Tek tel seçildiğinde dış kılıf gizlenir. Kablo içinde gösterilen iki yol merkez ve ekran bağlantılarını temsil eder.
- **Güç** — Jak artısı DC120 anahtar üzerinden J_IN1.1 üst vidaya, eksi uç J_IN1.2 alt vidaya gider. Jakın anahtarlı üçüncü ucunu boş bırak. Polariteyi bağlamadan önce kontrol et.

**Modellerdeki uç yerlerini fiziksel parçaya doğrudan kopyalama.** Gücü kesip multimetreyle komütatörlerde aynı kutbun ortak ucunu ve hangi konumda hangi kontakla birleştiğini bul. Kullanılmayan kutupları boş bırak. Pota mil tarafından bakarken CW saat yönündeki, CCW saat yönünün tersindeki son konumda sürgüye değen dış uçtur. Renkler telleri takip etmeyi kolaylaştırır.

## Üretim kopyası

Bu ayrı KiCad kartında panel, kablolar ve lehim görselleri H1’e bağlı ek 3B modellerdir. H1’i taşırsan panel de hareket eder. Karttaki gerçek pad, iz ve delik koordinatları Rev B ile aynıdır. PCB üretimi ve devre düzenlemeleri için orijinal Sinyal_RevB projesini kullan. Bu klasör 3B montajı incelemek içindir.
