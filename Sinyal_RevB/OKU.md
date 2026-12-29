# EEM 3121 · Analog sinyal jeneratörü · Rev B

ZIP’in tamamını çıkar ve [Sinyal.kicad_pro](Sinyal/Sinyal.kicad_pro) dosyasını KiCad 9 ile aç. Şema, PCB, proje kuralları, yerel simgeler, ayak izleri ve yaklaşık 3B modeller birlikte gelir.

**İlk iş olarak [montaj kılavuzunun](pdf/Montaj.pdf) 3. sayfasını %100 ölçekte bas.** F1 yuvasını ve U4 modülünü kâğıt üzerinde dene. Kart 120 × 98 mm’dir. 120 mm kenarı 200 mm yönüne getirince 100 × 200 mm plakete sığar. Kısa kenarda toplam 2 mm pay kalır.

Fiziksel prototip kurulmadı. Sayısal kontroller temiz çıktı. Besleme açılışı, kullanılan sigorta ile adaptörün birlikte davranışı, çıkış gürültüsü ve 50 kHz dalga biçimleri gerçek devrede ölçülmeli.

## Rev A → Rev B

- Harici ±12 V girişi ve J1/J2 kaldırıldı. Panelde izole 12 V DC adaptör, 2,1 mm şase jakı ve DC120 anahtar kullanılır. KiCad numaralı referans istediği için giriş klemensinin referansı **J_IN1**, değeri **J_IN**. J_IN1 ve J7 için iki adet 2 pinli 5,08 mm klemens yeter.
- F1 için kapaklı 5 × 20 mm yuva ve 500 mA cam sigorta eklendi. F1’den sonra paralel UF5408 (D14), 100 µF / 25 V (C13) ve 2,2 µF / 25 V (C14) bulunur.
- U4, kart üzerindeki MORNSUN A1212S-2WR3 modülüdür. Giriş ve çıkış ortakları W6 ile birleştirilir. C15 ve C16 her çıkışa birer 1 µF / 25 V ekler. C1 ve C2 100 µF olarak kalır. TP1, TP2 ve TP3 sırasıyla +12 V, 0 V ve −12 V ölçüm noktalarıdır.
- R4’ün 1. ucu LIM’den tamponlu SQ’ya (U2A, pin 1) taşındı. R4 ve R5 yine 10 kΩ. Rev A ile ortak 139 elektriksel pedde, köprüler takılıyken tek bağlantı değişikliği budur.
- LM311 Schmitt, iki yönde altışar 1N4148, U2A tamponu, U2B integratörü, BC547 diferansiyel çifti ve U3 katları korundu. C12 her konumda bağlı. J3’ün dördüncü konumu boş kalır.
- Kart 100 × 86 mm’den 120 × 98 mm’ye çıktı. İzler yalnız B.Cu üzerinde. Sinyal 0,60 mm, besleme en az 0,80 mm, giriş 1,10 mm. Via yok. Rev A’daki ortak pedler küçültülmedi.
- Genel farklı ağ boşluğu 0,60 mm. Yalnız D1’in 2,54 mm aralıklı Ø1,95 mm pedleri arasında 0,59 mm kalır. Bu çift için özel kural var. Kartın mutlak alt sınırı 0,50 mm. Üst yüz izleri ile viaları engelleyen kurallar projeye eklendi.
- Yalıtımlı köprü sayısı 7’den 6’ya düştü. W1–W6 sırasıyla **11, 15, 9, 14, 7 ve 8 mm**. Bunlar delik merkezleri arasındaki düz mesafeler. İki uçta bükme ve lehim payı bırak. Altısını da tak.

## Besleme ve montaj

J_IN1’in parça yüzünde üstte kalan 1. ucu +12V_IN, alttaki 2. ucu GND_IN (şemada GND). Jakın artı ucundan DC120 üzerinden 1’e, eksi ucundan doğrudan 2’ye git. F1’in giriş ve çıkışını ayırmak için sigortadan sonraki hattın adı **+12V_F**. D14’ün katodu (bant, pin 1) +12V_F, anodu GND. Böylece doğru polaritede akım seri bir diyottan geçmez. Ters polaritede D14 iletime geçer. F1’in açılması adaptörün sağlayabildiği hata akımına ve sigortanın açma eğrisine bağlı. Akımı sınırlayan veya kesip tekrar deneyen bir adaptörde sigorta açmayabilir. Polariteyi bağlamadan önce ölç. Ters bağlama deneyi yapma.

**F1 ölçüsü varsayıldı.** Yuva için 22,00 mm bacak aralığı, Ø2,00 mm delik, Ø5,00 mm ped ve 27,8 × 11 mm gövde alanı kullanıldı. 5 × 20 mm cam sigortanın ölçüsüdür. [BLX-A örnek mekanik çizimi](https://resource.selittel.com/pdf/product/BLX-A.pdf) eldeki yuvanın ölçülerini garanti etmez. Gerçek parçada bacak merkezlerini, yassı pimlerin kesitini ve kapak boşluğunu kontrol et. Uymuyorsa transferden önce F1’i ve bağlı yolları düzelt.

### U4 bacakları

[MORNSUN üretici veri sayfasının](https://www.mornsun-power.com/public/uploads/pdf/A_S-2WR3.pdf) çift çıkışlı sürüm için verdiği sıra, ilettiğin kütüphane sırasıyla aynı. Üstten bakıldığında pin 1 solda, bacaklar üst kenara yakın.

| Pin | İşlev | Kart bağlantısı |
|---|---|---|
| 1 | VIN | +12V_F |
| 2 | GND | GND, adaptör eksisi |
| 3 | Yok | Delik açılmaz |
| 4 | −VO | −12 V, TP3 |
| 5 | 0V | GND_3, W6 üzerinden GND ve TP2 |
| 6 | +VO | +12 V, TP1 |

2,54 mm adım ve Ø1,00 mm delik kullanıldı. 2 ile 4 arası 5,08 mm. 19,65 × 7,05 mm gövdenin altında kendi pin çıkışları dışında yol geçmez. Modülün üstünü açık bırak. W6 takılınca kartın giriş ve çıkış tarafları tek ortak toprak kullanır. Adaptörün çıkışı izole olmalı.

Üreticinin Şekil 3 ve Tablo 1 değerleri C14, C15 ve C16’dır. Giriş toplamı 102,2 µF. Çıkış başına C1 veya C2 ile üç yerel seramik de sayıldığında yaklaşık 101,3 µF vardır. Üretici tam yükte 220 µF sınırı verir ve büyük kapasitelerin kalkışı etkileyebileceğini belirtir. Gerçek yükle birkaç soğuk açılış ölç. C2 ve C16’nın artı uçları 0 V’ta, eksi uçları −12 V’tadır.

12 V girişin çalışma aralığı 10,8–13,2 V. Çıkış regülesizdir. Her çıkış için belirtilen yük aralığı 8–83 mA, toplam güç 2 W. U1–U3 soketleri boşken iki hattı ayrı ayrı yüklemek için TP1–TP2 ve TP3–TP2 arasına geçici birer 1 kΩ / 0,5 W direnç bağla. 12 V’ta her biri yaklaşık 12 mA çeker. Akım sınırlı 12 V ile TP2’ye göre gerilimleri ölç. Gücü kesip kondansatörler boşalınca geçici dirençleri çıkar ve entegreleri tak. Normal yükte iki gerilimi tekrar ölç. D1 yalnız pozitif hattı izler.

### Parça uyumu ve panel

- Q1/Q2 BC547, üstten alta C-B-E. Düz yüz sola bakar. RV1/RV2 3296W, düz sıra 2,54 mm. Polyester ve 100 nF seramikler 5,00 mm adımlı.
- C1, C2 ve C13 Ø6 × 12 mm. C14–C16 için Ø5 × 11 mm ve 2,50 mm adım ayrıldı. Rev A şeması ve malzeme listesinde takılı 10 µF yoktu. Stoktaki 10 µF / Ø5 × 11 mm parçalar bu sürümde kullanılmıyor. 1 µF / 50 V parçaların tipi ve ölçüsü uygunsa C15/C16’da kullanılabilir. C14 için gereken 2,2 µF stok listesinde görünmüyor.
- J3–J6 doğrudan kablo lehim noktaları. J3 için dört konum, J5 için üç konum sağlayan kutbu ölçerek bul. Frekans potunun iki 50 kΩ kanalı seri reosta şeklinde bağlanır. J3 ve J4 kabloları kısa olmalı. Tam kablo sırası [montaj kılavuzunun](pdf/Montaj.pdf) 2. sayfasında.
- J7’nin üst vidası OUT, alt vidası 0 V. BNC merkezini OUT’a, ekranı 0 V’a bağla. U3B kazancı 2,2. R19 ve R20 paraleli 50 Ω seri direnç verir. Ölçüm için yüksek empedanslı osiloskop girişi (1 MΩ) kullan.

## R4 neden SQ’ya taşındı?

[ngspice karşılaştırması](Model/R4_AB.csv) 30 koşul içerir. Her çiftte yalnız R4’ün sinyal kaynağı değişti. SQ’nun sıfırın üzerinde kaldığı süreyi ve frekansın besleme değişimine duyarlılığını karşılaştırdım. Besleme sütunları, ±11,4 V ve ±12,6 V’ta bulunan frekans farkının mutlak değerinin nominal ±12 V frekansına oranıdır. Nominal sıcaklık 25 °C.

| Etkin C ve seri pot | LIM ile görev oranı | SQ ile görev oranı | LIM besleme etkisi | SQ besleme etkisi |
|---|---:|---:|---:|---:|
| 471 nF · 50,2 kΩ | %50,8656 | %50,7742 | %0,1760 | %0,0171 |
| 48 nF · 1,6 kΩ | %50,8646 | %50,7735 | %0,1592 | %0,0012 |
| 1 nF · 880 Ω | %50,8107 | %50,7280 | %0,2400 | %0,0933 |

SQ seçimi üç noktada da görev oranını %50’ye biraz yaklaştırdı ve beslemeye duyarlılığı azalttı. Tampon, R4’ün değişken akımını doğrudan diyot zincirinden çekmesini önlüyor. 1 nF ve 880 Ω ile 10–45 °C uçları arasındaki göreli frekans farkı da %0,5997’den %0,5485’e düştü. **Tepe simetrisi her durumda iyileşmedi.** Aynı yüksek frekans ayarında mutlak tepe farkı 116,7 mV’tan yaklaşık 119,0 mV’a çıktı. Bu seçimde görev oranını ve frekans duyarlılığını esas aldım. Aynı pot ayarında 50,024 kHz yerine 49,475 kHz elde edildiği için 50 kHz’e yeniden ayar gerekir.

## Çıkış modeli

[model.csv](Model/model.csv) dört kademenin pot sınırlarını ve hedef uçlarda üç ayrı dalga seçimini içerir. Frekans son beş tam SQ döneminden, genlik aynı sürede J7’deki en yüksek ve en düşük gerilim farkından hesaplandı. İlk sekiz satırda her kademenin potu iki uç konumda hesaplandı. Hedefler bu ayar aralığının içindedir.

| Hedef ve toplam pot | Kare | Üçgen | Sinüs |
|---|---:|---:|---:|
| 10 Hz · 471 nF · 49,48 kΩ | 9,9995 Hz · 17,01 Vpp | 10,0006 Hz · 16,90 Vpp | 10,0003 Hz · 16,48 Vpp |
| 50 kHz · 1 nF · 827 Ω | 49,994 kHz · 16,89 Vpp | 50,003 kHz · 18,19 Vpp | 50,004 kHz · 16,85 Vpp |

Genlik tam açık, yük 1 MΩ, RV1 etkin 950 Ω, RV2 ortada. TL082 için sonlu bant genişliği ve değişim hızı, LM311 için gecikmeli açık kolektör modeli kullanıldı. [Model](Model/) klasöründeki .cir dosyaları ngspice ile ayrı ayrı çalıştırılabilir. R4_ ile başlayan dosyalar iki bağlantının nominal örnekleridir. Diğerleri son devreyi gösterir.

U4’ün çıkışları kararlı durum DC kaynaklarıyla temsil edildi. Anahtarlama gürültüsü, yük regülasyonu, korumanın hata davranışı, gerçek kablo ve eleman toleransları modellenmedi. Sayılar ölçüm ya da garanti değildir. Özellikle 50 kHz’de sinüs biçimini ve yüksek genlikte kırpılmayı osiloskopta denetle.

## Üretim dosyaları ve kontroller

- [Alt bakır kalıbı](pdf/Transfer_1_1.pdf) A4 boyutunda, aynalamasızdır. Lazer yazıcıda %100 gerçek boyutta, sayfaya sığdırma ve aynalama kapalı bas. Cetvel çizgisi tam 100 mm olmalı. Tonerli yüzü bakıra yatır. Yalnız köşe işaretleri arasındaki alanı aktar.
- [Şema](pdf/Sema.pdf) A3 boyutunda. [Kart görünümü](Kart.png) parça yönlerini gösteren 3B önizlemedir. Yeşil maske ve beyaz yazılar transfer kalıbında bulunmaz.
- [Malzeme listesi](Malzeme_Listesi.csv), [ağlar](Baglantilar.csv) ve [delikler](Delikler.csv) noktalı virgülle ayrılmış UTF-8 dosyalardır. Delik merkezlerinin başlangıcı parça yüzünden bakınca sol üst köşedir. X sağa, Y aşağı artar.
- [ERC](Kontrol/ERC.txt) ve [DRC](Kontrol/DRC.txt) KiCad 9.0.7 ile çalıştırıldı. Şema–PCB uyuşmazlığı, hata, uyarı ve bağlantısız ped sayısı sıfır. U1.5 ve U1.6 kasıtlı boş. [Revizyon karşılaştırması](Kontrol/RevA_RevB.txt) ve [transfer kontrolü](Kontrol/Transfer.txt) ayrıca verildi.
- Delikli elemanların pedleri KiCad’de iki bakır katmanında görünebilir. Üretim yalnız B.Cu’dan yapılır. W elemanlarında besleme devamını ERC’ye tanıtmak için birer uç güç çıkışı olarak tanımlıdır.

## Teknik kaynaklar

- [MORNSUN A_S-2WR3 serisi · A1212S-2WR3 satırı, Şekil 3, Tablo 1 ve çift çıkışlı üst görünüş](https://www.mornsun-power.com/public/uploads/pdf/A_S-2WR3.pdf)
- [Vishay UF5408 · gövde ve katot bandı](https://www.vishay.com/docs/88756/uf5400.pdf)
- [Texas Instruments LM311](https://www.ti.com/lit/ds/symlink/lm311.pdf) ve [TL082](https://www.ti.com/lit/ds/symlink/tl082.pdf)
- [onsemi BC547](https://www.onsemi.com/pdf/datasheet/bc546-d.pdf) ve [Bourns 3296W](https://www.bourns.com/docs/product-datasheets/3296.pdf)
