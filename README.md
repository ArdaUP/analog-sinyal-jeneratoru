# Analog Sinyal Jeneratörü

**Sinüs, üçgen ve kare dalga üreten, hazır sinyal üreteci entegresi kullanmayan analog devre.** Frekans aralığı tasarımda 10 Hz – 50 kHz, besleme tek 12 V DC.

Elektronik II dersi için dört kişilik bir öğrenci ekibinin projesi: şema, simülasyon, breadboard, elde üretilmiş PCB ve ön panel.

*English: An analog function generator (sine, triangle, square; 10 Hz – 50 kHz by design) built from an LM311, two TL082s and a BC547 pair, with no dedicated waveform IC. KiCad files, SPICE models, an interactive 3D breadboard guide and a printable front panel are included. Documentation is in Turkish.*

![PCB](gorseller/pcb.jpg)

*Kartın 28 Aralık 2026'daki, arıza giderme sırasındaki hâli.*

| Tasarım (KiCad) | Panelle birlikte 3D montaj |
|---|---|
| ![Kart](Sinyal_RevB/Kart.png) | ![Montaj](RevB_Tam_Montaj/Tam_Montaj.png) |

## Nasıl çalışıyor

```
12 V → sigorta → DC-DC modül (±12 V) → bütün entegreler

LM311 karşılaştırıcı → diyot sınırlayıcı → TL082 tampon → KARE
        ↑                                                  │
        │                                     frekans potu │
        └────────── ÜÇGEN ←── TL082 integratör ←───────────┘
                      │
                      └→ BC547 çifti → TL082 fark yükselteci → SİNÜS

KARE / ÜÇGEN / SİNÜS → komütatör → genlik potu → TL082 (×2,2) → 50 Ω → ÇIKIŞ
```

- **Frekans:** f = 1 / (4·R·C). Komütatör kondansatörü, pot direnci değiştirir.
- **Sinüs:** Üçgenin tepeleri transistör çiftinde yuvarlatılır. İki trimpot biçimi ve simetriyi ayarlar.
- **Çıkış kazancı:** 1 + 12 kΩ / 10 kΩ = 2,2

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

## Gerçek devrenin durumu

- **Breadboard:** Üç dalga da osiloskopta görüldü.
- **PCB:** Çıkış katındaki arızalı TL082 değiştirildikten sonra çalıştı.
- **Ölçülmeyenler:** Frekans aralığının tamamı ve sinüs bozulması (THD) gerçek devrede sistemli olarak ölçülmedi.

### Bilinen sorunlar

- Breadboard'da kare dalga bir ölçümde en çok 6 Vpp çıktı, öteki dalgalar yaklaşık 18 Vpp idi. Nedeni bulunmadı.
- PCB'de güç LED'i ara sıra sönükleşti. Gevşek temas veya soğuk lehimden şüphelenildi, doğrulanmadı.
- 50 kHz'te karenin kenarları eğikleşir; nedeni TL082'nin hız sınırıdır.

## Arıza gidermeden öğrendiklerimiz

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
- Bizim kartta tasarımdaki 2 W'lık A1212S-2WR3 yerine 1 W'lık bir A1212S kullanıldı.
- Dalga komütatörünü **güç kapalıyken** çevirin.

**Güvenlik:** Devre yalnız 12 V DC ile çalışır. Şebekeden yalıtılmış bir adaptör kullanın.
