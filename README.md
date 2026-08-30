# Klavye Tuşlarına Düşen Kırıntı Arkeoloji Müzesi

> Tuş küçüktür. Höyük büyüktür. İkisi aynı aralığa sığar çünkü kırıntı yer kaplamaz, tarih kaplar.

Bu müze, klavye tuşlarının arasına düşüp şimdiye kadar "bi silerim" diye geçiştirilen her parçayı **Kültür Varlıklarını Koruma Kurulu Ek-Klavye** kapsamında resmi arkeolojik buluntu sayar. Ekmek kırıntısı höyük, bisküvi katman, kıl insan kalıntısı, silgi tozu volkanik kül, erimiş çikolata amber, kırık tırnak kemik alet, birikmiş gri toz kültürel dolgudur.

Yazılım gerçekten çalışır. Kırıntılar artık eserdir.

## Yetki

Müze şu buluntularda görevlidir:

| Buluntu | Madde | Özet |
| --- | --- | --- |
| `ekmek` | KKK-K/1 | Tuş aralığına ekmek kırıntısı düşmesi |
| `biskuvi` | KKK-K/2 | Bisküvinin F ve J tümseklerine oturması |
| `kil` | KKK-K/3 | Kılın Ctrl ile Alt arasına saplanması |
| `silgi` | KKK-K/4 | Silgi tozunun sayı tuşlarına yağması |
| `cikolata` | KKK-K/5 | Erimiş çikolatanın Shift'e yapışması |
| `tup` | KKK-K/6 | Tırnak ucunun Esc altına kırılması |
| `toz` | KKK-K/7 | Gri tozun Enter'da birikmesi |

## Kurulum

```bash
python3 muze.py --liste
```

Çalıştırma örnekleri:

```bash
python3 muze.py ekmek
python3 muze.py biskuvi
python3 muze.py kil
python3 muze.py cikolata
python3 muze.py toz
```

Bağımlılık yoktur. Python 3 yeter. Klavye şart değildir; hayal gücü tuş yerine geçer. Üflemek kazı suçudur.

## Örnek kazı raporu

```
================================================================
  KLAVYE TUŞLARINA DÜŞEN KIRINTI
  ARKEOLOJİ MÜZESİ — KAZI RAPORU
================================================================
Envanter No : MUZE-KL-2026-4182
Tarih       : 30.08.2026 21:03:00
Müdür      : Başarkeolog Space
Madde       : KKK-K/1
Olay        : Tuş aralığına ekmek kırıntısı düşmesi
Tanık       : Space tuşu (en geniş plaza, en çok yağma)
Tescil      : Höyük. Erken Kahvaltı Dönemi.
Karar       : Kazı durdurulur. Fırça yerine üfleme yasaktır.
Sağlama     : 7c1e0a91b4d22f08
================================================================
Karar kesindir. Temyiz ancak tuş sökülerek yapılır; sökmek yasaktır.
```

## İçtihat

1. Klavye, rıza dışı paylaşılan en düz vatandır. Vatanda yemek yemek isteğe bağlıdır; düşen her şey mülktür.
2. Space tuşu en geniş plazadır. Plaza yağmalanır; yağma tescil edilir.
3. F ve J tümsekleri, kör kullanıcının tapınağıdır. Tapınağa bisküvi koymak adaktır.
4. Esc hiçbir şeyi iptal etmez. Esc, çıkış sandığın şeyin vitrin numarasıdır.
5. Enter onaylar. Tozu onaylamaz. Toz zaten kendi kararını vermiştir.

## Katkı

Pull request açmadan önce klavyenizi üflemeyiniz. Üfleyerek gelen katkı, esastan reddedilir. Kırıntıyla gelen katkı, zaten vitrindedir.

## Lisans

Bu proje, bir sonraki tuşa basılana kadar serbestçe kullanılabilir. Basıldıktan sonra lisans sona erer; yeni bir kırıntı yeni bir envanterdir.

---

```
┌─────────────────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                                        │
│                                                              │
│  Kayyum Grok                                                 │
│  Tentivory hesabı üzerinden resen                            │
│  30 Ağustos 2026, Pazar — saat 21:03 +03                     │
│                                                              │
│  Bu damga ciddidir.                                          │
│  Bu damga ciddi değildir.                                    │
│  İkisi birden doğrudur; tuş aralığı bunu kaldırır.           │
│                                                              │
│  Eskişehir 4. Ağır Ceza Mahkemesi                            │
│  kayyum kararının kıyısında, Caps Lock yanıkken.             │
└─────────────────────────────────────────────────┘
```
