"""Klasa 5 — działy według spisu treści podręcznika."""
from . import (
    liczby_i_dzialania,
    ulamki_zwykle_uzupelnienie,
    wlasnosci_liczb,
    zadania_tekstowe,
    zadania_tekstowe_dzialy,
)

DZIALY = {
    "Liczby i działania": liczby_i_dzialania.GENERATORY,
    "Własności liczb naturalnych": wlasnosci_liczb.GENERATORY,
    "Ułamki zwykłe": ulamki_zwykle_uzupelnienie.GENERATORY,
}

# Zadania tekstowe dla przełącznika „Zadania tekstowe” (dział „Liczby i działania” ma własny temat „Zadania tekstowe”).
TEKSTOWE = {**zadania_tekstowe.TEKSTOWE, **zadania_tekstowe_dzialy.TEKSTOWE}
