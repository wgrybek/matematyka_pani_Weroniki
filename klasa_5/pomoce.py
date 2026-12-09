"""Wspólne narzędzia nowych działów klasy 5: zapis liczb, wybór wariantu, brak powtórzeń na karcie."""
import random

from tekstowe import liczba as _liczba


def g(n) -> str:
    """Liczba całkowita do wzoru: od 10 000 w górę z cienką spacją co trzy cyfry."""
    return _liczba(int(n), True)


def znak(a, b) -> str:
    return "<" if a < b else (">" if a > b else "=")


def wariant(uzyte: set, nazwy: list[str]) -> str:
    """Losuje nazwę wariantu, której jeszcze nie użyto w tej karcie (gdy wszystkie użyte — zaczyna od nowa)."""
    wolne = [w for w in nazwy if w not in uzyte]
    if not wolne:
        for w in nazwy:
            uzyte.discard(w)
        wolne = list(nazwy)
    w = random.choice(wolne)
    uzyte.add(w)
    return w


def klucz_zadania(zad: dict) -> str:
    tresc = zad.get("tresc_latex") or "|".join(zad.get("tresc_linie", []))
    return "zad:" + zad["polecenie"] + "|" + tresc


def temat(funkcja):
    """Z funkcji `f(uzyte)` robi generator tematu `g(uzyte=None)`:
    w jednej karcie (wspólny zbiór `uzyte`) ta sama treść zadania nie wypada dwa razy."""
    def generator(uzyte: set | None = None):
        if uzyte is None:
            uzyte = set()
        for _ in range(60):
            zad = funkcja(uzyte)
            if klucz_zadania(zad) not in uzyte:
                break
        uzyte.add(klucz_zadania(zad))
        return zad
    generator.__name__ = funkcja.__name__
    return generator


def zaokraglij(n: int, rzad: int) -> int:
    """Zaokrąglenie do całych dziesiątek (rzad=10), setek (100), tysięcy (1000)… — od połowy w górę."""
    return (n + rzad // 2) // rzad * rzad


def lista(elementy, sep: str = ",\\quad ") -> str:
    return sep.join(str(e) for e in elementy)
