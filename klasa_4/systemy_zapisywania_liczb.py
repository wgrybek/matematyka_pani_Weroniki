import random

RZYMSKIE_PARY = [
    (1, "I"),
    (2, "II"),
    (3, "III"),
    (4, "IV"),
    (5, "V"),
    (6, "VI"),
    (7, "VII"),
    (8, "VIII"),
    (9, "IX"),
    (10, "X"),
    (12, "XII"),
    (14, "XIV"),
    (15, "XV"),
    (19, "XIX"),
    (20, "XX"),
    (24, "XXIV"),
    (29, "XXIX"),
    (30, "XXX"),
    (35, "XXXV"),
    (39, "XXXIX"),
]


def system_rzymski():
    liczba, rzymska = random.choice(RZYMSKIE_PARY)
    if random.choice([True, False]):
        return {
            "temat": "System rzymski",
            "polecenie": "Zapisz liczbę w systemie rzymskim:",
            "tresc_latex": f"{liczba} \\rightarrow \\dots",
            "odpowiedz_latex": f"\\text{{{rzymska}}}",
        }
    return {
        "temat": "System rzymski",
        "polecenie": "Zapisz liczbę w systemie dziesiątkowym:",
        "tresc_latex": f"\\text{{{rzymska}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{liczba}",
    }


def os_liczbowa_i_porownywanie():
    a = random.randint(100, 9999)
    b = random.randint(100, 9999)
    while b == a:
        b = random.randint(100, 9999)
    znak = "<" if a < b else ">"
    return {
        "temat": "Porównywanie liczb naturalnych",
        "polecenie": "Wstaw odpowiedni znak (< lub >):",
        "tresc_latex": f"{a} \\quad \\square \\quad {b}",
        "odpowiedz_latex": f"\\text{{Znak: }} {znak}",
    }


def zaokraglanie_liczb():
    rzad = random.choice([(10, "dziesiątek"), (100, "setek"), (1000, "tysięcy")])
    podstawa, nazwa = rzad
    liczba = random.randint(podstawa + 1, podstawa * 25)
    zaokraglona = round(liczba / podstawa) * podstawa
    return {
        "temat": "Zaokrąglanie liczb",
        "polecenie": f"Zaokrąglij liczbę do pełnych {nazwa}:",
        "tresc_latex": f"{liczba} \\approx \\dots",
        "odpowiedz_latex": f"{zaokraglona}",
    }


GENERATORY = {
    "System rzymski": system_rzymski,
    "Porównywanie liczb naturalnych": os_liczbowa_i_porownywanie,
    "Zaokrąglanie liczb": zaokraglanie_liczb,
}
