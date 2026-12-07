import streamlit as st


def pokaz_symulator() -> None:
    st.title("⚖️ Symulator równowagi (wagi)")
    st.write("Dobierz liczby lub działania tak, aby obie szalki ważyły tyle samo.")

    col_l, col_p = st.columns(2)
    with col_l:
        st.subheader("Lewa szalka")
        a = st.number_input("Liczba A", value=12, step=1, key="waga_a")
        b = st.number_input("Liczba B", value=8, step=1, key="waga_b")
        lewa = a + b
        st.metric("Suma lewej szalki", lewa)

    with col_p:
        st.subheader("Prawa szalka")
        c = st.number_input("Liczba C", value=15, step=1, key="waga_c")
        d = st.number_input("Liczba D", value=5, step=1, key="waga_d")
        prawa = c + d
        st.metric("Suma prawej szalki", prawa)

    st.divider()
    if lewa == prawa:
        st.success(f"⚖️ Równowaga! Obie szalki mają po {lewa}.")
    elif lewa > prawa:
        st.warning(f"⬅️ Lewa szalka jest cięższa o {lewa - prawa}.")
    else:
        st.warning(f"➡️ Prawa szalka jest cięższa o {prawa - lewa}.")
