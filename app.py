import streamlit as st
from klasa_5 import ulamki_zwykle

st.set_page_config(
    page_title="Arkusz zadań — Matematyka (LaTeX)",
    page_icon="📐",
    layout="centered",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;0,700;1,400&display=swap');

        .latex-card {
            background-color: #fcfbf7;
            color: #18181b;
            font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
            padding: 1.4rem 1.8rem;
            border: 1px solid #d6d3c9;
            border-radius: 6px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
            margin-bottom: 0.85rem;
        }

        .latex-header {
            text-align: center;
            border-bottom: 1.5px solid #27272a;
            padding-bottom: 0.75rem;
            margin-bottom: 1rem;
        }

        .latex-title {
            font-size: 1.8rem;
            font-weight: 700;
            letter-spacing: 0.2px;
            margin: 0;
            color: #111827;
        }

        .latex-subtitle {
            font-size: 1.05rem;
            font-style: italic;
            color: #4b5563;
            margin-top: 0.2rem;
        }

        .latex-meta {
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.75rem;
            font-size: 1.05rem;
            color: #1f2937;
        }

        .latex-task-label {
            font-size: 1.15rem;
            color: #111827;
            margin-bottom: 0.35rem;
        }

        .latex-task-topic {
            font-style: italic;
            color: #4b5563;
            font-size: 0.98rem;
        }

        .latex-key-header {
            background-color: #f4f1e6;
            border-left: 4px solid #374151;
            padding: 0.85rem 1.2rem;
            margin-top: 1.2rem;
            margin-bottom: 0.75rem;
            border-radius: 0 6px 6px 0;
            color: #111827;
            font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
            font-weight: 700;
            font-size: 1.15rem;
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }

        /* Jasne tło pod wzorami LaTeX wewnątrz arkusza */
        div[data-testid="stLatex"] {
            background-color: #ffffff;
            color: #111827;
            border: 1px solid #e5e2d8;
            border-radius: 4px;
            padding: 0.35rem 0.75rem;
            margin-top: 0.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📐 Generator kart pracy")
st.caption("Skład matematyczny w stylu LaTeX • Klasa 5 — Ułamki zwykłe")

col1, col2 = st.columns(2)
with col1:
    klasa = st.selectbox("Klasa", ["Klasa 5"], index=0)
with col2:
    dzial = st.selectbox("Dział", ["Ułamki zwykłe"], index=0)

dostepne_tematy = list(ulamki_zwykle.GENERATORY.keys())
wybrane_tematy = st.multiselect(
    "Tematy na arkuszu",
    options=dostepne_tematy,
    default=dostepne_tematy[:4],
)

col3, col4 = st.columns(2)
with col3:
    liczba_zadan = st.slider("Liczba zadań", min_value=4, max_value=30, value=10, step=2)
with col4:
    st.write("")
    st.write("")
    pokaz_odpowiedzi = st.toggle("Pokaż klucz odpowiedzi", value=False)

if st.button("Generuj nowy arkusz", type="primary"):
    st.session_state["zestaw"] = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)

zestaw = st.session_state.get("zestaw")
if not zestaw or not isinstance(zestaw, list) or "tresc_latex" not in zestaw[0]:
    zestaw = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)
    st.session_state["zestaw"] = zestaw

if not zestaw:
    st.warning("Wybierz przynajmniej jeden temat, aby wygenerować arkusz.")
else:
    st.markdown(
        f"""
        <div class="latex-card">
            <div class="latex-header">
                <div class="latex-title">Karta pracy — {dzial}</div>
                <div class="latex-subtitle">{klasa} • Szkoła Podstawowa</div>
            </div>
            <div class="latex-meta">
                <div><strong>Imię i nazwisko:</strong> ......................................</div>
                <div><strong>Data:</strong> ........................</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for zad in zestaw:
        st.markdown(
            f"""
            <div class="latex-card" style="padding: 1rem 1.4rem; margin-bottom: 0.7rem;">
                <div class="latex-task-label">
                    <strong>{zad['nr']}.</strong> {zad['polecenie']}
                    <span class="latex-task-topic">({zad['temat']})</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.latex(zad["tresc_latex"])

    if pokaz_odpowiedzi:
        st.markdown('<div class="latex-key-header">Klucz odpowiedzi</div>', unsafe_allow_html=True)
        for zad in zestaw:
            st.latex(f"\\text{{{zad['nr']}.}} \\quad {zad['odpowiedz_latex']}")
