# Analog Sinyal Jeneratörü

LM311, TL082 ve BC547 ile kurulmuş sinüs, üçgen ve kare dalga üreteci. Hazır sinyal üreteci entegresi kullanılmadı.

![Kart ve ön panelin 3D montajı](RevB_Tam_Montaj/Tam_Montaj.png)

| Özellik | Değer |
|---|---|
| Dalga şekilleri | Sinüs, üçgen, kare |
| Frekans | 10 Hz – 50 kHz, 4 kademe + ince ayar (tasarım) |
| Çıkış | Yaklaşık 17 Vpp, 50 Ω çıkış direnci (simülasyon) |
| Besleme | 12 V DC, kart üzerinde ±12 V'a çevrilir |
| Kart | 120 × 98 mm, tek yüzlü, KiCad 9 |

[Çalışma ilkesi](#nasıl-çalışıyor) · [Simülasyon](#simülasyon-sonuçları) · [Gerçek devre](#gerçek-devrenin-durumu) · [Arıza giderme](#arıza-gidermeden-çıkan-dersler) · [Dosyalar](#klasörler) · [Yapım notları](#kendiniz-yapacaksanız)

*An analog function generator (sine, triangle, square; 10 Hz – 50 kHz by design) built from an LM311, two TL082s and a BC547 pair, with no dedicated waveform IC. Documentation is in Turkish.*

## Nasıl çalışıyor

![Kare, üçgen ve sinüsün oluşumu](gorseller/calisma.gif)

*Animasyon çok yavaşlatılmıştır. Dalgalar ideal çizilmiştir, ölçüm değildir.*

Kare dalga üçgeni sürer, üçgen de sınıra gelince karenin yönünü değiştirir. Devre bu döngüyle kendi kendine salınır. Sinüs, üçgenin tepeleri yuvarlatılarak elde edilir.

### Bütün devre

![Devrenin çalışma şeması](gorseller/nasil_calisiyor.png)

1. **Karşılaştırıcı**, kare ile üçgenin toplamının işaretine bakar. Toplam sıfırı geçince çıkışı yön değiştirir.
2. **Sınırla + tamponla:** Diyotlar bu çıkışı yaklaşık ±3,8 V'ta keser, TL082 tamponlar. **Kare dalga** budur.
3. **İntegratör**, kareyi rampaya çevirir: kare artıdayken üçgen iner, eksideyken çıkar. **Üçgen dalga** budur.
4. **Sinüs şekillendirici**, üçgenin tepelerini transistör çiftiyle yuvarlatır. İki trimpot biçimi ve simetriyi ayarlar. **Sinüs dalga** budur.
5. **Dalga komütatörü** üç dalgadan birini seçer, genlik potu boyunu ayarlar.
6. **Yükselteç** seçilen dalgayı 1 + 12 kΩ / 10 kΩ = 2,2 kat büyütür ve 50 Ω üzerinden çıkışa verir.

**Devre neden kendi kendine salınıyor?** Kare +3,8 V iken üçgen iner. Üçgen yaklaşık −3,8 V'a gelince toplam sıfırı geçer ve kare −3,8 V'a atlar. Bu kez üçgen çıkmaya başlar, +3,8 V'ta kare yine döner. Bu döngü sürekli tekrarlanır.

**Frekans nasıl değişiyor?** f = 1 / (4·R·C). Kademe komütatörü kondansatörü (C) değiştirip yaklaşık 10'ar kat atlar, frekans potu direnci (R) değiştirip ince ayar yapar.

## Simülasyon sonuçları

PSpice, ideal ±12 V besleme, genlik potu tam açık. **Bunlar ölçüm değildir.**

| Frekans | Kare | Üçgen | Sinüs | Sinüs THD |
|---|---|---|---|---|
| 10,0 Hz | 17,1 Vpp | 16,8 Vpp | 16,4 Vpp | %1,7 |
| 927 Hz | 17,2 Vpp | 16,8 Vpp | 16,4 Vpp | %1,7 |
| 50,08 kHz | 16,8 Vpp | 18,1 Vpp | 16,8 Vpp | %2,3 |

| Kademe | Toplam C | Frekans aralığı (pot en çok 71 kΩ) |
|---|---|---|
| 1 | 471 nF | 7,1 – 147 Hz |
| 2 | 48 nF | 69,8 Hz – 1,44 kHz |
| 3 | 5,7 nF | 587 Hz – 11,85 kHz |
| 4 | 1 nF | 3,32 – 60,0 kHz |

### PSpice dalga şekilleri

Her grafikte üstten alta çıkıştaki kare, üçgen ve sinüs var. Üçü de aynı çıkıştan, komütatörün üç konumu için ayrı ayrı alındı.

**Yaklaşık 927 Hz** (C = 48 nF, pot 2 kΩ)

![PSpice, 927 Hz](gorseller/pspice_927Hz.png)

| 10 Hz (C = 471 nF, pot 49,48 kΩ) | 50 kHz (C = 1 nF, pot 950 Ω) |
|---|---|
| ![PSpice, 10 Hz](gorseller/pspice_10Hz.png) | ![PSpice, 50 kHz](gorseller/pspice_50kHz.png) |

50 kHz'te karenin kenarları TL082'nin hız sınırı yüzünden eğikleşir.

<details>
<summary><b>Simülasyonda kullanılan OrCAD şemaları</b> (açmak için tıklayın)</summary>

**Karşılaştırıcı, diyot sınırlayıcı, tampon ve integratör**

![OrCAD şeması 1](gorseller/pspice_sema_1.png)

**Sinüs şekillendirici, dalga seçimi ve çıkış katı**

![OrCAD şeması 2](gorseller/pspice_sema_2.png)

Komütatör ve genlik potu simülasyonda dirençlerle (RS1–RS3, RGEN) temsil edildi.

</details>

## Gerçek devrenin durumu

![Lehimlenmiş kart](gorseller/pcb.jpg)

*Kartın 28 Aralık 2026'daki, arıza giderme sırasındaki hâli.*

- **Breadboard:** Üç dalga da osiloskopta görüldü.
- **PCB:** Çıkış katındaki arızalı TL082 değiştirildikten sonra çalıştı.
- **Ölçülmeyenler:** Frekans aralığının tamamı ve sinüs bozulması (THD) gerçek devrede sistemli olarak ölçülmedi.

### Bilinen sorunlar

- Breadboard'da kare dalga bir ölçümde en çok 6 Vpp çıktı, öteki dalgalar yaklaşık 18 Vpp idi. Nedeni bulunmadı.
- PCB'de güç LED'i ara sıra sönükleşti. Gevşek temas veya soğuk lehimden şüphelenildi, doğrulanmadı.
- 50 kHz'te karenin kenarları eğikleşir; nedeni TL082'nin hız sınırıdır.

## Arıza gidermeden çıkan dersler

| Belirti | Neden / çözüm |
|---|---|
| PCB'de ±12 V var, hiç dalga yok | Frekans potunun uçları boştaydı. Bu uçlar boşken devre salınmaz |
| Hâlâ dalga yok | LM311'in 8. bacağı sokete değmiyordu. Voltajı sokette değil, **entegrenin kendi bacağında** ölçün |
| Kare ve üçgen kendi hatlarında var, çıkışta yok veya bozuk; sinüs yok | Çıkış katındaki TL082 (U3) bozuktu, değiştirilince düzeldi |
| Breadboard'da sinüs yerine dar çukurlar | Simetri trimpotuna +12 V gelmiyordu |
| Sigorta sürekli atıyor | Yerine tel takmayın. Akımı geçici olarak 1 kΩ ile sınırlayıp arızayı arayın |

## Klasörler

| Klasör | İçerik |
|---|---|
| [Sinyal_RevB](Sinyal_RevB/) | KiCad şeması ve PCB'si, malzeme listesi, [şema](Sinyal_RevB/pdf/Sema.pdf), [montaj kılavuzu](Sinyal_RevB/pdf/Montaj.pdf), 1:1 transfer çizimi, ngspice modelleri |
| [Simulasyon/PSpice](Simulasyon/PSpice/) | PSpice devre dosyaları |
| [Breadboard_Rehberi](Breadboard_Rehberi/) | 151 adımlı etkileşimli 3D breadboard rehberi |
| [RevB_Tam_Montaj](RevB_Tam_Montaj/) | Kart, panel ve kabloların 3D montajı |
| [On_Panel_A1_Mini](On_Panel_A1_Mini/), [On_Panel_3D_Baski](On_Panel_3D_Baski/) | Ön panelin 3D baskı dosyaları |

**HTML dosyaları** GitHub'da kaynak kod olarak görünür. İndirip tarayıcıda açın: `Breadboard_Rehberi/Breadboard_3D.html` ve `RevB_Tam_Montaj/Montaj_3D.html`.

## Kendiniz yapacaksanız

- KiCad 9 ile açın: `Sinyal_RevB/Sinyal/Sinyal.kicad_pro`. ERC 0 hata, DRC 0 ihlal.
- Transfer çizimini **%100 ölçekte** basın, delikleri parçalarla karşılaştırmadan aşındırmayın.
- Parçaları bakır yüze takarsanız kart KiCad görünüşünün aynası olur. Fotoğraftaki kartta bu yüzden entegrelerin bacakları ters kıvrıldı.
- Fotoğraftaki kartta tasarımdaki 2 W'lık A1212S-2WR3 yerine 1 W'lık bir A1212S kullanıldı.
- Dalga komütatörünü **güç kapalıyken** çevirin.

**Güvenlik:** Devre yalnız 12 V DC ile çalışır. Şebekeden yalıtılmış bir adaptör kullanın.
