import random

from . import (
    dzialania_pisemne,
    figury_geometryczne,
    liczby_i_dzialania,
    pola_figur,
    prostopadlosciany_i_szesciany,
    systemy_zapisywania_liczb,
    ulamki_dziesietne,
    ulamki_zwykle,
)

DZIALY: dict[str, dict[str, callable]] = {
    "Liczby i działania": liczby_i_dzialania.GENERATORY,
    "Systemy zapisywania liczb": systemy_zapisywania_liczb.GENERATORY,
    "Działania pisemne": dzialania_pisemne.GENERATORY,
    "Figury geometryczne": figury_geometryczne.GENERATORY,
    "Ułamki zwykłe": ulamki_zwykle.GENERATORY,
    "Ułamki dziesiętne": ulamki_dziesietne.GENERATORY,
    "Pola figur": pola_figur.GENERATORY,
    "Prostopadłościany i sześciany": prostopadlosciany_i_szesciany.GENERATORY,
}


def tematy_dla_dzialu(dzial: str) -> list[str]:
    """Zwraca listę tematów dla wybranego działu klasy 4."""
    return list(DZIALY.get(dzial, {}).keys())


def generuj_zestaw(dzial: str, tematy: list[str], liczba_zadan: int) -> list[dict]:
    """Generuje po `liczba_zadan` zadań z każdego wybranego tematu w danym dziale."""
    generatory_dzialu = DZIALY.get(dzial, {})
    wybrane = [t for t in tematy if t in generatory_dzialu]
    if not wybrane or liczba_zadan <= 0:
        return []

    zadania = []
    nr = 1
    for temat in wybrane:
        for _ in range(liczba_zadan):
            zad = generatory_dzialu[temat]()
            zad["nr"] = nr
            zadania.append(zad)
            nr += 1
    return zadania
