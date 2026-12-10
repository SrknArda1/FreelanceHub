# -*- coding: utf-8 -*-
# Rapor için ortak stiller ve yardımcılar (reportlab)
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle, Spacer, Image, KeepTogether, ListFlowable, ListItem
from PIL import Image as PI

D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", D + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DVBI", D + "DejaVuSans-BoldOblique.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("DV", 0, 0, "DV"); addMapping("DV", 1, 0, "DVB"); addMapping("DV", 0, 1, "DVI"); addMapping("DV", 1, 1, "DVBI")

W = A4[0] - 4 * cm          # kullanılabilir genişlik
HEAD = colors.HexColor("#1F3B5C"); ACC = colors.HexColor("#2E6DA4")
LIGHT = colors.HexColor("#EAF1F8"); GRID = colors.HexColor("#B9C7D6"); MUTED = colors.HexColor("#666666")
AMB, AMB_E = colors.HexColor("#FFF6E0"), colors.HexColor("#D9A400")
GRN, GRN_E = colors.HexColor("#E8F5EC"), colors.HexColor("#1B7F3A")

S = {
    "title": ParagraphStyle("title", fontName="DVB", fontSize=22, leading=27, textColor=HEAD),
    "sub": ParagraphStyle("sub", fontName="DV", fontSize=11.5, leading=15, textColor=MUTED),
    "h1": ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=19, textColor=HEAD, spaceBefore=6, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, textColor=ACC, spaceBefore=8, spaceAfter=3),
    "body": ParagraphStyle("body", fontName="DV", fontSize=9.6, leading=13.6, alignment=TA_JUSTIFY, spaceAfter=4),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=8.6, leading=11.2),
    "cellb": ParagraphStyle("cellb", fontName="DVB", fontSize=8.6, leading=11.2, textColor=colors.white),
    "cap": ParagraphStyle("cap", fontName="DVI", fontSize=8.3, leading=11, textColor=MUTED, alignment=TA_CENTER, spaceAfter=6),
    "center": ParagraphStyle("center", fontName="DV", fontSize=10, leading=14, alignment=TA_CENTER),
}


def P(t, st="body"):
    return Paragraph(t, S[st])


def ul(items, st="body"):
    return ListFlowable([ListItem(P(t, st), leftIndent=12, value="•") for t in items], bulletType="bullet", start="•",
                        leftIndent=12, bulletFontName="DV", bulletFontSize=8)


def table(rows, widths, head=True, zebra=True):
    data = []
    for i, r in enumerate(rows):
        data.append([c if not isinstance(c, str) else P(c, "cellb" if (head and i == 0) else "cell") for c in r])
    t = Table(data, colWidths=[w * W for w in widths], repeatRows=1 if head else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if head:
        st.append(("BACKGROUND", (0, 0), (-1, 0), HEAD))
    if zebra:
        for i in range(1 if head else 0, len(rows)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F5F8FB")))
    t.setStyle(TableStyle(st))
    return t


def kv(rows, w0=0.26):
    """Şablon tablosu: sol sütun başlık (açık mavi), sağ sütun içerik."""
    data = [[P(f"<b>{a}</b>", "cell"), P(b, "cell") if isinstance(b, str) else b] for a, b in rows]
    t = Table(data, colWidths=[w0 * W, (1 - w0) * W])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("BACKGROUND", (0, 0), (0, -1), LIGHT),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 4),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


def kutu(t, bg=AMB, edge=AMB_E, label=None):
    p = P((f"<b>{label}</b> " if label else "") + t, "cell")
    tb = Table([[p]], colWidths=[W])
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, edge),
                            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return tb


def fig(yol, en_cm, alt=None):
    w, h = PI.open(yol).size
    e = min(en_cm * cm, W)
    blk = [Spacer(1, 3), Image(yol, width=e, height=e * h / w)]
    if alt:
        blk.append(P(alt, "cap"))
    return KeepTogether(blk + [Spacer(1, 4)])
