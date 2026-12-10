# FreelanceHub

Freelance projeler için revizyon ve ödeme takip sistemi.
Sistem Analizi ve Tasarımı dersi final projesi — Serkan Arda Bölükbaş, Yalova Üniversitesi Çınarcık MYO.

Freelancer ve müşteri aynı kaydı görür: projeler, teslim edilen sürümler, revizyon talepleri ve ödemeler.
Revizyon hakkı sistem tarafından sayılır; hak bitince yeni talep ek ücretli revizyon olarak teklif edilir.

## Klasörler

| Klasör | İçerik |
|---|---|
| `arayuz/` | Çalışan prototip (HTML, CSS, JavaScript, PWA). `index.html` çift tıklayınca internetsiz açılır. |
| `rapor/` | Raporu üreten Python kodu, diyagramlar ve çıktı PDF'i (`rapor/cikti/`). |
| `sunum/` | Sunum dosyaları. |
| `odev/` | Ödev yönergesi. |

## Denemek

`arayuz/index.html` dosyasını tarayıcıda aç. Giriş ekranında rol seç:
**Freelancer** ya da **Müşteri** (Ayşe Kaya, Mehmet Demir). Ekrandaki demo senaryosunu izle.
"Demo verisini sıfırla" örnek veriyi ilk haline döndürür.

## Raporu yeniden üretmek

```
pip install reportlab matplotlib
python rapor/rapor.py
```
