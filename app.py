from itertools import groupby
import json
import streamlit as st
import streamlit.components.v1 as components
from klasa_5 import ulamki_zwykle

st.set_page_config(
    page_title="Karta pracy",
    page_icon="🧑‍🎓",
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

st.title("🧑‍🎓 Generator kart pracy")
st.caption("Jedna kartka w składzie LaTeX • Klasa 5 — Ułamki zwykłe")

col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    klasa = st.selectbox("Klasa", ["Klasa 5"], index=0)
with col2:
    dzial = st.selectbox("Dział", ["Ułamki zwykłe","Liczby i działania"], index=0)
with col3:
    liczba_zadan = st.slider("Liczba zadań", min_value=4, max_value=24, value=10, step=2)

dostepne_tematy = list(ulamki_zwykle.GENERATORY.keys())
wybrane_tematy = st.multiselect(
    "Tematy",
    options=dostepne_tematy,
    default=dostepne_tematy[:4],
)

col_a, col_b = st.columns([1, 1])
with col_a:
    if st.button("Generuj nową kartę", type="primary", use_container_width=True):
        st.session_state["zestaw"] = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)
with col_b:
    pokaz_odpowiedzi = st.toggle("Pokaż odpowiedzi na karcie", value=False)

zestaw = st.session_state.get("zestaw")
if not zestaw or not isinstance(zestaw, list) or "tresc_latex" not in zestaw[0]:
    zestaw = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)
    st.session_state["zestaw"] = zestaw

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
            ans_html = (
                f'<div class="answer-inline">Odp.: \\({zad["odpowiedz_latex"]}\\)</div>'
                if pokaz_odpowiedzi
                else ""
            )
            items_html.append(
                f'<div class="example-item">'
                f'<div class="example-row">'
                f'<span class="example-num">{zad["nr"]}.</span>'
                f'<span class="example-math">\\({zad["tresc_latex"]}\\)</span>'
                f'</div>'
                f'{ans_html}'
                f'</div>'
            )
            key_parts.append(
                f'<div class="key-item"><span class="key-num">{zad["nr"]}.</span> \\({zad["odpowiedz_latex"]}\\)</div>'
            )

        groups_parts.append(
            f'<div class="group-block">'
            f'<div class="group-header">'
            f'<span class="group-command">{grupa["polecenie"]}</span> '
            f'<span class="group-topic">({grupa["temat"]})</span>'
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

    height_px = (
        330
        + len(grupy) * 75
        + ((len(posortowane) + 1) // 2) * 76
        + (210 if pokaz_odpowiedzi else 0)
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
    border: 1px solid #d1d5db;
    border-radius: 3px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.14);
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

  .group-topic {{
    font-size: 14px;
    font-style: italic;
    color: #6b7280;
  }}

  .examples-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px 32px;
    padding-left: 4px;
  }}

  .example-item {{
    padding: 3px 0;
  }}

  .example-row {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}

  .example-num {{
    font-size: 14px;
    font-weight: 600;
    color: #4b5563;
    min-width: 22px;
    flex-shrink: 0;
  }}

  .example-math {{
    font-size: 18px;
  }}

  .answer-inline {{
    margin-top: 3px;
    padding-left: 32px;
    font-size: 14px;
    color: #065f46;
    font-weight: 600;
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

    components.html(html_doc, height=height_px, scrolling=True)
