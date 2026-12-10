# -*- coding: utf-8 -*-
# Bölüm 2 WBS ağacı (graphviz) ve Bölüm 4 use case diyagramı (matplotlib)
import subprocess
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Circle

FIG = str(Path(__file__).resolve().parent.parent / "fig") + "/"
plt.rcParams["font.family"] = "DejaVu Sans"
INK = "#222222"

# ------------------------------------------------------------------ WBS
WBS = [
    ("1.0 Planlama", ["1.1 Sistem talebi", "1.2 Fizibilite", "1.3 Proje planı ve WBS"]),
    ("2.0 Analiz", ["2.1 Gereksinimler", "2.2 Use case'ler", "2.3 Süreç modelleri"]),
    ("3.0 Tasarım", ["3.1 Mimari seçimi", "3.2 Sınıf ve sequence", "3.3 Veritabanı", "3.4 Wireframe"]),
    ("4.0 Geliştirme", ["4.1 HTML ekranlar", "4.2 CSS (360 px)", "4.3 JavaScript", "4.4 PWA"]),
    ("5.0 Test", ["5.1 Test senaryoları", "5.2 Kullanılabilirlik", "5.3 Hata düzeltme"]),
    ("6.0 Teslim", ["6.1 Rapor", "6.2 Sunum ve demo", "6.3 Geçiş ve bakım"]),
]
dot = ['digraph G { graph [rankdir=TB, splines=ortho, nodesep=0.18, ranksep=0.45, fontname="DejaVu Sans", bgcolor="white"];',
       'node [fontname="DejaVu Sans", shape=box, style="filled,rounded", fillcolor="#EAF1F8", color="#2E6DA4", fontsize=11];',
       'edge [color="#555555", arrowhead=none];',
       'root [label="FreelanceHub\\nGeliştirme Projesi", fillcolor="#1F3B5C", fontcolor="white", fontsize=13, penwidth=0];']
for i, (ana, alt) in enumerate(WBS):
    satir = "".join(f'<TR><TD ALIGN="LEFT">{a}</TD></TR>' for a in alt)
    dot.append(f'n{i} [shape=plain, label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="4" COLOR="#2E6DA4" BGCOLOR="#FFFFFF">'
               f'<TR><TD BGCOLOR="#EAF1F8"><B>{ana}</B></TD></TR>{satir}</TABLE>>];')
    dot.append(f"root -> n{i};")
dot.append("}")
subprocess.run(["dot", "-Tpng", "-Gdpi=200", "-o", FIG + "wbs.png"], input="\n".join(dot).encode(), check=True)


# ------------------------------------------------------------------ USE CASE DİYAGRAMI
def aktor(ax, x, y, ad):
    ax.add_patch(Circle((x, y + 0.95), 0.22, fc="white", ec=INK, lw=1.6))
    ax.plot([x, x], [y + 0.73, y + 0.1], color=INK, lw=1.6)
    ax.plot([x - 0.38, x + 0.38], [y + 0.5, y + 0.5], color=INK, lw=1.6)
    ax.plot([x, x - 0.32], [y + 0.1, y - 0.4], color=INK, lw=1.6)
    ax.plot([x, x + 0.32], [y + 0.1, y - 0.4], color=INK, lw=1.6)
    ax.text(x, y - 0.75, ad, ha="center", fontsize=10.5, fontweight="bold", color=INK)


def uc(ax, x, y, t, fc="#EAF1F8", w=3.0):
    ax.add_patch(Ellipse((x, y), w, 0.95, fc=fc, ec="#1F4E79", lw=1.5))
    ax.text(x, y, t, ha="center", va="center", fontsize=9.3, color=INK)


def ok(ax, a, b, etiket, ep):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color="#555555", lw=1.1, linestyle="--", mutation_scale=11))
    ax.text(*ep, etiket, ha="center", fontsize=8.3, color="#555555", style="italic")


fig, ax = plt.subplots(figsize=(11, 7.2))
ax.add_patch(FancyBboxPatch((2.2, 0.3), 7.6, 7.0, boxstyle="round,pad=0,rounding_size=0.15", fc="#FAFBFC", ec="#888888", lw=1.3))
ax.text(6.0, 6.95, "FreelanceHub (sistem sınırı)", ha="center", fontsize=10.5, color="#555555", fontweight="bold")
aktor(ax, 0.9, 3.6, "Müşteri")
aktor(ax, 11.1, 3.6, "Freelancer")
# müşteri tarafı (sol), freelancer tarafı (sağ), ortak (orta üst)
uc(ax, 6.0, 6.15, "Giriş Yap")
uc(ax, 4.0, 4.95, "Projelerini Görüntüle")
uc(ax, 4.0, 3.55, "Revizyon Talebi Gönder\n(ANA)", fc="#FDEBC8", w=3.3)
uc(ax, 4.0, 1.0, "Ek Ücretli Revizyon\nTeklif Et", w=3.2)
uc(ax, 6.95, 2.3, "Revizyon Hakkını\nKontrol Et", w=3.0)
uc(ax, 8.0, 4.95, "Proje Oluştur")
uc(ax, 8.0, 3.55, "Teslim Yükle")
uc(ax, 8.2, 1.0, "Ödeme Kaydet")
# aktör bağlantıları
for (x, y) in [(6.0 - 1.4, 6.0), (4.0 - 1.45, 4.85), (4.0 - 1.6, 3.55)]:
    ax.plot([1.35, x], [4.1, y], color=INK, lw=1.2)
for (x, y) in [(6.0 + 1.4, 6.0), (8.0 + 1.45, 4.85), (8.0 + 1.45, 3.55), (8.2 + 1.45, 1.1)]:
    ax.plot([10.65, x], [4.1, y], color=INK, lw=1.2)
# freelancer bildirimi alır: revizyon talebi ile ikincil aktör bağı
ok(ax, (4.9, 3.15), (6.25, 2.65), "«include»", (5.25, 2.75))
ok(ax, (4.0, 1.48), (4.0, 3.07), "«extend»\n(hak = 0 ise)", (4.75, 2.05))
ax.set_xlim(0, 12); ax.set_ylim(0, 7.5); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(FIG + "usecase.png", dpi=200, bbox_inches="tight", facecolor="white"); plt.close(fig)
print("ok")
