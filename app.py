from itertools import groupby
import inspect
import json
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
            if zad.get("tresc_linie"):
                linie_html = "".join(
                    f'<div class="example-line">\\({linia}\\)</div>'
                    for linia in zad["tresc_linie"]
                )
                math_html = f'<div class="example-math example-multiline">{linie_html}</div>'
            elif "[KROK]" in zad["tresc_latex"]:
                lewa, prawa = zad["tresc_latex"].split("[KROK]", 1)
                math_html = (
                    f'<span class="example-math">'
                    f'\\({lewa.strip()}\\)'
                    f'<span class="cmp-box"></span>'
                    f'\\({prawa.strip()}\\)'
                    f'</span>'
                )
            else:
                math_html = f'<span class="example-math">\\({zad["tresc_latex"]}\\)</span>'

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
                f'{svg_html}'
                f'{math_html}'
                f'</div>'
                f'</div>'
                f'</div>'
            )
            key_parts.append(
                f'<div class="key-item"><span class="key-num">{zad["nr"]}.</span> \\({zad["odpowiedz_latex"]}\\)</div>'
            )

        groups_parts.append(
            f'<div class="group-block">'
            f'<div class="group-header">'
            f'<span class="group-command">{grupa["polecenie"]}</span>'
            f'</div>'
            f'<div class="examples-grid">{"".join(items_html)}</div>'
            f'</div>'
        )

    key_block = ""
    if pokaz_odpowiedzi:
        key_block = (
            '<div class="key-section">'
            '<div class="key-title">Klucz odpowiedzi</div>'
            f'<div class="key-grid">{"".join(key_parts)}</div>'
            '</div>'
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

    html_doc = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
<script>
  window.MathJax = {{
    tex: {{
      inlineMath: [['\\\\(', '\\\\)'], ['$', '$']],
      displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']]
    }}
  }};
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
<style>
  @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;0,700;1,400&display=swap');

  * {{
    box-sizing: border-box;
  }}

  body {{
    margin: 0;
    padding: 12px;
    background: transparent;
    font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
    color: #111827;
  }}

  .sheet-page {{
    background-color: #ffffff;
    color: #111827;
    max-width: 794px;
    margin: 0 auto;
    padding: 36px 42px;
    border: 1.5px solid #9ca3af;
    border-radius: 6px;
    box-shadow: none;
  }}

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

  .key-section {{
    margin-top: 22px;
    padding-top: 14px;
    border-top: 2px solid #111827;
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
      <div class="sheet-title">Karta pracy — {json.dumps(dzial, ensure_ascii=False)[1:-1]}</div>
      <div class="sheet-sub">{json.dumps(klasa, ensure_ascii=False)[1:-1]}</div>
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

    st.iframe(html_doc, height=height_px)
