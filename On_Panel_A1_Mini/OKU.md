# RevB ön paneli · Bambu Lab A1 mini

![174 mm ön panel](Onizleme.png)

**On_Panel_A1_Mini.3mf** dosyasını Bambu Studio’da proje olarak aç. 174 × 51 mm yazılı panel, 180 × 180 mm tablada ortalıdır. X yönünde solda ve sağda 3 mm boşluk kalır. Ölçeği **%100** tut. Düz arka yüz altta, yazılar üstte olmalı.

Projede 0,4 mm nozül, Bambu PLA Basic, dokulu PEI tabla, 0,20 mm katman ve Arachne duvar ayarı seçili. Destek ve kenar şeridi kapalı. Baskıdan önce kendi tabla, nozül ve filamentini kontrol edip dilimle. Dosya tek renk için hazırlandı. Lacivert üzerine açık renk yazı için istersen 11. katman bittikten sonra, 12. katmana geçerken filament değiştir. Bu katman numarası ilk katman dahil 0,20 mm için geçerlidir.

## Ölçüler

En 224 mm’den 174 mm’ye indi. Parçaların merkezleri ve yazılar yeniden yerleştirildi. Yükseklik 51 mm, kalınlık 2,2 mm, kabartma 0,4 mm. Köşeler R4. Delikler ve tabla tarafındaki 0,2 mm pahlar önceki modelle aynı.

| Parça | Soldan merkez (mm) | Toleranslı açıklık (mm) |
|---|---:|---:|
| DC jak | 12,5 | 9,3 × 11,3 |
| DC120 | 29,5 | 11,8 × 21,3 |
| Frekans potu | 53 | Ø7,9 |
| Kademe komütatörü | 80 | Ø7,4 |
| Dalga komütatörü | 108,5 | Ø7,4 |
| Genlik potu | 135,5 | Ø7,9 |
| BNC | 160,5 | Ø14 |
| Dört M3 vidası | 5 ve 169 | Ø3,4 |

Yedi ana delik alttan 25,5 mm’de. Vida delikleri alttan 5,5 ve 45,5 mm’de. **Ayak merkezleri 164 × 40 mm** aralıkla yerleştirilmeli. Eski paneldeki 214 mm yatay aralık değişti. Ayaklar ve elektrik parçaları baskıya dahil değil.

## Prova ve diğer dosyalar

- **01_Delik_Prova.stl** ile parçaları tek tek dene. Önceki provayı bastıysan yeniden basman gerekmez. Jak ve DC120 çerçevelerinin panele bastığını ve tırnakların oturduğunu kontrol et. Pot ve komütatörlerin varsa yan pimleri için açıklık eklenmedi.
- **05_BNC_Prova.stl** üzerinde Ø10, 11, 12, 13 ve 14 mm delikler var. BNC’de Ø12,7 mm gövde varsayımı ve 1,3 mm ek pay kullanıldı. Gövdeyi deneyip pulun deliği çevrelediğini kontrol et.
- **Olcu_Ayarla_A1_Mini.html** ile 174 mm panelin deliklerini değiştirebilir, BNC şablonunda oturan numarayı seçip yeni STL indirebilirsin. Değişiklikler yalnız yeni STL’ye uygulanır. 3MF başlangıç ölçülerini korur.
- **02_A1_Mini_Yazili.stl** hazır projeyle aynı yazılı panel. **03_A1_Mini_Duz.stl** yazısız sürüm. **04_A1_Mini_Yazili_45deg.stl** aynı yazılı panelin 45° dönük hâli. Ek tabla payı istersen bu son modeli kullan. Yaklaşık 155,8 × 155,8 mm yer kaplar.

## Kontrol

11 açıklık eski modelle kesit ve ağız geometrileri üzerinden karşılaştırıldı. Önceki montaj görselinin eleman boyutlarıyla dört düğme arasında en az 7,4 mm kalıyor. Gerçek parçalarla fiziksel prova yapılmadı. Özellikle iki komütatörün merkezleri arasındaki 28,5 mm’ye gövdelerin ve bağlantı uçlarının sığdığını kontrol et.

Beş STL ve yeniden açılan 3MF, A1 mini profilinde uyarısız dilimlendi. Hazır projenin tahmini 36 dakika ve 18,6 g PLA. Baskı süresi ve tüketim seçilen ayarlara göre değişir.
