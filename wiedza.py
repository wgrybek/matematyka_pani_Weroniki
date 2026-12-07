from io import BytesIO
from pathlib import Path
import html
import streamlit as st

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


DZIALY_WIEDZY = [
    {
        "nr": "1",
        "dzial": "Działania pisemne",
        "podtematy": [
            {
                "id": "dzielenie-pisemne",
                "nr": "1",
                "tytul": "Dzielenie pisemne — algorytm i przykład krok po kroku",
                "kategoria": "Arytmetyka",
                "opis": "Zasady dzielenia pisemnego liczb naturalnych oraz pełny rozkład przykładów krok po kroku.",
                "nazwa_pliku_pdf": "dzielenie_pisemne_algorytm_i_przyklad.pdf",
                "kroki_algorytmu": [
                    "Zapisz dzielną pod kreską/daszkiem, a dzielnik po prawej stronie.",
                    "Patrz na kolejne cyfry dzielnej od lewej: wybierz najmniejszą grupę cyfr tworzącą liczbę większą lub równą dzielnikowi.",
                    "Sprawdź, ile razy dzielnik mieści się w tej liczbie — wpisz wynik jako kolejną cyfrę ilorazu.",
                    "Pomnóż tę cyfrę ilorazu przez dzielnik i zapisz iloczyn pod rozpatrywaną liczbą.",
                    "Wykonaj odejmowanie, aby otrzymać resztę pośrednią (musi być mniejsza od dzielnika).",
                    "Dopisz („opuść”) kolejną cyfrę dzielnej obok reszty i powtarzaj kroki 3–6, aż skończą się cyfry dzielnej.",
                    "Na końcu otrzymujesz iloraz oraz ewentualną resztę końcową. Sprawdzenie: dzielnik × iloraz + reszta = dzielna."
                ],
                "przyklady": [
                    {
                        "tytul": "Przykład 1: obliczmy 852 : 4",
                        "kroki": [
                            ("Krok 1 — pierwsze cyfry (8 : 4)", "Liczba 8 jest większa lub równa 4. Dzielnik 4 mieści się w 8 dokładnie 2 razy (bo 2 · 4 = 8). Wpisujemy 2 w ilorazie. Reszta: 8 − 8 = 0."),
                            ("Krok 2 — opuszczamy 5 (5 : 4)", "Opuszczamy cyfrę 5. Dzielnik 4 mieści się w 5 dokładnie 1 raz (bo 1 · 4 = 4). Wpisujemy 1 w ilorazie. Reszta pośrednia: 5 − 4 = 1."),
                            ("Krok 3 — opuszczamy 2 (12 : 4)", "Obok reszty 1 dopisujemy 2, otrzymując 12. Dzielnik 4 mieści się w 12 dokładnie 3 razy (bo 3 · 4 = 12). Wpisujemy 3 w ilorazie. Reszta: 12 − 12 = 0."),
                            ("Wynik i sprawdzenie", "Otrzymujemy wynik: 852 : 4 = 213 (reszta 0). Sprawdzenie: 4 · 213 + 0 = 852.")
                        ]
                    },
                    {
                        "tytul": "Przykład 2 (z resztą): obliczmy 193 : 9",
                        "kroki": [
                            ("Krok 1 — pierwsze cyfry (19 : 9)", "1 jest za małe na 9, bierzemy 19. W 19 dzielnik 9 mieści się 2 razy (2 · 9 = 18). Wpisujemy 2. Reszta: 19 − 18 = 1."),
                            ("Krok 2 — opuszczamy 3 (13 : 9)", "Dopiszemy 3 obok 1, co daje 13. W 13 dzielnik 9 mieści się 1 raz (1 · 9 = 9). Wpisujemy 1. Reszta: 13 − 9 = 4."),
                            ("Wynik i sprawdzenie", "193 : 9 = 21 reszty 4. Sprawdzenie: 9 · 21 + 4 = 189 + 4 = 193.")
                        ]
                    }
                ]
            }
        ]
    }
]


def _spłaszcz_tematy() -> dict[str, dict]:
    mapa = {}
    for dzial in DZIALY_WIEDZY:
        for pod in dzial["podtematy"]:
            mapa[pod["id"]] = {**pod, "dzial_nr": dzial["nr"], "dzial_nazwa": dzial["dzial"]}
    return mapa


def _zbuduj_html_pdf(dane: dict) -> str:
    kroki_alg_html = "\n".join(
        f"<li>{html.escape(krok)}</li>" for krok in dane["kroki_algorytmu"]
    )
    przyklady_html = []
    for prz in dane["przyklady"]:
        karty = "\n".join(
            f"<div class='step-card'><strong>{html.escape(nag)}:</strong> {html.escape(tresc)}</div>"
            for nag, tresc in prz["kroki"]
        )
        przyklady_html.append(f"<h2>{html.escape(prz['tytul'])}</h2>\n{karty}")

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <style>
        @page {{
            size: A4;
            margin: 20mm 20mm 20mm 20mm;
        }}
        body {{
            font-family: "EB Garamond", Georgia, serif;
            color: #111827;
            font-size: 14pt;
            line-height: 1.45;
        }}
        h1 {{
            font-size: 22pt;
            margin: 0 0 6pt 0;
            border-bottom: 1.5pt solid #111827;
            padding-bottom: 6pt;
        }}
        .meta {{
            font-size: 11pt;
            color: #4b5563;
            margin-bottom: 14pt;
        }}
        h2 {{
            font-size: 16pt;
            margin: 16pt 0 8pt 0;
        }}
        ol {{
            margin: 6pt 0 14pt 0;
            padding-left: 20pt;
        }}
        li {{
            margin-bottom: 5pt;
        }}
        .step-card {{
            border: 1px solid #d1d5db;
            border-radius: 4px;
            padding: 8pt 12pt;
            margin-bottom: 7pt;
            background: #fafafa;
        }}
    </style>
</head>
<body>
    <h1>{html.escape(dane["tytul"])}</h1>
    <div class="meta">Dział: {html.escape(dane["dzial_nazwa"])} · {html.escape(dane["kategoria"])}</div>
    <p>{html.escape(dane["opis"])}</p>

    <h2>Algorytm dzielenia pisemnego</h2>
    <ol>
        {kroki_alg_html}
    </ol>

    {"".join(przyklady_html)}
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
            return HTML(string=_zbuduj_html_pdf(dane)).write_pdf()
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
        h2_style = ParagraphStyle("Naglowek2", parent=styles["Heading2"], fontName=font_name, fontSize=14, leading=18, spaceBefore=12, spaceAfter=6)
        tekst_style = ParagraphStyle("Tekst", parent=styles["Normal"], fontName=font_name, fontSize=12, leading=16, spaceAfter=5)

        story = [
            Paragraph(html.escape(dane["tytul"]), tytul_style),
            Paragraph(html.escape(dane["opis"]), tekst_style),
            Spacer(1, 6),
            Paragraph("Algorytm dzielenia pisemnego", h2_style),
        ]
        for idx, krok in enumerate(dane["kroki_algorytmu"], start=1):
            story.append(Paragraph(f"{idx}. {html.escape(krok)}", tekst_style))

        for prz in dane["przyklady"]:
            story.append(Paragraph(html.escape(prz["tytul"]), h2_style))
            for nag, tresc in prz["kroki"]:
                story.append(Paragraph(f"<b>{html.escape(nag)}:</b> {html.escape(tresc)}", tekst_style))

        doc.build(story)
        return buffer.getvalue()

    return None


def pokaz_wiedze() -> None:
    mapa_tematow = _spłaszcz_tematy()
    if "wiedza_aktywny_temat" not in st.session_state:
        st.session_state.wiedza_aktywny_temat = "dzielenie-pisemne"
    if "wiedza_zwiniete_dzialy" not in st.session_state:
        st.session_state.wiedza_zwiniete_dzialy = set()

    st.markdown(
        """
        <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
        <style>
            .block-container {
                max-width: 1120px !important;
                padding-top: 1.2rem !important;
                padding-bottom: 1.8rem !important;
                font-family: 'EB Garamond', Georgia, serif !important;
            }
            .wiedza-tree-wrap {
                font-family: 'EB Garamond', Georgia, serif;
                color: #111827;
                font-size: 20px;
                margin-bottom: 18px;
            }
            .wiedza-header-row {
                display: grid;
                grid-template-columns: 1fr 1fr;
                background: #efeae1;
                border: 1px solid #9ca3af;
                text-align: center;
                font-weight: 500;
            }
            .wiedza-header-cell {
                padding: 7px 12px;
            }
            .wiedza-header-cell:first-child {
                border-right: 1px solid #9ca3af;
            }
            .wiedza-section-row {
                display: flex;
                align-items: stretch;
                border-left: 1px solid #9ca3af;
                border-right: 1px solid #9ca3af;
                border-bottom: 1px solid #9ca3af;
                background: #ffffff;
            }
            .wiedza-sec-num {
                width: 44px;
                background: #f5f2eb;
                border-right: 1px solid #9ca3af;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 19px;
            }
            .wiedza-sec-toggle {
                width: 44px;
                background: #f5f2eb;
                border-right: 1px solid #9ca3af;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 18px;
            }
            .wiedza-sec-title {
                flex: 1;
                padding: 7px 14px;
                font-size: 22px;
                font-weight: 500;
            }
            .wiedza-sub-row {
                display: flex;
                align-items: stretch;
                background: #ffffff;
            }
            .wiedza-sub-indent {
                width: 44px;
                background: #ffffff;
            }
            .wiedza-sub-num {
                width: 44px;
                background: #f5f2eb;
                border-left: 1px solid #9ca3af;
                border-right: 1px solid #9ca3af;
                border-bottom: 1px solid #9ca3af;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 19px;
            }
            .wiedza-sub-title {
                flex: 1;
                border-right: 1px solid #9ca3af;
                border-bottom: 1px solid #9ca3af;
                padding: 7px 14px;
                font-size: 21px;
            }
            .wiedza-sub-title.active {
                background: #f5f2eb;
                font-weight: 600;
            }
            .wiedza-content-box {
                border: 1px solid #9ca3af;
                background: #ffffff;
                padding: 20px 24px;
                font-family: 'EB Garamond', Georgia, serif;
                color: #111827;
            }
            .wiedza-step {
                border-left: 3px solid #111827;
                padding: 7px 14px;
                margin-bottom: 8px;
                background: #faf9f6;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="wiedza-tree-wrap">', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="wiedza-header-row">
            <div class="wiedza-header-cell">Główna</div>
            <div class="wiedza-header-cell">Szkoła</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for dzial in DZIALY_WIEDZY:
        d_nr = dzial["nr"]
        zwiniety = d_nr in st.session_state.wiedza_zwiniete_dzialy

        st.markdown(
            f"""
            <div class="wiedza-section-row">
                <div class="wiedza-sec-num">{html.escape(d_nr)}</div>
                <div class="wiedza-sec-toggle">⇅</div>
                <div class="wiedza-sec-title">{html.escape(dzial["dzial"])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col_btn_toggle, _ = st.columns([1, 5])
        with col_btn_toggle:
            if st.button("Rozwiń dział" if zwiniety else "Zwiń dział", key=f"toggle_{d_nr}"):
                if zwiniety:
                    st.session_state.wiedza_zwiniete_dzialy.remove(d_nr)
                else:
                    st.session_state.wiedza_zwiniete_dzialy.add(d_nr)
                st.rerun()

        if not zwiniety:
            for pod in dzial["podtematy"]:
                aktywny = st.session_state.wiedza_aktywny_temat == pod["id"]
                active_cls = " active" if aktywny else ""
                st.markdown(
                    f"""
                    <div class="wiedza-sub-row">
                        <div class="wiedza-sub-indent"></div>
                        <div class="wiedza-sub-num">{html.escape(pod["nr"])}</div>
                        <div class="wiedza-sub-title{active_cls}">{html.escape(pod["tytul"])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(f"Otwórz: {pod['tytul']}", key=f"open_{pod['id']}"):
                    st.session_state.wiedza_aktywny_temat = pod["id"]
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    dane = mapa_tematow[st.session_state.wiedza_aktywny_temat]

    col_title, col_dl = st.columns([3.5, 1])
    with col_title:
        st.markdown(f"### {dane['tytul']}")
        st.caption(f"Dział {dane['dzial_nr']}: {dane['dzial_nazwa']} · {dane['kategoria']}")
    with col_dl:
        pdf_bytes = _wygeneruj_pdf_bytes(dane)
        if pdf_bytes:
            st.download_button(
                label="📄 Pobierz PDF",
                data=pdf_bytes,
                file_name=dane["nazwa_pliku_pdf"],
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.info("Zainstaluj `weasyprint` lub `reportlab`, aby pobrać PDF.")

    st.write(dane["opis"])

    st.markdown("#### Algorytm dzielenia pisemnego")
    for idx, krok in enumerate(dane["kroki_algorytmu"], start=1):
        st.markdown(f"**{idx}.** {krok}")

    for prz in dane["przyklady"]:
        st.markdown(f"#### {prz['tytul']}")
        for nag, tresc in prz["kroki"]:
            st.markdown(
                f"<div class='wiedza-step'><strong>{nag}:</strong> {tresc}</div>",
                unsafe_allow_html=True,
            )
