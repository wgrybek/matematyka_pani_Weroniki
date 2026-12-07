import functools
import re
import textwrap

from . import figury_na_plaszczyznie
from . import figury_przestrzenne
from . import liczby_i_ulamki
from . import liczby_na_co_dzien
from . import liczby_ujemne
from . import pola_wielokatow
from . import predkosc_droga_czas
from . import procenty
from . import wyrazenia_i_rownania
from klasa_5 import ulamki_zwykle as _ulamki_zwykle_kl5

SZEROKOSC_LINII = 74  # PDF nie zawija linii, więc długi tekst dzielimy na kilka linii


def _zawin_linie(linie):
    """Długie linie z samym tekstem (\\text{...}) dzieli na kilka krótszych, na granicach wyrazów."""
    wynik = []
    for linia in linie:
        m = re.fullmatch(r"\\text\{([^{}]*)\}", linia)
        if m and len(m.group(1)) > SZEROKOSC_LINII:
            wynik += [f"\\text{{{c}}}" for c in textwrap.wrap(m.group(1), SZEROKOSC_LINII)]
        else:
            wynik.append(linia)
    return wynik


def _z_zawijaniem(funkcja):
    @functools.wraps(funkcja)
    def opakowana(*args, **kwargs):
        zadanie = funkcja(*args, **kwargs)
        if zadanie.get("tresc_linie"):
            zadanie["tresc_linie"] = _zawin_linie(zadanie["tresc_linie"])
        return zadanie
    return opakowana


def _opakuj(generatory):
    return {nazwa: _z_zawijaniem(f) for nazwa, f in generatory.items()}


DZIALY = {
    "Liczby naturalne i ułamki dziesiętne": _opakuj(liczby_i_ulamki.GENERATORY),
    "Ułamki zwykłe (powtórzenie z klasy 5)": _ulamki_zwykle_kl5.GENERATORY,
    "Figury na płaszczyźnie": _opakuj(figury_na_plaszczyznie.GENERATORY),
    "Liczby na co dzień": _opakuj(liczby_na_co_dzien.GENERATORY),
    "Prędkość, droga, czas": _opakuj(predkosc_droga_czas.GENERATORY),
    "Pola wielokątów": _opakuj(pola_wielokatow.GENERATORY),
    "Procenty": _opakuj(procenty.GENERATORY),
    "Liczby dodatnie i liczby ujemne": _opakuj(liczby_ujemne.GENERATORY),
    "Wyrażenia algebraiczne i równania": _opakuj(wyrazenia_i_rownania.GENERATORY),
    "Figury przestrzenne": _opakuj(figury_przestrzenne.GENERATORY),
}
