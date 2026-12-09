"""Klasa 5, dział „Ułamki zwykłe” — tematy ze spisu treści podręcznika, których nie było w ulamki_zwykle.py."""
import math
import random
from fractions import Fraction

from .pomoce import temat, wariant
from .ulamki_zwykle import GENERATORY as _ISTNIEJACE, latex_ulamek

T_ROSZERZANIE = "Rozszerzanie ułamków"
T_JEDNAKOWE = "Dodawanie i odejmowanie ułamków o jednakowych mianownikach"
T_MNOZENIE_NAT = "Mnożenie ułamków przez liczby naturalne"
T_ULAMEK_LICZBY = "Ułamek liczby naturalnej"
T_DZIELENIE_NAT = "Dzielenie ułamków przez liczby naturalne"

POLECENIE_SKROC = "Oblicz i skróć wynik, jeśli to możliwe (zapisz jako liczbę mieszaną):"


def _f(l: int, m: int) -> str:
    return f"\\frac{{{l}}}{{{m}}}"


def _mieszana(c: int, l: int, m: int) -> str:
    return f"{c}\\frac{{{l}}}{{{m}}}" if c else _f(l, m)


def _zadanie(tem, polecenie, tresc, odpowiedz, **dodatkowe):
    z = {"temat": tem, "polecenie": polecenie, "tresc_latex": tresc, "odpowiedz_latex": odpowiedz}
    z.update(dodatkowe)
    return z


# ============================================================ Rozszerzanie ułamków
def _roszerz_przez(uzyte):
    m = random.randint(2, 12)
    l = random.randint(1, m - 1)
    while math.gcd(l, m) != 1 and random.random() < 0.8:
        l = random.randint(1, m - 1)
    k = random.randint(2, 9)
    return _zadanie(T_ROSZERZANIE, f"Rozszerz ułamek przez {k}:", f"{_f(l, m)} =", _f(l * k, m * k))


def _uzupelnij_licznik(uzyte):
    m = random.randint(2, 10)
    l = random.randint(1, m - 1)
    k = random.randint(2, 9)
    return _zadanie(T_ROSZERZANIE, "Uzupełnij brakujący licznik:",
                    f"{_f(l, m)} = \\frac{{\\dots}}{{{m * k}}}", f"{l * k}")


def _uzupelnij_mianownik(uzyte):
    m = random.randint(2, 10)
    l = random.randint(1, m - 1)
    k = random.randint(2, 9)
    return _zadanie(T_ROSZERZANIE, "Uzupełnij brakujący mianownik:",
                    f"{_f(l, m)} = \\frac{{{l * k}}}{{\\dots}}", f"{m * k}")


def _do_mianownika(uzyte):
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    k = random.randint(2, 6)
    n = m * k
    l = random.randint(1, m - 1)
    return _zadanie(T_ROSZERZANIE, f"Zapisz ułamek w postaci ułamka o mianowniku {n}:", f"{_f(l, m)} =", _f(l * k, n))


def _mieszana_rozszerz(uzyte):
    m = random.randint(2, 8)
    c, l = random.randint(1, 5), random.randint(1, m - 1)
    k = random.randint(2, 6)
    return _zadanie(T_ROSZERZANIE, f"Rozszerz ułamkową część liczby mieszanej przez {k}:", f"{_mieszana(c, l, m)} =",
                    _mieszana(c, l * k, m * k))


@temat
def rozszerzanie(uzyte):
    w = wariant(uzyte, ["p", "l", "m", "d", "mi"])
    return {"p": _roszerz_przez, "l": _uzupelnij_licznik, "m": _uzupelnij_mianownik, "d": _do_mianownika,
            "mi": _mieszana_rozszerz}[w](uzyte)


# ============================================================ Dodawanie i odejmowanie — jednakowe mianowniki
def _jedn_suma(uzyte):
    m = random.randint(3, 15)
    a, b = random.randint(1, m - 1), random.randint(1, m - 1)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} + {_f(b, m)} =", latex_ulamek(Fraction(a + b, m)))


def _jedn_roznica(uzyte):
    m = random.randint(3, 15)
    a, b = random.sample(range(1, m), 2)
    a, b = max(a, b), min(a, b)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} - {_f(b, m)} =", latex_ulamek(Fraction(a - b, m)))


def _jedn_mieszane_suma(uzyte):
    m = random.randint(3, 12)
    c1, c2 = random.randint(1, 8), random.randint(1, 8)
    r1, r2 = random.randint(1, m - 1), random.randint(1, m - 1)
    wynik = Fraction(c1 * m + r1 + c2 * m + r2, m)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_mieszana(c1, r1, m)} + {_mieszana(c2, r2, m)} =",
                    latex_ulamek(wynik))


def _jedn_mieszane_roznica(uzyte):
    m = random.randint(3, 12)
    c2 = random.randint(1, 6)
    c1 = c2 + random.randint(1, 5)
    r1, r2 = random.randint(1, m - 1), random.randint(1, m - 1)
    wynik = Fraction(c1 * m + r1 - c2 * m - r2, m)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_mieszana(c1, r1, m)} - {_mieszana(c2, r2, m)} =",
                    latex_ulamek(wynik))


def _jedn_calosc_minus(uzyte):
    m = random.randint(3, 12)
    n = random.randint(1, 9)
    a = random.randint(1, m - 1)
    if random.choice([True, False]):
        return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{n} - {_f(a, m)} =", latex_ulamek(Fraction(n * m - a, m)))
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{n} + {_f(a, m)} =", latex_ulamek(Fraction(n * m + a, m)))


def _jedn_trzy(uzyte):
    m = random.randint(5, 16)
    a = random.randint(1, m - 2)
    b = random.randint(1, m - a - 1)
    c = random.randint(1, m - 1)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} + {_f(b, m)} + {_f(c, m)} =",
                    latex_ulamek(Fraction(a + b + c, m)))


@temat
def jednakowe_mianowniki(uzyte):
    w = wariant(uzyte, ["s", "r", "ms", "mr", "c", "t"])
    return {"s": _jedn_suma, "r": _jedn_roznica, "ms": _jedn_mieszane_suma, "mr": _jedn_mieszane_roznica,
            "c": _jedn_calosc_minus, "t": _jedn_trzy}[w](uzyte)


# ============================================================ Mnożenie ułamków przez liczby naturalne
def _mn_nat_ulamek(uzyte):
    m = random.randint(3, 12)
    l = random.randint(1, m - 1)
    n = random.randint(2, 12)
    wynik = Fraction(l, m) * n
    tresc = f"{_f(l, m)} \\cdot {n} =" if random.choice([True, False]) else f"{n} \\cdot {_f(l, m)} ="
    return _zadanie(T_MNOZENIE_NAT, POLECENIE_SKROC, tresc, latex_ulamek(wynik))


def _mn_nat_skracanie(uzyte):
    m = random.choice([4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20])
    l = random.randint(1, m - 1)
    n = random.choice([d for d in range(2, 13) if math.gcd(d, m) > 1])
    wynik = Fraction(l, m) * n
    return _zadanie(T_MNOZENIE_NAT, "Oblicz, skracając przed mnożeniem (zapisz jako liczbę mieszaną):",
                    f"{_f(l, m)} \\cdot {n} =", latex_ulamek(wynik))


def _mn_nat_mieszana(uzyte):
    m = random.randint(2, 9)
    c, l = random.randint(1, 6), random.randint(1, m - 1)
    n = random.randint(2, 9)
    wynik = Fraction(c * m + l, m) * n
    return _zadanie(T_MNOZENIE_NAT, POLECENIE_SKROC, f"{_mieszana(c, l, m)} \\cdot {n} =", latex_ulamek(wynik))


@temat
def mnozenie_przez_naturalne(uzyte):
    w = wariant(uzyte, ["u", "s", "m"])
    return {"u": _mn_nat_ulamek, "s": _mn_nat_skracanie, "m": _mn_nat_mieszana}[w](uzyte)


# ============================================================ Ułamek liczby naturalnej
def _ul_liczby(uzyte):
    m = random.choice([2, 3, 4, 5, 6, 8, 9, 10, 12])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 12)
    return _zadanie(T_ULAMEK_LICZBY, "Oblicz:", f"{_f(l, m)} \\text{{ z }} {n} =", f"{n // m * l}")


def _ul_jednostki(uzyte):
    jednostki = [("godziny", 60, "minut"), ("minuty", 60, "sekund"), ("kilograma", 1000, "gramów"),
                 ("metra", 100, "centymetrów"), ("złotego", 100, "groszy"), ("kilometra", 1000, "metrów"),
                 ("litra", 1000, "mililitrów"), ("doby", 24, "godzin")]
    nazwa, baza, wynikowa = random.choice(jednostki)
    m = random.choice([d for d in (2, 3, 4, 5, 6, 8, 10, 12) if baza % d == 0])
    l = random.randint(1, m - 1)
    return _zadanie(T_ULAMEK_LICZBY, f"Ile {wynikowa} to:", f"{_f(l, m)} \\text{{ {nazwa}}} =",
                    f"{baza // m * l}\\text{{ {wynikowa}}}")


def _ul_ile_wiecej(uzyte):
    m = random.choice([3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(3, 15)
    reszta = n - n // m * l
    return _zadanie(T_ULAMEK_LICZBY, "Oblicz:", f"{n} - {_f(l, m)} \\text{{ z }} {n} =", f"{reszta}",
                    pelna_szerokosc=True)


@temat
def ulamek_liczby_naturalnej(uzyte):
    w = wariant(uzyte, ["l", "l2", "j", "r"])
    return {"l": _ul_liczby, "l2": _ul_liczby, "j": _ul_jednostki, "r": _ul_ile_wiecej}[w](uzyte)


# ============================================================ Dzielenie ułamków przez liczby naturalne
def _dz_ulamek(uzyte):
    m = random.randint(3, 12)
    l = random.randint(1, m - 1)
    n = random.randint(2, 9)
    return _zadanie(T_DZIELENIE_NAT, POLECENIE_SKROC, f"{_f(l, m)} : {n} =", latex_ulamek(Fraction(l, m) / n))


def _dz_podzielny_licznik(uzyte):
    n = random.randint(2, 8)
    m = random.randint(3, 12)
    l = n * random.randint(1, 5)
    return _zadanie(T_DZIELENIE_NAT, "Oblicz, dzieląc licznik (zapisz wynik w najprostszej postaci):",
                    f"{_f(l, m)} : {n} =", latex_ulamek(Fraction(l, m) / n))


def _dz_mieszana(uzyte):
    m = random.randint(2, 8)
    c, l = random.randint(1, 8), random.randint(1, m - 1)
    n = random.randint(2, 9)
    return _zadanie(T_DZIELENIE_NAT, POLECENIE_SKROC, f"{_mieszana(c, l, m)} : {n} =",
                    latex_ulamek(Fraction(c * m + l, m) / n))


def _dz_naturalna_przez_naturalna(uzyte):
    n = random.randint(2, 15)
    k = random.randint(2, 9)
    return _zadanie(T_DZIELENIE_NAT, "Zapisz wynik jako ułamek (lub liczbę mieszaną):", f"{n} : {k} =",
                    latex_ulamek(Fraction(n, k)))


@temat
def dzielenie_przez_naturalne(uzyte):
    w = wariant(uzyte, ["u", "p", "m", "n"])
    return {"u": _dz_ulamek, "p": _dz_podzielny_licznik, "m": _dz_mieszana, "n": _dz_naturalna_przez_naturalna}[w](uzyte)


# ============================================================ Kolejność tematów w dziale (według spisu treści)
GENERATORY = {
    "Ułamki niewłaściwe i liczby mieszane": _ISTNIEJACE["Ułamki niewłaściwe i liczby mieszane"],
    "Ułamek jako dzielenie": _ISTNIEJACE["Ułamek jako dzielenie"],
    "Skracanie ułamków": _ISTNIEJACE["Skracanie ułamków"],
    T_ROSZERZANIE: rozszerzanie,
    "Porównywanie ułamków": _ISTNIEJACE["Porównywanie ułamków"],
    T_JEDNAKOWE: jednakowe_mianowniki,
    "Wspólny mianownik": _ISTNIEJACE["Wspólny mianownik"],
    "Dodawanie ułamków": _ISTNIEJACE["Dodawanie ułamków"],
    "Odejmowanie ułamków": _ISTNIEJACE["Odejmowanie ułamków"],
    T_MNOZENIE_NAT: mnozenie_przez_naturalne,
    T_ULAMEK_LICZBY: ulamek_liczby_naturalnej,
    "Mnożenie ułamków": _ISTNIEJACE["Mnożenie ułamków"],
    T_DZIELENIE_NAT: dzielenie_przez_naturalne,
    "Dzielenie ułamków": _ISTNIEJACE["Dzielenie ułamków"],
}
