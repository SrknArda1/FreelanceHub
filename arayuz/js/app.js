// FreelanceHub — uygulama mantığı (sunucusuz prototip)
// Ekranlar: E1 Giriş, E2 Proje listesi, E3 Proje detayı, E4 Revizyon talebi formu,
//           E5 Yeni proje formu, E6 Ödemeler
// Gezinme adres çubuğundaki # ile yapılır (#/projeler, #/proje/1 ...), bu yüzden
// index.html dosyadan çift tıklanarak açıldığında da çalışır.
(function () {
  "use strict";

  // ------------------------------------------------------------ veri ve oturum
  const VERI_ANAHTARI = "freelancehub_veri_v2";
  const OTURUM_ANAHTARI = "freelancehub_oturum_v1";

  function kopya(nesne) {
    return JSON.parse(JSON.stringify(nesne));
  }

  // localStorage bazı ortamlarda (gizli sekme vb.) kapalı olabilir; o zaman veri sadece bellekte tutulur
  function oku(anahtar) {
    try { return JSON.parse(localStorage.getItem(anahtar)); } catch (e) { return null; }
  }
  function yaz(anahtar, deger) {
    try { localStorage.setItem(anahtar, JSON.stringify(deger)); } catch (e) { /* bellekte kalır */ }
  }

  let veri = oku(VERI_ANAHTARI) || kopya(window.ORNEK_VERI);
  let oturum = oku(OTURUM_ANAHTARI); // { kullaniciId }

  function kaydet() { yaz(VERI_ANAHTARI, veri); }

  function demoyuSifirla() {
    veri = kopya(window.ORNEK_VERI);
    kaydet();
  }

  // ------------------------------------------------------------ yardımcılar
  const $ = (secici, kok) => (kok || document).querySelector(secici);
  const ekran = $("#ekran");

  // Kullanıcının yazdığı metin HTML'e konmadan önce kaçışlanır (XSS'e karşı)
  function esc(metin) {
    return String(metin).replace(/[&<>"']/g, (k) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[k]);
  }
  const tl = (n) => Number(n).toLocaleString("tr-TR") + " TL";
  function tarihYaz(iso) {
    return new Date(iso + "T00:00:00").toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric" });
  }
  function bugunISO() {
    const d = new Date();
    return new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }
  const yeniId = (liste) => liste.reduce((en, x) => Math.max(en, x.id), 0) + 1;

  const kullanici = (id) => veri.kullanicilar.find((k) => k.id === id);
  const aktifKullanici = () => (oturum ? kullanici(oturum.kullaniciId) : null);
  const freelancerMi = () => aktifKullanici() && aktifKullanici().rol === "freelancer";
  const proje = (id) => veri.projeler.find((p) => p.id === id);
  const teslimler = (projeId) => veri.teslimler.filter((t) => t.projeId === projeId).sort((a, b) => b.surumNo - a.surumNo);
  const talepler = (projeId) => veri.talepler.filter((t) => t.projeId === projeId).sort((a, b) => b.id - a.id);
  const kalemler = (projeId) => veri.odemeKalemleri.filter((k) => k.projeId === projeId);
  const kalanBorc = (projeId) => kalemler(projeId).reduce((t, k) => t + (k.tutar - k.odenen), 0);

  // İOG6: müşteri yalnızca kendi projelerini görür
  function gorunurProjeler() {
    const k = aktifKullanici();
    return k.rol === "freelancer" ? veri.projeler : veri.projeler.filter((p) => p.musteriId === k.id);
  }
  function erisimVarMi(p) {
    return p && (freelancerMi() || p.musteriId === oturum.kullaniciId);
  }

  // UC1 adım 7: kalan revizyon hakkı kontrolü
  const kalanHakVarMi = (p) => p.kalanHak > 0;

  function durumRozeti(durum) {
    const sinif = { "Aktif": "mavi", "Revizyonda": "turuncu", "Tamamlandı": "yesil", "Bekliyor": "turuncu",
                    "Ödendi": "yesil", "Kısmi ödendi": "turuncu", "Ödenmedi": "gri" }[durum] || "gri";
    return `<span class="rozet ${sinif}">${esc(durum)}</span>`;
  }
  function hakGostergesi(p) {
    let noktalar = "";
    for (let i = 0; i < p.revizyonHakki; i++) {
      noktalar += `<span class="nokta ${i < p.kalanHak ? "dolu" : ""}"></span>`;
    }
    return `<span class="hak" aria-label="Kalan revizyon hakkı ${p.kalanHak} / ${p.revizyonHakki}">${noktalar}
            <b>${p.kalanHak} / ${p.revizyonHakki}</b></span>`;
  }

  let toastZamani;
  function toast(mesaj) {
    const t = $("#toast");
    t.textContent = mesaj;
    t.hidden = false;
    clearTimeout(toastZamani);
    toastZamani = setTimeout(() => { t.hidden = true; }, 3200);
  }

  function git(hash) {
    if (location.hash === hash) yonlendir(); else location.hash = hash;
  }

  // ------------------------------------------------------------ çerçeve (üst çubuk, alt menü)
  function cerceve(baslik, geriVar) {
    $("#ekranBasligi").textContent = baslik;
    document.title = baslik + " · FreelanceHub";
    $("#geriBtn").hidden = !geriVar;
    const k = aktifKullanici();
    $("#kullaniciAdi").textContent = k ? (k.rol === "freelancer" ? "Freelancer" : k.ad) : "";

    const menu = $("#altMenu");
    if (!k) { menu.hidden = true; return; }
    const ogeler = k.rol === "freelancer"
      ? [["#/projeler", "Projeler", "▤"], ["#/yeni-proje", "Yeni Proje", "+"], ["#/odemeler", "Ödemeler", "₺"], ["#/cikis", "Çıkış", "↪"]]
      : [["#/projeler", "Projelerim", "▤"], ["#/cikis", "Çıkış", "↪"]];
    const hash = location.hash;
    menu.innerHTML = ogeler.map(([h, ad, ikon]) =>
      `<a href="${h}" class="${hash === h || (h === "#/projeler" && hash.startsWith("#/proje")) ? "secili" : ""}">
         <span class="ikon" aria-hidden="true">${ikon}</span>${ad}</a>`).join("");
    menu.hidden = false;
  }

  function yetkiYok(mesaj) {
    cerceve("Erişim engellendi", true);
    ekran.innerHTML = `<section class="kart uyari-kart" role="alert">
        <h2>Bu sayfayı görme yetkiniz yok</h2>
        <p>${esc(mesaj)}</p>
        <a class="btn birincil" href="#/projeler">Projelere dön</a></section>`;
  }

  // ============================================================ E1 — GİRİŞ
  function ekranGiris() {
    cerceve("FreelanceHub", false);
    const musteriler = veri.kullanicilar.filter((k) => k.rol === "musteri");
    ekran.innerHTML = `
      <section class="kart giris">
        <h2>Hoş geldiniz</h2>
        <p class="soluk">Freelance proje, revizyon ve ödeme takibi. Prototipte şifre yoktur; rolünüzü seçerek girin.</p>
        <button class="btn birincil genis" type="button" data-giris="1">
          Freelancer olarak gir <small>Serkan Arda Bölükbaş</small></button>
        <h3>Müşteri olarak gir</h3>
        <div class="liste-dikey">
          ${musteriler.map((m) => `<button class="btn ikincil genis" type="button" data-giris="${m.id}">
              ${esc(m.ad)} <small>${esc(m.firma)}</small></button>`).join("")}
        </div>
      </section>
      <section class="kart">
        <h3>Demo senaryosu</h3>
        <ol class="adimlar">
          <li><b>Normal akış:</b> Ayşe Kaya → "Köşe Kafe web sitesi" → Revizyon İste → formu doldur → talep kaydedilir, hak 2'den 1'e düşer.</li>
          <li><b>Hata durumu:</b> Ayşe Kaya → "Kafe menü tasarımı" (hak 0/3) → Revizyon İste → gönder → "Revizyon hakkınız bitti" ve 600 TL teklif.</li>
          <li><b>Form uyarısı:</b> Formu boş gönderin; alanların altında uyarı çıkar.</li>
          <li>Freelancer olarak girip yeni talebin bildirimini görün; projede "Yeni teslim yayınla" ile Sürüm 3'ü yayınlayın. Müşteri tarafında "Yeni teslim" bildirimi çıkar.</li>
        </ol>
        <button class="btn metin" type="button" id="sifirlaBtn">Demo verisini sıfırla</button>
      </section>`;
  }

  // ============================================================ E2 — PROJE LİSTESİ (JavaScript ile üretilen liste)
  const listeDurumu = { filtre: "Tümü", arama: "" };

  function ekranProjeler() {
    const f = freelancerMi();
    cerceve(f ? "Projeler" : "Projelerim", false);
    const okunmamis = f ? veri.bildirimler.filter((b) => !b.okundu) : [];
    const yeniTeslimler = f ? [] : veri.teslimler.filter((t) => t.musteriGormedi && erisimVarMi(proje(t.projeId)));
    ekran.innerHTML = `
      ${okunmamis.map((b) => {
        const t = veri.talepler.find((x) => x.id === b.talepId);
        const p = proje(b.projeId);
        return `<a class="bildirim" href="#/proje/${p.id}">
          <b>Yeni revizyon talebi${t.ucretli ? " (ücretli)" : ""}:</b> R-${t.id} · ${esc(t.baslik)} — ${esc(p.ad)}</a>`;
      }).join("")}
      ${yeniTeslimler.map((t) => `<a class="bildirim" href="#/proje/${t.projeId}">
          <b>Yeni teslim:</b> Sürüm ${t.surumNo} · ${esc(t.aciklama)} — ${esc(proje(t.projeId).ad)}</a>`).join("")}
      <section class="arac-cubugu">
        <label class="gizli" for="arama">Proje ara</label>
        <input id="arama" type="search" placeholder="Proje veya müşteri ara" value="${esc(listeDurumu.arama)}">
        <div class="filtreler" role="group" aria-label="Duruma göre filtrele">
          ${["Tümü", "Aktif", "Revizyonda", "Tamamlandı"].map((d) =>
            `<button type="button" class="cip" data-filtre="${d}" aria-pressed="${listeDurumu.filtre === d}">${d}</button>`).join("")}
        </div>
        ${f ? `<a class="btn birincil" href="#/yeni-proje">+ Yeni Proje</a>` : ""}
      </section>
      <p class="soluk sayac" id="projeSayaci"></p>
      <ul class="proje-listesi" id="projeListesi"></ul>`;
    listeyiCiz();
  }

  function listeyiCiz() {
    const f = freelancerMi();
    const aranan = listeDurumu.arama.trim().toLocaleLowerCase("tr-TR");
    const sonuc = gorunurProjeler().filter((p) => {
      const m = kullanici(p.musteriId);
      const metin = (p.ad + " " + m.ad + " " + m.firma).toLocaleLowerCase("tr-TR");
      return (listeDurumu.filtre === "Tümü" || p.durum === listeDurumu.filtre) && (!aranan || metin.includes(aranan));
    });
    $("#projeSayaci").textContent = `${sonuc.length} proje listeleniyor`;
    const liste = $("#projeListesi");
    if (!sonuc.length) {
      liste.innerHTML = `<li class="bos">Aramanıza uygun proje bulunamadı.</li>`;
      return;
    }
    // Liste elemanları veriden JavaScript ile üretilir
    liste.innerHTML = sonuc.map((p) => {
      const m = kullanici(p.musteriId);
      const bekleyen = talepler(p.id).filter((t) => t.durum === "Bekliyor").length;
      return `<li><a class="proje-karti" href="#/proje/${p.id}">
          <div class="satir"><h3>${esc(p.ad)}</h3>${durumRozeti(p.durum)}</div>
          ${f ? `<p class="soluk">${esc(m.ad)} · ${esc(m.firma)}</p>` : ""}
          <div class="satir kucuk">
            <span>Revizyon ${hakGostergesi(p)}</span>
            <span>Teslim: ${tarihYaz(p.teslimTarihi)}</span>
          </div>
          ${f ? `<div class="satir kucuk"><span>Kalan borç: <b>${tl(kalanBorc(p.id))}</b></span>
                 ${bekleyen ? `<span class="rozet turuncu">${bekleyen} bekleyen talep</span>` : ""}</div>` : ""}
        </a></li>`;
    }).join("");
  }

  // ============================================================ E3 — PROJE DETAYI
  function ekranProjeDetay(id) {
    const p = proje(id);
    if (!erisimVarMi(p)) return yetkiYok("Müşteriler yalnızca kendi projelerini görebilir.");
    const f = freelancerMi();
    if (f) { // freelancer bu projenin bildirimlerini görmüş sayılır
      veri.bildirimler.forEach((b) => { if (b.projeId === id) b.okundu = true; });
      kaydet();
    } else { // müşteri bu projenin yeni teslimlerini görmüş sayılır
      veri.teslimler.forEach((t) => { if (t.projeId === id && t.musteriGormedi) delete t.musteriGormedi; });
      kaydet();
    }
    cerceve("Proje detayı", true);
    const m = kullanici(p.musteriId);
    const ts = teslimler(id);
    const son = ts[0];
    const tps = talepler(id);
    const toplam = kalemler(id).reduce((t, k) => t + k.tutar, 0);
    ekran.innerHTML = `
      <section class="kart">
        <div class="satir"><h2>${esc(p.ad)}</h2>${durumRozeti(p.durum)}</div>
        <dl class="bilgi">
          <div><dt>Müşteri</dt><dd>${esc(m.ad)} · ${esc(m.firma)}</dd></div>
          <div><dt>Teslim tarihi</dt><dd>${tarihYaz(p.teslimTarihi)}</dd></div>
          <div><dt>Bütçe</dt><dd>${tl(p.butce)}</dd></div>
          <div><dt>Kalan revizyon hakkı</dt><dd>${hakGostergesi(p)}</dd></div>
        </dl>
        ${p.kalanHak === 0 ? `<p class="not uyari">Bu projedeki revizyon hakkının tamamı kullanıldı. Yeni revizyonlar ek ücretlidir (${tl(veri.ekUcret)}).</p>` : ""}
        ${!f && son ? `<a class="btn birincil genis" href="#/revizyon/${p.id}" id="revizyonIsteBtn">Revizyon İste</a>` : ""}
      </section>

      <section class="kart">
        <h3>Son teslim</h3>
        ${son ? `<p><b>Sürüm ${son.surumNo}</b> · ${tarihYaz(son.tarih)}</p><p>${esc(son.aciklama)}</p>` : `<p class="soluk">Henüz teslim yok.</p>`}
        ${ts.length > 1 ? `<details><summary>Önceki teslimler (${ts.length - 1})</summary><ul class="sade">
            ${ts.slice(1).map((t) => `<li>Sürüm ${t.surumNo} · ${tarihYaz(t.tarih)} — ${esc(t.aciklama)}</li>`).join("")}</ul></details>` : ""}
        ${f && p.durum !== "Tamamlandı" ? teslimFormu(p, son, tps) : ""}
      </section>

      <section class="kart">
        <h3>Revizyon talepleri (${tps.length})</h3>
        ${tps.length ? `<ul class="talep-listesi">${tps.map((t) => `
          <li>
            <div class="satir"><b>R-${t.id} · ${esc(t.baslik)}</b>${durumRozeti(t.durum)}</div>
            <p>${esc(t.aciklama)}</p>
            <p class="soluk kucuk">${tarihYaz(t.tarih)} · Öncelik: ${esc(t.oncelik)}${t.ucretli ? ` · <span class="rozet mor">Ücretli (${tl(veri.ekUcret)})</span>` : ""}</p>
            ${f && t.durum === "Bekliyor" ? `<button class="btn ikincil kucuk-btn" type="button" data-tamamla="${t.id}">Yapıldı olarak işaretle</button>` : ""}
          </li>`).join("")}</ul>` : `<p class="soluk">Henüz revizyon talebi yok.</p>`}
      </section>

      ${f ? `<section class="kart">
        <h3>Ödeme özeti</h3>
        <div class="ozet-satir"><span>Toplam</span><b>${tl(toplam)}</b></div>
        <div class="ozet-satir"><span>Ödenen</span><b>${tl(toplam - kalanBorc(id))}</b></div>
        <div class="ozet-satir"><span>Kalan borç</span><b>${tl(kalanBorc(id))}</b></div>
        <a class="btn ikincil" href="#/odemeler">Ödemelere git</a>
      </section>` : ""}`;
  }

  // Freelancer'ın yeni sürüm yayınladığı küçük form (Teslim Yükle use case'i)
  function teslimFormu(p, son, tps) {
    const yeniNo = son ? son.surumNo + 1 : 1;
    const bekleyen = tps.filter((t) => t.durum === "Bekliyor").length;
    return `
      <details class="teslim-ac"${bekleyen ? " open" : ""}><summary>Yeni teslim yayınla (Sürüm ${yeniNo})</summary>
        <form id="teslimFormu" data-proje="${p.id}" novalidate>
          <div class="alan">
            <label for="teslimAciklama">Bu sürümde neler değişti? <span class="zorunlu">*</span></label>
            <input id="teslimAciklama" type="text" maxlength="120" autocomplete="off"
                   placeholder="Örn. İletişim sayfasına harita eklendi" aria-describedby="teslimAciklamaHata">
            <p class="hata" id="teslimAciklamaHata"></p>
          </div>
          ${bekleyen ? `<label class="onay"><input id="talepleriKapat" type="checkbox" checked>
            Bekleyen ${bekleyen} talep bu sürümde karşılandı</label>` : ""}
          <button class="btn birincil" type="submit">Yayınla</button>
        </form>
      </details>`;
  }

  function teslimYayinla(projeId) {
    const p = proje(projeId);
    const aciklama = $("#teslimAciklama").value.trim();
    if (aciklama.length < 5) return alanHatasi("teslimAciklama", "Kısa bir açıklama yazın (en az 5 karakter).");
    alanHatasi("teslimAciklama", "");
    const son = teslimler(p.id)[0];
    const t = { id: yeniId(veri.teslimler), projeId: p.id, surumNo: son ? son.surumNo + 1 : 1,
                aciklama, tarih: bugunISO(), musteriGormedi: true };
    veri.teslimler.push(t);
    let kapanan = 0;
    if ($("#talepleriKapat")?.checked) {
      talepler(p.id).forEach((x) => { if (x.durum === "Bekliyor") { x.durum = "Tamamlandı"; kapanan++; } });
      if (p.durum === "Revizyonda") p.durum = "Aktif";
    }
    kaydet();
    toast(`Sürüm ${t.surumNo} yayınlandı${kapanan ? `, ${kapanan} talep tamamlandı` : ""}. Müşteri bilgilendirildi.`);
    return ekranProjeDetay(p.id);
  }

  // ============================================================ E4 — REVİZYON TALEBİ FORMU (UC1, ana use case)
  let bekleyenForm = null; // hak bittiğinde teklif ekranına taşınan form verisi

  function ekranRevizyon(id) {
    const p = proje(id);
    if (freelancerMi()) return yetkiYok("Revizyon talebini yalnızca müşteri gönderebilir.");
    if (!erisimVarMi(p)) return yetkiYok("Müşteriler yalnızca kendi projelerine talep gönderebilir.");
    cerceve("Revizyon talebi", true);
    const ts = teslimler(id);
    ekran.innerHTML = `
      <section class="kart">
        <h2>Revizyon talebi</h2>
        <p class="soluk">${esc(p.ad)} · Kalan hak: ${hakGostergesi(p)}</p>
        <div class="form-ozet" id="formOzet" role="alert" hidden>Lütfen işaretli alanları düzeltin.</div>
        <form id="revizyonFormu" novalidate>
          <div class="alan">
            <label for="teslim">Hangi teslim için?</label>
            <select id="teslim" name="teslim">
              ${ts.map((t, i) => `<option value="${t.id}" ${i === 0 ? "selected" : ""}>Sürüm ${t.surumNo} — ${esc(t.aciklama)}</option>`).join("")}
            </select>
          </div>
          <div class="alan">
            <label for="baslik">Başlık <span class="zorunlu">*</span></label>
            <input id="baslik" name="baslik" type="text" maxlength="80" autocomplete="off"
                   placeholder="Örn. İletişim sayfasına harita eklensin" aria-describedby="baslikHata">
            <p class="hata" id="baslikHata"></p>
          </div>
          <div class="alan">
            <label for="aciklama">Açıklama <span class="zorunlu">*</span></label>
            <textarea id="aciklama" name="aciklama" rows="5" maxlength="1000"
                      placeholder="Neyin, nasıl değişmesini istediğinizi yazın (en az 20 karakter)" aria-describedby="aciklamaSayac aciklamaHata"></textarea>
            <p class="soluk kucuk" id="aciklamaSayac">0 / en az 20 karakter</p>
            <p class="hata" id="aciklamaHata"></p>
          </div>
          <div class="alan">
            <label for="oncelik">Öncelik <span class="zorunlu">*</span></label>
            <select id="oncelik" name="oncelik" aria-describedby="oncelikHata">
              <option value="">Seçiniz</option><option>Düşük</option><option>Orta</option><option>Yüksek</option>
            </select>
            <p class="hata" id="oncelikHata"></p>
          </div>
          <div class="dugmeler">
            <button class="btn birincil" type="submit">Gönder</button>
            <a class="btn metin" href="#/proje/${p.id}">Vazgeç</a>
          </div>
        </form>
      </section>`;
    const aciklama = $("#aciklama");
    aciklama.addEventListener("input", () => {
      $("#aciklamaSayac").textContent = `${aciklama.value.trim().length} / en az 20 karakter`;
    });
    $("#revizyonFormu").addEventListener("submit", (e) => {
      e.preventDefault();
      talepGonder(p);
    });
  }

  // Alan hatasını gösterir veya temizler
  function alanHatasi(alanId, mesaj) {
    const alan = $("#" + alanId);
    const hata = $("#" + alanId + "Hata");
    alan.setAttribute("aria-invalid", mesaj ? "true" : "false");
    alan.closest(".alan").classList.toggle("hatali", !!mesaj);
    hata.textContent = mesaj || "";
  }

  // UC1 adım 6: zorunlu alanların doğrulanması (istisna 6a)
  function revizyonFormunuDogrula(form) {
    const hatalar = {};
    if (!form.baslik) hatalar.baslik = "Başlık boş bırakılamaz.";
    else if (form.baslik.length < 3) hatalar.baslik = "Başlık en az 3 karakter olmalı.";
    if (!form.aciklama) hatalar.aciklama = "Açıklama boş bırakılamaz.";
    else if (form.aciklama.length < 20) hatalar.aciklama = `Açıklama en az 20 karakter olmalı (şu an ${form.aciklama.length}).`;
    if (!form.oncelik) hatalar.oncelik = "Lütfen bir öncelik seçin.";
    return hatalar;
  }

  function talepGonder(p) {
    const form = {
      teslimId: Number($("#teslim").value),
      baslik: $("#baslik").value.trim(),
      aciklama: $("#aciklama").value.trim(),
      oncelik: $("#oncelik").value
    };
    const hatalar = revizyonFormunuDogrula(form);
    ["baslik", "aciklama", "oncelik"].forEach((a) => alanHatasi(a, hatalar[a]));
    const ilkHata = ["baslik", "aciklama", "oncelik"].find((a) => hatalar[a]);
    $("#formOzet").hidden = !ilkHata;
    if (ilkHata) { $("#" + ilkHata).focus(); return; } // 6a: form gönderilmez

    // UC1 adım 7: kalan hak kontrolü
    if (!kalanHakVarMi(p)) { // istisna 7a: hak bitti
      bekleyenForm = form;
      return hakBittiEkrani(p);
    }
    const t = talepKaydet(p, form, false);
    p.kalanHak -= 1; // adım 8: hak 1 azalır
    kaydet();
    basariEkrani(p, t);
  }

  // UC1 adım 8–9: talep kaydedilir ve freelancer'a bildirim oluşturulur
  function talepKaydet(p, form, ucretli) {
    const t = {
      id: yeniId(veri.talepler), projeId: p.id, teslimId: form.teslimId, musteriId: oturum.kullaniciId,
      baslik: form.baslik, aciklama: form.aciklama, oncelik: form.oncelik,
      durum: "Bekliyor", ucretli: ucretli, tarih: bugunISO()
    };
    veri.talepler.push(t);
    if (p.durum !== "Tamamlandı") p.durum = "Revizyonda";
    veri.bildirimler.push({ talepId: t.id, projeId: p.id, okundu: false });
    return t;
  }

  // İstisna 7a: revizyon hakkı bitti → ek ücretli teklif
  function hakBittiEkrani(p) {
    cerceve("Revizyon hakkı bitti", true);
    ekran.innerHTML = `
      <section class="kart uyari-kart" role="alertdialog" aria-labelledby="hakBittiBaslik" aria-describedby="hakBittiMetin">
        <h2 id="hakBittiBaslik">Revizyon hakkınız bitti</h2>
        <p id="hakBittiMetin">"${esc(p.ad)}" projesindeki ${p.revizyonHakki} revizyon hakkının tamamı kullanıldı.
           Talebiniz kaydedilmedi. İsterseniz bu talebi <b>ek ücretli revizyon</b> olarak gönderebilirsiniz.</p>
        <div class="teklif">
          <span>Ek revizyon ücreti</span><b>${tl(veri.ekUcret)}</b>
        </div>
        <p class="soluk kucuk">Talebiniz: "${esc(bekleyenForm.baslik)}"</p>
        <div class="dugmeler">
          <button class="btn birincil" type="button" id="teklifKabulBtn">${tl(veri.ekUcret)}'yi kabul et ve gönder</button>
          <button class="btn metin" type="button" id="teklifRedBtn">Vazgeç</button>
        </div>
      </section>`;
    $("#teklifKabulBtn").focus();
    $("#teklifKabulBtn").addEventListener("click", () => {
      const t = talepKaydet(p, bekleyenForm, true);
      veri.odemeKalemleri.push({ id: yeniId(veri.odemeKalemleri), projeId: p.id, tur: `Ek revizyon (R-${t.id})`, tutar: veri.ekUcret, odenen: 0 });
      bekleyenForm = null;
      kaydet();
      basariEkrani(p, t);
    });
    $("#teklifRedBtn").addEventListener("click", () => {
      bekleyenForm = null;
      toast("Talep gönderilmedi.");
      git("#/proje/" + p.id);
    });
  }

  function basariEkrani(p, t) {
    cerceve("Talep alındı", true);
    ekran.innerHTML = `
      <section class="kart basari-kart" role="status">
        <div class="tik" aria-hidden="true">✓</div>
        <h2>${t.ucretli ? "Ücretli revizyon talebiniz alındı" : "Talebiniz alındı"}</h2>
        <p>Talep numarası: <b>R-${t.id}</b></p>
        <p>Freelancer'a bildirim gönderildi. Durum: ${durumRozeti(t.durum)}</p>
        ${t.ucretli ? `<p>Projeye <b>${tl(veri.ekUcret)}</b> tutarında ödeme kalemi eklendi.</p>`
                    : `<p>Kalan revizyon hakkı: ${hakGostergesi(p)}</p>`}
        <a class="btn birincil genis" href="#/proje/${p.id}">Projeye dön</a>
      </section>`;
  }

  // ============================================================ E5 — YENİ PROJE FORMU (UC2)
  function ekranYeniProje() {
    if (!freelancerMi()) return yetkiYok("Yeni projeyi yalnızca freelancer oluşturabilir.");
    cerceve("Yeni proje", true);
    const musteriler = veri.kullanicilar.filter((k) => k.rol === "musteri");
    ekran.innerHTML = `
      <section class="kart">
        <h2>Yeni proje</h2>
        <div class="form-ozet" id="formOzet" role="alert" hidden>Lütfen işaretli alanları düzeltin.</div>
        <form id="projeFormu" novalidate>
          <div class="alan">
            <label for="ad">Proje adı <span class="zorunlu">*</span></label>
            <input id="ad" type="text" maxlength="80" aria-describedby="adHata"><p class="hata" id="adHata"></p>
          </div>
          <div class="alan">
            <label for="musteri">Müşteri <span class="zorunlu">*</span></label>
            <select id="musteri" aria-describedby="musteriHata"><option value="">Seçiniz</option>
              ${musteriler.map((m) => `<option value="${m.id}">${esc(m.ad)} — ${esc(m.firma)}</option>`).join("")}</select>
            <p class="hata" id="musteriHata"></p>
          </div>
          <div class="iki-sutun">
            <div class="alan">
              <label for="butce">Bütçe (TL) <span class="zorunlu">*</span></label>
              <input id="butce" type="number" inputmode="numeric" min="1" step="1" aria-describedby="butceHata"><p class="hata" id="butceHata"></p>
            </div>
            <div class="alan">
              <label for="teslimTarihi">Teslim tarihi <span class="zorunlu">*</span></label>
              <input id="teslimTarihi" type="date" min="${bugunISO()}" aria-describedby="teslimTarihiHata"><p class="hata" id="teslimTarihiHata"></p>
            </div>
          </div>
          <div class="alan">
            <label for="hak">Revizyon hakkı</label>
            <input id="hak" type="number" min="0" max="10" value="3" aria-describedby="hakHata"><p class="hata" id="hakHata"></p>
          </div>
          <p class="soluk kucuk">Kayıtta bütçenin %50'si için peşin, %50'si için kalan ödeme kalemi oluşturulur.</p>
          <div class="dugmeler">
            <button class="btn birincil" type="submit">Projeyi oluştur</button>
            <a class="btn metin" href="#/projeler">Vazgeç</a>
          </div>
        </form>
      </section>`;
    $("#projeFormu").addEventListener("submit", (e) => {
      e.preventDefault();
      projeOlustur();
    });
  }

  function projeOlustur() {
    const f = {
      ad: $("#ad").value.trim(), musteriId: Number($("#musteri").value),
      butce: Number($("#butce").value), teslimTarihi: $("#teslimTarihi").value, hak: $("#hak").value
    };
    const h = {};
    if (f.ad.length < 3) h.ad = "Proje adı en az 3 karakter olmalı.";
    else if (veri.projeler.some((p) => p.musteriId === f.musteriId && p.durum !== "Tamamlandı" &&
             p.ad.toLocaleLowerCase("tr-TR") === f.ad.toLocaleLowerCase("tr-TR"))) h.ad = "Bu müşteri için aynı adda aktif bir proje zaten var."; // 4b
    if (!f.musteriId) h.musteri = "Lütfen bir müşteri seçin.";
    if (!$("#butce").value || !(f.butce > 0)) h.butce = "Bütçe 0'dan büyük olmalı."; // 4a
    if (!f.teslimTarihi) h.teslimTarihi = "Teslim tarihi seçin.";
    else if (f.teslimTarihi < bugunISO()) h.teslimTarihi = "Teslim tarihi bugünden önce olamaz."; // 4a
    const hak = Number(f.hak);
    if (f.hak === "" || !Number.isInteger(hak) || hak < 0 || hak > 10) h.hak = "Revizyon hakkı 0 ile 10 arasında bir tam sayı olmalı.";
    ["ad", "musteri", "butce", "teslimTarihi", "hak"].forEach((a) => alanHatasi(a, h[a]));
    const ilk = ["ad", "musteri", "butce", "teslimTarihi", "hak"].find((a) => h[a]);
    $("#formOzet").hidden = !ilk;
    if (ilk) { $("#" + ilk).focus(); return; }

    const p = { id: yeniId(veri.projeler), ad: f.ad, musteriId: f.musteriId, butce: f.butce, teslimTarihi: f.teslimTarihi,
                revizyonHakki: hak, kalanHak: hak, durum: "Aktif" };
    veri.projeler.push(p);
    const pesin = Math.round(f.butce / 2);
    veri.odemeKalemleri.push({ id: yeniId(veri.odemeKalemleri), projeId: p.id, tur: "Peşin (%50)", tutar: pesin, odenen: 0 });
    veri.odemeKalemleri.push({ id: yeniId(veri.odemeKalemleri), projeId: p.id, tur: "Kalan (%50)", tutar: f.butce - pesin, odenen: 0 });
    kaydet();
    toast("Proje oluşturuldu.");
    git("#/proje/" + p.id);
  }

  // ============================================================ E6 — ÖDEMELER (UC3)
  function kalemDurumu(k) {
    return k.odenen >= k.tutar ? "Ödendi" : k.odenen > 0 ? "Kısmi ödendi" : "Ödenmedi";
  }

  function ekranOdemeler() {
    if (!freelancerMi()) return yetkiYok("Ödemeler ekranını yalnızca freelancer görebilir.");
    cerceve("Ödemeler", false);
    const toplam = veri.odemeKalemleri.reduce((t, k) => t + k.tutar, 0);
    const odenen = veri.odemeKalemleri.reduce((t, k) => t + k.odenen, 0);
    ekran.innerHTML = `
      <section class="ozet-kartlar">
        <div class="kart mini"><span>Toplam alacak</span><b>${tl(toplam)}</b></div>
        <div class="kart mini"><span>Tahsil edilen</span><b>${tl(odenen)}</b></div>
        <div class="kart mini vurgu"><span>Kalan borç</span><b>${tl(toplam - odenen)}</b></div>
      </section>
      ${veri.projeler.map((p) => `
        <section class="kart">
          <div class="satir"><h3><a href="#/proje/${p.id}">${esc(p.ad)}</a></h3><span class="soluk kucuk">Kalan: <b>${tl(kalanBorc(p.id))}</b></span></div>
          <ul class="kalem-listesi">
            ${kalemler(p.id).map((k) => `
              <li>
                <div class="satir"><span>${esc(k.tur)}</span>${durumRozeti(kalemDurumu(k))}</div>
                <div class="satir kucuk soluk"><span>Tutar: ${tl(k.tutar)}</span><span>Ödenen: ${tl(k.odenen)}</span></div>
                ${k.odenen < k.tutar ? `
                  <form class="odeme-formu" data-kalem="${k.id}" novalidate>
                    <label class="gizli" for="tutar${k.id}">Ödeme tutarı</label>
                    <input id="tutar${k.id}" type="number" inputmode="numeric" min="1" value="${k.tutar - k.odenen}" aria-describedby="tutar${k.id}Hata">
                    <button class="btn ikincil" type="submit">Ödeme kaydet</button>
                    <p class="hata" id="tutar${k.id}Hata"></p>
                  </form>` : ""}
              </li>`).join("")}
          </ul>
        </section>`).join("")}`;
  }

  function odemeKaydet(kalemId) {
    const k = veri.odemeKalemleri.find((x) => x.id === kalemId);
    const girdi = $("#tutar" + kalemId);
    const tutar = Number(girdi.value);
    const kalan = k.tutar - k.odenen;
    let mesaj = "";
    if (!girdi.value || !(tutar > 0)) mesaj = "Tutar 0'dan büyük olmalı.";
    else if (tutar > kalan) mesaj = `Tutar kalan borçtan (${tl(kalan)}) fazla olamaz.`; // UC3 istisna 4a
    girdi.setAttribute("aria-invalid", mesaj ? "true" : "false");
    $("#tutar" + kalemId + "Hata").textContent = mesaj;
    if (mesaj) { girdi.focus(); return; }
    k.odenen += tutar; // 4b: eksik tutar → kısmi ödendi
    const p = proje(k.projeId);
    if (kalanBorc(p.id) === 0 && teslimler(p.id).length && !talepler(p.id).some((t) => t.durum === "Bekliyor")) p.durum = "Tamamlandı";
    kaydet();
    toast(tutar < kalan ? `Kısmi ödeme kaydedildi. Kalan: ${tl(kalan - tutar)}` : "Ödeme kaydedildi.");
    ekranOdemeler();
  }

  // ------------------------------------------------------------ yönlendirici
  const rotalar = [
    [/^#\/projeler$/, () => ekranProjeler()],
    [/^#\/proje\/(\d+)$/, (m) => ekranProjeDetay(Number(m[1]))],
    [/^#\/revizyon\/(\d+)$/, (m) => ekranRevizyon(Number(m[1]))],
    [/^#\/yeni-proje$/, () => ekranYeniProje()],
    [/^#\/odemeler$/, () => ekranOdemeler()]
  ];

  function yonlendir() {
    const hash = location.hash || "#/giris";
    if (hash === "#/cikis") {
      oturum = null;
      try { localStorage.removeItem(OTURUM_ANAHTARI); } catch (e) { /* yok say */ }
      return git("#/giris");
    }
    if (!oturum || !aktifKullanici()) {
      if (hash !== "#/giris") return git("#/giris");
      ekranGiris();
    } else if (hash === "#/giris") {
      return git("#/projeler");
    } else {
      const r = rotalar.find(([desen]) => desen.test(hash));
      if (r) r[1](hash.match(r[0]));
      else return git("#/projeler");
    }
    window.scrollTo(0, 0);
    ekran.focus({ preventScroll: true });
  }

  // ------------------------------------------------------------ olaylar (tek dinleyici, olay yetkilendirme)
  ekran.addEventListener("click", (e) => {
    const giris = e.target.closest("[data-giris]");
    if (giris) {
      oturum = { kullaniciId: Number(giris.dataset.giris) };
      yaz(OTURUM_ANAHTARI, oturum);
      listeDurumu.filtre = "Tümü"; listeDurumu.arama = "";
      return git("#/projeler");
    }
    if (e.target.id === "sifirlaBtn") {
      demoyuSifirla();
      return toast("Demo verisi ilk haline döndürüldü.");
    }
    const filtre = e.target.closest("[data-filtre]");
    if (filtre) {
      listeDurumu.filtre = filtre.dataset.filtre;
      document.querySelectorAll("[data-filtre]").forEach((b) => b.setAttribute("aria-pressed", String(b === filtre)));
      return listeyiCiz();
    }
    const tamamla = e.target.closest("[data-tamamla]");
    if (tamamla) {
      const t = veri.talepler.find((x) => x.id === Number(tamamla.dataset.tamamla));
      t.durum = "Tamamlandı";
      const p = proje(t.projeId);
      if (!talepler(p.id).some((x) => x.durum === "Bekliyor") && p.durum === "Revizyonda") p.durum = "Aktif";
      kaydet();
      toast(`R-${t.id} tamamlandı olarak işaretlendi.`);
      return ekranProjeDetay(p.id);
    }
  });
  ekran.addEventListener("input", (e) => {
    if (e.target.id === "arama") { listeDurumu.arama = e.target.value; listeyiCiz(); }
  });
  ekran.addEventListener("submit", (e) => {
    const f = e.target.closest(".odeme-formu");
    if (f) { e.preventDefault(); odemeKaydet(Number(f.dataset.kalem)); }
    if (e.target.id === "teslimFormu") { e.preventDefault(); teslimYayinla(Number(e.target.dataset.proje)); }
  });
  $("#geriBtn").addEventListener("click", () => {
    if (history.length > 1) history.back(); else git("#/projeler");
  });
  window.addEventListener("hashchange", yonlendir);
  yonlendir();

  // PWA: service worker yalnızca http(s) üzerinden çalışır (dosyadan açınca gerek yok)
  if ("serviceWorker" in navigator && location.protocol.startsWith("http")) {
    navigator.serviceWorker.register("sw.js").catch(() => { /* prototipte sessizce geç */ });
  }
})();
