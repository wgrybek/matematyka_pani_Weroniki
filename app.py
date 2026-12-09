from itertools import groupby
import inspect
import streamlit as st
import klasa_4
import klasa_5
import klasa_6
from klasa_4 import zadania_tekstowe_dzialow as _tekstowe_4
from klasa_6 import zadania_tekstowe as _tekstowe_6
from pdf_exporter import zbuduj_pdf_karty_pracy
from podglad_html import zbuduj_html_karty_pracy

st.set_page_config(
    page_title="Matematyka — Generator i Symulatory",
    page_icon="🧮",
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

DZIALY_PO_KLASACH = {
    "Klasa 4": klasa_4.DZIALY,
    "Klasa 5": klasa_5.DZIALY,
    "Klasa 6": klasa_6.DZIALY,
}

# Zadania tekstowe dla przełącznika „Zadania tekstowe”: {klasa: {temat: funkcja(uzyte=None)}}.
# Tematu, którego tu nie ma (np. oś liczbowa, rysunki), przełącznik nie dotyczy.
TEKSTOWE_PO_KLASACH = {
    "Klasa 4": _tekstowe_4.TEKSTOWE,
    "Klasa 5": klasa_5.TEKSTOWE,
    "Klasa 6": _tekstowe_6.TEKSTOWE,
}

TEMATY_Z_TRESCIA = {
    "Rzędy i reszta",
    "Koszt biletów",
    "Pudełka i zużycie",
    "Zadania tekstowe",
    "Zadania tekstowe z działaniami pisemnymi",
    "Analiza informacji",
    "System dziesiątkowy",
    "Zapis liczb cyframi i słowami",
}

DZIALY_MENU_WIEDZY = [
    "Liczby i działania",
    "Systemy zapisywania liczb",
    "Działania pisemne",
    "Ułamki zwykłe",
    "Ułamki dziesiętne",
    "Figury geometryczne",
    "Pola figur",
    "Prostopadłościany i sześciany",
]

if "strona" not in st.session_state:
    st.session_state["strona"] = "generator"
if "wiedza_menu_otwarte" not in st.session_state:
    st.session_state["wiedza_menu_otwarte"] = False
if "wiedza_dzial" not in st.session_state:
    st.session_state["wiedza_dzial"] = DZIALY_MENU_WIEDZY[0]


def _przelacz_strone(nazwa_strony: str) -> None:
    st.session_state["strona"] = nazwa_strony


def _klik_wiedza() -> None:
    _przelacz_strone("wiedza")
    st.session_state["wiedza_menu_otwarte"] = not st.session_state["wiedza_menu_otwarte"]


def _wybierz_dzial_wiedzy(nazwa_dzialu: str) -> None:
    _przelacz_strone("wiedza")
    st.session_state["wiedza_menu_otwarte"] = True
    st.session_state["wiedza_dzial"] = nazwa_dzialu


def _pobierz_tematy(klasa_nazwa: str, dzial_nazwa: str) -> list[str]:
    return list(DZIALY_PO_KLASACH.get(klasa_nazwa, {}).get(dzial_nazwa, {}).keys())


def _klucz_zadania(zad: dict) -> str:
    """Odcisk zadania: dwa zadania o identycznej treści, poleceniu i rysunku mają ten sam klucz."""
    return repr(sorted((k, repr(v)) for k, v in zad.items() if k != "nr"))


def _losuj_bez_powtorek(gen, przyjmuje_uzyte: bool, ile: int, widziane: set[str]) -> list[dict]:
    """Losuje do `ile` zadań z jednego tematu, bez powtórzeń w jednej karcie.

    Gdy temat ma mniej różnych zadań, niż poproszono (np. mało możliwych liczb),
    karta dostaje tyle zadań, ile się da, zamiast kilku identycznych.
    """
    uzyte_warianty: set[str] = set()
    wynik: list[dict] = []
    nieudane_z_rzedu = 0
    while len(wynik) < ile and nieudane_z_rzedu < 60:
        zad = gen(uzyte_warianty) if przyjmuje_uzyte else gen()
        klucz = _klucz_zadania(zad)
        if klucz in widziane:
            nieudane_z_rzedu += 1
            continue
        widziane.add(klucz)
        wynik.append(zad)
        nieudane_z_rzedu = 0
    return wynik


def _generuj_dla_klasy(
    klasa_nazwa: str,
    dzial_nazwa: str,
    tematy: list[str],
    ile: int,
    dodaj_tekstowe: bool = False,
) -> list[dict]:
    generatory_dzialu = DZIALY_PO_KLASACH.get(klasa_nazwa, {}).get(dzial_nazwa, {})
    tekstowe_klasy = TEKSTOWE_PO_KLASACH.get(klasa_nazwa, {})
    zadania = []
    widziane: set[str] = set()

    for temat in tematy:
        gen = generatory_dzialu.get(temat)
        if gen is not None:
            przyjmuje_uzyte = "uzyte" in inspect.signature(gen).parameters
            zadania.extend(_losuj_bez_powtorek(gen, przyjmuje_uzyte, ile, widziane))

        gen_txt = tekstowe_klasy.get(temat) if dodaj_tekstowe else None
        if gen_txt is not None:
            zadania.extend(_losuj_bez_powtorek(gen_txt, True, ile, widziane))

    return zadania


def _pokaz_generator() -> None:
    st.title("🧮 Generator kart pracy")
    st.write(
        "Wybierz klasę, dział oraz interesujące Cię tematy, aby szybko wygenerować "
        "czytelną kartę pracy z losowymi przykładami i opcjonalnym kluczem odpowiedzi."
    )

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

    col_a, col_b, col_c = st.columns([1.2, 1, 1])
    with col_a:
        klik_generuj = st.button("Generuj nową kartę", type="primary", use_container_width=True)
    with col_b:
        tekstowe_w_dziale = [t for t in dostepne_tematy if t in TEKSTOWE_PO_KLASACH.get(klasa, {})]
        if tekstowe_w_dziale:
            dodaj_tekstowe = st.toggle(
                "Zadania tekstowe",
                value=False,
                help="Dołącza zadania tekstowe do tych wybranych tematów, w których mają sens "
                "(tyle samo, ile zwykłych zadań z tematu).",
            )
        else:
            dodaj_tekstowe = False
            st.caption("Dla tego działu nie ma zadań tekstowych.")
    with col_c:
        pokaz_odpowiedzi = st.toggle(
            "Pokaż klucz odpowiedzi",
            value=False,
            help="Dołącza odpowiedzi do zadań na dole karty pracy.",
        )

    # miejsce na przyciski PDF — tuż nad podglądem (wypełniane niżej, gdy karta jest gotowa)
    miejsce_pdf = st.container()

    kontekst_klucz = f"{klasa}::{dzial}::{tuple(wybrane_tematy)}::{liczba_zadan}::txt={dodaj_tekstowe}"

    if (
        klik_generuj
        or "zestaw" not in st.session_state
        or st.session_state.get("kontekst_zestawu") != kontekst_klucz
    ):
        st.session_state["zestaw"] = _generuj_dla_klasy(
            klasa, dzial, wybrane_tematy, liczba_zadan, dodaj_tekstowe=dodaj_tekstowe
        )
        st.session_state["kontekst_zestawu"] = kontekst_klucz
        st.session_state.pop("pdf_bytes", None)
        st.session_state.pop("pdf_kontekst", None)

    zestaw = st.session_state.get("zestaw", [])

    if not zestaw:
        st.warning("Wybierz przynajmniej jeden temat.")
        return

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

    html_podglad = zbuduj_html_karty_pracy(
        klasa=klasa,
        dzial=dzial,
        grupy=grupy,
        pokaz_odpowiedzi=pokaz_odpowiedzi,
        tematy_z_trescia=TEMATY_Z_TRESCIA,
        dla_pdf=False,
    )

    ma_os = sum(1 for z in posortowane if z.get("rysunek_svg"))
    # miejsce na zadania wielolinijkowe (m.in. tekstowe: 2–5 linii treści)
    miejsce_wielolinijkowe = sum(
        max(44, 30 * len(z["tresc_linie"])) for z in posortowane if z.get("tresc_linie")
    )
    height_px = (
        340
        + len(grupy) * 75
        + ((len(posortowane) + 1) // 2) * 68
        + ((ma_os + 1) // 2) * 72
        + miejsce_wielolinijkowe
        + (240 if pokaz_odpowiedzi else 0)
    )

    pdf_kontekst = f"{kontekst_klucz}::odp={pokaz_odpowiedzi}"
    with miejsce_pdf:
        # jeden przycisk na całą szerokość: najpierw „Przygotuj”, po kliknięciu w tym samym miejscu „Pobierz”
        if (
            st.session_state.get("pdf_bytes")
            and st.session_state.get("pdf_kontekst") == pdf_kontekst
        ):
            nazwa_pliku = (
                f"karta_pracy_{klasa.lower().replace(' ', '_')}_{dzial.lower().replace(' ', '_')}.pdf"
            )
            st.download_button(
                label="Pobierz PDF karty pracy",
                data=st.session_state["pdf_bytes"],
                file_name=nazwa_pliku,
                mime="application/pdf",
                type="primary",
                use_container_width=True,
            )
        elif st.button("Przygotuj PDF karty pracy", use_container_width=True):
            st.session_state["pdf_bytes"] = zbuduj_pdf_karty_pracy(
                klasa=klasa,
                dzial=dzial,
                grupy=grupy,
                pokaz_odpowiedzi=pokaz_odpowiedzi,
                tematy_z_trescia=TEMATY_Z_TRESCIA,
            )
            st.session_state["pdf_kontekst"] = pdf_kontekst
            st.rerun()

    if any(z.get("rozwiazanie") for z in posortowane):
        st.caption("💡 Kliknij przykład z żarówką, aby zobaczyć rozwiązanie: sposób, obliczenia i wynik.")

    st.iframe(html_podglad, height=height_px)


with st.sidebar:
    st.markdown("### 🧮 Menu")
    st.button(
        "📝 Generator kart pracy",
        use_container_width=True,
        type="primary" if st.session_state["strona"] == "generator" else "secondary",
        on_click=_przelacz_strone,
        args=("generator",),
    )
    st.button(
        "⚖️ Symulator wagi",
        use_container_width=True,
        type="primary" if st.session_state["strona"] == "waga" else "secondary",
        on_click=_przelacz_strone,
        args=("waga",),
    )
    st.button(
        "🏠 Oś i domki",
        use_container_width=True,
        type="primary" if st.session_state["strona"] == "os_domki" else "secondary",
        on_click=_przelacz_strone,
        args=("os_domki",),
    )

    st.button(
        "📖 Słownik",
        key="menu_slownik",
        use_container_width=True,
        type="primary" if st.session_state["strona"] == "slownik" else "secondary",
        on_click=_przelacz_strone,
        args=("slownik",),
    )

    trojkat_wiedza = "▾" if st.session_state["wiedza_menu_otwarte"] else "▸"
    st.button(
        f"Wiedza {trojkat_wiedza}",
        use_container_width=True,
        type="primary" if st.session_state["strona"] == "wiedza" else "secondary",
        on_click=_klik_wiedza,
    )

    if st.session_state["wiedza_menu_otwarte"]:
        for nazwa_dzialu in DZIALY_MENU_WIEDZY:
            aktywny_dzial = (
                st.session_state["strona"] == "wiedza"
                and st.session_state["wiedza_dzial"] == nazwa_dzialu
            )
            st.button(
                f"▸ {nazwa_dzialu}",
                key=f"wiedza_dzial_{nazwa_dzialu}",
                use_container_width=True,
                type="primary" if aktywny_dzial else "secondary",
                on_click=_wybierz_dzial_wiedzy,
                args=(nazwa_dzialu,),
            )

strona = st.session_state["strona"]

if strona == "generator":
    _pokaz_generator()
elif strona == "waga":
    try:
        from symulatory import waga
        waga.pokaz_symulator()
    except ImportError:
        st.title("⚖️ Symulator wagi")
        st.info("Utwórz plik `symulatory/waga.py` z funkcją `pokaz_symulator()`, aby uruchomić ten moduł.")
elif strona == "os_domki":
    try:
        from symulatory import os_liczbowych_domkow
        os_liczbowych_domkow.pokaz_symulator()
    except ImportError:
        st.title("🏠 Oś i domki")
        st.info(
            "Utwórz plik `symulatory/os_liczbowych_domkow.py` z funkcją `pokaz_symulator()`, "
            "aby uruchomić ten moduł."
        )
elif strona == "slownik":
    import slownik
    slownik.pokaz_slownik()
elif strona == "wiedza":
    try:
        import wiedza
        wiedza.pokaz_wiedze(st.session_state.get("wiedza_dzial"))
    except ImportError:
        st.title("Wiedza")
        st.info("Utwórz plik `wiedza.py` z funkcją `pokaz_wiedze()`, aby uruchomić tę zakładkę.")
