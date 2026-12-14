FreelanceHub — Freelance Proje ve Revizyon Takip Sistemi (arayüz prototipi)
Hazırlayan: Serkan Arda Bölükbaş · Sistem Analizi ve Tasarımı final ödevi

NASIL AÇILIR
1. ZIP dosyasını bir klasöre çıkarın.
2. index.html dosyasına çift tıklayın. Uygulama tarayıcıda açılır.
   Sunucu, veritabanı veya internet bağlantısı gerekmez. Bütün dosyalar yereldir.
3. Telefon görünümü için: Chrome'da F12 > cihaz simgesi > genişlik 360 px.

TELEFONA UYGULAMA OLARAK KURMAK (PWA, isteğe bağlı)
Service worker yalnızca http(s) üzerinden çalışır. Klasörü GitHub Pages'e yükleyin
veya klasörde "python -m http.server 8000" çalıştırıp http://localhost:8000 adresini açın.
Tarayıcı menüsündeki "Uygulamayı yükle / Ana ekrana ekle" ile kurulur; sonra internetsiz açılır.

GİRİŞ
Prototipte şifre yoktur. Giriş ekranında rol seçilir:
- Freelancer: Serkan Arda Bölükbaş
- Müşteri: Ayşe Kaya (Köşe Kafe), Mehmet Demir (Demir Yapı), Zeynep Arslan
  (Arslan Diş Kliniği), Emre Yıldız (Yıldız Oto Servis) veya Elif Şahin (Şahin Butik).
  Demo senaryosu Ayşe Kaya ile yapılır.
Değişiklikler tarayıcıda (localStorage) saklanır. Giriş ekranındaki
"Demo verisini sıfırla" düğmesi örnek veriyi ilk haline döndürür.

EKRANLAR
E1 Giriş ............... Rol seçimi, demo senaryosu, demo verisini sıfırlama
E2 Proje listesi ....... JavaScript ile üretilen liste; durum filtresi ve arama.
                         Müşteri yalnızca kendi projelerini görür.
E3 Proje detayı ........ Kalan revizyon hakkı, son teslim, revizyon talepleri,
                         (freelancer için) ödeme özeti ve "Yeni teslim yayınla"
E4 Revizyon talebi ..... Ana use case formu. Boş veya kısa girişte alanın altında uyarı.
E5 Yeni proje .......... Freelancer proje oluşturur; bütçe ve tarih doğrulaması
E6 Ödemeler ............ Ödeme kalemleri, kısmi ödeme, kalan borç

ANA USE CASE (UC1 Revizyon Talebi Gönder) — DEMO
Normal akış:
  Ayşe Kaya olarak gir > "Köşe Kafe web sitesi" > Revizyon İste >
  başlık, en az 20 karakterlik açıklama ve öncelik gir > Gönder >
  "Talebiniz alındı" ekranı; kalan hak 2/3'ten 1/3'e düşer.
Hata durumu (revizyon hakkı bitti):
  Ayşe Kaya olarak gir > "Kafe menü tasarımı (PDF)" (hak 0/3) > Revizyon İste >
  formu doldur > Gönder > "Revizyon hakkınız bitti" ve 600 TL ek ücret teklifi.
  Kabul edilirse talep "Ücretli" kaydedilir ve Ödemeler'e 600 TL kalem eklenir.
Form uyarısı:
  Formu boş gönderin; başlık, açıklama ve öncelik alanlarının altında uyarı çıkar.
Bildirim:
  Çıkış yapıp Freelancer olarak girin; listenin üstünde yeni talep bildirimi görünür.
Yeni teslim:
  Freelancer olarak "Köşe Kafe web sitesi"ni açın > "Yeni teslim yayınla" >
  açıklama yazın > Yayınla. Sürüm 3 oluşur, bekleyen talep tamamlanır.
  Müşteri olarak girince listenin üstünde "Yeni teslim" bildirimi görünür.

DOSYALAR
index.html .............. Tek sayfa; ekranlar js/app.js ile çizilir
css/style.css ........... Stil (360 px'ten başlayan duyarlı tasarım)
js/veri.js .............. Örnek veri
js/app.js ............... Gezinme, doğrulama, use case mantığı
manifest.webmanifest, sw.js, img/ ... PWA (kurulum ve internetsiz çalışma)
