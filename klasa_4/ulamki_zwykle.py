from fractions import Fraction
import random


def _format_latex(u: Fraction) -> str:
    u = Fraction(u.numerator, u.denominator)
    if u.denominator == 1:
        return f"{u.numerator}"
    calosci, reszta = divmod(u.numerator, u.denominator)
    if calosci > 0:
        return f"{calosci}\\frac{{{reszta}}}{{{u.denominator}}}"
    return f"\\frac{{{reszta}}}{{{u.denominator}}}"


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
        }
    l1 = random.randint(2, m)
    l2 = random.randint(1, l1 - 1)
    roznica = Fraction(l1 - l2, m)
    return {
        "temat": "Dodawanie i odejmowanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"\\frac{{{l1}}}{{{m}}} - \\frac{{{l2}}}{{{m}}} =",
        "odpowiedz_latex": _format_latex(roznica),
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
    }


GENERATORY = {
    "Ułamek danej liczby": czesc_calosci,
    "Dodawanie i odejmowanie ułamków": dodawanie_i_odejmowanie_o_tych_samych_mianownikach,
    "Ułamki niewłaściwe i liczby mieszane": wylaczanie_calosci,
}
