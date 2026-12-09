"""Klasa 5, dział „Ułamki zwykłe” — tematy ze spisu treści podręcznika, których nie było w ulamki_zwykle.py."""
import math
import random
from fractions import Fraction

from rozwiazania import roz

from .pomoce import temat, wariant
from .ulamki_zwykle import GENERATORY as _ISTNIEJACE, kroki_konca, kroki_roznicy, kroki_sumy, latex_ulamek

T_ROSZERZANIE = "Rozszerzanie ułamków"
T_JEDNAKOWE = "Dodawanie i odejmowanie ułamków o jednakowych mianownikach"
T_MNOZENIE_NAT = "Mnożenie ułamków przez liczby naturalne"
T_ULAMEK_LICZBY = "Ułamek liczby naturalnej"
T_DZIELENIE_NAT = "Dzielenie ułamków przez liczby naturalne"

SP_DODAWANIE = ("Mianowniki są takie same, więc dodajemy tylko liczniki, a mianownik przepisujemy. "
                "Na końcu skracamy i wyłączamy całości.")
SP_ODEJMOWANIE = ("Mianowniki są takie same, więc odejmujemy tylko liczniki, a mianownik przepisujemy. "
                  "Na końcu skracamy.")
SP_DODAWANIE_MIESZANYCH = ("Całości dodajemy do całości, a ułamki do ułamków (mianownik przepisujemy). "
                           "Jeśli ułamki dają więcej niż całość, wyłączamy całości.")
SP_ODEJMOWANIE_MIESZANYCH = ("Całości odejmujemy od całości, a ułamki od ułamków. Gdy odjemny ułamek jest za mały, "
                             "pożyczamy jedną całość.")

SP_ULAMEK_Z_LICZBY = ("Aby obliczyć ułamek z liczby, dzielimy tę liczbę przez mianownik (to jest jedna część), "
                      "a wynik mnożymy przez licznik (tyle części bierzemy).")

SP_DZIELENIE = ("Dzielenie ułamka przez liczbę naturalną to pomnożenie mianownika przez tę liczbę "
                "(licznik przepisujemy). Na końcu skracamy.")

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
    return _zadanie(T_ROSZERZANIE, f"Rozszerz ułamek przez {k}:", f"{_f(l, m)} =", _f(l * k, m * k),
                    rozwiazanie=roz(
                        "Rozszerzanie ułamka to pomnożenie licznika i mianownika przez tę samą liczbę. Wartość ułamka się nie zmienia.",
                        f"{_f(l, m)} = \\frac{{{l} \\cdot {k}}}{{{m} \\cdot {k}}} = {_f(l * k, m * k)}",
                    ))


def _uzupelnij_licznik(uzyte):
    m = random.randint(2, 10)
    l = random.randint(1, m - 1)
    k = random.randint(2, 9)
    return _zadanie(T_ROSZERZANIE, "Uzupełnij brakujący licznik:",
                    f"{_f(l, m)} = \\frac{{\\dots}}{{{m * k}}}", f"{l * k}",
                    rozwiazanie=roz(
                        "Sprawdzamy, przez ile razy rozszerzono mianownik. Przez tyle samo mnożymy licznik.",
                        f"{m * k} : {m} = {k}\\text{{ — mianownik pomnożono przez }}{k}",
                        f"\\text{{licznik też mnożę przez }}{k}\\text{{: }}{l} \\cdot {k} = {l * k}",
                    ))


def _uzupelnij_mianownik(uzyte):
    m = random.randint(2, 10)
    l = random.randint(1, m - 1)
    k = random.randint(2, 9)
    return _zadanie(T_ROSZERZANIE, "Uzupełnij brakujący mianownik:",
                    f"{_f(l, m)} = \\frac{{{l * k}}}{{\\dots}}", f"{m * k}",
                    rozwiazanie=roz(
                        "Sprawdzamy, przez ile razy rozszerzono licznik. Przez tyle samo mnożymy mianownik.",
                        f"{l * k} : {l} = {k}\\text{{ — licznik pomnożono przez }}{k}",
                        f"\\text{{mianownik też mnożę przez }}{k}\\text{{: }}{m} \\cdot {k} = {m * k}",
                    ))


def _do_mianownika(uzyte):
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    k = random.randint(2, 6)
    n = m * k
    l = random.randint(1, m - 1)
    return _zadanie(T_ROSZERZANIE, f"Zapisz ułamek w postaci ułamka o mianowniku {n}:", f"{_f(l, m)} =", _f(l * k, n),
                    rozwiazanie=roz(
                        "Sprawdzamy, przez ile razy trzeba pomnożyć mianownik, żeby dostać nowy. "
                        "Przez tyle samo mnożymy licznik i mianownik.",
                        f"{n} : {m} = {k}",
                        f"{_f(l, m)} = \\frac{{{l} \\cdot {k}}}{{{m} \\cdot {k}}} = {_f(l * k, n)}",
                    ))


def _mieszana_rozszerz(uzyte):
    m = random.randint(2, 8)
    c, l = random.randint(1, 5), random.randint(1, m - 1)
    k = random.randint(2, 6)
    return _zadanie(T_ROSZERZANIE, f"Rozszerz ułamkową część liczby mieszanej przez {k}:", f"{_mieszana(c, l, m)} =",
                    _mieszana(c, l * k, m * k),
                    rozwiazanie=roz(
                        "Rozszerzamy tylko część ułamkową — całości przepisujemy bez zmian.",
                        f"{_mieszana(c, l, m)} = {c}\\frac{{{l} \\cdot {k}}}{{{m} \\cdot {k}}} = {_mieszana(c, l * k, m * k)}",
                    ))


@temat
def rozszerzanie(uzyte):
    w = wariant(uzyte, ["p", "l", "m", "d", "mi"])
    return {"p": _roszerz_przez, "l": _uzupelnij_licznik, "m": _uzupelnij_mianownik, "d": _do_mianownika,
            "mi": _mieszana_rozszerz}[w](uzyte)


# ============================================================ Dodawanie i odejmowanie — jednakowe mianowniki
def _jedn_suma(uzyte):
    m = random.randint(3, 15)
    a, b = random.randint(1, m - 1), random.randint(1, m - 1)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} + {_f(b, m)} =", latex_ulamek(Fraction(a + b, m)),
                    rozwiazanie=roz(SP_DODAWANIE, *kroki_sumy(0, a, 0, b, m)))


def _jedn_roznica(uzyte):
    m = random.randint(3, 15)
    a, b = random.sample(range(1, m), 2)
    a, b = max(a, b), min(a, b)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} - {_f(b, m)} =", latex_ulamek(Fraction(a - b, m)),
                    rozwiazanie=roz(SP_ODEJMOWANIE, *kroki_roznicy(0, a, 0, b, m)))


def _jedn_mieszane_suma(uzyte):
    m = random.randint(3, 12)
    c1, c2 = random.randint(1, 8), random.randint(1, 8)
    r1, r2 = random.randint(1, m - 1), random.randint(1, m - 1)
    wynik = Fraction(c1 * m + r1 + c2 * m + r2, m)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_mieszana(c1, r1, m)} + {_mieszana(c2, r2, m)} =",
                    latex_ulamek(wynik), rozwiazanie=roz(SP_DODAWANIE_MIESZANYCH, *kroki_sumy(c1, r1, c2, r2, m)))


def _jedn_mieszane_roznica(uzyte):
    m = random.randint(3, 12)
    c2 = random.randint(1, 6)
    c1 = c2 + random.randint(1, 5)
    r1, r2 = random.randint(1, m - 1), random.randint(1, m - 1)
    wynik = Fraction(c1 * m + r1 - c2 * m - r2, m)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_mieszana(c1, r1, m)} - {_mieszana(c2, r2, m)} =",
                    latex_ulamek(wynik), rozwiazanie=roz(SP_ODEJMOWANIE_MIESZANYCH, *kroki_roznicy(c1, r1, c2, r2, m)))


def _jedn_calosc_minus(uzyte):
    m = random.randint(3, 12)
    n = random.randint(1, 9)
    a = random.randint(1, m - 1)
    if random.choice([True, False]):
        if n == 1:
            linie = [f"1 - {_f(a, m)} = {_f(m, m)} - {_f(a, m)} = {_f(m - a, m)}"]
        else:
            linie = [f"{n} - {_f(a, m)} = {n - 1}{_f(m, m)} - {_f(a, m)} = {n - 1}{_f(m - a, m)}"]
        linie += kroki_konca(n - 1, m - a, m, domknij=False)
        return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{n} - {_f(a, m)} =", latex_ulamek(Fraction(n * m - a, m)),
                        rozwiazanie=roz("Od liczby naturalnej odejmujemy ułamek: pożyczamy jedną całość i zamieniamy ją "
                                        "na ułamek o tym samym mianowniku (np. 1 = 5/5). Potem odejmujemy liczniki.", *linie))
    linie = kroki_konca(n, a, m)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{n} + {_f(a, m)} =", latex_ulamek(Fraction(n * m + a, m)),
                    rozwiazanie=roz("Liczbę naturalną i ułamek zapisujemy razem jako liczbę mieszaną. "
                                    "Jeśli da się skrócić część ułamkową, skracamy.",
                                    *(linie or [f"{n} + {_f(a, m)} = {n}{_f(a, m)}"])))


def _jedn_trzy(uzyte):
    m = random.randint(5, 16)
    a = random.randint(1, m - 2)
    b = random.randint(1, m - a - 1)
    c = random.randint(1, m - 1)
    return _zadanie(T_JEDNAKOWE, POLECENIE_SKROC, f"{_f(a, m)} + {_f(b, m)} + {_f(c, m)} =",
                    latex_ulamek(Fraction(a + b + c, m)),
                    rozwiazanie=roz(
                        SP_DODAWANIE,
                        f"{_f(a, m)} + {_f(b, m)} + {_f(c, m)} = \\frac{{{a} + {b} + {c}}}{{{m}}} = {_f(a + b + c, m)}",
                        *kroki_konca(0, a + b + c, m)))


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
    return _zadanie(T_MNOZENIE_NAT, POLECENIE_SKROC, tresc, latex_ulamek(wynik),
                    rozwiazanie=roz(
                        "Mnożymy licznik przez liczbę naturalną, a mianownik przepisujemy. "
                        "Na końcu skracamy i wyłączamy całości.",
                        f"{_f(l, m)} \\cdot {n} = \\frac{{{l} \\cdot {n}}}{{{m}}} = {_f(l * n, m)}",
                        *kroki_konca(0, l * n, m)))


def _mn_nat_skracanie(uzyte):
    m = random.choice([4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20])
    l = random.randint(1, m - 1)
    n = random.choice([d for d in range(2, 13) if math.gcd(d, m) > 1])
    wynik = Fraction(l, m) * n
    g = math.gcd(n, m)
    n2, m2 = n // g, m // g
    if m2 == 1:
        linie = [f"{_f(l, m)} \\cdot {n} = \\frac{{{l} \\cdot {n}}}{{{m}}} = {l} \\cdot {n2} = {l * n2}"]
    else:
        linie = [f"{_f(l, m)} \\cdot {n} = \\frac{{{l} \\cdot {n}}}{{{m}}} = \\frac{{{l} \\cdot {n2}}}{{{m2}}} = {_f(l * n2, m2)}"]
        linie += kroki_konca(0, l * n2, m2)
    return _zadanie(T_MNOZENIE_NAT, "Oblicz, skracając przed mnożeniem (zapisz jako liczbę mieszaną):",
                    f"{_f(l, m)} \\cdot {n} =", latex_ulamek(wynik),
                    rozwiazanie=roz(
                        f"Liczba {n} i mianownik {m} dzielą się przez {g}, więc skracamy je przed mnożeniem "
                        f"({n} : {g} = {n2}, {m} : {g} = {m2}). Potem mnożymy licznik przez {n2}.",
                        *linie))


def _mn_nat_mieszana(uzyte):
    m = random.randint(2, 9)
    c, l = random.randint(1, 6), random.randint(1, m - 1)
    n = random.randint(2, 9)
    wynik = Fraction(c * m + l, m) * n
    x = c * m + l
    return _zadanie(T_MNOZENIE_NAT, POLECENIE_SKROC, f"{_mieszana(c, l, m)} \\cdot {n} =", latex_ulamek(wynik),
                    rozwiazanie=roz(
                        "Liczbę mieszaną zamieniamy na ułamek niewłaściwy, mnożymy licznik przez liczbę naturalną, "
                        "mianownik przepisujemy. Na końcu skracamy i wyłączamy całości.",
                        f"{_mieszana(c, l, m)} = \\frac{{{c} \\cdot {m} + {l}}}{{{m}}} = {_f(x, m)}",
                        f"{_f(x, m)} \\cdot {n} = \\frac{{{x} \\cdot {n}}}{{{m}}} = {_f(x * n, m)}",
                        *kroki_konca(0, x * n, m)))


@temat
def mnozenie_przez_naturalne(uzyte):
    w = wariant(uzyte, ["u", "s", "m"])
    return {"u": _mn_nat_ulamek, "s": _mn_nat_skracanie, "m": _mn_nat_mieszana}[w](uzyte)


# ============================================================ Ułamek liczby naturalnej
def _ul_liczby(uzyte):
    m = random.choice([2, 3, 4, 5, 6, 8, 9, 10, 12])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 12)
    return _zadanie(T_ULAMEK_LICZBY, "Oblicz:", f"{_f(l, m)} \\text{{ z }} {n} =", f"{n // m * l}",
                    rozwiazanie=roz(SP_ULAMEK_Z_LICZBY,
                                    f"\\text{{jedna część: }}{n} : {m} = {n // m}",
                                    f"\\text{{licznik to {l}, więc mnożę przez {l}: }}{n // m} \\cdot {l} = {n // m * l}"))


_JEDN_JEDNA = {"godziny": "godzina", "minuty": "minuta", "kilograma": "kilogram", "metra": "metr",
               "złotego": "złoty", "kilometra": "kilometr", "litra": "litr", "doby": "doba"}


def _ul_jednostki(uzyte):
    jednostki = [("godziny", 60, "minut"), ("minuty", 60, "sekund"), ("kilograma", 1000, "gramów"),
                 ("metra", 100, "centymetrów"), ("złotego", 100, "groszy"), ("kilometra", 1000, "metrów"),
                 ("litra", 1000, "mililitrów"), ("doby", 24, "godzin")]
    nazwa, baza, wynikowa = random.choice(jednostki)
    m = random.choice([d for d in (2, 3, 4, 5, 6, 8, 10, 12) if baza % d == 0])
    l = random.randint(1, m - 1)
    return _zadanie(T_ULAMEK_LICZBY, f"Ile {wynikowa} to:", f"{_f(l, m)} \\text{{ {nazwa}}} =",
                    f"{baza // m * l}\\text{{ {wynikowa}}}",
                    rozwiazanie=roz(
                        f"Zamieniamy jednostki: 1 {_JEDN_JEDNA[nazwa]} to {baza} {wynikowa}. "
                        f"Ułamek z całości liczymy tak: dzielimy przez mianownik i mnożymy przez licznik.",
                        f"\\text{{1 {_JEDN_JEDNA[nazwa]} = }}{baza}\\text{{ {wynikowa}}}",
                        f"\\text{{jedna część: }}{baza} : {m} = {baza // m}",
                        f"\\text{{licznik to {l}, więc mnożę przez {l}: }}{baza // m} \\cdot {l} = {baza // m * l}\\text{{ {wynikowa}}}"))


def _ul_ile_wiecej(uzyte):
    m = random.choice([3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(3, 15)
    reszta = n - n // m * l
    return _zadanie(T_ULAMEK_LICZBY, "Oblicz:", f"{n} - {_f(l, m)} \\text{{ z }} {n} =", f"{reszta}",
                    pelna_szerokosc=True,
                    rozwiazanie=roz(
                        "Najpierw liczymy ułamek z liczby (dzielimy przez mianownik i mnożymy przez licznik), "
                        "a potem odejmujemy go od całości.",
                        f"\\text{{jedna część: }}{n} : {m} = {n // m}",
                        f"{_f(l, m)} \\text{{ z }} {n} = {n // m} \\cdot {l} = {n // m * l}",
                        f"{n} - {n // m * l} = {reszta}"))


@temat
def ulamek_liczby_naturalnej(uzyte):
    w = wariant(uzyte, ["l", "l2", "j", "r"])
    return {"l": _ul_liczby, "l2": _ul_liczby, "j": _ul_jednostki, "r": _ul_ile_wiecej}[w](uzyte)


# ============================================================ Dzielenie ułamków przez liczby naturalne
def _dz_ulamek(uzyte):
    m = random.randint(3, 12)
    l = random.randint(1, m - 1)
    n = random.randint(2, 9)
    return _zadanie(T_DZIELENIE_NAT, POLECENIE_SKROC, f"{_f(l, m)} : {n} =", latex_ulamek(Fraction(l, m) / n),
                    rozwiazanie=roz(
                        SP_DZIELENIE,
                        f"{_f(l, m)} : {n} = \\frac{{{l}}}{{{m} \\cdot {n}}} = {_f(l, m * n)}",
                        *kroki_konca(0, l, m * n)))


def _dz_podzielny_licznik(uzyte):
    n = random.randint(2, 8)
    m = random.randint(3, 12)
    l = n * random.randint(1, 5)
    k = l // n
    return _zadanie(T_DZIELENIE_NAT, "Oblicz, dzieląc licznik (zapisz wynik w najprostszej postaci):",
                    f"{_f(l, m)} : {n} =", latex_ulamek(Fraction(l, m) / n),
                    rozwiazanie=roz(
                        f"Licznik {l} dzieli się przez {n}, więc możemy podzielić licznik, a mianownik przepisać.",
                        f"{_f(l, m)} : {n} = \\frac{{{l} : {n}}}{{{m}}} = {_f(k, m)}",
                        *kroki_konca(0, k, m)))


def _dz_mieszana(uzyte):
    m = random.randint(2, 8)
    c, l = random.randint(1, 8), random.randint(1, m - 1)
    n = random.randint(2, 9)
    x = c * m + l
    return _zadanie(T_DZIELENIE_NAT, POLECENIE_SKROC, f"{_mieszana(c, l, m)} : {n} =",
                    latex_ulamek(Fraction(c * m + l, m) / n),
                    rozwiazanie=roz(
                        "Liczbę mieszaną zamieniamy na ułamek niewłaściwy. " + SP_DZIELENIE,
                        f"{_mieszana(c, l, m)} = \\frac{{{c} \\cdot {m} + {l}}}{{{m}}} = {_f(x, m)}",
                        f"{_f(x, m)} : {n} = \\frac{{{x}}}{{{m} \\cdot {n}}} = {_f(x, m * n)}",
                        *kroki_konca(0, x, m * n)))


def _dz_naturalna_przez_naturalna(uzyte):
    n = random.randint(2, 15)
    k = random.randint(2, 9)
    return _zadanie(T_DZIELENIE_NAT, "Zapisz wynik jako ułamek (lub liczbę mieszaną):", f"{n} : {k} =",
                    latex_ulamek(Fraction(n, k)),
                    rozwiazanie=roz(
                        "Kreska ułamkowa oznacza dzielenie, więc iloraz zapisujemy jako ułamek: dzielna w liczniku, "
                        "dzielnik w mianowniku. Potem skracamy i wyłączamy całości.",
                        f"{n} : {k} = {_f(n, k)}",
                        *kroki_konca(0, n, k)))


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
