"""Klasa 6, dział: Liczby naturalne i ułamki (rachunki pamięciowe i pisemne, ułamki dziesiętne, rozwinięcia)."""
import random
from decimal import Decimal
from fractions import Fraction
from math import gcd

from .wspolne import licz, mieszana_tex, ulamek_tex, na_decimal


def _dec(cyfr_calkowitych: int, miejsca: int, minimum: int = 1) -> Decimal:
    """Losowy ułamek dziesiętny o podanej liczbie cyfr całkowitych i miejsc po przecinku."""
    maks = 10 ** (cyfr_calkowitych + miejsca) - 1
    return Decimal(random.randint(minimum, maks)) / Decimal(10 ** miejsca)


def rachunki_pamieciowe_naturalne():
    wariant = random.choice(["iloczyn", "iloraz", "trzy", "nawias"])
    if wariant == "iloczyn":
        a = random.choice([25, 50, 125, 15, 12, 11, 20, 30, 40])
        b = random.choice([4, 8, 12, 16, 20, 24, 6, 14, 18, 36, 48])
        tresc, wynik = f"{a} \\cdot {b}", a * b
    elif wariant == "iloraz":
        d = random.choice([5, 12, 15, 25, 50, 20, 30, 40])
        q = random.randint(6, 48)
        tresc, wynik = f"{d * q} : {d}", q
    elif wariant == "trzy":
        a = random.choice([2, 4, 5, 8, 25])
        b = random.randint(3, 19)
        c = random.choice([5, 20, 25, 50, 125] if a in (2, 4, 8) else [2, 4, 8, 20])
        tresc, wynik = f"{a} \\cdot {b} \\cdot {c}", a * b * c
    else:
        c = random.choice([4, 5, 6, 8, 9])
        s = c * random.randint(5, 30)
        a = random.randint(1, s - 1)
        tresc, wynik = f"({a} + {s - a}) : {c}", s // c
    return {
        "temat": "Rachunki pamięciowe na liczbach naturalnych",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{tresc} = \\dots",
        "odpowiedz_latex": licz(wynik),
    }


def dodawanie_odejmowanie_dziesietnych():
    a = _dec(random.randint(1, 3), random.randint(1, 3))
    b = _dec(random.randint(1, 2), random.randint(1, 3))
    if random.choice([True, False]):
        return {
            "temat": "Dodawanie i odejmowanie ułamków dziesiętnych",
            "polecenie": "Oblicz pisemnie:",
            "tresc_latex": f"{licz(a)} + {licz(b)} = \\dots",
            "odpowiedz_latex": licz(a + b),
        }
    a, b = max(a, b), min(a, b)
    if a == b:
        a += Decimal("0.5")
    return {
        "temat": "Dodawanie i odejmowanie ułamków dziesiętnych",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{licz(a)} - {licz(b)} = \\dots",
        "odpowiedz_latex": licz(a - b),
    }


def mnozenie_dziesietnych():
    a = random.choice([_dec(random.randint(1, 2), 1, 11), _dec(1, 2, 101)])
    b = random.choice([_dec(1, 1, 11), Decimal(random.randint(2, 19))])
    if random.choice([True, False]):
        a, b = b, a
    return {
        "temat": "Mnożenie ułamków dziesiętnych",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{licz(a)} \\cdot {licz(b)} = \\dots",
        "odpowiedz_latex": licz(a * b),
    }


def dzielenie_dziesietnych():
    if random.random() < 0.6:
        d = Decimal(random.randint(2, 12))
        q = _dec(random.randint(1, 2), random.randint(1, 2), 11)
    else:
        d = random.choice([Decimal("0.2"), Decimal("0.5"), Decimal("0.4"), Decimal("1.5"),
                           Decimal("0.25"), Decimal("2.5"), Decimal("0.3")])
        q = _dec(random.randint(1, 2), 1, 11)
    a = q * d
    return {
        "temat": "Dzielenie ułamków dziesiętnych",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{licz(a)} : {licz(d)} = \\dots",
        "odpowiedz_latex": licz(q),
    }


def mnozenie_dzielenie_przez_10_100_1000():
    k = random.choice([10, 100, 1000])
    if random.choice([True, False]):
        n = random.choice([_dec(random.randint(1, 3), random.randint(1, 3)), Decimal(random.randint(2, 99))])
        znak, wynik = "\\cdot", n * k
    else:
        n = random.choice([_dec(random.randint(2, 4), random.randint(0, 2), 10), Decimal(random.randint(2, 999))])
        znak, wynik = ":", n / k
    return {
        "temat": "Mnożenie i dzielenie przez 10, 100, 1000",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{licz(n)} {znak} {k} = \\dots",
        "odpowiedz_latex": licz(wynik),
    }


def zamiana_ulamkow():
    m = random.choice([2, 4, 5, 8, 10, 20, 25, 50, 100])
    l = random.randint(1, m - 1)
    cal = random.choice([0, 0, random.randint(1, 5)])
    f = Fraction(l, m)
    if random.choice([True, False]):
        tresc = (f"{cal}" if cal else "") + ulamek_tex(l, m)
        return {
            "temat": "Zamiana ułamków zwykłych i dziesiętnych",
            "polecenie": "Zamień ułamek zwykły na dziesiętny:",
            "tresc_latex": f"{tresc} = \\dots",
            "odpowiedz_latex": licz(na_decimal(f) + cal),
        }
    dec = na_decimal(f) + cal
    return {
        "temat": "Zamiana ułamków zwykłych i dziesiętnych",
        "polecenie": "Zamień ułamek dziesiętny na zwykły (skróć, jeśli można):",
        "tresc_latex": f"{licz(dec)} = \\dots",
        "odpowiedz_latex": mieszana_tex(f + cal),
    }


def rozwiniecie_dziesietne(p: int, q: int) -> tuple[str, str]:
    """Rozwinięcie dziesiętne p/q (0 < p < q): (część nieokresowa, okres) po przecinku; okres '' gdy skończone."""
    reszta = p
    cyfry, widziane = [], {}
    while reszta and reszta not in widziane:
        widziane[reszta] = len(cyfry)
        reszta *= 10
        cyfry.append(str(reszta // q))
        reszta %= q
    if not reszta:
        return "".join(cyfry), ""
    start = widziane[reszta]
    return "".join(cyfry[:start]), "".join(cyfry[start:])


def zapis_rozwiniecia(p: int, q: int) -> str:
    nieokr, okres = rozwiniecie_dziesietne(p, q)
    return "0{,}" + nieokr + (f"({okres})" if okres else "")


def rozwiniecia_okresowe():
    q = random.choice([3, 6, 9, 11, 12, 15, 18, 22, 33])
    p = random.choice([x for x in range(1, q) if gcd(x, q) == 1])
    if random.choice([True, False]):
        return {
            "temat": "Rozwinięcia dziesiętne ułamków zwykłych",
            "polecenie": "Zapisz rozwinięcie dziesiętne ułamka (okres w nawiasie):",
            "tresc_latex": f"{ulamek_tex(p, q)} = \\dots",
            "odpowiedz_latex": zapis_rozwiniecia(p, q),
        }
    n = random.randint(12, 40)
    cyfra = (p * 10 ** n // q) % 10
    return {
        "temat": "Rozwinięcia dziesiętne ułamków zwykłych",
        "polecenie": "Jaka cyfra stoi na wskazanym miejscu po przecinku w rozwinięciu ułamka?",
        "tresc_latex": f"{ulamek_tex(p, q)}\\text{{, miejsce numer }}{n}",
        "odpowiedz_latex": f"{cyfra}",
    }


def ulamek_z_liczby():
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 15)
    return {
        "temat": "Ułamek z liczby",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{ulamek_tex(l, m)}\\text{{ liczby }}{n} = \\dots",
        "odpowiedz_latex": licz(n // m * l),
    }


def porownanie_ulamka_i_dziesietnego():
    m = random.choice([2, 4, 5, 8, 10, 20, 25])
    l = random.randint(1, m - 1)
    f = Fraction(l, m)
    dec = na_decimal(f)
    if random.random() < 0.3:
        d2 = dec
    else:
        d2 = dec + random.choice([Decimal("0.1"), Decimal("0.05"), Decimal("0.02"), Decimal("-0.02"), Decimal("-0.05")])
        if d2 <= 0:
            d2 = dec + Decimal("0.1")
    znak = "=" if Fraction(d2) == f else ("<" if f < Fraction(d2) else ">")
    return {
        "temat": "Porównywanie ułamków zwykłych i dziesiętnych",
        "polecenie": "Wstaw znak <, > lub =:",
        "tresc_latex": f"{ulamek_tex(l, m)} \\quad [KROK] \\quad {licz(d2)}",
        "odpowiedz_latex": znak,
    }


GENERATORY = {
    "Rachunki pamięciowe na liczbach naturalnych": rachunki_pamieciowe_naturalne,
    "Dodawanie i odejmowanie ułamków dziesiętnych": dodawanie_odejmowanie_dziesietnych,
    "Mnożenie ułamków dziesiętnych": mnozenie_dziesietnych,
    "Dzielenie ułamków dziesiętnych": dzielenie_dziesietnych,
    "Mnożenie i dzielenie przez 10, 100, 1000": mnozenie_dzielenie_przez_10_100_1000,
    "Zamiana ułamków zwykłych i dziesiętnych": zamiana_ulamkow,
    "Porównywanie ułamków zwykłych i dziesiętnych": porownanie_ulamka_i_dziesietnego,
    "Rozwinięcia dziesiętne ułamków zwykłych": rozwiniecia_okresowe,
    "Ułamek z liczby": ulamek_z_liczby,
}
