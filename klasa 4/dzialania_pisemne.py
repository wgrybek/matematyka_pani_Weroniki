import random

from rozwiazania import (
    roz,
    slupek_dodawania,
    slupek_dzielenia,
    slupek_mnozenia,
    slupek_odejmowania,
)

# W działaniach pisemnych w okienku pokazujemy tylko samo obliczenie w zapisie pisemnym (w słupku).


def dodawanie_pisemne():
    a = random.randint(135, 5480)
    b = random.randint(145, 4390)
    return {
        "temat": "Dodawanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} + {b} =",
        "odpowiedz_latex": f"{a + b}",
        "rozwiazanie": roz("", slupek=slupek_dodawania(a, b)),
    }


def odejmowanie_pisemne():
    a = random.randint(500, 8200)
    b = random.randint(120, a - 60)
    return {
        "temat": "Odejmowanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} - {b} =",
        "odpowiedz_latex": f"{a - b}",
        "rozwiazanie": roz("", slupek=slupek_odejmowania(a, b)),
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
            "rozwiazanie": roz("", slupek=slupek_dodawania(a, b)),
        }
    if a < b:
        a, b = b, a
    return {
        "temat": "Sumy i różnice liczb opisanych słownie",
        "polecenie": "Oblicz różnicę podanych liczb:",
        "tresc_latex": f"\\text{{liczby }} {a} \\text{{ oraz }} {b} \\rightarrow \\dots",
        "odpowiedz_latex": f"{a - b}",
        "rozwiazanie": roz("", slupek=slupek_odejmowania(a, b)),
    }


def mnozenie_pisemne():
    if random.choice([True, False]):
        a = random.randint(124, 985)
        b = random.randint(2, 9)
    else:
        a = random.randint(24, 240)
        b = random.randint(12, 38)
    return {
        "temat": "Mnożenie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} \\cdot {b} =",
        "odpowiedz_latex": f"{a * b}",
        "rozwiazanie": roz("", slupek=slupek_mnozenia(a, b)),
    }


def dzielenie_pisemne_i_sprawdzenie():
    dzielnik = random.randint(2, 9)
    iloraz = random.randint(35, 420)
    dzielna = dzielnik * iloraz
    if random.choice([True, False]):
        return {
            "temat": "Dzielenie pisemne i sprawdzenie",
            "polecenie": "Wykonaj dzielenie pisemne:",
            "tresc_latex": f"{dzielna} : {dzielnik} =",
            "odpowiedz_latex": f"{iloraz}",
            "rozwiazanie": roz("", slupek=slupek_dzielenia(dzielna, dzielnik)),
        }
    return {
        "temat": "Dzielenie pisemne i sprawdzenie",
        "polecenie": "Wykonaj dzielenie pisemne i zapisz sprawdzenie:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz} \\quad ({iloraz} \\cdot {dzielnik} = {dzielna})",
        "rozwiazanie": roz(
            "",
            f"\\text{{sprawdzenie: }}{iloraz} \\cdot {dzielnik} = {dzielna}",
            slupek=slupek_dzielenia(dzielna, dzielnik),
        ),
    }


def zadania_tekstowe_pisemne():
    karton = random.randint(12, 36)
    sztuk = random.randint(15, 48)
    zuzyto = random.randint(40, (karton * sztuk) // 2)
    razem = karton * sztuk
    wynik = razem - zuzyto
    return {
        "temat": "Zadania tekstowe z działaniami pisemnymi",
        "polecenie": "Oblicz pisemnie i podaj odpowiedź:",
        "tresc_latex": f"\\text{{{karton} opakowań po {sztuk} szt., sprzedano {zuzyto} szt. — zostało: }} \\dots",
        "odpowiedz_latex": f"{wynik}",
        "rozwiazanie": roz(
            "",
            slupek=[
                (f"Ile sztuk było razem:", slupek_mnozenia(karton, sztuk)),
                (f"Ile zostało:", slupek_odejmowania(razem, zuzyto)),
            ],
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
