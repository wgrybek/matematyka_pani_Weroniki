"""Klasa 6, dział: Procenty."""
import random
from decimal import Decimal
from fractions import Fraction

from .wspolne import licz, j, mieszana_tex, na_decimal

PROCENTY = [5, 10, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 75, 80, 90]


def _zl(x, latex: bool = True) -> str:
    """Kwota w złotych: pełne złote bez groszy, w przeciwnym razie z dwoma miejscami po przecinku."""
    d = na_decimal(x)
    if d == d.to_integral_value():
        return licz(d, latex=latex)
    return licz(d.quantize(Decimal("0.01")), latex=latex)


def procenty_i_ulamki():
    if random.choice([True, False]):
        p = random.choice([x for x in PROCENTY if x not in (12,)] + [1, 2, 4, 8, 16, 24, 32, 48, 125, 150])
        f = Fraction(p, 100)
        return {
            "temat": "Procenty i ułamki",
            "polecenie": "Zapisz procent jako ułamek zwykły (skrócony) i jako ułamek dziesiętny:",
            "tresc_latex": f"{p}\\%",
            "odpowiedz_latex": f"{mieszana_tex(f)} = {licz(na_decimal(f))}",
        }
    m = random.choice([2, 4, 5, 10, 20, 25, 50, 100])
    l = random.randint(1, m - 1)
    return {
        "temat": "Procenty i ułamki",
        "polecenie": "Zapisz ułamek w postaci procentu:",
        "tresc_latex": f"\\frac{{{l}}}{{{m}}} = \\dots\\%",
        "odpowiedz_latex": f"{licz(Fraction(100 * l, m))}\\%",
    }


def jaki_to_procent():
    while True:
        b = random.choice([10, 20, 25, 40, 50, 80, 100, 200, 250, 400, 500])
        a = random.randint(1, b - 1)
        if (100 * a) % b == 0:
            break
    return {
        "temat": "Jaki to procent?",
        "polecenie": "Jakim procentem liczby b jest liczba a?",
        "tresc_latex": f"a = {a}, \\quad b = {b}",
        "odpowiedz_latex": f"{100 * a // b}\\%",
    }


def procent_z_liczby():
    p = random.choice(PROCENTY)
    n = 10 * random.randint(2, 60)
    return {
        "temat": "Obliczanie procentu liczby",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{p}\\%\\text{{ liczby }}{n} = \\dots",
        "odpowiedz_latex": licz(Fraction(p * n, 100)),
    }


def liczba_z_procentu():
    p = random.choice([5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80])
    x = 20 * random.randint(1, 25)
    w = p * x // 100
    return {
        "temat": "Obliczanie liczby, gdy dany jest jej procent",
        "polecenie": "Oblicz liczbę, gdy dany jest jej procent:",
        "tresc_latex": f"{p}\\%\\text{{ pewnej liczby to }}{w}",
        "odpowiedz_latex": f"{x}",
    }


def obnizki_i_podwyzki():
    cena = 10 * random.randint(3, 60)
    p = random.choice([5, 10, 15, 20, 25, 30, 40, 50])
    if random.choice([True, False]):
        nowa = Fraction(cena * (100 - p), 100)
        zdanie = f"\\text{{Cenę towaru {cena} zł obniżono o {p}\\%. Oblicz nową cenę.}}"
    else:
        nowa = Fraction(cena * (100 + p), 100)
        zdanie = f"\\text{{Cenę towaru {cena} zł podwyższono o {p}\\%. Oblicz nową cenę.}}"
    return {
        "temat": "Obniżki i podwyżki",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [zdanie],
        "odpowiedz_latex": f"{_zl(nowa)}{j('zł')}",
    }


def zadania_z_procentami():
    wariant = random.choice(["klasa", "test", "ksiazka"])
    if wariant == "klasa":
        while True:
            n = random.choice([20, 25, 30, 40, 50, 60, 80, 100, 120])
            p = random.choice([10, 20, 25, 30, 35, 40, 45, 50, 60, 70, 75])
            if (n * p) % 100 == 0:
                break
        dz = n * p // 100
        return {
            "temat": "Zadania z procentami",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{W grupie jest {n} dzieci, z czego {p}\\% to dziewczynki.}}",
                "\\text{Ilu chłopców jest w tej grupie?}",
            ],
            "odpowiedz_latex": f"{n - dz}",
        }
    if wariant == "test":
        while True:
            n = random.choice([20, 25, 40, 50, 80])
            m = random.randint(n // 2, n)
            if (100 * m) % n == 0:
                break
        return {
            "temat": "Zadania z procentami",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Za sprawdzian można było otrzymać {n} punktów. Ola zdobyła {m} punktów.}}",
                "\\text{Ile procent wszystkich punktów zdobyła Ola?}",
            ],
            "odpowiedz_latex": f"{100 * m // n}\\%",
        }
    p = random.choice([10, 20, 25, 30, 35, 40, 45, 60])
    x = 20 * random.randint(5, 30)
    zostalo = x * (100 - p) // 100
    return {
        "temat": "Zadania z procentami",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [
            f"\\text{{Przeczytano {p}\\% stron książki. Zostało jeszcze {zostalo} stron do przeczytania.}}",
            "\\text{Ile stron ma ta książka?}",
        ],
        "odpowiedz_latex": f"{x}",
    }


GENERATORY = {
    "Procenty i ułamki": procenty_i_ulamki,
    "Jaki to procent?": jaki_to_procent,
    "Obliczanie procentu liczby": procent_z_liczby,
    "Obliczanie liczby, gdy dany jest jej procent": liczba_z_procentu,
    "Obniżki i podwyżki": obnizki_i_podwyzki,
    "Zadania z procentami": zadania_z_procentami,
}
