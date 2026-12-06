import random


def pole_prostokata_i_kwadratu():
    if random.choice([True, False]):
        a = random.randint(2, 18)
        b = random.randint(2, 18)
        j = random.choice(["cm", "m", "dm"])
        return {
            "temat": "Pole prostokąta i kwadratu",
            "polecenie": "Oblicz pole prostokąta o bokach:",
            "tresc_latex": f"a = {a}\\text{{ {j}}}, \\quad b = {b}\\text{{ {j}}}",
            "odpowiedz_latex": f"{a * b}\\text{{ {j}}}^2",
        }
    a = random.randint(2, 16)
    j = random.choice(["cm", "m", "dm"])
    return {
        "temat": "Pole prostokąta i kwadratu",
        "polecenie": "Oblicz pole kwadratu o boku:",
        "tresc_latex": f"a = {a}\\text{{ {j}}}",
        "odpowiedz_latex": f"{a * a}\\text{{ {j}}}^2",
    }


def jednostki_pola():
    if random.choice([True, False]):
        cm2 = random.randint(1, 20) * 100
        return {
            "temat": "Jednostki pola",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{cm2}\\text{{ cm}}^2 = \\dots\\text{{ dm}}^2",
            "odpowiedz_latex": f"{cm2 // 100}\\text{{ dm}}^2",
        }
    m2 = random.randint(1, 15)
    return {
        "temat": "Jednostki pola",
        "polecenie": "Zamień jednostkę pola:",
        "tresc_latex": f"{m2}\\text{{ m}}^2 = \\dots\\text{{ dm}}^2",
        "odpowiedz_latex": f"{m2 * 100}\\text{{ dm}}^2",
    }


GENERATORY = {
    "Pole prostokąta i kwadratu": pole_prostokata_i_kwadratu,
    "Jednostki pola": jednostki_pola,
}
