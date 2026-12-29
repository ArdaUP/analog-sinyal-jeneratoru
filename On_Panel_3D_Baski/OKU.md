# EEM 3121 · RevB ön paneli

![Ön panelin önden görünüşü](Onizleme.png)

RevB montaj görselindeki mavi levha, **224 × 51 × 2,2 mm**. Köşeler R4. Yazılı modelde çizgi ve yazılar 0,4 mm kabartmalı, toplam yükseklik 2,6 mm. Ayaklar, vidalar, düğmeler ve elektrik parçaları ayrıca takılır.

## Önce delikleri dene

1. **01_Delik_Prova.stl** dosyasını %100 ölçekte, panelde kullanacağın filament ve ayarlarla bas. 132 × 31 mm parçaya elemanları tek tek tak. F frekansı, K kademeyi, D dalgayı, G genliği gösterir. Deliklerin aralığı bu küçük parçada daraltıldı.
2. Jak ve anahtarın ön çerçevesi panelin üstünde kalmalı. Tırnaklar arka tarafta kilitlenmeli. **DC120 için 21 mm ön çerçevenin boyuysa** gövdenin sert kısmını yeniden ölç ve tam panelden önce ayarı değiştir.
3. **BNC ölçüsü bilinmiyor.** Varsayılan Ø14 mm delikte soketin omzu ve somunun altındaki pul çevreye sağlam oturmalı. Boşluk fazlaysa **05_BNC_Prova.stl** dosyasını bas. 92 × 25 mm şablonda Ø10, 11, 12, 13 ve 14 mm delikler var. Dişlerin zorlanmadan geçtiği ve pulun çevreye bastığı en küçük deliği seç.
4. Değişiklik gerekiyorsa **Olcu_Ayarla.html** dosyasını tarayıcıda aç. İnternet gerekmez. BNC şablonundan seçtiğin numarayı tıklarsan o çap korunur ve ek pay sıfırlanır. Diğer parçalarda ham ölçüyü gir. Sağdaki STL değerini kontrol edip yeni dosyayı indir. İlk dosyalar değişmez.

## Basılacak modeli seç

| Dosya | Kullanım |
|---|---|
| 02_On_Panel_Yazili.stl | Görseldeki gibi kabartmalı yazılar, skala ve dalga işaretleri |
| 03_On_Panel_Duz.stl | Aynı delikler, düz yüzey |
| 04_On_Panel_Yazili_45deg.stl | 02 ile aynı boyut, tablaya 45° dönük. Yaklaşık 191,2 × 191,2 mm alan gerekir. |

Düz arka yüzü tablaya koy, yazılar yukarı baksın. Birim mm, ölçek %100, destek kapalı. Otomatik boyutlandırma kullanma. 45° modelde otomatik yerleşim açıyı değiştirirse yönü tekrar ayarla. Kenar şeridi için gereken alanı kontrol et.

0,4 mm nozül ve 0,2 mm katmanla başlayabilirsin. STL renk içermez. Görseldeki gibi lacivert gövde ve açık renk yazılar için ilk katman dahil tüm katmanlar 0,2 mm ise **11. katman bitince, 12. katman başlamadan** filamenti değiştir. Katman kalınlığını değiştirirsen dilimleyicide yalnız kabartmanın başladığı ilk katmanı seç.

## Hazır dosyalardaki ölçüler

Ön yüzden bakarken X soldan, Y alttan ölçülür. Ana deliklerin hepsi Y = 25,5 mm hattında. Tüm değerler mm. Dikdörtgenler en × boy şeklinde ve uzun kenarları dik. Jak istenirse ayar sayfasında 90° döndürülebilir.

| Parça | X | Gövde veya diş | Toplam ek pay | STL açıklığı |
|---|---:|---:|---:|---:|
| DC jak | 18 | 9 × 11 | Her ölçüye 0,3 | 9,3 × 11,3 |
| DC120 | 40 | 11,5 × 21 | Her ölçüye 0,3 | 11,8 × 21,3 |
| Frekans potu | 72 | Ø7,5 | 0,4 | Ø7,9 |
| Kademe komütatörü | 109 | Ø7 | 0,4 | Ø7,4 |
| Dalga komütatörü | 146 | Ø7 | 0,4 | Ø7,4 |
| Genlik potu | 181 | Ø7,5 | 0,4 | Ø7,9 |
| BNC | 208 | Ø12,7 varsayımı | 1,3 | Ø14 |
| 4 köşe vidası | 5 ve 219 | M3 varsayımı | 0,4 | Ø3,4 |

Köşe delikleri Y = 5,5 ve 45,5 mm. Ayak merkezleri arası 214 × 40 mm. Köşe vidaları için havşa yok. Deliklerin tablaya bakan ağızlarında ilk katmanın taşmasına karşı 0,2 mm pah var. Ölçüler deliğin düz kısmına aittir.

Pot ve komütatörlerde dişli boynun dış çapını esas aldım. Dönmeyi önleyen yan pimlerin konumu bilinmediği için ilave pim deliği yok. Parçada pim varsa yerini sıkmadan önce işaretle. Düğmelerin başlangıç konumunu ve anahtar kademelerini baskıdaki işaretlerle karşılaştır.

BNC için farklı gövde ve somun ölçüleri bulunur. 12,7 mm yalnızca bir başlangıç varsayımıdır. [Amphenol RF BNC şase soketi çizimleri](https://www.amphenolrf.com/assets/file/4065861574#page=115)

## Dijital kontrol

Beş STL de tek parça ve kapalı. Kesitlerden açıklık boyutları ve merkezleri kontrol edildi. Bambu Studio’da A1, 0,4 mm nozül, 0,20 mm Standard ve PLA Basic profiliyle beşi de uyarısız dilimlendi. Fiziksel baskı ve gerçek parçalarla uyum testi yapılmadı.
