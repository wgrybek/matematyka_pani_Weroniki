from io import BytesIO
from pathlib import Path
import html
import streamlit as st

from . import liczby_i_dzialania, ulamki_zwykle, jednostki_masy, os_liczbowa

try:
    from weasyprint import HTML
    _WEASYPRINT_AVAILABLE = True
except Exception:
    _WEASYPRINT_AVAILABLE = False

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    _REPORTLAB_AVAILABLE = True
except Exception:
    _REPORTLAB_AVAILABLE = False


MODULY_DZIALOW = [
    liczby_i_dzialania.DZIAL,
    ulamki_zwykle.DZIAL,
    jednostki_masy.DZIAL,
    os_liczbowa.DZIAL,
]

COL_WIDTHS = ["1.1em", "1.1em", "1.1em", "1.45em", "1.1em"]


def _pobierz_wszystkie_tematy() -> list[dict]:
    tematy = []
    for dzial in MODULY_DZIALOW:
        for t in dzial.get("tematy", []):
            tematy.append({
                **t,
                "dzial_nr": dzial["nr"],
                "dzial_nazwa": dzial["nazwa"],
            })
    return tematy


def _render_wiersz_siatki(
    komorki: list[str],
    minus: str = "",
    podkreslony: bool = False,
) -> str:
    minus_html = (
        f"<span class='siatka-minus'>{html.escape(minus)}</span>"
        if minus
        else "<span class='siatka-minus pusty'></span>"
    )

    ostatnia_niepusta = -1
    if podkreslony:
        for i, val in enumerate(komorki):
            if val.strip():
                ostatnia_niepusta = i

    cells = []
    for idx, val in enumerate(komorki):
        w = COL_WIDTHS[idx] if idx < len(COL_WIDTHS) else "1.1em"
        pod_cls = " kreska-dol" if (podkreslony and 0 <= idx <= ostatnia_niepusta) else ""
        cells.append(
            f"<span class='siatka-kom{pod_cls}' style='width:{w};'>{html.escape(val)}</span>"
        )

    return f"<div class='siatka-wiersz'>{minus_html}{''.join(cells)}</div>"


def _render_krok_html(krok: dict) -> str:
    wynik_kom = krok.get("wynik_komorki", [])
    minus_html = "<span class='siatka-minus pusty'></span>"
    wynik_cells = []
    for idx, val in enumerate(wynik_kom):
        w = COL_WIDTHS[idx] if idx < len(COL_WIDTHS) else "1.1em"
        wynik_cells.append(
            f"<span class='siatka-kom' style='width:{w};'>{html.escape(val)}</span>"
        )

    # Długa kreska pod całym wierszem wyniku nad dzieleniem
    wynik_row_html = (
        f"<div class='siatka-wiersz kreska-wynik-dluga'>"
        f"{minus_html}{''.join(wynik_cells)}"
        f"</div>"
    )

    if krok.get("etykieta_wyniku"):
        wynik_row_html = (
            f"<div class='wiersz-z-etykieta'>"
            f"<span class='etykieta-boczna'>{html.escape(krok['etykieta_wyniku'])} ➜</span>"
            f"{wynik_row_html}"
            f"</div>"
        )

    wiersze_html = []
    for w_obj in krok.get("wiersze", []):
        row_html = _render_wiersz_siatki(
            w_obj.get("komorki", []),
            minus=w_obj.get("minus", ""),
            podkreslony=bool(w_obj.get("podkreslony")),
        )
        if w_obj.get("etykieta_reszty"):
            row_html = (
                f"<div class='wiersz-z-etykieta'>"
                f"<span class='etykieta-boczna'>{html.escape(w_obj['etykieta_reszty'])} ➜</span>"
                f"{row_html}"
                f"</div>"
            )
        wiersze_html.append(row_html)

    return f"""
    <div class="krok-kolumna">
        <div class="chmurka">{html.escape(krok["opis"])}</div>
        <div class="slupek-blok">
            {wynik_row_html}
            {"".join(wiersze_html)}
        </div>
    </div>
    """


def _render_sprawdzenie_mnozenie(wiersze: list[dict]) -> str:
    widths = ["1.15em", "1.15em", "1.15em"]
    html_rows = []
    for w_obj in wiersze:
        komorki = w_obj.get("komorki", [])
        minus = w_obj.get("minus", "")
        minus_html = (
            f"<span class='siatka-minus'>{html.escape(minus)}</span>"
            if minus
            else "<span class='siatka-minus pusty'></span>"
        )
        widoczne = komorki[1:] if len(komorki) > 3 else komorki
        pod_cls = " podkreslona" if w_obj.get("podkreslony") else ""
        cells = []
        for idx, val in enumerate(widoczne):
            w = widths[idx] if idx < len(widths) else "1.15em"
            cells.append(
                f"<span class='siatka-kom' style='width:{w};'>{html.escape(val)}</span>"
            )
        html_rows.append(f"<div class='siatka-wiersz{pod_cls}'>{minus_html}{''.join(cells)}</div>")
    return "".join(html_rows)


def _zbuduj_html_arkusza(dane: dict, dla_pdf: bool = False) -> str:
    kroki_html = []
    for idx, krok in enumerate(dane.get("kroki", [])):
        kroki_html.append(_render_krok_html(krok))
        if idx < len(dane.get("kroki", [])) - 1:
            kroki_html.append("<div class='strzalka-krok'>➜</div>")

    mnozenie_html = _render_sprawdzenie_mnozenie(dane.get("sprawdzenie_mnozenie", []))
    margines_strony = "14mm 14mm 14mm 14mm" if dla_pdf else "0"
    wynik_tekst = dane.get("wynik_tekst", "Po wykonaniu dzielenia możemy zapisać wynik:")

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>
    @page {{
        size: A4;
        margin: {margines_strony};
    }}
    * {{
        box-sizing: border-box;
    }}
    body {{
        margin: 0;
        padding: {"0" if dla_pdf else "4px"};
        background: #ffffff;
        font-family: 'EB Garamond', Georgia, serif;
        color: #111827;
    }}
    .arkusz {{
        border: {"none" if dla_pdf else "1.5px solid #9ca3af"};
        border-radius: {"0" if dla_pdf else "6px"};
        padding: {"0" if dla_pdf else "20px 24px"};
        background: #ffffff;
    }}
    .tytul-strony {{
        font-size: 26px;
        font-weight: 700;
        margin: 0 0 8px 0;
        padding-bottom: 8px;
        border-bottom: 2px solid #111827;
    }}
    .wstep {{
        font-size: 19px;
        line-height: 1.4;
        margin: 0 0 18px 0;
    }}
    .kroki-rzad {{
        display: flex;
        flex-direction: row;
        flex-wrap: nowrap;
        align-items: flex-start;
        justify-content: space-between;
        gap: 6px;
        margin-bottom: 22px;
        width: 100%;
    }}
    .krok-kolumna {{
        flex: 1 1 0;
        min-width: 0;
    }}
    .chmurka {{
        background: #eef6e9;
        border: 1px solid #c6dfc0;
        border-radius: 18px;
        padding: 11px 12px;
        font-size: 14px;
        line-height: 1.32;
        margin-bottom: 16px;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }}
    .strzalka-krok {{
        align-self: flex-start;
        margin-top: 158px;
        font-size: 17px;
        color: #9ca3af;
        flex: 0 0 auto;
        padding: 0 1px;
    }}
    .slupek-blok {{
        display: flex;
        flex-direction: column;
        align-items: center;
        font-size: 20px;
        line-height: 1.28;
        font-variant-numeric: tabular-nums;
        width: 100%;
    }}
    .wiersz-z-etykieta {{
        display: inline-flex;
        align-items: center;
        justify-content: flex-end;
        gap: 6px;
    }}
    .etykieta-boczna {{
        font-size: 12px;
        line-height: 1.1;
        color: #0284c7;
        font-weight: 600;
        text-align: right;
        white-space: nowrap;
    }}
    .siatka-wiersz {{
        display: inline-flex;
        align-items: center;
        justify-content: flex-start;
    }}
    .siatka-wiersz.kreska-wynik-dluga {{
        border-bottom: 1.5px solid #111827;
        padding-bottom: 1px;
        margin-bottom: 1px;
    }}
    .siatka-wiersz.podkreslona {{
        border-bottom: 1.5px solid #111827;
    }}
    .siatka-minus {{
        display: inline-block;
        width: 0.75em;
        margin-left: -0.75em;
        text-align: right;
        padding-right: 2px;
    }}
    .siatka-minus.pusty {{
        width: 0;
        margin-left: 0;
        padding-right: 0;
    }}
    .siatka-kom {{
        display: inline-block;
        text-align: center;
    }}
    .siatka-kom.kreska-dol {{
        border-bottom: 1.5px solid #111827;
    }}
    .wynik-tekst {{
        font-size: 19px;
        margin: 14px 0 8px 0;
    }}
    .wynik-rownanie {{
        text-align: center;
        font-size: 21px;
        margin: 10px 0 18px 0;
    }}
    .sprawdzenie-wstep {{
        font-size: 19px;
        margin: 12px 0 10px 0;
    }}
    .sprawdzenie-blok {{
        display: flex;
        justify-content: center;
        align-items: flex-start;
        gap: 14px;
        font-size: 20px;
        line-height: 1.3;
        margin: 8px 0 12px 0;
        font-variant-numeric: tabular-nums;
    }}
    .sprawdzenie-etykieta {{
        font-size: 19px;
        padding-top: 2px;
    }}
    .sprawdzenie-suma {{
        text-align: center;
        font-size: 20px;
        margin-top: 8px;
    }}
</style>
</head>
<body>
<div class="arkusz">
    <h1 class="tytul-strony">{html.escape(dane["tytul"])}</h1>
    <p class="wstep">{html.escape(dane["wstep"])}</p>

    <div class="kroki-rzad">
        {"".join(kroki_html)}
    </div>

    <div class="wynik-tekst">{html.escape(wynik_tekst)}</div>
    <div class="wynik-rownanie">{html.escape(dane["wynik_koncowy"])}</div>

    <div class="sprawdzenie-wstep">{html.escape(dane["sprawdzenie_wstep"])}</div>
    <div class="sprawdzenie-blok">
        <div class="sprawdzenie-etykieta">Sprawdzenie:</div>
        <div>{mnozenie_html}</div>
    </div>
    <div class="sprawdzenie-suma">{html.escape(dane["sprawdzenie_suma"])}</div>
</div>
</body>
</html>"""


def _znajdz_czcionke_ttf() -> str | None:
    kandydaci = [
        "/usr/share/fonts/truetype/ebgaramond/EBGaramond-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ]
    for sciezka in kandydaci:
        if Path(sciezka).exists():
            return sciezka
    return None


def _wygeneruj_pdf_bytes(dane: dict) -> bytes | None:
    if _WEASYPRINT_AVAILABLE:
        try:
            return HTML(string=_zbuduj_html_arkusza(dane, dla_pdf=True)).write_pdf()
        except Exception:
            pass

    if _REPORTLAB_AVAILABLE:
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=45, bottomMargin=45)
        styles = getSampleStyleSheet()

        font_path = _znajdz_czcionke_ttf()
        font_name = "Times-Roman"
        if font_path:
            try:
                pdfmetrics.registerFont(TTFont("CustomSerif", font_path))
                font_name = "CustomSerif"
            except Exception:
                font_name = "Times-Roman"

        tytul_style = ParagraphStyle("Tytul", parent=styles["Heading1"], fontName=font_name, fontSize=18, leading=22, spaceAfter=8)
        tekst_style = ParagraphStyle("Tekst", parent=styles["Normal"], fontName=font_name, fontSize=12, leading=16, spaceAfter=6)

        story = [
            Paragraph(html.escape(dane["tytul"]), tytul_style),
            Paragraph(html.escape(dane["wstep"]), tekst_style),
            Spacer(1, 6),
        ]
        for idx, krok in enumerate(dane.get("kroki", []), start=1):
            story.append(Paragraph(f"<b>Krok {idx}:</b> {html.escape(krok['opis'])}", tekst_style))
            story.append(Spacer(1, 4))

        story.append(Paragraph(f"<b>Wynik:</b> {html.escape(dane['wynik_koncowy'])}", tekst_style))
        story.append(Paragraph(html.escape(dane["sprawdzenie_wstep"]), tekst_style))
        story.append(Paragraph(html.escape(dane["sprawdzenie_suma"]), tekst_style))

        doc.build(story)
        return buffer.getvalue()

    return None


def pokaz_wiedze(wybrany_dzial: str | None = None) -> None:
    wszystkie_tematy = _pobierz_wszystkie_tematy()
    mapa_tematow = {t["id"]: t for t in wszystkie_tematy}

    if "wiedza_aktywny_temat" not in st.session_state:
        st.session_state.wiedza_aktywny_temat = "dzielenie-pisemne"
    if "wiedza_ostatni_dzial_z_menu" not in st.session_state:
        st.session_state.wiedza_ostatni_dzial_z_menu = None

    if wybrany_dzial and wybrany_dzial != st.session_state.wiedza_ostatni_dzial_z_menu:
        st.session_state.wiedza_ostatni_dzial_z_menu = wybrany_dzial
        dopasowane = [t for t in wszystkie_tematy if t["dzial_nazwa"] == wybrany_dzial]
        if dopasowane:
            st.session_state.wiedza_aktywny_temat = dopasowane[0]["id"]

    tematy_w_dziale = (
        [t for t in wszystkie_tematy if t["dzial_nazwa"] == wybrany_dzial]
        if wybrany_dzial
        else wszystkie_tematy
    )
    if not tematy_w_dziale:
        tematy_w_dziale = wszystkie_tematy

    aktywne_id = st.session_state.wiedza_aktywny_temat
    if aktywne_id not in {t["id"] for t in tematy_w_dziale}:
        aktywne_id = tematy_w_dziale[0]["id"]
        st.session_state.wiedza_aktywny_temat = aktywne_id

    col_wybor, col_pdf = st.columns([3, 1.1])
    with col_wybor:
        if len(tematy_w_dziale) > 1:
            wybrane_id = st.selectbox(
                "Temat",
                options=[t["id"] for t in tematy_w_dziale],
                index=[t["id"] for t in tematy_w_dziale].index(aktywne_id),
                format_func=lambda tid: mapa_tematow[tid]["tytul"],
            )
            st.session_state.wiedza_aktywny_temat = wybrane_id
            aktywne_id = wybrane_id

    dane = mapa_tematow[aktywne_id]

    with col_pdf:
        pdf_bytes = _wygeneruj_pdf_bytes(dane)
        if pdf_bytes:
            st.download_button(
                label="Pobierz PDF",
                data=pdf_bytes,
                file_name=dane["nazwa_pliku_pdf"],
                mime="application/pdf",
                use_container_width=True,
            )

    html_arkusza = _zbuduj_html_arkusza(dane, dla_pdf=False)
    st.components.v1.html(html_arkusza, height=820, scrolling=True)
