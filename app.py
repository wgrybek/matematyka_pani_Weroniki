import streamlit as st
from klasa_5 import ulamki_zwykle

st.set_page_config(
    page_title="Karta pracy — Matematyka",
    page_icon="📐",
    layout="wide",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;0,700;1,400&display=swap');

        .block-container {
            max-width: 960px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }

        .sheet-page {
            background-color: #ffffff;
            color: #111827;
            font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
            width: 100%;
            max-width: 794px;
            margin: 1.2rem auto 0 auto;
            padding: 36px 42px;
            border: 1px solid #cbd5e1;
            border-radius: 4px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
            box-sizing: border-box;
        }

        .sheet-top {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            border-bottom: 2px solid #111827;
            padding-bottom: 10px;
            margin-bottom: 14px;
        }

        .sheet-title {
            font-size: 26px;
            font-weight: 700;
            line-height: 1.15;
            color: #111827;
        }

        .sheet-sub {
            font-size: 16px;
            font-style: italic;
            color: #374151;
        }

        .sheet-meta {
            display: flex;
            justify-content: space-between;
            gap: 24px;
            font-size: 16px;
            color: #111827;
            padding-bottom: 14px;
            margin-bottom: 20px;
            border-bottom: 1px solid #cbd5e1;
        }

        .tasks-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 16px 28px;
        }

        .task-cell {
            padding: 10px 12px;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
            background-color: #fcfcfd;
            min-height: 88px;
        }

        .task-head {
            font-size: 15px;
            line-height: 1.3;
            color: #111827;
            margin-bottom: 6px;
        }

        .task-topic {
            font-size: 13px;
            font-style: italic;
            color: #6b7280;
        }

        .task-math {
            font-size: 19px;
            color: #111827;
            padding-top: 2px;
            overflow-x: auto;
        }

        .answer-inline {
            margin-top: 6px;
            padding-top: 5px;
            border-top: 1px dashed #cbd5e1;
            font-size: 15px;
            color: #065f46;
            font-weight: 600;
        }

        .key-section {
            margin-top: 26px;
            padding-top: 16px;
            border-top: 2px solid #111827;
        }

        .key-title {
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 10px;
            color: #111827;
        }

        .key-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 8px 16px;
            font-size: 15px;
            color: #111827;
        }

        .key-item {
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
            padding: 6px 10px;
        }

        /* Ukryj ciemne ramki wokół katex wewnątrz siatki zadań */
        .sheet-page div[data-testid="stLatex"] {
            display: none;
        }

        @media (max-width: 700px) {
            .sheet-page {
                padding: 20px 16px;
            }
            .tasks-grid {
                grid-template-columns: 1fr;
            }
            .key-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }

        @media print {
            [data-testid="stSidebar"],
            [data-testid="stHeader"],
            .stButton,
            .stSelectbox,
            .stMultiSelect,
            .stSlider,
            .stToggle,
            h1,
            .stCaption {
                display: none !important;
            }
            .sheet-page {
                box-shadow: none;
                border: none;
                margin: 0;
                padding: 0;
                max-width: 100%;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📐 Generator kart pracy")
st.caption("Jedna kartka A4 z zadaniami • Klasa 5 — Ułamki zwykłe")

col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    klasa = st.selectbox("Klasa", ["Klasa 5"], index=0)
with col2:
    dzial = st.selectbox("Dział", ["Ułamki zwykłe"], index=0)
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
    tasks_html = []
    key_html = []

    for zad in zestaw:
        ans_html = (
            f'<div class="answer-inline">Odp.: $${zad["odpowiedz_latex"]}$$</div>'
            if pokaz_odpowiedzi
            else ""
        )
        tasks_html.append(
            f"""
            <div class="task-cell">
                <div class="task-head">
                    <strong>{zad['nr']}.</strong> {zad['polecenie']}
                    <span class="task-topic">({zad['temat']})</span>
                </div>
                <div class="task-math">$${zad['tresc_latex']}$$</div>
                {ans_html}
            </div>
            """
        )
        key_html.append(
            f'<div class="key-item"><strong>{zad["nr"]}.</strong> $${zad["odpowiedz_latex"]}$$</div>'
        )

    key_block = ""
    if pokaz_odpowiedzi:
        key_block = f"""
        <div class="key-section">
            <div class="key-title">Klucz odpowiedzi</div>
            <div class="key-grid">
                {"".join(key_html)}
            </div>
        </div>
        """

    page_html = f"""
    <div class="sheet-page">
        <div class="sheet-top">
            <div class="sheet-title">Karta pracy — {dzial}</div>
            <div class="sheet-sub">{klasa}</div>
        </div>
        <div class="sheet-meta">
            <div><strong>Imię i nazwisko:</strong> ..........................................</div>
            <div><strong>Data:</strong> ............................</div>
        </div>
        <div class="tasks-grid">
            {"".join(tasks_html)}
        </div>
        {key_block}
    </div>
    """

    st.markdown(page_html, unsafe_allow_html=True)
