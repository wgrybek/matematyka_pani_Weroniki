import streamlit as st
from klasa_5 import ulamki_zwykle

st.set_page_config(page_title="Generator zadań z matematyki", page_icon="📐", layout="centered")

st.title("📐 Generator zadań z matematyki")
st.caption("Klasa 5 — Ułamki zwykłe")

klasa = st.selectbox("Wybierz klasę", ["Klasa 5"], index=0)
dzial = st.selectbox("Wybierz dział", ["Ułamki zwykłe"], index=0)

dostepne_tematy = list(ulamki_zwykle.GENERATORY.keys())
wybrane_tematy = st.multiselect(
    "Wybierz tematy",
    options=dostepne_tematy,
    default=dostepne_tematy[:4],
)

liczba_zadan = st.slider("Liczba zadań", min_value=4, max_value=30, value=10, step=2)
pokaz_odpowiedzi = st.toggle("Pokaż klucz odpowiedzi", value=False)

if st.button("Generuj nowy zestaw", type="primary"):
    st.session_state["zestaw"] = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)

if "zestaw" not in st.session_state:
    st.session_state["zestaw"] = ulamki_zwykle.generuj_zestaw(wybrane_tematy, liczba_zadan)

zestaw = st.session_state["zestaw"]

if not zestaw:
    st.warning("Wybierz przynajmniej jeden temat, aby wygenerować zadania.")
else:
    st.divider()
    st.subheader(f"Karta pracy — {klasa} ({dzial})")

    for zad in zestaw:
        st.markdown(f"**{zad['nr']}.** *{zad['temat']}* — {zad['polecenie']}")
        st.markdown(f"`{zad['tresc']}`")
        if pokaz_odpowiedzi:
            st.success(f"Odpowiedź: `{zad['odpowiedz']}`")

    if pokaz_odpowiedzi:
        st.divider()
        st.subheader("Klucz odpowiedzi")
        for zad in zestaw:
            st.write(f"**{zad['nr']}.** `{zad['odpowiedz']}`")
