# -*- coding: utf-8 -*-
# Bölüm 10: 4 düşük doğruluklu (gri) wireframe — telefon genişliğinde
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle

FIG = Path(__file__).resolve().parent.parent / "fig"
plt.rcParams["font.family"] = "DejaVu Sans"
K, A, O = "#333333", "#DDDDDD", "#F4F4F4"   # kenar, açık gri, çok açık gri
W = 3.6                                       # telefon genişliği


def kutu(ax, x, y, w, h, t="", fc="white", ec=K, fs=7.5, bold=False, ha="center", r=0.08, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=1.1, ls=ls))
    if t:
        tx = x + w / 2 if ha == "center" else x + 0.12
        ax.text(tx, y + h / 2, t, ha=ha, va="center", fontsize=fs, color=K, fontweight="bold" if bold else "normal")


def cizgi(ax, x, y, w):  # metin yerine gri çizgi
    ax.add_patch(Rectangle((x, y), w, 0.07, fc="#BBBBBB", ec="none"))


def telefon(ax, x0, baslik, kod, cizici):
    ax.add_patch(FancyBboxPatch((x0 - 0.12, -0.15), W + 0.24, 7.6, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=K, lw=2))
    kutu(ax, x0, 6.75, W, 0.5, "", fc=A, ec=K, r=0.02)
    ax.text(x0 + 0.15, 7.0, "←", fontsize=9, va="center", color=K)
    ax.text(x0 + W / 2, 7.0, baslik, ha="center", va="center", fontsize=8.5, fontweight="bold", color=K)
    kutu(ax, x0, 0.0, W, 0.5, "", fc=O, ec=K, r=0.02)          # alt menü
    for i, ad in enumerate(["Projeler", "Ödemeler", "Çıkış"]):
        ax.text(x0 + W / 6 + i * W / 3, 0.25, ad, ha="center", va="center", fontsize=6.5, color="#555555")
    cizici(ax, x0 + 0.15, W - 0.3)
    ax.text(x0 + W / 2, -0.55, kod, ha="center", fontsize=9, fontweight="bold", color="#1F3B5C")


def e2(ax, x, w):
    kutu(ax, x, 6.2, w, 0.4, "Proje veya müşteri ara", ha="left", fs=7)
    for i, c in enumerate(["Tümü", "Aktif", "Revizyonda", "Tamamlandı"]):
        kutu(ax, x + i * 0.83, 5.7, 0.78, 0.33, c, fc=A if i == 0 else "white", fs=6, r=0.15)
    kutu(ax, x, 5.15, w, 0.4, "+ Yeni Proje", fc=A, bold=True)
    for j in range(3):
        y = 4.0 - j * 1.15
        kutu(ax, x, y, w, 1.0, "", fc="white")
        ax.text(x + 0.12, y + 0.75, "Proje adı", fontsize=7.5, fontweight="bold", color=K)
        kutu(ax, x + w - 0.85, y + 0.62, 0.75, 0.25, "Durum", fc=O, fs=6, r=0.12)
        cizgi(ax, x + 0.12, y + 0.45, 1.6)
        ax.text(x + 0.12, y + 0.18, "Revizyon ●●○ 2/3      Teslim tarihi", fontsize=6.3, color="#555555")
    ax.text(x + w / 2, 0.7, "(liste JavaScript ile üretilir)", ha="center", fontsize=6.3, style="italic", color="#777777")


def e3(ax, x, w):
    kutu(ax, x, 4.4, w, 2.2, "", fc="white")
    ax.text(x + 0.12, 6.35, "Proje adı", fontsize=8, fontweight="bold", color=K)
    kutu(ax, x + w - 0.85, 6.22, 0.75, 0.25, "Durum", fc=O, fs=6, r=0.12)
    for i, (a, b) in enumerate([("Müşteri", "Ad · Firma"), ("Teslim tarihi", "gg.aa.yyyy"), ("Bütçe", "0.000 TL"), ("Kalan hak", "●●○  2 / 3")]):
        ax.text(x + 0.12, 5.95 - i * 0.25, a, fontsize=6.5, color="#555555"); ax.text(x + w - 0.12, 5.95 - i * 0.25, b, fontsize=6.5, ha="right", color=K)
    kutu(ax, x + 0.12, 4.55, w - 0.24, 0.42, "Revizyon İste", fc=A, bold=True)
    kutu(ax, x, 3.0, w, 1.2, "", fc="white")
    ax.text(x + 0.12, 3.95, "Son teslim — Sürüm 2", fontsize=7.2, fontweight="bold", color=K)
    cizgi(ax, x + 0.12, 3.6, 2.6); cizgi(ax, x + 0.12, 3.35, 1.8)
    kutu(ax, x, 0.75, w, 2.05, "", fc="white")
    ax.text(x + 0.12, 2.55, "Revizyon talepleri", fontsize=7.2, fontweight="bold", color=K)
    for j in range(2):
        y = 2.1 - j * 0.65
        ax.text(x + 0.12, y, "R-1021 · Başlık", fontsize=6.5, color=K)
        kutu(ax, x + w - 0.95, y - 0.12, 0.85, 0.24, "Durum", fc=O, fs=5.8, r=0.1)
        cizgi(ax, x + 0.12, y - 0.3, 2.4)


def e4(ax, x, w):
    ax.text(x, 6.4, "Revizyon talebi", fontsize=8, fontweight="bold", color=K)
    ax.text(x, 6.12, "Proje adı · Kalan hak ●●○ 2/3", fontsize=6.5, color="#555555")
    y = 5.75
    for etiket, h, not_ in [("Hangi teslim için?", 0.38, "▾"), ("Başlık *", 0.38, ""), ("Açıklama *", 1.0, ""), ("Öncelik *", 0.38, "Seçiniz ▾")]:
        ax.text(x, y, etiket, fontsize=6.8, fontweight="bold", color=K)
        kutu(ax, x, y - 0.12 - h, w, h, not_, ha="left", fs=6.5, r=0.06)
        y = y - 0.12 - h - 0.22
        if etiket == "Açıklama *":
            ax.text(x, y + 0.1, "0 / en az 20 karakter", fontsize=6, color="#777777")
            y -= 0.12
    ax.text(x, y + 0.02, "⚠ Alanın altında uyarı metni (boş / kısa giriş)", fontsize=6.2, color="#555555", style="italic")
    kutu(ax, x, y - 0.65, 1.4, 0.45, "Gönder", fc=A, bold=True)
    ax.text(x + 1.75, y - 0.42, "Vazgeç", fontsize=7, color=K, va="center")


def e4b(ax, x, w):
    kutu(ax, x, 2.9, w, 3.7, "", fc=O, ls="--")
    ax.text(x + 0.12, 6.3, "Revizyon hakkınız bitti", fontsize=8, fontweight="bold", color=K)
    for i in range(3):
        cizgi(ax, x + 0.12, 5.9 - i * 0.25, w - 0.5 - i * 0.4)
    kutu(ax, x + 0.12, 4.55, w - 0.24, 0.5, "", fc="white")
    ax.text(x + 0.25, 4.8, "Ek revizyon ücreti", fontsize=6.8, va="center", color=K)
    ax.text(x + w - 0.25, 4.8, "600 TL", fontsize=9, va="center", ha="right", fontweight="bold", color=K)
    ax.text(x + 0.12, 4.25, "Talebiniz: \"…\"", fontsize=6.3, color="#555555")
    kutu(ax, x + 0.12, 3.5, w - 0.24, 0.45, "600 TL'yi kabul et ve gönder", fc=A, bold=True, fs=7)
    ax.text(x + 0.12, 3.15, "Vazgeç", fontsize=7, color=K)
    ax.text(x + w / 2, 2.4, "Kabul → \"Ücretli\" talep\n+ 600 TL ödeme kalemi", ha="center", fontsize=6.5, color="#777777", style="italic")


fig, ax = plt.subplots(figsize=(15, 8.4))
for i, (baslik, kod, f) in enumerate([("Projeler", "W1 — E2 Proje listesi", e2), ("Proje detayı", "W2 — E3 Proje detayı", e3),
                                       ("Revizyon talebi", "W3 — E4 Revizyon formu", e4), ("Revizyon hakkı bitti", "W4 — E4 Hata: hak bitti", e4b)]):
    telefon(ax, i * 4.3, baslik, kod, f)
ax.set_xlim(-0.4, 4 * 4.3 - 0.3); ax.set_ylim(-0.9, 7.6); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(FIG / "wireframe.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig)
print("ok")
