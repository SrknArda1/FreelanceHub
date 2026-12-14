// FreelanceHub — örnek veri (sunucu ve veritabanı yok; uygulama ilk açılışta bu veriyi kullanır)
// Değişiklikler tarayıcının localStorage alanına kaydedilir. Giriş ekranındaki
// "Demo verisini sıfırla" düğmesi her şeyi bu haline geri döndürür.

window.ORNEK_VERI = {
  ekUcret: 600, // revizyon hakkı bitince teklif edilen ek revizyon ücreti (TL)

  kullanicilar: [
    { id: 1, rol: "freelancer", ad: "Serkan Arda Bölükbaş", eposta: "serkan@freelancehub.dev" },
    { id: 2, rol: "musteri", ad: "Ayşe Kaya", firma: "Köşe Kafe", eposta: "ayse@kosekafe.com" },
    { id: 3, rol: "musteri", ad: "Mehmet Demir", firma: "Demir Yapı", eposta: "mehmet@demiryapi.com" },
    { id: 4, rol: "musteri", ad: "Zeynep Arslan", firma: "Arslan Diş Kliniği", eposta: "zeynep@arslandis.com" },
    { id: 5, rol: "musteri", ad: "Emre Yıldız", firma: "Yıldız Oto Servis", eposta: "emre@yildizoto.com" },
    { id: 6, rol: "musteri", ad: "Elif Şahin", firma: "Şahin Butik", eposta: "elif@sahinbutik.com" }
  ],

  projeler: [
    // Normal akış için: 2 revizyon hakkı kaldı
    { id: 1, ad: "Köşe Kafe web sitesi", musteriId: 2, butce: 12000, teslimTarihi: "2026-12-20",
      revizyonHakki: 3, kalanHak: 2, durum: "Aktif" },  // son talep tamamlandı, açık talep yok
    // Hata durumu için: revizyon hakkı bitti (0 / 3)
    { id: 2, ad: "Kafe menü tasarımı (PDF)", musteriId: 2, butce: 3000, teslimTarihi: "2026-12-12",
      revizyonHakki: 3, kalanHak: 0, durum: "Aktif" },
    { id: 3, ad: "Demir Yapı kurumsal site", musteriId: 3, butce: 18000, teslimTarihi: "2027-01-15",
      revizyonHakki: 3, kalanHak: 3, durum: "Aktif" },
    { id: 4, ad: "Demir Yapı logo", musteriId: 3, butce: 2500, teslimTarihi: "2026-11-30",
      revizyonHakki: 2, kalanHak: 1, durum: "Tamamlandı" },
    // Ek örnek projeler: listeyi, filtreleri ve ödemeleri daha gerçekçi göstermek için
    { id: 5, ad: "Diş kliniği randevu sayfası", musteriId: 4, butce: 9000, teslimTarihi: "2027-01-10",
      revizyonHakki: 3, kalanHak: 1, durum: "Revizyonda" },  // R-1012 bekliyor
    { id: 6, ad: "Klinik sosyal medya görselleri", musteriId: 4, butce: 3500, teslimTarihi: "2026-11-20",
      revizyonHakki: 2, kalanHak: 0, durum: "Tamamlandı" },
    { id: 7, ad: "Oto servis web sitesi", musteriId: 5, butce: 15000, teslimTarihi: "2027-02-01",
      revizyonHakki: 3, kalanHak: 3, durum: "Aktif" },
    { id: 8, ad: "Butik vitrin sayfası", musteriId: 6, butce: 16000, teslimTarihi: "2027-01-25",
      revizyonHakki: 4, kalanHak: 3, durum: "Aktif" },
    { id: 9, ad: "Butik logo yenileme", musteriId: 6, butce: 4000, teslimTarihi: "2026-11-15",
      revizyonHakki: 2, kalanHak: 1, durum: "Tamamlandı" }
  ],

  teslimler: [
    { id: 1, projeId: 1, surumNo: 1, aciklama: "Ana sayfa ve menü sayfası ilk sürüm", tarih: "2026-12-02" },
    { id: 2, projeId: 1, surumNo: 2, aciklama: "Logo büyütüldü, iletişim formu eklendi", tarih: "2026-12-06" },
    { id: 3, projeId: 2, surumNo: 1, aciklama: "Menü PDF taslağı", tarih: "2026-12-01" },
    { id: 4, projeId: 2, surumNo: 2, aciklama: "Fiyatlar ve yazı tipi güncellendi", tarih: "2026-12-04" },
    { id: 5, projeId: 2, surumNo: 3, aciklama: "Renkler kafenin tabelasına uyarlandı", tarih: "2026-12-07" },
    { id: 6, projeId: 4, surumNo: 1, aciklama: "Logo final dosyaları (SVG, PNG)", tarih: "2026-11-28" },
    { id: 7, projeId: 3, surumNo: 1, aciklama: "Ana sayfa ve hizmetler sayfası taslağı", tarih: "2026-12-08" },
    { id: 8, projeId: 5, surumNo: 1, aciklama: "Randevu formu ve hekim kartları", tarih: "2026-11-30" },
    { id: 9, projeId: 5, surumNo: 2, aciklama: "Formdaki telefon alanı ve çalışma saatleri eklendi", tarih: "2026-12-06" },
    { id: 10, projeId: 6, surumNo: 1, aciklama: "Instagram için 6 gönderi şablonu", tarih: "2026-11-10" },
    { id: 11, projeId: 6, surumNo: 2, aciklama: "Yazılar büyütüldü, renkler logoya uyarlandı", tarih: "2026-11-14" },
    { id: 12, projeId: 6, surumNo: 3, aciklama: "Hikâye (story) boyutları eklendi", tarih: "2026-11-18" },
    { id: 13, projeId: 7, surumNo: 1, aciklama: "Ana sayfa taslağı ve renk paleti", tarih: "2026-12-10" },
    { id: 14, projeId: 8, surumNo: 1, aciklama: "Vitrin sayfası ilk sürüm, 12 ürün kartı", tarih: "2026-12-05" },
    { id: 15, projeId: 8, surumNo: 2, aciklama: "Ürün kartlarına beden bilgisi eklendi", tarih: "2026-12-11" },
    { id: 16, projeId: 9, surumNo: 1, aciklama: "Üç logo önerisi", tarih: "2026-11-05" },
    { id: 17, projeId: 9, surumNo: 2, aciklama: "Seçilen logonun son hali (SVG, PNG)", tarih: "2026-11-12" }
  ],

  talepler: [
    { id: 1021, projeId: 1, teslimId: 1, musteriId: 2, baslik: "Logo daha büyük olsun",
      aciklama: "Ana sayfadaki logo telefonda çok küçük görünüyor, biraz büyütülebilir mi?", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-03" },
    { id: 1022, projeId: 2, teslimId: 3, musteriId: 2, baslik: "Fiyatlar güncellensin",
      aciklama: "Kahve fiyatları değişti, yeni fiyat listesini WhatsApp'tan gönderdim.", oncelik: "Yüksek",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-02" },
    { id: 1023, projeId: 2, teslimId: 4, musteriId: 2, baslik: "Renkler tabelaya uysun",
      aciklama: "Menünün renkleri kafenin tabelasındaki yeşil tonuna uyarlansın.", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-05" },
    { id: 1024, projeId: 2, teslimId: 5, musteriId: 2, baslik: "Tatlılar bölümü eklensin",
      aciklama: "Menünün sonuna tatlılar için yarım sayfalık bir bölüm eklenmesini istiyoruz.", oncelik: "Düşük",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-07" },
    { id: 1025, projeId: 4, teslimId: 6, musteriId: 3, baslik: "Koyu zemin için beyaz logo",
      aciklama: "Logonun koyu renkli zeminlerde kullanılacak beyaz bir versiyonu da olsun.", oncelik: "Düşük",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-11-29" },
    // Ek örnek talepler (numaraları 1021'den küçük tutuldu; demodaki yeni talep yine R-1026 olur)
    { id: 1011, projeId: 5, teslimId: 8, musteriId: 4, baslik: "Randevu formuna telefon alanı",
      aciklama: "Hastalar e-posta yerine telefonla dönüş istiyor, forma telefon numarası alanı eklensin.", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-01" },
    { id: 1012, projeId: 5, teslimId: 9, musteriId: 4, baslik: "Hekim fotoğrafları değişsin",
      aciklama: "Yeni çekilen hekim fotoğraflarını e-postayla gönderdim, eskilerinin yerine bunlar konsun.", oncelik: "Yüksek",
      durum: "Bekliyor", ucretli: false, tarih: "2026-12-13" },
    { id: 1013, projeId: 6, teslimId: 10, musteriId: 4, baslik: "Yazılar daha okunaklı olsun",
      aciklama: "Gönderilerdeki yazılar telefonda zor okunuyor, yazı boyutu büyütülebilir mi?", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-11-11" },
    { id: 1014, projeId: 6, teslimId: 11, musteriId: 4, baslik: "Story boyutu da gerekli",
      aciklama: "Aynı görsellerin Instagram hikâye boyutunda da hazırlanmasını istiyoruz.", oncelik: "Düşük",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-11-15" },
    { id: 1015, projeId: 8, teslimId: 14, musteriId: 6, baslik: "Ürün kartlarına beden bilgisi",
      aciklama: "Ürün kartlarında hangi bedenlerin stokta olduğu da görünsün.", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-12-07" },
    { id: 1016, projeId: 9, teslimId: 16, musteriId: 6, baslik: "İkinci öneriyle devam edelim",
      aciklama: "Üç öneriden ikincisini beğendik, sadece rengi biraz daha koyu olsun.", oncelik: "Orta",
      durum: "Tamamlandı", ucretli: false, tarih: "2026-11-07" }
  ],

  // Her projede %50 peşin + %50 teslimde ödeme kalemi
  odemeKalemleri: [
    { id: 1, projeId: 1, tur: "Peşin (%50)", tutar: 6000, odenen: 6000 },
    { id: 2, projeId: 1, tur: "Kalan (%50)", tutar: 6000, odenen: 0 },
    { id: 3, projeId: 2, tur: "Peşin (%50)", tutar: 1500, odenen: 1500 },
    { id: 4, projeId: 2, tur: "Kalan (%50)", tutar: 1500, odenen: 0 },
    { id: 5, projeId: 3, tur: "Peşin (%50)", tutar: 9000, odenen: 9000 },
    { id: 6, projeId: 3, tur: "Kalan (%50)", tutar: 9000, odenen: 0 },
    { id: 7, projeId: 4, tur: "Peşin (%50)", tutar: 1250, odenen: 1250 },
    { id: 8, projeId: 4, tur: "Kalan (%50)", tutar: 1250, odenen: 1250 },
    { id: 9, projeId: 5, tur: "Peşin (%50)", tutar: 4500, odenen: 4500 },
    { id: 10, projeId: 5, tur: "Kalan (%50)", tutar: 4500, odenen: 0 },
    { id: 11, projeId: 6, tur: "Peşin (%50)", tutar: 1750, odenen: 1750 },
    { id: 12, projeId: 6, tur: "Kalan (%50)", tutar: 1750, odenen: 1750 },
    { id: 13, projeId: 7, tur: "Peşin (%50)", tutar: 7500, odenen: 7500 },
    { id: 14, projeId: 7, tur: "Kalan (%50)", tutar: 7500, odenen: 0 },
    { id: 15, projeId: 8, tur: "Peşin (%50)", tutar: 8000, odenen: 8000 },
    { id: 16, projeId: 8, tur: "Kalan (%50)", tutar: 8000, odenen: 3000 },  // kısmi ödeme örneği
    { id: 17, projeId: 9, tur: "Peşin (%50)", tutar: 2000, odenen: 2000 },
    { id: 18, projeId: 9, tur: "Kalan (%50)", tutar: 2000, odenen: 2000 }
  ],

  bildirimler: []
};
