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
        "dzial": "Liczby i działania",
        "podtematy": [
            {
                "id": "dzielenie-pisemne",
                "nr": "1.1",
                "tytul": "Dzielenie pisemne — algorytm i przykład krok po kroku",
                "kategoria": "Liczby i działania",
                "opis": "Zasady dzielenia pisemnego liczb naturalnych oraz rozkład przykładów krok po kroku.",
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
                            ("Krok 2 — opuszczamy 3 (13 : 9)", "Dopisujemy 3 obok 1, co daje 13. W 13 dzielnik 9 mieści się 1 raz (1 · 9 = 9). Wpisujemy 1. Reszta: 13 − 9 = 4."),
                            ("Wynik i sprawdzenie", "193 : 9 = 21 reszty 4. Sprawdzenie: 9 · 21 + 4 = 189 + 4 = 193.")
                        ]
                    }
                ]
            }
        ]
    },
    {
        "nr": "2",
        "dzial": "Ułamki zwykłe",
        "podtematy": [
            {
                "id": "ulamki-zwykle-wprowadzenie",
                "nr": "2.1",
                "tytul": "Ułamki zwykłe — licznik, mianownik i całość",
                "kategoria": "Ułamki zwykłe",
                "opis": "Jak czytać i zapisywać ułamki zwykłe oraz rozumieć ich znaczenie jako części całości.",
                "nazwa_pliku_pdf": "ulamki_zwykle_wprowadzenie.pdf",
                "kroki_algorytmu": [
                    "Mianownik (pod kreską ułamkową) mówi, na ile równych części podzielono całość.",
                    "Licznik (nad kreską ułamkową) mówi, ile takich równych części bierzemy.",
                    "Gdy licznik jest mniejszy od mianownika, mamy ułamek właściwy (mniejszy od 1).",
                    "Gdy licznik jest równy mianownikowi, ułamek równa się 1 całości."
                ],
                "przyklady": [
                    {
                        "tytul": "Przykład: ułamek 3/4 tabliczki czekolady",
                        "kroki": [
                            ("Podział całości", "Mianownik 4 oznacza, że całą tabliczkę podzielono na 4 równe części."),
                            ("Wybrana część", "Licznik 3 oznacza, że bierzemy 3 z tych 4 części, czyli 3/4.")
                        ]
                    }
                ]
            }
        ]
    },
    {
        "nr": "3",
        "dzial": "Jednostki masy",
        "podtematy": [
            {
                "id": "jednostki-masy-przeliczanie",
                "nr": "3.1",
                "tytul": "Jednostki masy — kilogram, dekagram i gram",
                "kategoria": "Jednostki masy",
                "opis": "Podstawowe zależności między gramem (g), dekagramem (dag) i kilogramem (kg).",
                "nazwa_pliku_pdf": "jednostki_masy_przeliczanie.pdf",
                "kroki_algorytmu": [
                    "1 dag = 10 g (zamieniając dekagramy na gramy, mnożymy przez 10).",
                    "1 kg = 100 dag = 1000 g (zamieniając kilogramy na gramy, mnożymy przez 1000).",
                    "Przy zamianie z mniejszej jednostki na większą (np. g na dag lub kg) dzielimy przez odpowiednią potęgę 10."
                ],
                "przyklady": [
                    {
                        "tytul": "Przykład: zamień 2 dag 5 g na gramy",
                        "kroki": [
                            ("Dekagramy na gramy", "2 dag = 2 · 10 g = 20 g."),
                            ("Suma", "20 g + 5 g = 25 g.")
                        ]
                    }
                ]
            }
        ]
    },
    {
        "nr": "4",
        "dzial": "Oś liczbowa",
        "podtematy": [
            {
                "id": "os-liczbowa-odczyt",
                "nr": "4.1",
                "tytul": "Oś liczbowa — wyznaczanie wartości jednej kreski",
                "kategoria": "Oś liczbowa",
                "opis": "Jak odczytać liczbę zaznaczoną na osi liczbowej, gdy nie wszystkie kreski mają opis.",
                "nazwa_pliku_pdf": "os_liczbowa_wartosc_kreski.pdf",
                "kroki_algorytmu": [
                    "Znajdź dwie sąsiednie opisane liczby na osi i oblicz ich różnicę.",
                    "Policz, na ile równych odcinków (kroków) podzielony jest odcinek między tymi liczbami.",
                    "Podziel różnicę liczb przez liczbę równych odcinków — otrzymasz wartość jednej kreski.",
                    "Dodawaj wartość jednego kroku od znanej liczby, aby odczytać wskazany punkt."
                ],
                "przyklady": [
                    {
                        "tytul": "Przykład: od 0 do 100 są 4 równe odcinki",
                        "kroki": [
                            ("Różnica i liczba odcinków", "Różnica wynosi 100 − 0 = 100, a odcinków są 4."),
                            ("Wartość jednej kreski", "100 : 4 = 25 — każda kolejna kreska zwiększa wartość o 25.")
                        ]
                    }
                ]
            }
        ]
    }
]


def _spłaszcz_tematy() -> list[dict]:
    wynik = []
    for dzial in DZIALY_WIEDZY:
        for pod in dzial["podtematy"]:
            wynik.append({**pod, "dzial_nr": dzial["nr"], "dzial_nazwa": dzial["dzial"]})
    return wynik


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
    <div class="meta">Dział: {html.escape(dane["dzial_nazwa"])}</div>
    <p>{html.escape(dane["opis"])}</p>

    <h2>Algorytm i zasady</h2>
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
            Paragraph("Algorytm i zasady", h2_style),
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


def pokaz_wiedze(wybrany_dzial: str | None = None) -> None:
    wszystkie_tematy = _spłaszcz_tematy()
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

    st.markdown(
        """
        <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
        <style>
            .block-container {
                max-width: 960px !important;
                padding-top: 1.4rem !important;
                padding-bottom: 2rem !important;
                font-family: 'EB Garamond', Georgia, serif !important;
            }
            .arkusz-wiedzy {
                background: #ffffff;
                border: 1.5px solid #9ca3af;
                border-radius: 6px;
                padding: 24px 28px;
                color: #111827;
                font-family: 'EB Garamond', Georgia, serif;
            }
            .arkusz-naglowek {
                border-bottom: 2px solid #111827;
                padding-bottom: 10px;
                margin-bottom: 16px;
            }
            .arkusz-dzial {
                font-size: 15px;
                color: #4b5563;
                margin-bottom: 4px;
            }
            .arkusz-tytul {
                font-size: 28px;
                font-weight: 700;
                line-height: 1.2;
                margin: 0;
            }
            .arkusz-opis {
                font-size: 18px;
                line-height: 1.5;
                margin-bottom: 18px;
            }
            .arkusz-sekcja-tytul {
                font-size: 21px;
                font-weight: 700;
                margin: 18px 0 10px;
                padding-bottom: 4px;
                border-bottom: 1px solid #d1d5db;
            }
            .arkusz-krok-alg {
                font-size: 18px;
                line-height: 1.45;
                margin-bottom: 7px;
            }
            .arkusz-krok-prz {
                font-size: 17px;
                line-height: 1.45;
                border: 1px solid #d1d5db;
                border-radius: 5px;
                padding: 9px 13px;
                margin-bottom: 8px;
                background: #fafafa;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Jeśli w wybranym dziale jest więcej tematów, można przełączać się między nimi prostym wyborem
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

    kroki_alg_html = "".join(
        f"<div class='arkusz-krok-alg'><strong>{idx}.</strong> {html.escape(krok)}</div>"
        for idx, krok in enumerate(dane["kroki_algorytmu"], start=1)
    )

    przyklady_html = []
    for prz in dane["przyklady"]:
        karty_html = "".join(
            f"<div class='arkusz-krok-prz'><strong>{html.escape(nag)}:</strong> {html.escape(tresc)}</div>"
            for nag, tresc in prz["kroki"]
        )
        przyklady_html.append(
            f"<div class='arkusz-sekcja-tytul'>{html.escape(prz['tytul'])}</div>{karty_html}"
        )

    st.markdown(
        f"""
        <div class="arkusz-wiedzy">
            <div class="arkusz-naglowek">
                <div class="arkusz-dzial">{html.escape(dane["dzial_nazwa"])}</div>
                <h1 class="arkusz-tytul">{html.escape(dane["tytul"])}</h1>
            </div>
            <div class="arkusz-opis">{html.escape(dane["opis"])}</div>
            <div class="arkusz-sekcja-tytul">Algorytm i zasady</div>
            {kroki_alg_html}
            {"".join(przyklady_html)}
        </div>
        """,
        unsafe_allow_html=True,
    )
