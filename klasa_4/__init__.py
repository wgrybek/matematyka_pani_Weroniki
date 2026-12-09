from . import dzialania_pisemne
from . import figury_geometryczne
from . import liczby_i_dzialania
from . import pola_figur
from . import prostopadlosciany_i_szesciany
from . import systemy_zapisywania_liczb
from . import ulamki_dziesietne
from . import ulamki_zwykle
from . import uzupelnienia_gwo

DZIALY = {
    "Liczby i działania": liczby_i_dzialania.GENERATORY,
    "Systemy zapisywania liczb": systemy_zapisywania_liczb.GENERATORY,
    "Działania pisemne": dzialania_pisemne.GENERATORY,
    "Ułamki zwykłe": ulamki_zwykle.GENERATORY,
    "Ułamki dziesiętne": ulamki_dziesietne.GENERATORY,
    "Figury i ich pola": {
        **figury_geometryczne.GENERATORY,
        **pola_figur.GENERATORY,
    },
    "Prostopadłościany i sześciany": prostopadlosciany_i_szesciany.GENERATORY,
}


# tematy dopisane po przeglądzie podręcznika GWO (klasa_4/uzupelnienia_gwo.py)
for _dzial, _nowe in uzupelnienia_gwo.NOWE_TEMATY.items():
    DZIALY[_dzial] = {**DZIALY[_dzial], **_nowe}


def tematy_dla_dzialu(dzial):
    """Zwraca listę tematów dla wybranego działu klasy 4."""
    return list(DZIALY.get(dzial, {}).keys())


def generuj_zestaw(dzial, tematy, liczba_zadan):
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
