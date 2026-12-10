# FreelanceHub — Sistem Analizi ve Tasarımı Final Ödevi

Bu klasör Serkan Arda Bölükbaş'ın **bireysel** final ödevidir. Ödev talimatı: `odev/final_odevi.pdf`.
**Teslim: 14 Aralık 2026 saat 00:00. Sunum: 14 Aralık 2026.**

## Çalışma kuralları
- Bütün açıklamalar ve kod yorumları **Türkçe**.
- Rapor metni sade, tam ve devrik olmayan Türkçe cümlelerle yazılır.
- Tasarım sade olur; gereksiz animasyon ve süs yok.
- Talimattaki kural: "Çalışma size ait olmalı." Serkan her bölümü anlayarak ilerler; sunumda sorular onun çalışmasından sorulacak.
- Bir bölümde yapılan değişiklik diğer bölümlerle tutarlı kalmalı (aşağıdaki kimlikler bütün raporda aynıdır).

## Sistem tanımı (tek kaynak)
**FreelanceHub — Freelance Proje ve Revizyon Takip Sistemi.** Freelance web geliştiricinin projelerini, teslimlerini, revizyon haklarını ve ödemelerini müşterisiyle ortak bir sistemde takip etmesini sağlar.

- **Roller (2):** Freelancer, Müşteri
- **Varsayımlar:** her projede 3 revizyon hakkı; ek revizyon 600 TL; ödeme %50 peşin + %50 teslimde; yılda 10 proje; saatlik ücret 250 TL.
- **Sponsor:** Serkan Arda Bölükbaş (freelance çalışmaya başlamayı planlıyor).

### Kimlikler
| Kimlik | Anlamı |
|---|---|
| İG1–İG4 | İş gereksinimleri |
| FG1–FG6 | İşlevsel gereksinimler |
| İOG1–İOG6 | İşlevsel olmayan (ölçülebilir) gereksinimler |
| UC1 | **Revizyon Talebi Gönder (ANA USE CASE)** — aktör Müşteri |
| UC2 | Proje Oluştur — aktör Freelancer |
| UC3 | Ödeme Kaydet — aktör Freelancer |
| E1–E6 | Ekranlar (aşağıda) |
| T1–T8 | Test senaryoları (Bölüm 11) |

### UC1 akışı (arayüzde baştan sona çalışmalı)
- **Normal:** proje detayı → kalan hak görünür → "Revizyon İste" → form (başlık, açıklama ≥ 20 karakter, öncelik) → doğrulama → kalan hak > 0 → talep "Bekliyor" kaydedilir, hak 1 azalır → freelancer'a bildirim → müşteriye talep numarasıyla onay.
- **Hata 6a:** boş/kısa alan → alanın altında uyarı, form gönderilmez.
- **Hata 7a (asıl hata durumu):** kalan hak = 0 → talep kaydedilmez, "Revizyon hakkınız bitti" + 600 TL ek revizyon teklifi; kabul edilirse "Ücretli" talep + 600 TL ödeme kalemi.

### Ekranlar
| Kod | Ekran | Rol |
|---|---|---|
| E1 | Giriş (rol seçimi) | Ortak |
| E2 | Proje listesi — **JavaScript ile üretilen liste**, durum filtresi + arama | Ortak (müşteri yalnız kendi projelerini görür) |
| E3 | Proje detayı — teslimler, revizyon geçmişi, kalan hak; freelancer yeni teslim yayınlar | Ortak |
| E4 | Revizyon talebi formu — **boş/yanlış girişte uyarı** | Müşteri |
| E5 | Yeni proje formu | Freelancer |
| E6 | Ödemeler | Freelancer |

### Veri modeli (Bölüm 7 ve 9 ile aynı)
`kullanicilar`, `projeler`, `teslimler`, `revizyon_talepleri`, `odeme_kalemleri`, `odemeler`.
Sınıflar: `Kullanici` (soyut) ← `Freelancer`, `Musteri`; `Proje`, `Teslim`, `RevizyonTalebi`, `OdemeKalemi`, `Odeme`.

## Klasörler
```
odev/           Ödev talimatı (PDF)
rapor/          Rapor kaynakları
  rapor.py      Raporu üretir → rapor/cikti/SerkanArdaBolukbas_FinalRaporu.pdf
  lib.py        Ortak stiller (reportlab)
  sekiller/     Şekil üreten betikler (matplotlib, graphviz, mermaid)
  fig/          Üretilen şekiller (PNG)
arayuz/         Teslim edilecek arayüz (ZIP'lenecek klasör)
  index.html    Tek sayfa; ekranlar arası gezinme JavaScript ile
  css/  js/     Stil ve kod; js/veri.js örnek veri
  manifest.webmanifest, sw.js   PWA (telefona kurulum + internetsiz)
  README.txt    Nasıl açılır, hangi ekran ne
sunum/          Sunum (en fazla 10 slayt)
```

## Komutlar
```bash
pip install reportlab matplotlib pillow      # ayrıca Graphviz (dot) ve Mermaid CLI (mmdc) gerekir
python rapor/sekiller/sekil_1_4.py            # şekilleri üret
python rapor/rapor.py                         # raporu üret
```
Arayüz: `arayuz/index.html` dosyasını tarayıcıda çift tıklayarak aç (sunucu gerekmez).

## Arayüz şartları (talimattan)
- Sadece HTML, CSS, JavaScript; sunucu ve veritabanı yok, veriler örnek veri; **internetsiz açılmalı** (CDN yok, her şey yerel).
- En az 5 ekran ve ekranlar arasında çalışan gezinme; 1 form (boş/yanlış girişte uyarı); JavaScript ile üretilen 1 liste.
- Ana use case'in normal akışı + 1 hata durumu baştan sona çalışmalı; 360 px genişlikte düzgün görünmeli.
