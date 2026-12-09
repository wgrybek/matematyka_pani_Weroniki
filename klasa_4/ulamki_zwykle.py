from fractions import Fraction
from math import gcd
import random

from rozwiazania import roz


def _format_latex(u: Fraction) -> str:
    u = Fraction(u.numerator, u.denominator)
    if u.denominator == 1:
        return f"{u.numerator}"
    calosci, reszta = divmod(u.numerator, u.denominator)
    if calosci > 0:
        return f"{calosci}\\frac{{{reszta}}}{{{u.denominator}}}"
    return f"\\frac{{{reszta}}}{{{u.denominator}}}"


def _dalsze_kroki(licznik: int, mianownik: int) -> list[str]:
    """Skracanie i wyłączanie całości — kolejne linie od ułamka licznik/mianownik do wyniku."""
    linie = []
    g = gcd(licznik, mianownik)
    if g > 1:
        licznik, mianownik = licznik // g, mianownik // g
        linie.append(
            f"\\text{{skracam przez }}{g}\\text{{: }}\\frac{{{licznik * g}}}{{{mianownik * g}}} = "
            + (f"{licznik}" if mianownik == 1 else f"\\frac{{{licznik}}}{{{mianownik}}}")
        )
    if mianownik > 1 and licznik >= mianownik:
        cale, reszta = divmod(licznik, mianownik)
        linie.append(
            f"\\text{{wyłączam całości: }}{licznik} : {mianownik} = {cale}\\text{{ reszta }}{reszta}"
            f"\\;\\Rightarrow\\; \\frac{{{licznik}}}{{{mianownik}}} = {cale}\\frac{{{reszta}}}{{{mianownik}}}"
        )
    return linie


def czesc_calosci():
    mianownik = random.choice([2, 3, 4, 5, 6, 8, 10])
    licznik = random.randint(1, mianownik - 1)
    calosc = mianownik * random.randint(2, 10)
    wynik = (calosc // mianownik) * licznik
    return {
        "temat": "Ułamek danej liczby",
        "polecenie": "Oblicz ułamek z podanej liczby:",
        "tresc_latex": f"\\frac{{{licznik}}}{{{mianownik}}} \\text{{ z }} {calosc} =",
        "odpowiedz_latex": f"{wynik}",
        "rozwiazanie": roz(
            "Aby obliczyć ułamek z liczby, dzielimy tę liczbę przez mianownik (to jest jedna część), "
            "a wynik mnożymy przez licznik (tyle części bierzemy).",
            f"\\text{{jedna część: }}{calosc} : {mianownik} = {calosc // mianownik}",
            f"\\text{{bierzemy {licznik} takie części, więc mnożę przez {licznik}: }}{calosc // mianownik} \\cdot {licznik} = {wynik}",
        ),
    }


def dodawanie_i_odejmowanie_o_tych_samych_mianownikach():
    m = random.randint(4, 12)
    if random.choice([True, False]):
        l1 = random.randint(1, m - 2)
        l2 = random.randint(1, m - l1)
        suma = Fraction(l1 + l2, m)
        return {
            "temat": "Dodawanie i odejmowanie ułamków",
            "polecenie": "Oblicz:",
            "tresc_latex": f"\\frac{{{l1}}}{{{m}}} + \\frac{{{l2}}}{{{m}}} =",
            "odpowiedz_latex": _format_latex(suma),
            "rozwiazanie": roz(
                "Mianowniki są takie same, więc dodajemy tylko liczniki, a mianownik przepisujemy. "
                "Wynik, jeśli się da, skracamy, a ułamek niewłaściwy zamieniamy na liczbę mieszaną.",
                f"\\frac{{{l1}}}{{{m}}} + \\frac{{{l2}}}{{{m}}} = \\frac{{{l1} + {l2}}}{{{m}}} = \\frac{{{l1 + l2}}}{{{m}}}",
                *_dalsze_kroki(l1 + l2, m),
            ),
        }
    l1 = random.randint(2, m)
    l2 = random.randint(1, l1 - 1)
    roznica = Fraction(l1 - l2, m)
    return {
        "temat": "Dodawanie i odejmowanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"\\frac{{{l1}}}{{{m}}} - \\frac{{{l2}}}{{{m}}} =",
        "odpowiedz_latex": _format_latex(roznica),
        "rozwiazanie": roz(
            "Mianowniki są takie same, więc odejmujemy tylko liczniki, a mianownik przepisujemy. "
            "Wynik, jeśli się da, skracamy.",
            f"\\frac{{{l1}}}{{{m}}} - \\frac{{{l2}}}{{{m}}} = \\frac{{{l1} - {l2}}}{{{m}}} = \\frac{{{l1 - l2}}}{{{m}}}",
            *_dalsze_kroki(l1 - l2, m),
        ),
    }


def wylaczanie_calosci():
    m = random.randint(3, 10)
    calosci = random.randint(1, 7)
    reszta = random.randint(1, m - 1)
    licznik = calosci * m + reszta
    return {
        "temat": "Ułamki niewłaściwe i liczby mieszane",
        "polecenie": "Wyłącz całości z ułamka:",
        "tresc_latex": f"\\frac{{{licznik}}}{{{m}}} =",
        "odpowiedz_latex": f"{calosci}\\frac{{{reszta}}}{{{m}}}",
        "rozwiazanie": roz(
            "Dzielimy licznik przez mianownik. Iloraz to liczba całości, reszta to nowy licznik, "
            "a mianownik zostaje taki sam.",
            f"{licznik} : {m} = {calosci}\\text{{ reszta }}{reszta}",
            f"\\frac{{{licznik}}}{{{m}}} = {calosci}\\frac{{{reszta}}}{{{m}}}",
        ),
    }


GENERATORY = {
    "Ułamek danej liczby": czesc_calosci,
    "Dodawanie i odejmowanie ułamków": dodawanie_i_odejmowanie_o_tych_samych_mianownikach,
    "Ułamki niewłaściwe i liczby mieszane": wylaczanie_calosci,
}
