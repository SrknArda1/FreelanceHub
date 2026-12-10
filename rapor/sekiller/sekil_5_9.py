# -*- coding: utf-8 -*-
# Bölüm 5–9 şekilleri: flowchart (matplotlib), context + Level 0 DFD + mimari (graphviz),
# sınıf + sequence + ER diyagramları (Mermaid). Mermaid kaynakları sekiller/mermaid/ altına yazılır.
import subprocess
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

KOK = Path(__file__).resolve().parent
FIG = KOK.parent / "fig"
MMD = KOK / "mermaid"
MMD.mkdir(exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"
INK, OK = "#222222", "#444444"
TERM = ("#FDDCDC", "#9B2C2C"); PROC = ("#EAF4FC", "#2E6DA4"); DEC = ("#FDEBC8", "#C8702A"); IO = ("#E3FAF6", "#2F5E5A")


# ------------------------------------------------------------------ flowchart sembolleri
def terminal(ax, x, y, t, w=2.4, h=0.7):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.33", fc=TERM[0], ec=TERM[1], lw=1.8))
    ax.text(x, y, t, ha="center", va="center", fontsize=10, fontweight="bold", color="#6B1F1F")


def islem(ax, x, y, t, w=3.6, h=0.8):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=PROC[0], ec=PROC[1], lw=1.8))
    ax.text(x, y, t, ha="center", va="center", fontsize=9.2, color=INK)


def girdi(ax, x, y, t, w=3.6, h=0.8, s=0.3):
    ax.add_patch(Polygon([(x - w / 2 + s, y + h / 2), (x + w / 2 + s, y + h / 2), (x + w / 2 - s, y - h / 2), (x - w / 2 - s, y - h / 2)],
                         closed=True, fc=IO[0], ec=IO[1], lw=1.8))
    ax.text(x, y, t, ha="center", va="center", fontsize=9.2, color=INK)


def karar(ax, x, y, t, w=3.0, h=1.4):
    ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)], closed=True, fc=DEC[0], ec=DEC[1], lw=1.8))
    ax.text(x, y, t, ha="center", va="center", fontsize=9, color=INK)


def ok(ax, pts, etiket=None, epos=None):
    for (x1, y1), (x2, y2) in zip(pts[:-2], pts[1:-1]):
        ax.plot([x1, x2], [y1, y2], color=OK, lw=1.4)
    ax.annotate("", xy=pts[-1], xytext=pts[-2], arrowprops=dict(arrowstyle="-|>", color=OK, lw=1.4, mutation_scale=14))
    if etiket:
        ax.text(*epos, etiket, fontsize=8.5, color="#333333", fontweight="bold")


# ------------------------------------------------------------------ 5.1 FLOWCHART (UC1)
fig, ax = plt.subplots(figsize=(10.5, 13.5))
X, XL, XR = 5.6, 1.7, 10.0
y = {"bas": 20.0, "ac": 18.8, "goster": 17.6, "iste": 16.4, "form": 15.2, "k1": 13.8, "k2": 12.1,
     "kaydet": 10.6, "bildir": 9.2, "onay": 7.8, "bit": 6.6}
terminal(ax, X, y["bas"], "BAŞLA")
girdi(ax, X, y["ac"], "Müşteri proje detayını açar")
islem(ax, X, y["goster"], "Son teslim ve kalan\nrevizyon hakkı gösterilir")
girdi(ax, X, y["iste"], "Müşteri \"Revizyon İste\"ye basar")
girdi(ax, X, y["form"], "Başlık, açıklama ve\nöncelik girilir")
karar(ax, X, y["k1"], "Alanlar\ngeçerli mi?")
karar(ax, X, y["k2"], "Kalan hak\n> 0 mı?")
islem(ax, X, y["kaydet"], "Talep \"Bekliyor\" kaydedilir,\nkalan hak 1 azaltılır")
islem(ax, X, y["bildir"], "Freelancer'a bildirim\ngönderilir")
girdi(ax, X, y["onay"], "Talep numarasıyla\nonay gösterilir")
terminal(ax, X, y["bit"], "BİTİR")
islem(ax, XL, y["k1"], "Alanın altında\nuyarı gösterilir", w=2.6, h=0.9)
islem(ax, XR, y["k2"], "\"Revizyon hakkınız bitti\"\n+ 600 TL teklif gösterilir", w=3.4, h=0.9)
karar(ax, XR, y["kaydet"], "Teklif kabul\nedildi mi?", w=2.8, h=1.3)
islem(ax, XR, y["bildir"], "\"Ücretli\" talep ve 600 TL\nödeme kalemi eklenir", w=3.4, h=0.9)
terminal(ax, 12.6, 12.1 - 3.6, "BİTİR", w=1.6)
for a, b_, da, db in [("bas", "ac", 0.35, 0.4), ("ac", "goster", 0.4, 0.4), ("goster", "iste", 0.4, 0.4), ("iste", "form", 0.4, 0.4),
                      ("form", "k1", 0.4, 0.7), ("kaydet", "bildir", 0.4, 0.4), ("bildir", "onay", 0.4, 0.4), ("onay", "bit", 0.4, 0.35)]:
    ok(ax, [(X, y[a] - da), (X, y[b_] + db)])
ok(ax, [(X, y["k1"] - 0.7), (X, y["k2"] + 0.7)], "Evet", (X + 0.12, y["k1"] - 1.1))
ok(ax, [(X, y["k2"] - 0.7), (X, y["kaydet"] + 0.4)], "Evet", (X + 0.12, y["k2"] - 1.05))
ok(ax, [(X - 1.5, y["k1"]), (XL + 1.3, y["k1"])], "Hayır", (X - 1.45, y["k1"] + 0.12))
ok(ax, [(XL, y["k1"] + 0.45), (XL, y["form"]), (X - 2.1, y["form"])])
ok(ax, [(X + 1.5, y["k2"]), (XR - 1.7, y["k2"])], "Hayır", (X + 1.6, y["k2"] + 0.12))
ok(ax, [(XR, y["k2"] - 0.45), (XR, y["kaydet"] + 0.65)])
ok(ax, [(XR, y["kaydet"] - 0.65), (XR, y["bildir"] + 0.45)], "Evet", (XR + 0.12, y["kaydet"] - 1.0))
ok(ax, [(XR - 1.7, y["bildir"]), (X + 1.8, y["bildir"])])
ok(ax, [(XR + 1.4, y["kaydet"]), (12.6, y["kaydet"]), (12.6, 12.1 - 3.6 + 0.35)], "Hayır", (XR + 1.45, y["kaydet"] + 0.12))
ax.text(6.8, 20.95, "UC1 Revizyon Talebi Gönder — Flowchart", ha="center", fontsize=13, fontweight="bold", color="#1F3B5C")
ax.set_xlim(0, 13.6); ax.set_ylim(6.0, 21.4); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(FIG / "flowchart.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig)


# ------------------------------------------------------------------ graphviz yardımcı
def dot(kaynak, ad):
    (MMD / f"{ad}.dot").write_text(kaynak, encoding="utf-8")
    subprocess.run(["dot", "-Tpng", "-Gdpi=200", "-o", str(FIG / f"{ad}.png")], input=kaynak.encode(), check=True)


ORTAK = ('graph [fontname="DejaVu Sans", bgcolor="white", pad=0.2]; node [fontname="DejaVu Sans", fontsize=11]; '
         'edge [fontname="DejaVu Sans", fontsize=9, color="#444444"];')
VARLIK = 'shape=box, style="filled", fillcolor="#FDEBC8", color="#C8702A", penwidth=1.6, fontsize=12'

# ------------------------------------------------------------------ 5.2 CONTEXT DİYAGRAMI
dot(f'''digraph C {{ {ORTAK} rankdir=LR; nodesep=0.6; ranksep=1.3;
M [label="Müşteri", {VARLIK}];
F [label="Freelancer", {VARLIK}];
E [label="E-posta\\nServisi", {VARLIK}];
S [label="0\\nFreelanceHub", shape=circle, style=filled, fillcolor="#EAF1F8", color="#2E6DA4", penwidth=2, fontsize=13, width=2];
M -> S [label="giriş bilgileri"];
M -> S [label="revizyon talebi"];
M -> S [label="teklif yanıtı"];
S -> M [label="proje durumu ve teslimler"];
S -> M [label="talep onayı / hak bitti mesajı"];
S -> F [label="giriş bilgileri", dir=back];
S -> F [label="proje bilgileri ve teslim", dir=back];
S -> F [label="ödeme bilgisi", dir=back];
S -> F [label="proje listesi"];
S -> F [label="ödeme özeti"];
S -> E [label="bildirim e-postası"];
{{rank=same; S; E}}
}}''', "context")

# ------------------------------------------------------------------ 5.3 LEVEL 0 DFD (Gane–Sarson)
def surec(no, ad):
    return (f'shape=plain, label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="5" STYLE="ROUNDED" COLOR="#2E6DA4" BGCOLOR="#EAF1F8">'
            f'<TR><TD><B>{no}</B></TD></TR><HR/><TR><TD>{ad}</TD></TR></TABLE>>')


def depo(no, ad):
    return (f'shape=plain, label=<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="5" COLOR="#2F5E5A" BGCOLOR="#E3FAF6">'
            f'<TR><TD SIDES="TBL"><B>{no}</B></TD><TD SIDES="TB" ALIGN="LEFT">{ad}</TD></TR></TABLE>>')



def dfd0():
    fig, ax = plt.subplots(figsize=(15, 10.6))

    def varlik(x, y, t, w=2.0, h=0.95):
        ax.add_patch(Rectangle((x - w / 2 + 0.08, y - h / 2 - 0.08), w, h, fc="#D9C3A0", ec="none"))
        ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="#FDEBC8", ec="#C8702A", lw=1.8))
        ax.text(x, y, t, ha="center", va="center", fontsize=11, fontweight="bold", color=INK)

    def surec(x, y, no, t, w=2.7, h=1.35):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.18", fc="#EAF1F8", ec="#2E6DA4", lw=1.8))
        ax.plot([x - w / 2, x + w / 2], [y + h / 2 - 0.42, y + h / 2 - 0.42], color="#2E6DA4", lw=1.2)
        ax.text(x, y + h / 2 - 0.21, no, ha="center", va="center", fontsize=10, fontweight="bold", color="#1F3B5C")
        ax.text(x, y - 0.2, t, ha="center", va="center", fontsize=9.6, color=INK)

    def depo(x, y, no, t, w=2.9, h=0.6):
        ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="#E3FAF6", ec="none"))
        ax.plot([x + w / 2, x - w / 2, x - w / 2, x + w / 2], [y + h / 2, y + h / 2, y - h / 2, y - h / 2], color="#2F5E5A", lw=1.6)
        ax.plot([x - w / 2 + 0.55] * 2, [y - h / 2, y + h / 2], color="#2F5E5A", lw=1.2)
        ax.text(x - w / 2 + 0.27, y, no, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#2F5E5A")
        ax.text(x - w / 2 + 0.7, y, t, ha="left", va="center", fontsize=9.5, color=INK)

    def akis(pts, t=None, tp=None, ha="center"):
        for (x1, y1), (x2, y2) in zip(pts[:-2], pts[1:-1]):
            ax.plot([x1, x2], [y1, y2], color=OK, lw=1.2)
        ax.annotate("", xy=pts[-1], xytext=pts[-2], arrowprops=dict(arrowstyle="-|>", color=OK, lw=1.2, mutation_scale=12))
        if t:
            ax.text(*tp, t, ha=ha, va="center", fontsize=8.6, color="#333333",
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))

    # yerleşim
    varlik(1.4, 5.6, "Müşteri"); varlik(14.6, 5.6, "Freelancer"); varlik(14.6, 0.8, "E-posta\nServisi")
    surec(8.0, 8.9, "1.0", "Kullanıcıyı\nDoğrula"); surec(8.0, 6.3, "2.0", "Projeleri\nYönet")
    surec(4.5, 3.3, "3.0", "Revizyon Talebini\nİşle"); surec(11.5, 3.3, "4.0", "Ödemeleri\nYönet")
    surec(8.0, 0.8, "5.0", "Bildirim\nGönder")
    depo(8.0, 10.6, "D1", "Kullanıcılar"); depo(4.4, 7.7, "D4", "Teslimler"); depo(8.0, 4.4, "D2", "Projeler")
    depo(1.9, 1.3, "D3", "Revizyon Talepleri"); depo(8.0, 2.4, "D5", "Ödeme Kalemleri")
    # 1.0
    akis([(0.9, 6.08), (0.9, 8.9), (6.65, 8.9)], "giriş bilgileri", (3.0, 8.9))
    akis([(15.1, 6.08), (15.1, 8.9), (9.35, 8.9)], "giriş bilgileri", (12.6, 8.9))
    akis([(8.0, 10.3), (8.0, 9.58)], "kullanıcı kaydı", (8.1, 9.95), "left")
    # 2.0
    akis([(13.6, 5.85), (9.35, 6.5)], "proje bilgileri ve teslim", (11.6, 6.55))
    akis([(9.35, 6.1), (13.6, 5.45)], "proje listesi", (11.9, 5.55))
    akis([(6.65, 6.55), (5.85, 7.4)], "teslim kaydı", (5.7, 6.95), "right")
    akis([(6.65, 6.1), (1.8, 6.1)], "proje durumu ve teslimler", (4.1, 6.1))
    akis([(8.0, 5.62), (8.0, 4.7)], "proje kaydı", (8.1, 5.15), "left")
    # 3.0
    akis([(1.6, 5.12), (3.6, 3.98)], "revizyon talebi,\nteklif yanıtı", (3.15, 4.75))
    akis([(3.3, 2.9), (1.2, 5.12)], "talep onayı /\nhak bitti mesajı", (1.25, 3.7), "center")
    akis([(6.8, 4.1), (5.85, 3.85)], "kalan hak", (5.6, 4.35), "right")
    akis([(5.85, 3.4), (7.3, 4.1)], "güncel kalan hak", (6.75, 3.4), "left")
    akis([(3.15, 2.85), (2.4, 1.6)], "talep kaydı", (2.55, 2.25), "right")
    akis([(5.85, 2.8), (6.55, 2.4)], "ek ödeme kalemi", (6.3, 1.95), "right")
    akis([(4.5, 2.62), (4.5, 0.8), (6.65, 0.8)], "talep bilgisi", (5.55, 0.8))
    akis([(9.35, 0.8), (13.6, 0.8)], "bildirim e-postası", (11.5, 0.8))
    # 4.0
    akis([(14.3, 5.12), (12.4, 3.98)], "ödeme bilgisi", (13.65, 4.45), "left")
    akis([(12.85, 3.1), (14.9, 5.12)], "ödeme özeti", (14.25, 3.6), "left")
    akis([(9.45, 2.3), (10.15, 2.9)], "ödeme kalemleri", (9.85, 2.05), "left")
    akis([(10.15, 3.4), (9.45, 2.55)], "ödeme kaydı", (9.6, 3.35), "right")
    ax.text(8.0, 11.45, "FreelanceHub — Level 0 DFD", ha="center", fontsize=13, fontweight="bold", color="#1F3B5C")
    ax.set_xlim(0, 16); ax.set_ylim(0, 11.8); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(FIG / "dfd0.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig)


dfd0()

# ------------------------------------------------------------------ 6 MİMARİ
dot(f'''digraph A {{ {ORTAK} rankdir=LR; compound=true; nodesep=0.35; ranksep=0.7;
node [shape=box, style="filled,rounded", fillcolor="#EAF1F8", color="#2E6DA4"];
subgraph cluster_p {{ label=<<B>Prototip (bu ödev)</B><BR/>istemci tarafı tek sayfa uygulama + PWA>; style="rounded,dashed"; color="#888888"; fontsize=11;
  P1 [label="index.html\\n(6 ekran)"]; P2 [label="js/app.js\\n(gezinme, doğrulama,\\nUC1 mantığı)"]; P3 [label="js/veri.js\\n(örnek veri)"];
  P4 [label="localStorage\\n(talep ve hak durumu)", fillcolor="#E3FAF6", color="#2F5E5A"]; P5 [label="sw.js\\n(internetsiz önbellek)", fillcolor="#FDEBC8", color="#C8702A"];
  P1 -> P2; P2 -> P3; P2 -> P4; P1 -> P5 [style=dashed]; }}
subgraph cluster_h {{ label=<<B>Hedef sürüm</B><BR/>3 katmanlı istemci–sunucu>; style="rounded,dashed"; color="#888888"; fontsize=11;
  H1 [label="Sunum katmanı\\nPWA (aynı arayüz)"]; H2 [label="İş mantığı katmanı\\nREST API (Laravel)"]; H3 [label="Veri katmanı\\nMySQL", shape=cylinder, fillcolor="#E3FAF6", color="#2F5E5A"];
  H4 [label="E-posta servisi\\n(SMTP)", fillcolor="#FDEBC8", color="#C8702A"];
  H1 -> H2 [label="HTTPS / JSON"]; H2 -> H3 [label="SQL"]; H2 -> H4 [label="bildirim"]; }}
P5 -> H1 [ltail=cluster_p, lhead=cluster_h, label="geçiş", style=bold, color="#1F3B5C"];
}}''', "mimari")


# ------------------------------------------------------------------ Mermaid yardımcı
CFG = MMD / "ayar.json"
CFG.write_text('{"theme":"neutral","themeVariables":{"fontFamily":"DejaVu Sans","fontSize":"15px"},'
               '"sequence":{"mirrorActors":false,"messageFontSize":14,"actorFontSize":14,"noteFontSize":13},'
               '"class":{"useMaxWidth":false},"er":{"useMaxWidth":false}}', encoding="utf-8")


def mermaid(kaynak, ad, w=1400):
    f = MMD / f"{ad}.mmd"
    f.write_text(kaynak, encoding="utf-8")
    subprocess.run(["mmdc", "-i", str(f), "-o", str(FIG / f"{ad}.png"), "-c", str(CFG), "-s", "2", "-w", str(w), "-b", "white"],
                   check=True, capture_output=True)


# ------------------------------------------------------------------ 7 SINIF DİYAGRAMI
mermaid('''classDiagram
direction TB
class Kullanici {
  <<abstract>>
  #id : int
  #ad : string
  #eposta : string
  #sifreHash : string
  +girisYap(eposta, sifre) bool
  +cikisYap() void
}
class Freelancer {
  -unvan : string
  -iban : string
  +projeOlustur(bilgi) Proje
  +teslimYukle(proje, dosya) Teslim
  +odemeKaydet(kalem, tutar) Odeme
}
class Musteri {
  -firma : string
  -telefon : string
  +revizyonTalepEt(teslim, form) RevizyonTalebi
}
class Proje {
  -id : int
  -ad : string
  -butce : decimal
  -teslimTarihi : date
  -revizyonHakki : int
  -kalanHak : int
  -durum : string
  +kalanHakVarMi() bool
  +hakDus() void
  +kalanBorc() decimal
}
class Teslim {
  -id : int
  -surumNo : int
  -aciklama : string
  -dosyaAdi : string
  -tarih : datetime
}
class RevizyonTalebi {
  -id : int
  -baslik : string
  -aciklama : string
  -oncelik : string
  -durum : string
  -ucretli : bool
  +dogrula() bool
}
class OdemeKalemi {
  -id : int
  -tur : string
  -tutar : decimal
  -odenen : decimal
  -durum : string
  +odemeEkle(tutar) void
}
class Odeme {
  -id : int
  -tutar : decimal
  -tarih : date
}
Kullanici <|-- Freelancer
Kullanici <|-- Musteri
Freelancer "1" --> "0..*" Proje : yönetir
Musteri "1" --> "1..*" Proje : sahibidir
Proje "1" *-- "0..*" Teslim : içerir
Proje "1" *-- "0..*" RevizyonTalebi : içerir
Teslim "1" --> "0..*" RevizyonTalebi : hakkında
Musteri "1" --> "0..*" RevizyonTalebi : gönderir
Proje "1" *-- "1..*" OdemeKalemi : içerir
OdemeKalemi "1" *-- "0..*" Odeme : karşılanır
''', "sinif", 1600)

# ------------------------------------------------------------------ 8 SEQUENCE: normal akış
mermaid('''sequenceDiagram
autonumber
actor M as Müşteri
participant UI as Arayüz (E3/E4)
participant K as TalepKontrol
participant P as :Proje
participant D as Veri Deposu
participant B as Bildirim
M->>UI: "Revizyon İste"ye basar
UI-->>M: revizyon formunu gösterir (E4)
M->>UI: gönder(başlık, açıklama, öncelik)
UI->>K: talepGonder(form)
K->>K: dogrula(form)
K->>P: kalanHakVarMi()
P-->>K: true (2 hak kaldı)
K->>D: talepKaydet(talep, "Bekliyor")
K->>P: hakDus()
K->>B: bildir(freelancer, talepNo)
K-->>UI: basarili(talepNo)
UI-->>M: "Talebiniz alındı: R-1026"
''', "seq_normal", 1500)

# ------------------------------------------------------------------ 8 SEQUENCE: hata durumu (alt)
mermaid('''sequenceDiagram
autonumber
actor M as Müşteri
participant UI as Arayüz (E4)
participant K as TalepKontrol
participant P as :Proje
participant D as Veri Deposu
M->>UI: gönder(başlık, açıklama, öncelik)
UI->>K: talepGonder(form)
K->>K: dogrula(form)
alt alanlar geçersiz (boş başlık / açıklama < 20 karakter)
    K-->>UI: hata(alan, mesaj)
    UI-->>M: alanın altında uyarı gösterir
else kalan hak = 0
    K->>P: kalanHakVarMi()
    P-->>K: false
    K-->>UI: hakBitti(ekUcret = 600 TL)
    UI-->>M: "Revizyon hakkınız bitti" + 600 TL teklif
    opt müşteri teklifi kabul ederse
        M->>UI: teklifiKabulEt()
        UI->>K: ucretliTalepOlustur(form)
        K->>D: talepKaydet(talep, "Ücretli")
        K->>D: odemeKalemiEkle(proje, 600 TL)
        K-->>UI: basarili(talepNo)
        UI-->>M: "Ücretli revizyon talebiniz alındı"
    end
end
''', "seq_hata", 1500)

# ------------------------------------------------------------------ 9 ER DİYAGRAMI
mermaid('''erDiagram
KULLANICILAR ||--o{ PROJELER : "freelancer_id"
KULLANICILAR ||--o{ PROJELER : "musteri_id"
PROJELER ||--o{ TESLIMLER : "proje_id"
PROJELER ||--o{ REVIZYON_TALEPLERI : "proje_id"
TESLIMLER ||--o{ REVIZYON_TALEPLERI : "teslim_id"
KULLANICILAR ||--o{ REVIZYON_TALEPLERI : "musteri_id"
PROJELER ||--|{ ODEME_KALEMLERI : "proje_id"
ODEME_KALEMLERI ||--o{ ODEMELER : "kalem_id"
KULLANICILAR {
  int id PK
  varchar ad
  varchar eposta UK
  varchar sifre_hash
  enum rol
  varchar telefon
  varchar firma
}
PROJELER {
  int id PK
  int freelancer_id FK
  int musteri_id FK
  varchar ad
  decimal butce
  date teslim_tarihi
  tinyint revizyon_hakki
  tinyint kalan_hak
  enum durum
}
TESLIMLER {
  int id PK
  int proje_id FK
  int surum_no
  varchar aciklama
  varchar dosya_adi
  datetime tarih
}
REVIZYON_TALEPLERI {
  int id PK
  int proje_id FK
  int teslim_id FK
  int musteri_id FK
  varchar baslik
  text aciklama
  enum oncelik
  enum durum
  bool ucretli
  datetime tarih
}
ODEME_KALEMLERI {
  int id PK
  int proje_id FK
  enum tur
  decimal tutar
  decimal odenen
  enum durum
  date vade
}
ODEMELER {
  int id PK
  int kalem_id FK
  decimal tutar
  date tarih
}
''', "er", 1600)
print("ok")
