import random

from rozwiazania import (
    kolumny,
    kroki_dodawania,
    kroki_dzielenia_przez_cyfre,
    kroki_mnozenia_przez_cyfre,
    kroki_odejmowania,
    roz,
)

_SPOSOB_DODAWANIA = (
    "Podpisujemy liczby jedna pod drugą (jedności pod jednościami, dziesiątki pod dziesiątkami…) "
    "i dodajemy rząd po rzędzie, od prawej strony. Gdy suma w rzędzie jest równa co najmniej 10, "
    "piszemy tylko jedności, a 1 dodajemy w następnym rzędzie."
)
_SPOSOB_ODEJMOWANIA = (
    "Podpisujemy liczby jedna pod drugą i odejmujemy rząd po rzędzie, od prawej strony. "
    "Gdy w rzędzie nie da się odjąć (np. 3 − 8), pożyczamy 1 z następnego rzędu — "
    "do cyfry dodajemy 10, a w następnym rzędzie o 1 mniej."
)


def _rozw_dodawania(a, b):
    return roz(
        _SPOSOB_DODAWANIA,
        kolumny(str(a), "+", str(b), str(a + b)),
        *kroki_dodawania(a, b),
        f"{a} + {b} = {a + b}",
    )


def _rozw_odejmowania(a, b):
    return roz(
        _SPOSOB_ODEJMOWANIA,
        kolumny(str(a), "-", str(b), str(a - b)),
        *kroki_odejmowania(a, b),
        f"{a} - {b} = {a - b}",
        f"\\text{{sprawdzenie: }}{a - b} + {b} = {a}",
    )


def dodawanie_pisemne():
    a = random.randint(135, 5480)
    b = random.randint(145, 4390)
    return {
        "temat": "Dodawanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} + {b} =",
        "odpowiedz_latex": f"{a + b}",
        "rozwiazanie": _rozw_dodawania(a, b),
    }


def odejmowanie_pisemne():
    a = random.randint(500, 8200)
    b = random.randint(120, a - 60)
    return {
        "temat": "Odejmowanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} - {b} =",
        "odpowiedz_latex": f"{a - b}",
        "rozwiazanie": _rozw_odejmowania(a, b),
    }


def sumy_i_roznice_slownie():
    a = random.randint(150, 2500)
    b = random.randint(120, 2200)
    if random.choice([True, False]):
        return {
            "temat": "Sumy i różnice liczb opisanych słownie",
            "polecenie": "Oblicz sumę podanych liczb:",
            "tresc_latex": f"\\text{{liczby }} {a} \\text{{ oraz }} {b} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a + b}",
            "rozwiazanie": roz(
                "Suma to wynik dodawania. " + _SPOSOB_DODAWANIA,
                kolumny(str(a), "+", str(b), str(a + b)),
                *kroki_dodawania(a, b),
                f"{a} + {b} = {a + b}",
            ),
        }
    if a < b:
        a, b = b, a
    return {
        "temat": "Sumy i różnice liczb opisanych słownie",
        "polecenie": "Oblicz różnicę podanych liczb:",
        "tresc_latex": f"\\text{{liczby }} {a} \\text{{ oraz }} {b} \\rightarrow \\dots",
        "odpowiedz_latex": f"{a - b}",
        "rozwiazanie": roz(
            "Różnica to wynik odejmowania: od większej liczby odejmujemy mniejszą. " + _SPOSOB_ODEJMOWANIA,
            kolumny(str(a), "-", str(b), str(a - b)),
            *kroki_odejmowania(a, b),
            f"{a} - {b} = {a - b}",
        ),
    }


def mnozenie_pisemne():
    if random.choice([True, False]):
        a = random.randint(124, 985)
        b = random.randint(2, 9)
        rozw = roz(
            f"Mnożymy kolejno każdą cyfrę pierwszej liczby przez {b}, zaczynając od jedności. "
            "Gdy wynik ma dwie cyfry, piszemy jedności, a dziesiątki przenosimy do następnego rzędu.",
            *kroki_mnozenia_przez_cyfre(a, b),
            f"{a} \\cdot {b} = {a * b}",
        )
    else:
        a = random.randint(24, 240)
        b = random.randint(12, 38)
        j, d = b % 10, b // 10
        rozw = roz(
            f"Mnożymy najpierw przez cyfrę jedności ({j}), potem przez cyfrę dziesiątek ({d}) — "
            "ten wynik przesuwamy o jedno miejsce w lewo (dopisujemy 0). Na końcu dodajemy oba wyniki.",
            f"{a} \\cdot {j} = {a * j}\\quad \\text{{(jedności)}}",
            f"{a} \\cdot {d} = {a * d}\\;\\to\\; {a * d * 10}\\quad \\text{{(dziesiątki, czyli razy 10)}}",
            f"{a * j} + {a * d * 10} = {a * b}",
            f"{a} \\cdot {b} = {a * b}",
        )
    return {
        "temat": "Mnożenie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} \\cdot {b} =",
        "odpowiedz_latex": f"{a * b}",
        "rozwiazanie": rozw,
    }


def dzielenie_pisemne_i_sprawdzenie():
    dzielnik = random.randint(2, 9)
    iloraz = random.randint(35, 420)
    dzielna = dzielnik * iloraz
    sposob = (
        f"Dzielimy cyfra po cyfrze, od lewej: bierzemy tyle pierwszych cyfr, żeby dało się podzielić przez {dzielnik}, "
        "zapisujemy wynik, a resztę razem z następną cyfrą dzielimy dalej. "
        f"Dzielenie sprawdzamy mnożeniem: iloraz razy {dzielnik} ma dać dzielną."
    )
    kroki = kroki_dzielenia_przez_cyfre(dzielna, dzielnik)
    if random.choice([True, False]):
        return {
            "temat": "Dzielenie pisemne i sprawdzenie",
            "polecenie": "Wykonaj dzielenie pisemne:",
            "tresc_latex": f"{dzielna} : {dzielnik} =",
            "odpowiedz_latex": f"{iloraz}",
            "rozwiazanie": roz(sposob, *kroki, f"{dzielna} : {dzielnik} = {iloraz}"),
        }
    return {
        "temat": "Dzielenie pisemne i sprawdzenie",
        "polecenie": "Wykonaj dzielenie pisemne i zapisz sprawdzenie:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz} \\quad ({iloraz} \\cdot {dzielnik} = {dzielna})",
        "rozwiazanie": roz(
            sposob,
            *kroki,
            f"{dzielna} : {dzielnik} = {iloraz}",
            "\\text{sprawdzenie: iloraz razy dzielnik daje dzielną}",
            *kroki_mnozenia_przez_cyfre(iloraz, dzielnik),
            f"{iloraz} \\quad ({iloraz} \\cdot {dzielnik} = {dzielna})",
        ),
    }


def zadania_tekstowe_pisemne():
    karton = random.randint(12, 36)
    sztuk = random.randint(15, 48)
    zuzyto = random.randint(40, (karton * sztuk) // 2)
    wynik = karton * sztuk - zuzyto
    razem = karton * sztuk
    return {
        "temat": "Zadania tekstowe z działaniami pisemnymi",
        "polecenie": "Oblicz pisemnie i podaj odpowiedź:",
        "tresc_latex": f"\\text{{{karton} opakowań po {sztuk} szt., sprzedano {zuzyto} szt. — zostało: }} \\dots",
        "odpowiedz_latex": f"{wynik}",
        "rozwiazanie": roz(
            "Najpierw obliczamy, ile sztuk było razem (liczba opakowań razy sztuk w opakowaniu), "
            "a potem odejmujemy to, co sprzedano. Oba działania wykonujemy pisemnie.",
            f"\\text{{razem: }}{karton} \\cdot {sztuk} = {razem}",
            f"\\text{{zostało: }}{razem} - {zuzyto} = {wynik}",
        ),
    }


GENERATORY = {
    "Dodawanie pisemne": dodawanie_pisemne,
    "Odejmowanie pisemne": odejmowanie_pisemne,
    "Sumy i różnice liczb opisanych słownie": sumy_i_roznice_slownie,
    "Mnożenie pisemne": mnozenie_pisemne,
    "Dzielenie pisemne i sprawdzenie": dzielenie_pisemne_i_sprawdzenie,
    "Zadania tekstowe z działaniami pisemnymi": zadania_tekstowe_pisemne,
}
