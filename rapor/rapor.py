# -*- coding: utf-8 -*-
# FreelanceHub — Sistem Analizi ve Tasarımı final raporu
import sys
from pathlib import Path
KOK = Path(__file__).resolve().parent
sys.path.insert(0, str(KOK))
from lib import *
from reportlab.platypus import SimpleDocTemplate, PageBreak, CondPageBreak, Paragraph
from reportlab.lib.styles import ParagraphStyle

FIG = str(KOK / "fig") + "/"
F = []


def bolum(no, ad):
    return [PageBreak(), P(f"{no}. {ad}", "h1")]


def h2(t):
    return [CondPageBreak(3.5 * cm), P(t, "h2")]


def tl(x):
    return f"{x:,.0f}".replace(",", ".") + " TL"


# ====================================================================== KAPAK
F += [Spacer(1, 4 * cm), P("SİSTEM ANALİZİ VE TASARIMI", "sub"), Spacer(1, 4), P("Final Raporu", "title"), Spacer(1, 14),
      P("<b>FreelanceHub</b>", "title"), Spacer(1, 4),
      P("Freelance Proje ve Revizyon Takip Sistemi", "sub"), Spacer(1, 3 * cm),
      kv([("Hazırlayan", "Serkan Arda Bölükbaş"),
          ("Kurum", "Yalova Üniversitesi, Çınarcık Meslek Yüksekokulu"),
          ("Ders", "Sistem Analizi ve Tasarımı"),
          ("Teslim tarihi", "14 Aralık 2026")], 0.3)]
from reportlab.platypus.tableofcontents import TableOfContents
ICINDEKILER = TableOfContents()
ICINDEKILER.levelStyles = [ParagraphStyle("t0", fontName="DV", fontSize=10.5, leading=17, leftIndent=0)]
F += [PageBreak(), P("İçindekiler", "h1"), Spacer(1, 6), ICINDEKILER]

# ====================================================================== 1
F += bolum(1, "Sistem Talebi ve Fizibilite")
F += [P("FreelanceHub, serbest çalışan (freelance) bir web geliştiricinin müşterileriyle yürüttüğü projeleri tek yerden takip etmesini sağlayan bir bilgi sistemidir. "
        "Müşteri kendi projesinin durumunu görür ve teslim edilen işe revizyon talebi gönderir. Freelancer ise projeleri, teslimleri, revizyon haklarını ve ödemeleri yönetir.")]
F += h2("1.1 Sorun ve problem")
F += [P("Sorun, kullanıcının gözlemlediği belirtidir; problem ise bu belirtilere yol açan asıl nedendir. Freelance çalışmada gözlenen sorunlar ve asıl problem aşağıdadır:"),
      table([["Sorun (gözlenen belirti)", "Sonucu"],
             ["Müşteri talepleri WhatsApp, e-posta ve telefon arasında dağılıyor.", "Bazı talepler unutuluyor, hangi talebin yapıldığı bilinmiyor."],
             ["Revizyon sayısı kayıt altında değil.", "Sözleşmede olmayan revizyonlar ücretsiz yapılıyor, proje süresi uzuyor."],
             ["Müşteri projenin durumunu öğrenmek için sürekli mesaj atıyor.", "Freelancer'ın zamanının önemli bir kısmı iletişime gidiyor."],
             ["Peşin ve kalan ödemeler not defterinde tutuluyor.", "Kalan ödemeler gecikiyor veya unutuluyor."]], [0.52, 0.48]),
      Spacer(1, 4)]
F += [kutu("Projeye ait taleplerin, revizyon haklarının ve ödemelerin <b>tek ve ortak bir kayıtta</b> tutulmaması. Freelancer ve müşteri aynı bilgiyi görmediği için "
           "her konu mesajlaşmayla çözülmeye çalışılıyor.", GRN, GRN_E, "Asıl problem:")]
F += h2("1.2 Sistem talebi")
F += [kv([("Sistem adı", "FreelanceHub — Freelance Proje ve Revizyon Takip Sistemi"),
          ("Talep eden / sponsor", "Serkan Arda Bölükbaş — freelance çalışmaya başlamayı planlayan web geliştirici. Sistemi kendi işi için istemekte ve geliştirme maliyetini karşılamaktadır."),
          ("Kullanıcılar", "Freelancer (sistemin sahibi) ve müşteriler"),
          ("Amaç", "Proje, revizyon ve ödeme bilgilerini iki tarafın da görebildiği tek bir sistemde toplamak."),
          ("Kapsam", "Proje oluşturma, teslim yayınlama, revizyon talebi ve revizyon hakkı takibi, ödeme takibi."),
          ("Kapsam dışı", "Online ödeme alma (kart ile tahsilat), faturalama ve muhasebe entegrasyonu."),
          ("Kısıtlar", "Prototip yalnızca HTML, CSS ve JavaScript ile geliştirilecek; sunucu ve veritabanı yerine örnek veri kullanılacak. Teslim tarihi 14 Aralık 2026.")])]
F += h2("1.3 İş gereksinimleri")
F += [table([["Kod", "İş gereksinimi"],
             ["İG1", "Bir projeye ait bütün talepler, teslimler ve revizyonlar tek bir yerde kayıt altında tutulmalıdır."],
             ["İG2", "Sözleşmedeki revizyon hakkı sistem tarafından takip edilmeli, hak bittiğinde ek revizyon ücretli olmalıdır."],
             ["İG3", "Müşteri, mesaj atmadan kendi projesinin durumunu ve kalan revizyon hakkını görebilmelidir."],
             ["İG4", "Her projenin peşin ve kalan ödemeleri takip edilmeli, kalan borç her zaman görünür olmalıdır."]], [0.1, 0.9])]
F += h2("1.4 Sayısal faydalar")
F += [P("Aşağıdaki değerler, yılda 10 proje yapan ve saatlik ücreti 250 TL olan bir freelancer varsayımıyla hesaplanmış <b>hedef</b> değerlerdir."),
      table([["Fayda", "Bugün (tahmin)", "Hedef", "Yıllık değer"],
             ["<b>F1.</b> Müşteri iletişimine (durum sorma, talep toplama) harcanan süre", "Haftada 5 saat", "Haftada 2 saat",
              "3 saat × 48 hafta = 144 saat → " + tl(144 * 250)],
             ["<b>F2.</b> Sözleşme dışı ücretsiz yapılan revizyon", "Proje başına 1,5", "0 (ek revizyon ücretli)",
              "10 proje × 1,5 × 600 TL = " + tl(10 * 1.5 * 600)]], [0.38, 0.17, 0.18, 0.27])]

# maliyet–fayda
UCRET = 250
GEL = 120 * UCRET
YIL_MAL = 2000 + 20 * UCRET
YIL_FAY = 144 * UCRET + 10 * 1.5 * 600
rows = [["Kalem", "Yıl 0", "Yıl 1", "Yıl 2", "Yıl 3"],
        ["Geliştirme (120 saat × 250 TL)", tl(GEL), "—", "—", "—"],
        ["Alan adı ve barındırma", "—", tl(2000), tl(2000), tl(2000)],
        ["Bakım (yılda 20 saat × 250 TL)", "—", tl(20 * UCRET), tl(20 * UCRET), tl(20 * UCRET)],
        ["<b>Toplam maliyet</b>", f"<b>{tl(GEL)}</b>"] + [f"<b>{tl(YIL_MAL)}</b>"] * 3,
        ["F1 zaman tasarrufu", "—"] + [tl(144 * UCRET)] * 3,
        ["F2 ek revizyon geliri", "—"] + [tl(9000)] * 3,
        ["<b>Toplam fayda</b>", "—"] + [f"<b>{tl(YIL_FAY)}</b>"] * 3]
net = [-GEL] + [YIL_FAY - YIL_MAL] * 3
kum, k = [], 0
for x in net:
    k += x; kum.append(k)
rows += [["<b>Net nakit akışı</b>"] + [f"<b>{tl(x)}</b>" for x in net],
         ["<b>Kümülatif</b>"] + [tl(x) for x in kum]]
top_mal = GEL + 3 * YIL_MAL
top_fay = 3 * YIL_FAY
roi = (top_fay - top_mal) / top_mal * 100
geri = GEL / (YIL_FAY - YIL_MAL)
F += h2("1.5 Maliyet–fayda tablosu (3 yıl)")
F += [table(rows, [0.36, 0.16, 0.16, 0.16, 0.16]), Spacer(1, 4),
      P(f"<b>Geri ödeme süresi:</b> {tl(GEL)} ÷ {tl(YIL_FAY - YIL_MAL)} ≈ <b>{geri:.2f} yıl</b> (yaklaşık {geri * 12:.0f} ay). "
        f"<b>3 yıllık yatırım getirisi (ROI):</b> ({tl(top_fay)} − {tl(top_mal)}) ÷ {tl(top_mal)} ≈ <b>%{roi:.0f}</b>. "
        "Sistem bir yıldan kısa sürede kendini amorti ettiği için ekonomik olarak uygundur.")]
F += h2("1.6 Fizibilite değerlendirmesi")
F += [table([["Fizibilite türü", "Değerlendirme", "Sonuç"],
             ["Teknik", "HTML, CSS ve JavaScript bilgisi yeterli. Prototip sunucusuz çalışır; ileride Laravel veya Flask ile sunucu tarafı eklenebilir.", "Uygun"],
             ["Operasyonel", "Müşteri sisteme bir bağlantıyla girer, ek program kurmaz. Telefondan kullanılabilir (PWA).", "Uygun"],
             ["Ekonomik", f"Geri ödeme süresi yaklaşık {geri * 12:.0f} ay, 3 yıllık ROI %{roi:.0f}.", "Uygun"],
             ["Zamanlama", "Prototip 5 günde (9–14 Aralık) tamamlanabilir; tam sürüm için 4 haftalık plan yeterli.", "Uygun"],
             ["Hukuki", "Müşterinin ad, e-posta ve telefon bilgileri kişisel veridir; KVKK aydınlatma metni gerekir.", "Önlemle uygun"]],
            [0.18, 0.64, 0.18])]

# ====================================================================== 2
F += bolum(2, "Proje Yönetimi")
F += h2("2.1 Metodoloji ve gerekçe")
F += [P("Projede <b>çevik (agile) yaklaşım</b> seçilmiştir. Scrum'ın tek kişilik bir projeye uyarlanmış hali kullanılır: işler kısa döngülere (sprint) bölünür, "
        "her döngünün sonunda çalışan bir ara ürün ortaya çıkar. Arayüz <b>prototipleme</b> ile geliştirilir; kullanılabilirlik testinden gelen geri bildirimler bir sonraki döngüde uygulanır."),
      table([["Gerekçe", "Açıklama"],
             ["Gereksinimler değişebilir", "Müşteri ekranları gördükçe yeni istekler ortaya çıkar. Şelale modelinde geriye dönmek pahalıdır; çevik modelde değişiklik bir sonraki döngüye eklenir."],
             ["Erken çalışan ürün", "Arayüz prototipi ilk günlerde çalışır hale gelir ve kullanılabilirlik testi erkenden yapılabilir."],
             ["Tek geliştirici, kısa süre", "Ağır belgeleme ve onay aşamaları yerine kısa döngüler ve günlük ilerleme takibi yeterlidir."],
             ["Neden şelale değil?", "Şelale, gereksinimleri baştan kesin olan büyük projelere uygundur. Bu projede kullanıcı geri bildirimi kritik olduğu için uygun değildir."]],
            [0.26, 0.74]),
      Spacer(1, 4)]
F += [kutu("Sprint 1 (9–10 Aralık): planlama, analiz, use case'ler · Sprint 2 (11–12 Aralık): tasarım ve arayüz kodu · Sprint 3 (13 Aralık): test, kullanılabilirlik testi, düzeltme · 14 Aralık: teslim ve sunum.",
           GRN, GRN_E, "Döngüler:")]
F += h2("2.2 İş kırılım yapısı (WBS)")
F += [fig(FIG + "wbs.png", 16.5, "Şekil 2.1 — FreelanceHub iş kırılım yapısı (6 ana görev)"),
      table([["Kod", "Ana görev", "Çıktı", "Süre", "Tarih"],
             ["1.0", "Planlama", "Sistem talebi, fizibilite, WBS", "0,5 gün", "9 Ara"],
             ["2.0", "Analiz", "Gereksinimler, use case şablonları, flowchart, DFD", "1 gün", "9–10 Ara"],
             ["3.0", "Tasarım", "Mimari, sınıf ve sequence diyagramları, veritabanı, wireframe", "1 gün", "11 Ara"],
             ["4.0", "Geliştirme", "6 ekranlı HTML/CSS/JS arayüz, PWA", "1,5 gün", "11–12 Ara"],
             ["5.0", "Test", "8 test senaryosu, 3 kişiyle kullanılabilirlik testi", "0,5 gün", "13 Ara"],
             ["6.0", "Teslim", "Rapor, sunum, geçiş ve bakım planı", "0,5 gün", "13–14 Ara"]],
            [0.07, 0.15, 0.48, 0.12, 0.18])]

# ====================================================================== 3
F += bolum(3, "Gereksinimler")
F += h2("3.1 İşlevsel gereksinimler")
F += [table([["Kod", "İşlevsel gereksinim", "İş gereks."],
             ["FG1", "Sistem, kullanıcının <b>freelancer</b> veya <b>müşteri</b> rolüyle giriş yapmasını sağlamalı ve her role kendi ekranlarını göstermelidir.", "İG3"],
             ["FG2", "Freelancer; proje adı, müşteri, bütçe, teslim tarihi ve revizyon hakkı girerek <b>yeni proje oluşturabilmelidir</b>.", "İG1"],
             ["FG3", "Sistem projeleri durumlarıyla (Aktif, Revizyonda, Tamamlandı) <b>listelemeli</b>, duruma göre filtreleme ve adla arama yapılabilmelidir.", "İG1, İG3"],
             ["FG4", "Müşteri, teslim edilen işe başlık, açıklama ve öncelik girerek <b>revizyon talebi gönderebilmelidir</b>.", "İG1"],
             ["FG5", "Sistem her talepte <b>kalan revizyon hakkını kontrol etmeli</b>; hak bittiyse talebi kaydetmemeli ve ek ücretli revizyon teklif etmelidir.", "İG2"],
             ["FG6", "Freelancer <b>ödeme kaydedebilmeli</b>; sistem peşin, kalan ve ödenen tutarları ile kalan borcu göstermelidir.", "İG4"]],
            [0.08, 0.8, 0.12])]
F += h2("3.2 İşlevsel olmayan (ölçülebilir) gereksinimler")
F += [table([["Kod", "Tür", "Gereksinim", "Ölçüt"],
             ["İOG1", "Performans", "Ekranlar arası geçiş hızlı olmalıdır.", "Her ekran 1 saniyeden kısa sürede açılır."],
             ["İOG2", "Duyarlılık", "Arayüz telefonda düzgün görünmelidir.", "360 px genişlikte yatay kaydırma yok; dokunma alanları en az 44×44 px."],
             ["İOG3", "Kullanılabilirlik", "İlk kez kullanan müşteri revizyon talebini kolayca gönderebilmelidir.", "3 kişilik testte en az 3 kişiden 2'si 2 dakikadan kısa sürede tamamlar."],
             ["İOG4", "Erişilebilirlik", "Metinler okunaklı, form alanları anlaşılır olmalıdır.", "Kontrast oranı en az 4,5:1; her form alanının görünür etiketi var."],
             ["İOG5", "Çevrimdışı çalışma", "Uygulama internetsiz açılabilmelidir.", "Bağlantı kesikken 6 ekranın 6'sı da açılır (PWA önbelleği)."],
             ["İOG6", "Güvenlik", "Müşteri yalnızca kendi projelerini görmelidir.", "Başka müşterinin projesi istendiğinde erişim %100 engellenir."]],
            [0.08, 0.15, 0.37, 0.4])]

# ====================================================================== 4
F += bolum(4, "Use Case'ler")
F += [P("Sistemde iki aktör vardır: <b>Müşteri</b> ve <b>Freelancer</b>. Ana use case <b>UC1 Revizyon Talebi Gönder</b>'dir; sonraki bölümlerdeki süreç modeli, "
        "sequence diyagramları, arayüz ve testler bu use case'e göre hazırlanmıştır."),
      fig(FIG + "usecase.png", 15.5, "Şekil 4.1 — FreelanceHub use case diyagramı"),
      kutu("<b>Ön koşul</b>, use case başlamadan önce zaten doğru olması gereken durumdur (ör. müşterinin giriş yapmış olması). "
           "<b>Tetikleyici</b> ise use case'i başlatan olaydır (ör. müşterinin \"Revizyon İste\" butonuna basması).", LIGHT, ACC, "Not:")]


def uc_sablon(rows):
    return kv(rows, 0.22)


F += h2("4.1 UC1 — Revizyon Talebi Gönder (ANA USE CASE)")
F += [uc_sablon([
    ("Kimlik / ad", "UC1 — Revizyon Talebi Gönder"),
    ("Birincil aktör", "Müşteri"),
    ("İkincil aktör", "Freelancer (talep bildirimini alır)"),
    ("Açıklama", "Müşteri, freelancer'ın teslim ettiği işte değişiklik ister. Sistem kalan revizyon hakkını kontrol eder ve talebi kaydeder."),
    ("Ön koşul", "Müşteri giriş yapmıştır ve projede en az bir teslim yayınlanmıştır."),
    ("Tetikleyici", "Müşterinin proje detay ekranında <b>\"Revizyon İste\"</b> butonuna basması."),
    ("Normal akış", "1. Müşteri proje detay ekranını açar.<br/>2. Sistem son teslimi ve kalan revizyon hakkını gösterir (ör. \"2 / 3 hak kaldı\").<br/>"
                    "3. Müşteri \"Revizyon İste\" butonuna basar.<br/>4. Sistem revizyon talebi formunu açar.<br/>"
                    "5. Müşteri başlık, açıklama ve öncelik bilgisini girip \"Gönder\"e basar.<br/>6. Sistem zorunlu alanları doğrular.<br/>"
                    "7. Sistem kalan revizyon hakkının 0'dan büyük olduğunu kontrol eder.<br/>"
                    "8. Sistem talebi \"Bekliyor\" durumuyla kaydeder ve kalan hakkı 1 azaltır.<br/>"
                    "9. Sistem freelancer'a bildirim gönderir, müşteriye talep numarasıyla onay mesajı gösterir."),
    ("İstisna akışı", "<b>6a. Eksik veya hatalı giriş:</b> Başlık boşsa veya açıklama 20 karakterden kısaysa sistem ilgili alanın altında uyarı gösterir ve formu göndermez. Akış 5. adıma döner.<br/>"
                      "<b>7a. Revizyon hakkı bitti:</b> Kalan hak 0 ise sistem talebi kaydetmez, \"Revizyon hakkınız bitti\" mesajını ve 600 TL'lik ek ücretli revizyon teklifini gösterir. "
                      "Müşteri teklifi kabul ederse talep \"Ücretli\" olarak kaydedilir ve projeye 600 TL'lik ödeme kalemi eklenir. Reddederse use case sona erer."),
    ("Son koşul", "Talep kaydedilmiştir, kalan revizyon hakkı güncellenmiştir ve freelancer bilgilendirilmiştir."),
    ("İlgili gereksinimler", "FG4, FG5, İOG3")])]
F += h2("4.2 UC2 — Proje Oluştur")
F += [uc_sablon([
    ("Kimlik / ad", "UC2 — Proje Oluştur"),
    ("Birincil aktör", "Freelancer"),
    ("Ön koşul", "Freelancer giriş yapmıştır."),
    ("Tetikleyici", "Freelancer'ın yeni bir müşteriyle anlaşma yapması."),
    ("Normal akış", "1. Freelancer \"Yeni Proje\" butonuna basar.<br/>2. Sistem proje formunu açar.<br/>"
                    "3. Freelancer proje adı, müşteri adı ve e-postası, bütçe, teslim tarihi ve revizyon hakkını (varsayılan 3) girer.<br/>"
                    "4. Sistem alanları doğrular.<br/>5. Sistem projeyi \"Aktif\" durumuyla kaydeder, bütçenin %50'si için peşin ödeme kalemi ve %50'si için kalan ödeme kalemi oluşturur.<br/>"
                    "6. Sistem projeyi listede gösterir ve müşteri için giriş bağlantısı üretir."),
    ("İstisna akışı", "<b>4a.</b> Bütçe boşsa veya 0'dan küçükse ya da teslim tarihi bugünden önceyse sistem uyarı gösterir, kayıt yapılmaz.<br/>"
                      "<b>4b.</b> Aynı müşteri için aynı adda aktif bir proje varsa sistem \"Bu proje zaten var\" uyarısı gösterir."),
    ("Son koşul", "Proje ve iki ödeme kalemi oluşturulmuştur."),
    ("İlgili gereksinimler", "FG2, FG6")])]
F += h2("4.3 UC3 — Ödeme Kaydet")
F += [uc_sablon([
    ("Kimlik / ad", "UC3 — Ödeme Kaydet"),
    ("Birincil aktör", "Freelancer"),
    ("Ön koşul", "Projede ödenmemiş en az bir ödeme kalemi vardır."),
    ("Tetikleyici", "Müşteriden ödeme gelmesi."),
    ("Normal akış", "1. Freelancer ödemeler ekranını açar.<br/>2. Sistem projelerin ödeme kalemlerini ve kalan borcu listeler.<br/>"
                    "3. Freelancer ilgili kalemi seçip tutarı ve tarihi girer.<br/>4. Sistem tutarı doğrular.<br/>"
                    "5. Sistem kalemi \"Ödendi\" yapar ve kalan borcu günceller.<br/>6. Bütün kalemler ödendiyse ve proje teslim edildiyse proje durumu \"Tamamlandı\" olur."),
    ("İstisna akışı", "<b>4a.</b> Girilen tutar kalemin kalan tutarından büyükse sistem \"Tutar kalan borçtan fazla\" uyarısı gösterir, kayıt yapılmaz.<br/>"
                      "<b>4b.</b> Girilen tutar kalan tutardan küçükse kalem \"Kısmi ödendi\" olarak kaydedilir ve kalan tutar gösterilir."),
    ("Son koşul", "Ödeme kaydedilmiş, kalan borç güncellenmiştir."),
    ("İlgili gereksinimler", "FG6")])]


# ====================================================================== 5
F += bolum(5, "Süreç Modeli")
F += [P("Bu bölümde ana use case (UC1 Revizyon Talebi Gönder) için akış şeması çizilmiş, ardından sistemin dış dünyayla ilişkisi context diyagramı ve Level 0 DFD ile gösterilmiştir.")]
F += h2("5.1 Flowchart — UC1 Revizyon Talebi Gönder")
F += [fig(FIG + "flowchart.png", 14.5, "Şekil 5.1 — UC1 akış şeması"),
      table([["Sembol", "Anlamı", "Bu şemadaki örnek"],
             ["Oval", "Başla / bitir", "BAŞLA, BİTİR"],
             ["Paralelkenar", "Girdi veya çıktı", "Başlık, açıklama ve öncelik girilir"],
             ["Dikdörtgen", "İşlem", "Talep \"Bekliyor\" kaydedilir, kalan hak 1 azaltılır"],
             ["Eşkenar dörtgen", "Karar (Evet / Hayır)", "Kalan hak > 0 mı?"]], [0.2, 0.25, 0.55]),
      Spacer(1, 3),
      P("Şemada iki karar noktası vardır. İlki form alanlarının doğruluğunu kontrol eder; hatalı girişte müşteri forma geri döner (istisna 6a). "
        "İkincisi revizyon hakkını kontrol eder; hak bitmişse ek ücretli revizyon teklifi gösterilir (istisna 7a).")]
F += h2("5.2 Context diyagramı")
F += [fig(FIG + "context.png", 16, "Şekil 5.2 — FreelanceHub context diyagramı"),
      P("Context diyagramında bütün sistem tek bir süreç (0) olarak gösterilir. Sistemle veri alışverişi yapan üç dış varlık vardır: <b>Müşteri</b>, <b>Freelancer</b> ve bildirimleri ileten "
        "<b>E-posta Servisi</b>. Veri depoları bu seviyede gösterilmez.")]
F += h2("5.3 Level 0 DFD")
F += [fig(FIG + "dfd0.png", 16.5, "Şekil 5.3 — FreelanceHub Level 0 veri akış diyagramı (Gane–Sarson gösterimi)"),
      table([["Süreç", "Görevi", "Kullandığı veri deposu"],
             ["1.0 Kullanıcıyı Doğrula", "Giriş bilgilerini kontrol eder, kullanıcının rolünü belirler.", "D1 Kullanıcılar"],
             ["2.0 Projeleri Yönet", "Proje oluşturur, teslimleri kaydeder, proje durumunu gösterir.", "D2 Projeler, D4 Teslimler"],
             ["3.0 Revizyon Talebini İşle", "Talebi doğrular, kalan hakkı kontrol eder, talebi kaydeder veya ek ücret teklif eder.", "D2, D3 Revizyon Talepleri, D5"],
             ["4.0 Ödemeleri Yönet", "Ödemeleri kaydeder, kalan borcu hesaplar.", "D5 Ödeme Kalemleri"],
             ["5.0 Bildirim Gönder", "Yeni talebi freelancer'a e-postayla bildirir.", "—"]], [0.27, 0.5, 0.23]),
      Spacer(1, 3),
      kutu("Context diyagramındaki her giriş ve çıkış akışı (giriş bilgileri, revizyon talebi, teklif yanıtı, proje bilgileri ve teslim, ödeme bilgisi, proje durumu, "
           "talep onayı, proje listesi, ödeme özeti, bildirim e-postası) Level 0 DFD'de de aynen yer alır. Böylece iki diyagram birbiriyle <b>dengelidir</b> (balancing).",
           GRN, GRN_E, "Dengeleme:")]

# ====================================================================== 6
F += bolum(6, "Strateji ve Mimari")
F += h2("6.1 Ağırlıklı alternatif matrisi")
F += [P("Sorunu çözmek için üç alternatif değerlendirilmiştir: <b>A1</b> hazır bir görev aracı (Trello veya Notion) kullanmak, <b>A2</b> mevcut yöntemi (Excel + WhatsApp) düzenlemek, "
        "<b>A3</b> özel bir web uygulaması (PWA) geliştirmek. Her ölçüte 1–5 arası puan verilmiş, puan ağırlıkla çarpılmıştır.")]
KRIT = [("Revizyon hakkının otomatik takibi", 25, 2, 1, 5), ("Müşterinin proje durumunu kendisi görmesi", 20, 4, 1, 5),
        ("Maliyet", 20, 3, 5, 4), ("Mobil ve çevrimdışı kullanım", 15, 4, 2, 5),
        ("Kurulum / geliştirme süresi", 10, 5, 5, 2), ("Özelleştirme ve büyüme", 10, 2, 1, 5)]
rows = [["Ölçüt", "Ağırlık", "A1 Trello/Notion", "A2 Excel+WhatsApp", "A3 Özel PWA"]]
top = [0, 0, 0]
for ad, w, *p in KRIT:
    rows.append([ad, f"%{w}"] + [f"{x} → {x * w / 100:.2f}" for x in p])
    for i, x in enumerate(p):
        top[i] += x * w / 100
rows.append(["<b>Ağırlıklı toplam (5 üzerinden)</b>", "<b>%100</b>"] + [f"<b>{t:.2f}</b>" for t in top])
F += [table(rows, [0.34, 0.1, 0.18, 0.2, 0.18]), Spacer(1, 3),
      P(f"<b>Sonuç:</b> A3 Özel PWA {top[2]:.2f} puanla seçilmiştir. Hazır araçlar revizyon hakkını otomatik takip edemez ve müşteriye özel bir görünüm sunmaz. "
        "Excel ve WhatsApp ucuzdur ama bugünkü sorunların kaynağıdır. Özel uygulamanın tek zayıf yanı geliştirme süresidir; bu da prototipin 5 günde tamamlanabilmesiyle karşılanır.")]
F += h2("6.2 Mimari seçimi ve gerekçe")
F += [fig(FIG + "mimari.png", 16.5, "Şekil 6.1 — Prototip mimarisi ve hedef 3 katmanlı mimari"),
      P("<b>Prototip</b> (bu ödev), tarayıcıda çalışan tek sayfalık bir istemci uygulamasıdır. Ekranlar arası gezinme JavaScript ile yapılır, örnek veri <i>js/veri.js</i> dosyasında durur, "
        "talep ve revizyon hakkı değişiklikleri tarayıcının localStorage alanında saklanır. Service worker (<i>sw.js</i>) dosyaları önbelleğe aldığı için uygulama internetsiz açılır."),
      P("<b>Hedef sürüm</b> 3 katmanlı istemci–sunucu mimarisidir: sunum katmanı aynı PWA arayüzü, iş mantığı katmanı Laravel ile yazılmış bir REST API, veri katmanı MySQL'dir."),
      table([["Gerekçe", "Açıklama"],
             ["İki taraf, farklı cihazlar", "Freelancer ve müşteri farklı yerlerden ve cihazlardan bağlanır. Web uygulaması kurulum gerektirmez, bir bağlantıyla açılır."],
             ["Telefon öncelikli kullanım", "PWA, telefona uygulama gibi kurulabilir ve internetsiz açılabilir (İOG2, İOG5)."],
             ["İş kuralının güvenliği", "Hedef sürümde revizyon hakkı kontrolü sunucuda yapılır. Böylece müşteri tarayıcıda veriyi değiştirerek hakkını artıramaz (İOG6)."],
             ["Kademeli geçiş", "Prototipteki arayüz hedef sürümde aynen kullanılır; sadece veri katmanı localStorage'dan API'ye taşınır."]], [0.26, 0.74])]
F += h2("6.3 Donanım ve yazılım tablosu")
F += [table([["Ortam", "Donanım", "Yazılım"],
             ["Geliştirme", "Dizüstü bilgisayar", "VS Code, Git ve GitHub, Chrome DevTools (360 px cihaz görünümü), Python (rapor şekilleri)"],
             ["Kullanıcı (istemci)", "Akıllı telefon (en az 360 px ekran) veya bilgisayar", "Güncel bir tarayıcı: Chrome, Edge, Safari veya Firefox"],
             ["Prototip barındırma", "Gerekmez", "index.html dosyadan açılır; istenirse GitHub Pages"],
             ["Hedef sunucu", "VPS: 2 vCPU, 4 GB RAM, 40 GB SSD", "Ubuntu 24.04, Nginx, PHP 8.3 + Laravel, MySQL 8, Let's Encrypt SSL"],
             ["Yedekleme", "Bulut depolama", "Günlük otomatik veritabanı yedeği"]], [0.2, 0.3, 0.5])]

# ====================================================================== 7
F += bolum(7, "Sınıf Diyagramı")
F += [fig(FIG + "sinif.png", 12.5, "Şekil 7.1 — FreelanceHub sınıf diyagramı"),
      table([["Sınıf", "Sorumluluğu"],
             ["Kullanici (soyut)", "Ortak kullanıcı bilgileri ve giriş işlemi. Tek başına nesnesi oluşturulmaz."],
             ["Freelancer", "Proje oluşturur, teslim yükler, ödeme kaydeder."],
             ["Musteri", "Kendi projelerini görür, revizyon talebi gönderir."],
             ["Proje", "Bütçe, teslim tarihi ve revizyon hakkını tutar; kalan hakkı kontrol eder ve azaltır."],
             ["Teslim", "Freelancer'ın yayınladığı her sürüm."],
             ["RevizyonTalebi", "Müşterinin bir teslim hakkındaki değişiklik isteği; ücretli olup olmadığını tutar."],
             ["OdemeKalemi / Odeme", "Peşin, kalan ve ek revizyon kalemleri ile bunlara yapılan ödemeler."]], [0.26, 0.74]),
      Spacer(1, 3),
      ul(["<b>Kalıtım:</b> Freelancer ve Musteri, soyut Kullanici sınıfından türer (içi boş üçgenli ok). Ortak alanlar ve giriş işlemi tek yerde tanımlanır.",
          "<b>Çokluklar:</b> Bir freelancer 0..* projeyi yönetir; bir müşterinin 1..* projesi vardır; bir projenin 0..* teslimi ve 0..* revizyon talebi, en az bir (1..*) ödeme kalemi olur.",
          "<b>Bileşim (dolu baklava):</b> Teslim, RevizyonTalebi ve OdemeKalemi projeye aittir; proje silinirse onlar da silinir."])]

# ====================================================================== 8
F += bolum(8, "Sequence Diyagramları")
F += h2("8.1 Normal akış — revizyon talebi kaydedilir")
F += [fig(FIG + "seq_normal.png", 16.5, "Şekil 8.1 — UC1 normal akış sequence diyagramı"),
      P("Müşteri formu gönderdiğinde <i>TalepKontrol</i> önce formu doğrular, sonra <i>Proje</i> nesnesine kalan hakkı sorar. Hak olduğu için talep kaydedilir, hak bir azaltılır ve freelancer'a bildirim gider. "
        "Düz oklar çağrıyı, kesikli oklar dönüşü gösterir.")]
F += [PageBreak(), P("8.2 Hata durumu — alt kutusu", "h2")]
F += [fig(FIG + "seq_hata.png", 16.5, "Şekil 8.2 — UC1 hata durumları sequence diyagramı"),
      P("<b>alt</b> kutusu iki seçenekli bir durumu gösterir: üst bölümde form alanları geçersizdir ve müşteriye uyarı gösterilir (istisna 6a); alt bölümde kalan hak 0'dır ve "
        "ek ücretli revizyon teklifi gösterilir (istisna 7a). İçteki <b>opt</b> kutusu yalnızca müşteri teklifi kabul ederse çalışan isteğe bağlı adımları gösterir.")]

# ====================================================================== 9
F += bolum(9, "Veritabanı")
F += h2("9.1 Varlık–ilişki diyagramı")
F += [fig(FIG + "er.png", 10.5, "Şekil 9.1 — FreelanceHub ER diyagramı (PK: birincil anahtar, FK: yabancı anahtar, UK: benzersiz)")]
F += h2("9.2 Tablolar")
F += [table([["Tablo", "Sütunlar (PK / FK işaretli)", "İlişki"],
             ["kullanicilar", "<b>id (PK)</b>, ad, eposta (benzersiz), sifre_hash, rol (freelancer / musteri), telefon, firma", "—"],
             ["projeler", "<b>id (PK)</b>, <i>freelancer_id (FK)</i>, <i>musteri_id (FK)</i>, ad, butce, teslim_tarihi, revizyon_hakki, kalan_hak, durum",
              "kullanicilar 1 — N projeler (iki kez)"],
             ["teslimler", "<b>id (PK)</b>, <i>proje_id (FK)</i>, surum_no, aciklama, dosya_adi, tarih", "projeler 1 — N teslimler"],
             ["revizyon_talepleri", "<b>id (PK)</b>, <i>proje_id (FK)</i>, <i>teslim_id (FK)</i>, <i>musteri_id (FK)</i>, baslik, aciklama, oncelik, durum, ucretli, tarih",
              "projeler, teslimler, kullanicilar 1 — N"],
             ["odeme_kalemleri", "<b>id (PK)</b>, <i>proje_id (FK)</i>, tur (pesin / kalan / ek_revizyon), tutar, odenen, durum, vade", "projeler 1 — N"],
             ["odemeler", "<b>id (PK)</b>, <i>kalem_id (FK)</i>, tutar, tarih", "odeme_kalemleri 1 — N"]], [0.19, 0.55, 0.26])]
F += h2("9.3 Normalizasyon örneği")
F += [P("Freelancer'ın bugün kullandığı tek parça \"proje takip tablosu\" adım adım normalleştirilmiştir."),
      P("<b>Normalleştirilmemiş hali:</b> Bir hücrede birden fazla revizyon var (tekrar eden grup)."),
      table([["ProjeNo", "ProjeAdı", "MüşteriAdı", "MüşteriEposta", "Revizyonlar"],
             ["P1", "Kafe sitesi", "Ayşe Kaya", "ayse@ornek.com", "R1: Logo büyüsün; R2: Menü rengi değişsin"],
             ["P2", "Kafe menü PDF", "Ayşe Kaya", "ayse@ornek.com", "R1: Fiyatlar güncellensin"]], [0.11, 0.17, 0.16, 0.2, 0.36]),
      Spacer(1, 3),
      P("<b>1NF:</b> Her hücrede tek değer olur; her revizyon ayrı satıra yazılır. Birincil anahtar (ProjeNo, TalepNo) olur."),
      table([["ProjeNo (PK)", "TalepNo (PK)", "ProjeAdı", "MüşteriAdı", "MüşteriEposta", "TalepBaşlığı"],
             ["P1", "R1", "Kafe sitesi", "Ayşe Kaya", "ayse@ornek.com", "Logo büyüsün"],
             ["P1", "R2", "Kafe sitesi", "Ayşe Kaya", "ayse@ornek.com", "Menü rengi değişsin"],
             ["P2", "R1", "Kafe menü PDF", "Ayşe Kaya", "ayse@ornek.com", "Fiyatlar güncellensin"]], [0.13, 0.13, 0.17, 0.15, 0.2, 0.22]),
      Spacer(1, 3),
      P("<b>2NF:</b> ProjeAdı, MüşteriAdı ve MüşteriEposta anahtarın tamamına değil yalnızca ProjeNo'ya bağlıdır (kısmi bağımlılık). Bu sütunlar ayrı tabloya alınır:"),
      table([["Tablo", "Sütunlar"],
             ["PROJE", "<b>ProjeNo (PK)</b>, ProjeAdı, MüşteriAdı, MüşteriEposta"],
             ["TALEP", "<b>ProjeNo (PK, FK)</b>, <b>TalepNo (PK)</b>, TalepBaşlığı"]], [0.2, 0.8]),
      Spacer(1, 3),
      P("<b>3NF:</b> MüşteriAdı, ProjeNo'ya doğrudan değil müşteri üzerinden bağlıdır (geçişli bağımlılık); Ayşe Kaya'nın e-postası değişirse birçok satır güncellenmek zorunda kalır. "
        "Müşteri bilgisi kendi tablosuna alınır:"),
      table([["Tablo", "Sütunlar"],
             ["MUSTERI", "<b>MusteriID (PK)</b>, Ad, Eposta"],
             ["PROJE", "<b>ProjeNo (PK)</b>, ProjeAdı, <i>MusteriID (FK)</i>"],
             ["TALEP", "<b>ProjeNo (PK, FK)</b>, <b>TalepNo (PK)</b>, TalepBaşlığı"]], [0.2, 0.8]),
      Spacer(1, 3),
      P("Son halde her bilgi tek yerde tutulur. Bu yapı, 9.2'deki <i>kullanicilar</i>, <i>projeler</i> ve <i>revizyon_talepleri</i> tablolarının temelidir.")]


# ====================================================================== 10
import json
F += bolum(10, "Arayüz Tasarımı")
F += h2("10.1 Wireframe'ler")
F += [P("Kodlamadan önce ana use case'in geçtiği ekranlar düşük doğruluklu (gri, renksiz) wireframe olarak çizilmiştir. Amaç renklerle değil, "
        "ekrandaki bilgilerin yerleşimi ve kullanıcının izleyeceği yol ile ilgilenmektir."),
      fig(FIG + "wireframe.png", 16.5, "Şekil 10.1 — Dört wireframe: W1 proje listesi, W2 proje detayı, W3 revizyon formu, W4 hak bitti uyarısı"),
      table([["Wireframe", "Ekran", "Tasarım kararı"],
             ["W1", "E2 Proje listesi", "Arama kutusu ve durum filtreleri listenin üstünde; her kartta kalan revizyon hakkı noktalarla gösteriliyor."],
             ["W2", "E3 Proje detayı", "\"Revizyon İste\" düğmesi kalan hak bilgisinin hemen altında; müşteri karar vermeden önce hakkını görüyor."],
             ["W3", "E4 Revizyon formu", "Zorunlu alanlar yıldızla işaretli; açıklama için karakter sayacı var; hata mesajı alanın altında çıkıyor."],
             ["W4", "E4 Hata durumu", "Hak bittiğinde talep kaybolmuyor; ek ücret açıkça yazılıyor ve tek düğmeyle kabul edilebiliyor."]], [0.12, 0.22, 0.66])]

KU = json.loads((KOK / "kullanilabilirlik.json").read_text(encoding="utf-8"))


def d(x):
    return x if str(x).strip() else "…"


F += h2("10.2 Kullanılabilirlik testi (3 kişi)")
F += [P("<b>Yöntem:</b> Her katılımcı uygulamayı telefon genişliğinde (360 px) kullanmıştır. Katılımcıya yalnızca görevler okunmuş, yardım edilmemiştir. "
        "Katılımcıdan düşündüklerini sesli söylemesi istenmiş (sesli düşünme yöntemi), gözlemci süreyi, başarıyı ve hata sayısını not etmiştir. "
        f"Test tarihi: {d(KU['tarih'])}."),
      table([["Görev", "Açıklama", "Başarı ölçütü"],
             ["G1", "Müşteri olarak giriş yapın ve \"Köşe Kafe web sitesi\" projesinde kaç revizyon hakkınız kaldığını bulun.", "Doğru sayıyı söylemek"],
             ["G2", "Bu projeye revizyon talebi gönderin (ana use case).", "Talep numarasını görmek; İOG3: 2 dakikadan kısa"],
             ["G3", "\"Kafe menü tasarımı\" projesine talep göndermeyi deneyin ve çıkan mesaja göre karar verin.", "Hak bittiğini ve ek ücreti anlamak"]],
            [0.09, 0.61, 0.3]),
      Spacer(1, 3)]
rows = [["Katılımcı", "Profil", "G1 süre / başarı / hata", "G2 süre / başarı / hata", "G3 süre / başarı / hata", "Memnuniyet (1–5)"]]
for k in KU["katilimcilar"]:
    s = KU["sonuclar"][k["kod"]]
    rows.append([k["kod"], d(k["profil"])] + [f"{d(s[g]['sure'])} sn / {d(s[g]['basari'])} / {d(s[g]['hata'])}" for g in ("G1", "G2", "G3")] + [d(s["memnuniyet"])])
F += [table(rows, [0.1, 0.18, 0.19, 0.19, 0.19, 0.15]), Spacer(1, 3)]
yorumlar = [f"<b>{k['kod']}:</b> {KU['sonuclar'][k['kod']]['yorum']}" for k in KU["katilimcilar"] if KU["sonuclar"][k["kod"]]["yorum"].strip()]
if yorumlar:
    F += [P("<b>Katılımcı yorumları</b>"), ul(yorumlar)]
g2 = [KU["sonuclar"][k["kod"]]["G2"] for k in KU["katilimcilar"]]
if all(str(x["sure"]).strip() for x in g2):
    basarili = sum(1 for x in g2 if str(x["basari"]).lower().startswith("e") and float(x["sure"]) < 120)
    F += [P(f"<b>İOG3 değerlendirmesi:</b> 3 katılımcıdan {basarili}'i revizyon talebini 2 dakikadan kısa sürede gönderdi. "
            f"Ölçüt (3 kişiden en az 2'si) {'<b>karşılandı</b>' if basarili >= 2 else '<b>karşılanmadı</b>'}.")]
bul = [b for b in KU["bulgular"] if b["bulgu"].strip()]
F += [table([["Bulgu", "Yapılan iyileştirme"]] + ([[b["bulgu"], d(b["iyilestirme"])] for b in bul] or [["…", "…"], ["…", "…"]]), [0.5, 0.5])]
if not bul:
    F += [Spacer(1, 3), kutu("Bu bölümdeki tablolar 3 kişiyle yapılacak testten sonra <i>rapor/kullanilabilirlik.json</i> dosyası doldurularak tamamlanacaktır.", AMB, AMB_E, "Not:")]

# ====================================================================== 11
TS = json.loads((KOK / "test_sonuclari.json").read_text(encoding="utf-8"))
SON = {s["id"]: s for s in TS["sonuc"]}
F += bolum(11, "Test Planı")
F += [P("Test senaryoları normal akış, istisna akışı ve sınır değer durumlarını kapsar. Sınır değer testlerinde kuralın tam sınırı ve sınırın bir adım ötesi birlikte denenmiştir "
        "(ör. açıklama için 19 ve 20 karakter). Testler 360 px telefon görünümünde ve internet bağlantısı kapalıyken uygulanmış, her testten önce demo verisi sıfırlanmıştır."),
      ]
TESTLER = [
    ("T1", "Normal", "UC1, FG4, FG5", "Ayşe Kaya; proje \"Köşe Kafe web sitesi\" (hak 2/3). Geçerli başlık, 20+ karakter açıklama, öncelik \"Orta\"."),
    ("T2", "İstisna", "UC1-6a, FG4", "Aynı proje; başlık boş, diğer alanlar geçerli."),
    ("T3", "Sınır değer", "UC1-6a, FG4", "Açıklama önce 19, sonra 20 karakter."),
    ("T4", "İstisna", "UC1-7a, FG5", "Proje \"Kafe menü tasarımı\" (hak 0/3); geçerli form."),
    ("T5", "Normal", "UC1-7a, FG5, FG6", "T4'ün devamı: \"600 TL'yi kabul et ve gönder\"."),
    ("T6", "Sınır değer", "UC2-4a, FG2", "Freelancer; yeni proje, teslim tarihi önce dün, sonra bugün."),
    ("T7", "Sınır değer", "UC3-4a, FG6", "Ödemeler; 6.000 TL kalan kaleme önce 6.001 TL, sonra 6.000 TL."),
    ("T8", "Normal / güvenlik", "FG1, FG3, İOG6", "Ayşe Kaya ile giriş; liste, \"menü\" araması ile \"Aktif\" filtresi birlikte, başka müşterinin projesinin adresi (#/proje/3)."),
]
rows = [["Kod", "Tür", "İlgili", "Girdi / adımlar", "Beklenen sonuç", "Gerçek sonuç", "Durum"]]
for kod, tur, ilgili, girdi in TESTLER:
    s = SON[kod]
    rows.append([f"<b>{kod}</b>", tur, ilgili, girdi, s["beklenen"], s["gercek"].replace("ücretli=true", "ücretli: evet").replace(" · ", "<br/>"),
                 '<font color="#1B7F3A"><b>Geçti</b></font>' if s["gecti"] else '<font color="#B42318"><b>Kaldı</b></font>'])
F += [table(rows, [0.06, 0.1, 0.11, 0.23, 0.2, 0.2, 0.1]), Spacer(1, 4),
      P(f"<b>Sonuç:</b> {sum(1 for s in TS['sonuc'] if s['gecti'])} / {len(TS['sonuc'])} test geçti."),
      P("İşlevsel olmayan gereksinimler de ölçülerek kontrol edilmiştir:"),
      table([["Kod", "Ölçüt", "Ölçülen değer", "Durum"],
             ["İOG1", "Ekran 1 saniyeden kısa sürede açılır", "İlk açılış 29 ms; ekranlar arası geçiş 0–16 ms", "Karşılandı"],
             ["İOG2", "360 px'te yatay kaydırma yok", "6 ekranın 6'sında sayfa genişliği 360 px", "Karşılandı"],
             ["İOG3", "3 kişiden en az 2'si talebi 2 dakikadan kısa sürede gönderir", "Kullanılabilirlik testine bakınız (10.2)", "Teste bağlı"],
             ["İOG4", "Kontrast en az 4,5:1; her alanın etiketi var", "En düşük kontrast 4,8:1 (rozetler); ana metin 15,6:1; etiketsiz alan 0", "Karşılandı"],
             ["İOG5", "İnternetsiz 6 ekran açılır", "Dosyadan açılışta ve PWA önbelleğiyle bağlantı kapalıyken açıldı", "Karşılandı"],
             ["İOG6", "Başka müşterinin projesine erişim %100 engellenir", "T8: \"Bu sayfayı görme yetkiniz yok\"", "Karşılandı"]], [0.09, 0.33, 0.43, 0.15])]

# ====================================================================== 12
F += bolum(12, "Geçiş ve Bakım")
F += h2("12.1 Geçiş stratejisi")
F += [table([["Strateji", "Açıklama", "Bu proje için"],
             ["Doğrudan", "Eski yöntem bir günde bırakılır.", "Riskli: hata olursa müşteri iletişimi kopar."],
             ["Paralel", "Eski ve yeni yöntem birlikte yürür.", "Güvenli ama iki yerde kayıt tutmak yorucu."],
             ["Pilot", "Önce küçük bir grupla denenir.", "<b>Seçildi:</b> tek müşteriyle denenir."],
             ["Aşamalı", "Özellikler parça parça devreye alınır.", "Prototipte bütün özellikler zaten hazır."]], [0.15, 0.4, 0.45]),
      Spacer(1, 3),
      P("<b>Seçilen yol: pilot + kısa paralel çalışma.</b> Sistem önce bir pilot müşteriyle kullanılır. Bu sürede WhatsApp da açık kalır (paralel), "
        "böylece bir sorun çıkarsa iletişim kesilmez. Pilot başarılı olursa bütün yeni projeler sisteme alınır."),
      table([["Hafta", "Adım", "Başarı ölçütü"],
             ["1", "Freelancer sistemi kendi deneme projesiyle kullanır; veri taşıma yapılır.", "Açık projelerin tamamı sistemde"],
             ["2–3", "Pilot: bir müşteri revizyon taleplerini sistemden gönderir, WhatsApp paralel açıktır.", "Taleplerin en az %80'i sistemden gelir"],
             ["4", "Bütün yeni projeler sistemde açılır; müşterilere kısa kullanım notu gönderilir.", "Yeni projelerin %100'ü sistemde"],
             ["5+", "WhatsApp yalnızca acil durumlar için kullanılır.", "Durum soran mesajlarda azalma (F1)"]], [0.1, 0.62, 0.28])]
F += h2("12.2 Veri taşıma")
F += [P("Mevcut veriler freelancer'ın Excel tablosunda ve WhatsApp yazışmalarındadır. Taşıma beş adımda yapılır:"),
      ul(["<b>Dışa aktar:</b> Excel tablosu UTF-8 CSV olarak kaydedilir.",
          "<b>Temizle:</b> Aynı müşterinin farklı yazılmış kayıtları birleştirilir, tarihler YYYY-AA-GG biçimine çevrilir, boş bütçeler tamamlanır.",
          "<b>Eşle:</b> Her Excel sütunu aşağıdaki tabloya göre veritabanı sütununa eşlenir.",
          "<b>İçe aktar:</b> Prototipte veriler <i>js/veri.js</i> dosyasına, hedef sürümde Laravel içe aktarma komutuyla veritabanına yüklenir.",
          "<b>Doğrula:</b> Kayıt sayıları, toplam alacak tutarı ve rastgele seçilen 3 projenin bilgileri Excel ile karşılaştırılır."]),
      table([["Excel sütunu", "Hedef tablo.sütun", "Dönüşüm"],
             ["Müşteri adı, E-posta", "kullanicilar.ad, kullanicilar.eposta", "rol = \"musteri\"; e-postaya göre tekilleştirme"],
             ["Proje", "projeler.ad", "—"],
             ["Ücret", "projeler.butce", "\"12.000 TL\" → 12000"],
             ["Teslim", "projeler.teslim_tarihi", "\"20.12.2026\" → 2026-12-20"],
             ["Alınan avans", "odeme_kalemleri.odenen (tur = peşin)", "Kalan kalem: bütçe − peşin"],
             ["Revizyon notları", "revizyon_talepleri", "Her not ayrı talep; durum \"Tamamlandı\""],
             ["Yapılan revizyon sayısı", "projeler.kalan_hak", "kalan_hak = 3 − yapılan"]], [0.25, 0.38, 0.37])]
F += h2("12.3 Bakım planı")
F += [table([["Bakım türü", "Örnek", "Sıklık / süre"],
             ["Düzeltici", "Kullanıcının bildirdiği hataların giderilmesi", "Bildirimden sonra en geç 48 saat"],
             ["Uyarlayıcı", "Tarayıcı, PHP veya Laravel sürüm değişikliklerine uyum; KVKK değişiklikleri", "6 ayda bir gözden geçirme"],
             ["Mükemmelleştirici", "Yeni özellikler: online ödeme, dosya yükleme, e-posta şablonları", "Her çeyrekte bir sürüm"],
             ["Önleyici", "Bağımlılık güncellemeleri, kayıt (log) inceleme, yedekten geri yükleme denemesi", "Ayda bir"]], [0.2, 0.5, 0.3]),
      Spacer(1, 3),
      ul(["<b>Yedekleme:</b> Veritabanı her gece otomatik yedeklenir, yedekler 30 gün saklanır.",
          "<b>Sürüm yönetimi:</b> Kod Git ile tutulur; her yayın bir sürüm etiketi (ör. v1.1) ve değişiklik notu alır.",
          "<b>Geri bildirim:</b> Müşteriler hata ve önerileri uygulama içindeki bir bağlantıdan iletir; bunlar bakım listesine eklenir."])]

# ====================================================================== SONUÇ
F += [PageBreak(), P("Sonuç", "h1"),
      P("Bu çalışmada freelance bir web geliştiricinin proje, revizyon ve ödeme takibini tek yerde toplayan FreelanceHub sistemi, dersin aşamaları sırayla uygulanarak analiz ve tasarım edilmiştir. "
        "Fizibilite çalışması sistemin yaklaşık 9 ayda kendini amorti ettiğini göstermiştir. Ana use case olan revizyon talebi gönderme, normal akışı ve iki istisna akışıyla birlikte "
        "flowchart, DFD, sequence diyagramları ve çalışan bir arayüzle modellenmiştir. 8 test senaryosunun tamamı geçmiştir."),
      P("Sistemin en önemli katkısı revizyon hakkını otomatik takip etmesidir: hak bittiğinde talep kaybolmaz, ek ücret açıkça gösterilir. Sonraki adım, prototipteki arayüzü "
        "koruyarak veri katmanını Laravel ve MySQL ile sunucuya taşımaktır.")]
F += h2("İzlenebilirlik tablosu")
F += [table([["Gereksinim", "Use case", "Ekran", "Test"],
             ["FG1 Rol ile giriş", "UC1–UC3 (ön koşul)", "E1", "T8"],
             ["FG2 Proje oluşturma", "UC2", "E5", "T6"],
             ["FG3 Listeleme, filtre, arama", "UC1 adım 1", "E2", "T8"],
             ["FG4 Revizyon talebi gönderme", "UC1", "E3, E4", "T1, T2, T3"],
             ["FG5 Revizyon hakkı kontrolü", "UC1 (7a)", "E4", "T1, T4, T5"],
             ["FG6 Ödeme takibi", "UC3, UC1 (7a)", "E6", "T5, T7"],
             ["İOG2 360 px", "Tümü", "E1–E6", "Ölçüm (Bölüm 11)"],
             ["İOG3 Kullanılabilirlik", "UC1", "E3, E4", "Kullanılabilirlik testi (10.2)"],
             ["İOG5 İnternetsiz çalışma", "Tümü", "E1–E6", "Ölçüm (Bölüm 11)"],
             ["İOG6 Yalnızca kendi projesi", "UC1", "E2, E3", "T8"]], [0.34, 0.22, 0.16, 0.28])]
F += h2("Kaynakça")
F += [ul(["Dennis, A., Wixom, B. H. ve Roth, R. M. (2018). <i>Systems Analysis and Design</i> (7. baskı). Wiley.",
          "Kendall, K. E. ve Kendall, J. E. (2019). <i>Systems Analysis and Design</i> (10. baskı). Pearson.",
          "Sistem Analizi ve Tasarımı ders notları (2026). Yalova Üniversitesi, Çınarcık Meslek Yüksekokulu.",
          "Object Management Group (2017). <i>Unified Modeling Language (UML) Specification</i>, sürüm 2.5.1.",
          "W3C (2023). <i>Web Content Accessibility Guidelines (WCAG) 2.2</i>.",
          "MDN Web Docs. <i>Progressive web apps</i>. Mozilla.",
          "6698 sayılı Kişisel Verilerin Korunması Kanunu (2016). Resmî Gazete."])]


def sayfa(c, doc):
    if doc.page == 1:
        return
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(MUTED)
    c.drawString(2 * cm, 1.1 * cm, "FreelanceHub · Sistem Analizi ve Tasarımı Final Raporu · Serkan Arda Bölükbaş")
    c.drawRightString(A4[0] - 2 * cm, 1.1 * cm, str(doc.page)); c.restoreState()


if __name__ == "__main__":
    out = str(KOK / "cikti" / "SerkanArdaBolukbas_FinalRaporu.pdf")

    class Belge(SimpleDocTemplate):
        # h1 başlıklarını içindekiler tablosuna ekler (İçindekiler başlığının kendisi hariç)
        def afterFlowable(self, f):
            if isinstance(f, Paragraph) and f.style.name == "h1" and f.getPlainText() != "İçindekiler":
                self.notify("TOCEntry", (0, f.getPlainText(), self.page))

    Belge(out, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                      title="FreelanceHub — Final Raporu", author="Serkan Arda Bölükbaş").multiBuild(F, onFirstPage=sayfa, onLaterPages=sayfa)
    print(out, f"geri={geri:.2f} roi={roi:.0f}")
