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

# 5 kolumn: [0]=setki, [1]=dziesiątki, [2]=jedności, [3]=" : ", [4]=dzielnik
COL_WIDTHS = ["1.05em", "1.05em", "1.05em", "1.35em", "1.05em"]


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
    kreska_pelna: bool = False,
    etykieta_lewa: str = "",
) -> str:
    etykieta_html = (
        f"<div class='etykieta-slot'>{html.escape(etykieta_lewa)} ➜</div>"
        if etykieta_lewa
        else "<div class='etykieta-slot'></div>"
    )

    minus_html = (
        f"<span class='siatka-minus'>{html.escape(minus)}</span>"
        if minus
        else "<span class='siatka-minus pusty'></span>"
    )

    pierwsza_niepusta = -1
    ostatnia_niepusta = -1
    if podkreslony:
        for i, val in enumerate(komorki):
            if val.strip():
                if pierwsza_niepusta == -1:
                    pierwsza_niepusta = i
                ostatnia_niepusta = i

    cells = []
    for idx in range(len(COL_WIDTHS)):
        val = komorki[idx] if idx < len(komorki) else ""
        w = COL_WIDTHS[idx]
        pod_cls = ""
        if podkreslony and pierwsza_niepusta <= idx <= ostatnia_niepusta:
            pod_cls = " kreska-dol"
        cells.append(
            f"<span class='siatka-kom{pod_cls}' style='width:{w};'>{html.escape(val)}</span>"
        )

    pelna_cls = " kreska-pelna" if kreska_pelna else ""
    siatka_html = f"<div class='siatka-wiersz{pelna_cls}'>{minus_html}{''.join(cells)}</div>"

    return f"<div class='wiersz-caly'>{etykieta_html}{siatka_html}</div>"


def _render_krok_html(krok: dict, nr_kroku: int, aktywny: bool = False) -> str:
    wynik_html = _render_wiersz_siatki(
        krok.get("wynik_komorki", []),
        minus="",
        podkreslony=False,
        kreska_pelna=True,
        etykieta_lewa=krok.get("etykieta_wyniku", ""),
    )

    wiersze_html = []
    for w_obj in krok.get("wiersze", []):
        wiersze_html.append(
            _render_wiersz_siatki(
                w_obj.get("komorki", []),
                minus=w_obj.get("minus", ""),
                podkreslony=bool(w_obj.get("podkreslony")),
                kreska_pelna=False,
                etykieta_lewa=w_obj.get("etykieta_reszty", ""),
            )
        )

    aktywny_cls = " aktywny-krok" if aktywny else ""
    return f"""
    <div class="krok-kolumna{aktywny_cls}">
        <div class="krok-etykieta">Krok {nr_kroku}</div>
        <div class="chmurka">{html.escape(krok["opis"])}</div>
        <div class="slupek-blok">
            {wynik_html}
            {"".join(wiersze_html)}
        </div>
    </div>
    """


def _render_sprawdzenie_mnozenie(wiersze: list[dict]) -> str:
    widths = ["1.1em", "1.1em", "1.1em"]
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
        pod_cls = " kreska-pelna" if w_obj.get("podkreslony") else ""
        cells = []
        for idx, val in enumerate(widoczne):
            w = widths[idx] if idx < len(widths) else "1.1em"
            cells.append(
                f"<span class='siatka-kom' style='width:{w};'>{html.escape(val)}</span>"
            )
        html_rows.append(f"<div class='siatka-wiersz{pod_cls}'>{minus_html}{''.join(cells)}</div>")
    return "".join(html_rows)


def _zbuduj_html_arkusza(
    dane: dict,
    dla_pdf: bool = False,
    widoczne_kroki: int | None = None,
    pokaz_podsumowanie: bool = True,
) -> str:
    wszystkie_kroki = dane.get("kroki", [])
    if dla_pdf or widoczne_kroki is None:
        limit_krokow = len(wszystkie_kroki)
    else:
        limit_krokow = max(0, min(widoczne_kroki, len(wszystkie_kroki)))

    kroki_html = []
    for idx in range(limit_krokow):
        krok = wszystkie_kroki[idx]
        jest_ostatni_widoczny = (not dla_pdf) and (idx == limit_krokow - 1)
        kroki_html.append(_render_krok_html(krok, nr_kroku=idx + 1, aktywny=jest_ostatni_widoczny))
        if idx < limit_krokow - 1:
            kroki_html.append("<div class='strzalka-krok'>➜</div>")

    if not kroki_html:
        kroki_sekcja_html = (
            "<div class='pusty-start'>Kliknij <strong>„Następny krok”</strong>, "
            "aby odsłonić pierwszy krok dzielenia pisemnego.</div>"
        )
    else:
        kroki_sekcja_html = f"<div class='kroki-rzad'>{''.join(kroki_html)}</div>"

    mnozenie_html = _render_sprawdzenie_mnozenie(dane.get("sprawdzenie_mnozenie", []))
    margines_strony = "14mm 14mm 14mm 14mm" if dla_pdf else "0"
    wynik_tekst = dane.get("wynik_tekst", "Po wykonaniu dzielenia możemy zapisać wynik:")

    if dla_pdf or pokaz_podsumowanie:
        podsumowanie_html = f"""
        <div class="wynik-tekst">{html.escape(wynik_tekst)}</div>
        <div class="wynik-rownanie">{html.escape(dane["wynik_koncowy"])}</div>

        <div class="sprawdzenie-wstep">{html.escape(dane["sprawdzenie_wstep"])}</div>
        <div class="sprawdzenie-blok">
            <div class="sprawdzenie-etykieta">Sprawdzenie:</div>
            <div>{mnozenie_html}</div>
        </div>
        <div class="sprawdzenie-suma">{html.escape(dane["sprawdzenie_suma"])}</div>
        """
    else:
        podsumowanie_html = ""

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
    .pusty-start {{
        border: 1px dashed #9ca3af;
        border-radius: 8px;
        padding: 18px;
        text-align: center;
        font-size: 18px;
        color: #4b5563;
        background: #fafafa;
        margin-bottom: 16px;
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
        border-radius: 10px;
        padding: 4px;
        transition: background-color 0.2s ease;
    }}
    .krok-kolumna.aktywny-krok {{
        background: #f6fbf3;
        box-shadow: inset 0 0 0 1px #c6dfc0;
    }}
    .krok-etykieta {{
        font-size: 13px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #4b5563;
        margin-bottom: 6px;
        padding-left: 4px;
    }}
    .chmurka {{
        background: #eef6e9;
        border: 1px solid #c6dfc0;
        border-radius: 18px;
        padding: 11px 12px;
        font-size: 13.8px;
        line-height: 1.32;
        margin-bottom: 16px;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }}
    .strzalka-krok {{
        align-self: flex-start;
        margin-top: 176px;
        font-size: 16px;
        color: #9ca3af;
        flex: 0 0 auto;
        padding: 0 2px;
    }}
    .slupek-blok {{
        display: flex;
        flex-direction: column;
        align-items: center;
        font-size: 19.5px;
        line-height: 1.28;
        font-variant-numeric: tabular-nums;
        width: 100%;
    }}
    .wiersz-caly {{
        display: flex;
        align-items: center;
        justify-content: center;
        width: 100%;
    }}
    .etykieta-slot {{
        width: 74px;
        flex: 0 0 74px;
        padding-right: 6px;
        font-size: 11px;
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
    .siatka-wiersz.kreska-pelna {{
        border-bottom: 1.5px solid #111827;
    }}
    .siatka-minus {{
        display: inline-block;
        width: 0.72em;
        margin-left: -0.72em;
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

    {kroki_sekcja_html}
    {podsumowanie_html}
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
    if "wiedza_krok_postep" not in st.session_state:
        st.session_state.wiedza_krok_postep = 1

    if wybrany_dzial and wybrany_dzial != st.session_state.wiedza_ostatni_dzial_z_menu:
        st.session_state.wiedza_ostatni_dzial_z_menu = wybrany_dzial
        dopasowane = [t for t in wszystkie_tematy if t["dzial_nazwa"] == wybrany_dzial]
        if dopasowane:
            st.session_state.wiedza_aktywny_temat = dopasowane[0]["id"]
            st.session_state.wiedza_krok_postep = 1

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
        st.session_state.wiedza_krok_postep = 1

    col_wybor, col_pdf = st.columns([3, 1.1])
    with col_wybor:
        if len(tematy_w_dziale) > 1:
            wybrane_id = st.selectbox(
                "Temat",
                options=[t["id"] for t in tematy_w_dziale],
                index=[t["id"] for t in tematy_w_dziale].index(aktywne_id),
                format_func=lambda tid: mapa_tematow[tid]["tytul"],
            )
            if wybrane_id != aktywne_id:
                st.session_state.wiedza_aktywny_temat = wybrane_id
                st.session_state.wiedza_krok_postep = 1
                aktywne_id = wybrane_id

    dane = mapa_tematow[aktywne_id]
    liczba_krokow = len(dane.get("kroki", []))
    # Kroki 1..liczba_krokow to kolejne kroki algorytmu, a liczba_krokow + 1 to podsumowanie (wynik + sprawdzenie)
    maks_etap = liczba_krokow + 1
    etap = max(1, min(st.session_state.wiedza_krok_postep, maks_etap))
    st.session_state.wiedza_krok_postep = etap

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

    c_prev, c_next, c_all, c_reset, c_status = st.columns([1.1, 1.3, 1.1, 1, 1.4])
    with c_prev:
        if st.button("← Poprzedni", disabled=(etap <= 1), use_container_width=True):
            st.session_state.wiedza_krok_postep = max(1, etap - 1)
            st.rerun()
    with c_next:
        etap_po_klik = min(maks_etap, etap + 1)
        etykieta_next = "Wynik i sprawdzenie →" if etap == liczba_krokow else "Następny krok →"
        if st.button(etykieta_next, type="primary", disabled=(etap >= maks_etap), use_container_width=True):
            st.session_state.wiedza_krok_postep = etap_po_klik
            st.rerun()
    with c_all:
        if st.button("Pokaż całość", disabled=(etap >= maks_etap), use_container_width=True):
            st.session_state.wiedza_krok_postep = maks_etap
            st.rerun()
    with c_reset:
        if st.button("Od nowa", use_container_width=True):
            st.session_state.wiedza_krok_postep = 1
            st.rerun()
    with c_status:
        if etap <= liczba_krokow:
            opis_etapu = f"Krok {etap} z {liczba_krokow}"
        else:
            opis_etapu = "Pełny wynik i sprawdzenie"
        st.markdown(f"<div style='padding-top: 7px; font-weight: 600;'>{opis_etapu}</div>", unsafe_allow_html=True)

    widoczne_kroki = min(etap, liczba_krokow)
    pokaz_podsumowanie = etap > liczba_krokow

    html_arkusza = _zbuduj_html_arkusza(
        dane,
        dla_pdf=False,
        widoczne_kroki=widoczne_kroki,
        pokaz_podsumowanie=pokaz_podsumowanie,
    )
    st.components.v1.html(html_arkusza, height=840, scrolling=True)
