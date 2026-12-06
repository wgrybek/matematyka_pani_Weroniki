import random


def dodawanie_pisemne():
    a = random.randint(125, 4890)
    b = random.randint(145, 3980)
    return {
        "temat": "Dodawanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} + {b} =",
        "odpowiedz_latex": f"{a + b}",
    }


def odejmowanie_pisemne():
    a = random.randint(450, 7500)
    b = random.randint(115, a - 50)
    return {
        "temat": "Odejmowanie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} - {b} =",
        "odpowiedz_latex": f"{a - b}",
    }


def mnozenie_pisemne():
    if random.choice([True, False]):
        a = random.randint(124, 985)
        b = random.randint(2, 9)
    else:
        a = random.randint(24, 240)
        b = random.randint(12, 45)
    return {
        "temat": "Mnożenie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} \\cdot {b} =",
        "odpowiedz_latex": f"{a * b}",
    }


def dzielenie_pisemne():
    dzielnik = random.randint(2, 9)
    iloraz = random.randint(25, 320)
    dzielna = dzielnik * iloraz
    return {
        "temat": "Dzielenie pisemne",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz}",
    }


GENERATORY = {
    "Dodawanie pisemne": dodawanie_pisemne,
    "Odejmowanie pisemne": odejmowanie_pisemne,
    "Mnożenie pisemne": mnozenie_pisemne,
    "Dzielenie pisemne": dzielenie_pisemne,
}
