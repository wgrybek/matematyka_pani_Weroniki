from io import BytesIO
from itertools import groupby
import html
import inspect
import json
import os
import re
import streamlit as st
import klasa_4
from klasa_5 import ulamki_zwykle

st.set_page_config(
    page_title="Karta pracy — Matematyka",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 960px;
            padding-top: 1.4rem;
            padding-bottom: 2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Generator kart pracy")
st.write(
    "Wybierz klasę, dział oraz interesujące Cię tematy, aby szybko wygenerować "
    "czytelną kartę pracy z losowymi przykładami i opcjonalnym kluczem odpowiedzi."
)

DZIALY_PO_KLASACH = {
    "Klasa 4": klasa_4.DZIALY,
    "Klasa 5": {
        "Ułamki zwykłe": ulamki_zwykle.GENERATORY,
    },
}

TEMATY_Z_TRESCIA = {
    "Rzędy i reszta",
    "Koszt biletów",
    "Pudełka i zużycie",
    "Zadania tekstowe",
    "Analiza informacji",
    "Zapis liczb cyframi i słowami",
}

_POLSKIE_ZNAKI_MAP = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o", "ś": "s", "ź": "z", "ż": "z",
    "Ą": "A", "Ć": "C", "Ę": "E", "Ł": "L", "Ń": "N", "Ó": "O", "Ś": "S", "Ź": "Z", "Ż": "Z",
    "—": "-", "–": "-", "→": "->", "…": "...", "·": "*", "×": "x", "÷": "/",
    "≤": "<=", "≥": ">=", "≠": "!=", "„": '"', "”": '"', "’": "'",
})


def _pobierz_tematy(klasa_nazwa: str, dzial_nazwa: str) -> list[str]:
    return list(DZIALY_PO_KLASACH.get(klasa_nazwa, {}).get(dzial_nazwa, {}).keys())


def _generuj_dla_klasy(klasa_nazwa: str, dzial_nazwa: str, tematy: list[str], ile: int) -> list[dict]:
    if klasa_nazwa != "Klasa 4":
        return ulamki_zwykle.generuj_zestaw(tematy, ile)

    generatory_dzialu = DZIALY_PO_KLASACH["Klasa 4"].get(dzial_nazwa, {})
    zadania = []

    for temat in tematy:
        gen = generatory_dzialu.get(temat)
        if gen is None:
            continue

        ile_dla_tematu = ile
        przyjumje_uzyte = "uzyte" in inspect.signature(gen).parameters
        uzyte_warianty: set[str] = set()

        for _ in range(ile_dla_tematu):
            zad = gen(uzyte_warianty) if przyjumje_uzyte else gen()
            zadania.append(zad)

    return zadania


def _rozwin_klamry(tekst: str, start_idx: int) -> tuple[str, int]:
    glebokosc = 0
    i = start_idx
    while i < len(tekst):
        if tekst[i] == "{":
            glebokosc += 1
        elif tekst[i] == "}":
            glebokosc -= 1
            if glebokosc == 0:
                return tekst[start_idx + 1 : i], i + 1
        i += 1
    return tekst[start_idx + 1 :], len(tekst)


def _zamien_frac_na_html(tekst: str) -> str:
    wynik: list[str] = []
    i = 0
    while i < len(tekst):
        if tekst.startswith("\\frac", i):
            j = i + len("\\frac")
            while j < len(tekst) and tekst[j].isspace():
                j += 1
            if j < len(tekst) and tekst[j] == "{":
                licznik, po_liczniku = _rozwin_klamry(tekst, j)
                k = po_liczniku
                while k < len(tekst) and tekst[k].isspace():
                    k += 1
                if k < len(tekst) and tekst[k] == "{":
                    mianownik, po_mianowniku = _rozwin_klamry(tekst, k)
                    licznik_html = _zamien_frac_na_html(licznik)
                    mianownik_html = _zamien_frac_na_html(mianownik)
                    wynik.append(
                        f'<span class="pdf-frac">'
                        f'<span class="pdf-num">{licznik_html}</span>'
                        f'<span class="pdf-den">{mianownik_html}</span>'
                        f"</span>"
                    )
                    i = po_mianowniku
                    continue
        wynik.append(tekst[i])
        i += 1
    return "".join(wynik)


def _latex_do_czystego_tekstu(expr: str) -> str:
    s = expr.strip()
    while "\\frac" in s:
        idx = s.find("\\frac")
        j = idx + len("\\frac")
        while j < len(s) and s[j].isspace():
            j += 1
        if j < len(s) and s[j] == "{":
            licznik, po_liczniku = _rozwin_klamry(s, j)
            k = po_liczniku
            while k < len(s) and s[k].isspace():
                k += 1
            if k < len(s) and s[k] == "{":
                mianownik, po_mianowniku = _rozwin_klamry(s, k)
                s = s[:idx] + f"({licznik})/({mianownik})" + s[po_mianowniku:]
                continue
        break

    while "\\text{" in s:
        idx = s.find("\\text{")
        zawartosc, koniec = _rozwin_klamry(s, idx + len("\\text"))
        s = s[:idx] + zawartosc + s[koniec:]

    podmiany = [
        (r"\\rightarrow", " -> "),
        (r"\\to", " -> "),
        (r"\\dots", "..."),
        (r"\\ldots", "..."),
        (r"\\quad", " "),
        (r"\\qquad", "  "),
        (r"\\cdot", "*"),
        (r"\\times", "x"),
        (r"\\div", "/"),
        (r"\\le", "<="),
        (r"\\ge", ">="),
        (r"\\ne", "!="),
        (r"\\,", " "),
        (r"\\;", " "),
        (r"\\!", ""),
    ]
    for wzorzec, zamiennik in podmiany:
        s = re.sub(wzorzec, zamiennik, s)

    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"[ \t]{2,}", " ", s).strip()
    return s


def _latex_do_pdf_html(expr: str) -> str:
    s = expr.strip()
    s = _zamien_frac_na_html(s)

    while "\\text{" in s:
        idx = s.find("\\text{")
        zawartosc, koniec = _rozwin_klamry(s, idx + len("\\text"))
        s = s[:idx] + html.escape(zawartosc) + s[koniec:]

    podmiany = [
        (r"\\rightarrow", " → "),
        (r"\\to", " → "),
        (r"\\dots", "…"),
        (r"\\ldots", "…"),
        (r"\\quad", " "),
        (r"\\qquad", "  "),
        (r"\\cdot", "·"),
        (r"\\times", "×"),
        (r"\\div", "÷"),
        (r"\\le", "≤"),
        (r"\\ge", "≥"),
        (r"\\ne", "≠"),
        (r"\\,", " "),
        (r"\\;", " "),
        (r"\\!", ""),
    ]
    for wzorzec, zamiennik in podmiany:
        s = re.sub(wzorzec, zamiennik, s)

    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"[ \t]{2,}", " ", s).strip()
    return s


def _zbuduj_tresc_zadania(zad: dict, dla_pdf: bool) -> str:
    if zad.get("tresc_linie"):
        if dla_pdf:
            linie_html = "".join(
                f'<div class="example-line">{_latex_do_pdf_html(linia)}</div>'
                for linia in zad["tresc_linie"]
            )
        else:
            linie_html = "".join(
                f'<div class="example-line">\\({linia}\\)</div>'
                for linia in zad["tresc_linie"]
            )
        return f'<div class="example-math example-multiline">{linie_html}</div>'

    if "[KROK]" in zad["tresc_latex"]:
        lewa, prawa = zad["tresc_latex"].split("[KROK]", 1)
        if dla_pdf:
            return (
                '<span class="example-math">'
                f"{_latex_do_pdf_html(lewa)}"
                '<span class="cmp-box"></span>'
                f"{_latex_do_pdf_html(prawa)}"
                "</span>"
            )
        return (
            '<span class="example-math">'
            f"\\({lewa.strip()}\\)"
            '<span class="cmp-box"></span>'
            f"\\({prawa.strip()}\\)"
            "</span>"
        )

    if dla_pdf:
        return f'<span class="example-math">{_latex_do_pdf_html(zad["tresc_latex"])}</span>'
    return f'<span class="example-math">\\({zad["tresc_latex"]}\\)</span>'


def _zbuduj_html_karty_pracy(
    klasa: str,
    dzial: str,
    grupy: list[dict],
    pokaz_odpowiedzi: bool,
    dla_pdf: bool = False,
) -> str:
    groups_parts = []
    key_parts = []

    for grupa in grupy:
        items_html = []
        for zad in grupa["pozycje"]:
            svg_html = (
                f'<div class="number-line-box">{zad["rysunek_svg"]}</div>'
                if zad.get("rysunek_svg")
                else ""
            )
            math_html = _zbuduj_tresc_zadania(zad, dla_pdf=dla_pdf)

            pelna_klasa = (
                " example-full"
                if (
                    zad.get("pelna_szerokosc")
                    or zad.get("tresc_linie")
                    or zad.get("temat") in TEMATY_Z_TRESCIA
                )
                else ""
            )
            items_html.append(
                f'<div class="example-item{pelna_klasa}">'
                f'<div class="example-row">'
                f'<span class="example-num">{zad["nr"]}.</span>'
                f'<div class="example-body">'
                f"{svg_html}"
                f"{math_html}"
                f"</div>"
                f"</div>"
                f"</div>"
            )

            if dla_pdf:
                odp_html = _latex_do_pdf_html(zad["odpowiedz_latex"])
            else:
                odp_html = f'\\({zad["odpowiedz_latex"]}\\)'
            key_parts.append(
                f'<div class="key-item"><span class="key-num">{zad["nr"]}.</span> {odp_html}</div>'
            )

        groups_parts.append(
            f'<div class="group-block">'
            f'<div class="group-header">'
            f'<span class="group-command">{html.escape(grupa["polecenie"])}</span>'
            f"</div>"
            f'<div class="examples-grid">{"".join(items_html)}</div>'
            f"</div>"
        )

    key_block = ""
    if pokaz_odpowiedzi:
        key_block = (
            '<div class="key-section">'
            '<div class="key-title">Klucz odpowiedzi</div>'
            f'<div class="key-grid">{"".join(key_parts)}</div>'
            "</div>"
        )

    mathjax_script = (
        ""
        if dla_pdf
        else """
<script>
  window.MathJax = {
    tex: {
      inlineMath: [['\\\\(', '\\\\)'], ['$', '$']],
      displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']]
    }
  };
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""
    )

    page_css = (
        """
  @page {
    size: A4 portrait;
    margin: 14mm 14mm;
  }
  .sheet-page {
    max-width: none;
    border: none;
    padding: 0;
  }
"""
        if dla_pdf
        else """
  .sheet-page {
    max-width: 794px;
    margin: 0 auto;
    padding: 36px 42px;
    border: 1.5px solid #9ca3af;
    border-radius: 6px;
  }
"""
    )

    tytul_bezpieczny = json.dumps(dzial, ensure_ascii=False)[1:-1]
    klasa_bezpieczna = json.dumps(klasa, ensure_ascii=False)[1:-1]

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
{mathjax_script}
<style>
  @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;0,700;1,400&display=swap');

  * {{
    box-sizing: border-box;
  }}

  body {{
    margin: 0;
    padding: {0 if dla_pdf else 12}px;
    background: transparent;
    font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
    color: #111827;
  }}

  .sheet-page {{
    background-color: #ffffff;
    color: #111827;
  }}
  {page_css}

  .sheet-top {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 2px solid #111827;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }}

  .sheet-title {{
    font-size: 26px;
    font-weight: 700;
    line-height: 1.15;
  }}

  .sheet-sub {{
    font-size: 16px;
    font-style: italic;
    color: #374151;
  }}

  .sheet-meta {{
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    font-size: 16px;
    padding-bottom: 12px;
    margin-bottom: 20px;
    border-bottom: 1px solid #d1d5db;
  }}

  .group-block {{
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1px solid #e5e7eb;
    break-inside: avoid;
  }}

  .group-block:last-of-type {{
    border-bottom: none;
    margin-bottom: 6px;
  }}

  .group-header {{
    font-size: 17px;
    line-height: 1.35;
    margin-bottom: 10px;
  }}

  .group-command {{
    font-weight: 600;
  }}

  .examples-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px 32px;
    padding-left: 4px;
  }}

  .example-item {{
    padding: 2px 0;
    min-width: 0;
    break-inside: avoid;
  }}

  .example-item.example-full {{
    grid-column: 1 / -1;
    padding: 4px 0;
  }}

  .example-row {{
    display: flex;
    align-items: flex-start;
    gap: 10px;
  }}

  .example-num {{
    font-size: 14px;
    font-weight: 600;
    color: #4b5563;
    min-width: 22px;
    flex-shrink: 0;
    padding-top: 2px;
  }}

  .example-body {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    width: 100%;
    min-width: 0;
  }}

  .number-line-box {{
    max-width: 310px;
    width: 100%;
  }}

  .example-math {{
    font-size: 18px;
    line-height: 1.35;
  }}

  .cmp-box {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 24px;
    height: 24px;
    border: 1.5px solid #111827;
    border-radius: 3px;
    margin: 0 10px;
    vertical-align: middle;
    background: #ffffff;
  }}

  .example-multiline {{
    display: flex;
    flex-direction: column;
    gap: 3px;
  }}

  .example-line {{
    font-size: 16.5px;
    line-height: 1.4;
  }}

  .pdf-frac {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    line-height: 1.05;
    margin: 0 2px;
    font-size: 0.85em;
  }}

  .pdf-num {{
    border-bottom: 1px solid #111827;
    padding: 0 3px 1px 3px;
  }}

  .pdf-den {{
    padding: 1px 3px 0 3px;
  }}

  .key-section {{
    margin-top: 22px;
    padding-top: 14px;
    border-top: 2px solid #111827;
    break-before: page;
  }}

  .key-title {{
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 10px;
  }}

  .key-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 6px 16px;
    font-size: 15px;
  }}

  .key-item {{
    padding: 4px 0;
    border-bottom: 1px dotted #e5e7eb;
  }}

  .key-num {{
    font-size: 13px;
    font-weight: 600;
    color: #4b5563;
    margin-right: 4px;
  }}

  @media (max-width: 680px) {{
    body {{
      padding: 4px;
    }}
    .sheet-page {{
      padding: 20px 16px;
    }}
    .examples-grid {{
      grid-template-columns: 1fr;
      gap: 8px;
    }}
    .key-grid {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
  }}
</style>
</head>
<body>
  <div class="sheet-page">
    <div class="sheet-top">
      <div class="sheet-title">Karta pracy — {tytul_bezpieczny}</div>
      <div class="sheet-sub">{klasa_bezpieczna}</div>
    </div>
    <div class="sheet-meta">
      <div><strong>Imię i nazwisko:</strong> ..........................................</div>
      <div><strong>Data:</strong> ............................</div>
    </div>
    {"".join(groups_parts)}
    {key_block}
  </div>
</body>
</html>"""


def _znajdz_czcionke_ttf() -> str | None:
    kandydaci = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibri.ttf",
    ]
    for sciezka in kandydaci:
        if os.path.exists(sciezka):
            return sciezka
    return None


def _bezpieczny_tekst_pdf(tekst: str, max_ciag: int = 45) -> str:
    czesci: list[str] = []
    for slowo in tekst.split(" "):
        if len(slowo) > max_ciag:
            for i in range(0, len(slowo), max_ciag):
                czesci.append(slowo[i : i + max_ciag])
        else:
            czesci.append(slowo)
    return " ".join(czesci)


def _zbuduj_pdf_karty_pracy(
    klasa: str,
    dzial: str,
    grupy: list[dict],
    pokaz_odpowiedzi: bool,
) -> bytes:
    from fpdf import FPDF

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    ttf_path = _znajdz_czcionke_ttf()
    if ttf_path:
        pdf.add_font("PolskaCzcionka", "", ttf_path)
        font_family = "PolskaCzcionka"
        fmt = lambda txt: _bezpieczny_tekst_pdf(txt)
    else:
        font_family = "Helvetica"
        fmt = lambda txt: _bezpieczny_tekst_pdf(txt.translate(_POLSKIE_ZNAKI_MAP))

    pdf.set_font(font_family, size=15)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(0, 8, fmt(f"Karta pracy - {dzial} ({klasa})"))

    pdf.set_font(font_family, size=10)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(
        0,
        6,
        fmt("Imię i nazwisko: ..........................................    Data: ............................"),
    )
    pdf.ln(3)

    odpowiedzi: list[tuple[int, str]] = []

    for grupa in grupy:
        pdf.set_font(font_family, size=11)
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 6, fmt(grupa["polecenie"]))
        pdf.ln(1)

        pdf.set_font(font_family, size=10)
        for zad in grupa["pozycje"]:
            if zad.get("tresc_linie"):
                tresc = " | ".join(_latex_do_czystego_tekstu(l) for l in zad["tresc_linie"])
            elif "[KROK]" in zad["tresc_latex"]:
                lewa, prawa = zad["tresc_latex"].split("[KROK]", 1)
                tresc = f"{_latex_do_czystego_tekstu(lewa)} [   ] {_latex_do_czystego_tekstu(prawa)}"
            else:
                tresc = _latex_do_czystego_tekstu(zad["tresc_latex"])

            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(0, 5.5, fmt(f"{zad['nr']}.  {tresc}"))
            odpowiedzi.append((zad["nr"], _latex_do_czystego_tekstu(zad["odpowiedz_latex"])))

        pdf.ln(3)

    if pokaz_odpowiedzi and odpowiedzi:
        pdf.add_page()
        pdf.set_font(font_family, size=14)
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 8, fmt("Klucz odpowiedzi"))
        pdf.ln(2)
        pdf.set_font(font_family, size=10)
        for nr, odp in odpowiedzi:
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(0, 5.5, fmt(f"{nr}. {odp}"))

    out = pdf.output()
    if isinstance(out, (bytes, bytearray)):
        return bytes(out)
    buf = BytesIO()
    buf.write(out.encode("latin-1", errors="replace"))
    return buf.getvalue()


col1, col2, col3 = st.columns([1, 1.3, 1])
with col1:
    klasa = st.selectbox("Klasa", list(DZIALY_PO_KLASACH.keys()), index=0)

dostepne_dzialy = list(DZIALY_PO_KLASACH[klasa].keys())
with col2:
    dzial = st.selectbox("Dział", dostepne_dzialy, index=0)

with col3:
    liczba_zadan = st.slider(
        "Liczba zadań z każdego tematu",
        min_value=2,
        max_value=20,
        value=10,
        step=1,
        help="Tyle przykładów zostanie wygenerowanych dla każdego zaznaczonego tematu.",
    )

dostepne_tematy = _pobierz_tematy(klasa, dzial)
wybrane_tematy = st.multiselect(
    "Tematy",
    options=dostepne_tematy,
    default=dostepne_tematy,
    key=f"tematy_{klasa}_{dzial}",
)

col_a, col_b = st.columns([1, 1])
with col_a:
    klik_generuj = st.button("Generuj nową kartę", type="primary", use_container_width=True)
with col_b:
    pokaz_odpowiedzi = st.toggle(
        "Pokaż klucz odpowiedzi",
        value=False,
        help="Dołącza odpowiedzi do zadań na dole karty pracy.",
    )

kontekst_klucz = f"{klasa}::{dzial}::{tuple(wybrane_tematy)}::{liczba_zadan}"

if (
    klik_generuj
    or "zestaw" not in st.session_state
    or st.session_state.get("kontekst_zestawu") != kontekst_klucz
):
    st.session_state["zestaw"] = _generuj_dla_klasy(klasa, dzial, wybrane_tematy, liczba_zadan)
    st.session_state["kontekst_zestawu"] = kontekst_klucz
    st.session_state.pop("pdf_bytes", None)
    st.session_state.pop("pdf_kontekst", None)

zestaw = st.session_state.get("zestaw", [])

if not zestaw:
    st.warning("Wybierz przynajmniej jeden temat.")
else:
    posortowane = sorted(zestaw, key=lambda z: (z["temat"], z["polecenie"]))
    grupy = []
    licznik_nr = 1
    for (temat, polecenie), items_iter in groupby(
        posortowane, key=lambda z: (z["temat"], z["polecenie"])
    ):
        pozycje = []
        for item in items_iter:
            nowy = dict(item)
            nowy["nr"] = licznik_nr
            pozycje.append(nowy)
            licznik_nr += 1
        grupy.append({"temat": temat, "polecenie": polecenie, "pozycje": pozycje})

    html_podglad = _zbuduj_html_karty_pracy(
        klasa=klasa,
        dzial=dzial,
        grupy=grupy,
        pokaz_odpowiedzi=pokaz_odpowiedzi,
        dla_pdf=False,
    )

    ma_os = sum(1 for z in posortowane if z.get("rysunek_svg"))
    ma_wielolinijkowe = sum(1 for z in posortowane if z.get("tresc_linie"))
    height_px = (
        340
        + len(grupy) * 75
        + ((len(posortowane) + 1) // 2) * 68
        + ((ma_os + 1) // 2) * 72
        + ma_wielolinijkowe * 44
        + (240 if pokaz_odpowiedzi else 0)
    )

    st.iframe(html_podglad, height=height_px)

    pdf_kontekst = f"{kontekst_klucz}::odp={pokaz_odpowiedzi}"
    if st.button("Przygotuj PDF karty pracy", use_container_width=True):
        st.session_state["pdf_bytes"] = _zbuduj_pdf_karty_pracy(
            klasa=klasa,
            dzial=dzial,
            grupy=grupy,
            pokaz_odpowiedzi=pokaz_odpowiedzi,
        )
        st.session_state["pdf_kontekst"] = pdf_kontekst

    if st.session_state.get("pdf_bytes") and st.session_state.get("pdf_kontekst") == pdf_kontekst:
        nazwa_pliku = (
            f"karta_pracy_{klasa.lower().replace(' ', '_')}_{dzial.lower().replace(' ', '_')}.pdf"
        )
        st.download_button(
            label="Pobierz PDF karty pracy",
            data=st.session_state["pdf_bytes"],
            file_name=nazwa_pliku,
            mime="application/pdf",
            use_container_width=True,
        )
