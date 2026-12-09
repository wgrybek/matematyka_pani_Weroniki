"""Słownik polsko-angielski dla każdego działu (klasy 4–6): tabelki jak w kartach nauczycielki."""
from html import escape

from .dane import SLOWNIK

DOMYSLNA_KLASA = "Klasa 4"
DOMYSLNY_DZIAL = "Liczby i działania"

_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Quicksand', 'Trebuchet MS', 'DejaVu Sans', sans-serif; color: #222; }
h2 { text-align: center; letter-spacing: .03em; text-transform: uppercase; font-size: 1.25rem; margin: .6rem 0 .8rem; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: .86rem; margin-bottom: 1rem; }
th, td { border: 1px solid #bdbdbd; padding: 7px 9px; vertical-align: middle; text-align: left; }
th { font-weight: 600; background: var(--kolor); }
tr.podtytul td { background: #f1f1f1; font-weight: 700; text-transform: uppercase; font-size: .78rem; letter-spacing: .04em; }
td.pl { width: 19%; font-weight: 600; }
td.zn { width: 21%; }
td.en { width: 23%; }
td.ex { width: 37%; }
table.ex-t { width: 100%; margin: 0; border: 0; table-layout: auto; }
table.ex-t td { border: 0; padding: 0; vertical-align: middle; }
table.ex-t td.sv { width: 112px; text-align: right; }
table.ex-t svg { width: 104px; height: auto; }
.uwaga { color: #666; font-size: .78rem; margin-top: .2rem; }
"""


def klasy() -> list[str]:
    return list(SLOWNIK.keys())


def dzialy(klasa: str) -> list[str]:
    return list(SLOWNIK.get(klasa, {}).keys())


def _wiersz(w: tuple) -> str:
    pl, zn, en, przyklad, rys = w
    svg = rys() if rys else ""
    if svg:
        ex = f'<table class="ex-t"><tr><td>{escape(przyklad)}</td><td class="sv">{svg}</td></tr></table>'
    else:
        ex = escape(przyklad)
    return (
        f'<tr><td class="pl">{escape(pl)}</td><td class="zn">{escape(zn)}</td>'
        f'<td class="en">{escape(en)}</td><td class="ex">{ex}</td></tr>'
    )


def zbuduj_html(klasa: str, dzial: str) -> str:
    dane = SLOWNIK[klasa][dzial]
    kol2 = dane.get("kolumna2", ZN_DOMYSLNE)
    czesci = []
    for sekcja in dane["sekcje"]:
        if sekcja.get("podtytul"):
            czesci.append(f'<tr class="podtytul"><td colspan="4">{escape(sekcja["podtytul"])}</td></tr>')
        czesci.extend(_wiersz(w) for w in sekcja["wiersze"])
    return (
        f'<html><head><meta charset="utf-8"><style>{_CSS}</style></head>'
        f'<body style="--kolor:{dane["kolor"]}"><h2>{escape(dzial)}</h2>'
        f'<table><thead><tr><th>Polskie określenie</th><th>{escape(kol2)}</th>'
        f'<th>English meaning</th><th>Przykład</th></tr></thead><tbody>{"".join(czesci)}</tbody></table>'
        f'<div class="uwaga">W języku angielskim zamiast przecinka dziesiętnego piszemy kropkę (0,5 → 0.5).</div>'
        f'</body></html>'
    )


def liczba_wierszy(klasa: str, dzial: str) -> tuple[int, int]:
    """(liczba wierszy z rysunkiem, bez rysunku) — do oszacowania wysokości ramki."""
    z_rys = bez = 0
    for sekcja in SLOWNIK[klasa][dzial]["sekcje"]:
        for w in sekcja["wiersze"]:
            if w[4]:
                z_rys += 1
            else:
                bez += 1
    return z_rys, bez


def wysokosc_ramki(klasa: str, dzial: str) -> int:
    z_rys, bez = liczba_wierszy(klasa, dzial)
    podtytuly = sum(1 for s in SLOWNIK[klasa][dzial]["sekcje"] if s.get("podtytul"))
    return int(110 + z_rys * 92 + bez * 52 + podtytuly * 36)


ZN_DOMYSLNE = "Znaczenie / symbol"


def pokaz_slownik() -> None:
    import streamlit as st

    st.title("📖 Słownik polsko-angielski")
    st.caption("Wybierz klasę i dział — tabelka z określeniami, symbolami, angielskimi odpowiednikami i przykładami.")

    c1, c2 = st.columns([1, 2.4])
    with c1:
        klasa = st.selectbox("Klasa", klasy(), index=klasy().index(DOMYSLNA_KLASA), key="slownik_klasa")
    with c2:
        lista = dzialy(klasa)
        dzial = st.selectbox("Dział", lista, key=f"slownik_dzial_{klasa}")

    html = zbuduj_html(klasa, dzial)
    wys = wysokosc_ramki(klasa, dzial)
    if hasattr(st, "iframe"):
        st.iframe(html, height=wys)
    else:  # starsze wersje Streamlita
        import streamlit.components.v1 as components
        components.html(html, height=wys, scrolling=True)
