// FreelanceHub — örnek veri (sunucu ve veritabanı yok; uygulama ilk açılışta bu veriyi kullanır)
// Değişiklikler tarayıcının localStorage alanına kaydedilir. Giriş ekranındaki
// "Demo verisini sıfırla" düğmesi her şeyi bu haline geri döndürür.

window.ORNEK_VERI = {
  ekUcret: 600, // revizyon hakkı bitince teklif edilen ek revizyon ücreti (TL)

  kullanicilar: [
    { id: 1, rol: "freelancer", ad: "Serkan Arda Bölükbaş", eposta: "serkan@freelancehub.dev" },
    { id: 2, rol: "musteri", ad: "Ayşe Kaya", firma: "Köşe Kafe", eposta: "ayse@kosekafe.com" },
    { id: 3, rol: "musteri", ad: "Mehmet Demir", firma: "Demir Yapı", eposta: "mehmet@demiryapi.com" }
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
      revizyonHakki: 2, kalanHak: 1, durum: "Tamamlandı" }
  ],

  teslimler: [
    { id: 1, projeId: 1, surumNo: 1, aciklama: "Ana sayfa ve menü sayfası ilk sürüm", tarih: "2026-12-02" },
    { id: 2, projeId: 1, surumNo: 2, aciklama: "Logo büyütüldü, iletişim formu eklendi", tarih: "2026-12-06" },
    { id: 3, projeId: 2, surumNo: 1, aciklama: "Menü PDF taslağı", tarih: "2026-12-01" },
    { id: 4, projeId: 2, surumNo: 2, aciklama: "Fiyatlar ve yazı tipi güncellendi", tarih: "2026-12-04" },
    { id: 5, projeId: 2, surumNo: 3, aciklama: "Renkler kafenin tabelasına uyarlandı", tarih: "2026-12-07" },
    { id: 6, projeId: 4, surumNo: 1, aciklama: "Logo final dosyaları (SVG, PNG)", tarih: "2026-11-28" }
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
      durum: "Tamamlandı", ucretli: false, tarih: "2026-11-29" }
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
    { id: 8, projeId: 4, tur: "Kalan (%50)", tutar: 1250, odenen: 1250 }
  ],

  bildirimler: []
};
