import random


def dodawanie_i_odejmowanie():
    if random.choice([True, False]):
        a = random.randint(120, 4800)
        b = random.randint(85, 3600)
        return {
            "temat": "Dodawanie i odejmowanie",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a} + {b} =",
            "odpowiedz_latex": f"{a + b}",
        }
    a = random.randint(500, 6500)
    b = random.randint(120, a - 50)
    return {
        "temat": "Dodawanie i odejmowanie",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{a} - {b} =",
        "odpowiedz_latex": f"{a - b}",
    }


def mnozenie_i_dzielenie_w_pamieci():
    if random.choice([True, False]):
        a = random.randint(12, 95)
        b = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 100])
        return {
            "temat": "Mnożenie i dzielenie w pamięci",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} \\cdot {b} =",
            "odpowiedz_latex": f"{a * b}",
        }
    wynik = random.randint(12, 140)
    dzielnik = random.randint(2, 12)
    dzielna = wynik * dzielnik
    return {
        "temat": "Mnożenie i dzielenie w pamięci",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{wynik}",
    }


def dzielenie_z_reszta():
    dzielnik = random.randint(3, 12)
    iloraz = random.randint(4, 25)
    reszta = random.randint(1, dzielnik - 1)
    dzielna = iloraz * dzielnik + reszta
    return {
        "temat": "Dzielenie z resztą",
        "polecenie": "Wykonaj dzielenie z resztą:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz} \\text{{ r. }} {reszta}",
    }


def kolejnosc_dzialan():
    tryb = random.choice(["nawias", "mnozenie_przed_dodawaniem", "dzielenie_przed_odejmowaniem"])
    if tryb == "nawias":
        a = random.randint(2, 12)
        b = random.randint(3, 15)
        c = random.randint(2, 9)
        wynik = (a + b) * c
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz pamiętając o kolejności działań:",
            "tresc_latex": f"({a} + {b}) \\cdot {c} =",
            "odpowiedz_latex": f"{wynik}",
        }
    if tryb == "mnozenie_przed_dodawaniem":
        a = random.randint(10, 60)
        b = random.randint(3, 12)
        c = random.randint(2, 9)
        wynik = a + b * c
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz pamiętając o kolejności działań:",
            "tresc_latex": f"{a} + {b} \\cdot {c} =",
            "odpowiedz_latex": f"{wynik}",
        }
    dzielnik = random.randint(2, 8)
    iloraz = random.randint(4, 15)
    dzielna = dzielnik * iloraz
    odejmik = random.randint(2, min(20, iloraz - 1))
    wynik = dzielna // dzielnik - odejmik
    return {
        "temat": "Kolejność wykonywania działań",
        "polecenie": "Oblicz pamiętając o kolejności działań:",
        "tresc_latex": f"{dzielna} : {dzielnik} - {odejmik} =",
        "odpowiedz_latex": f"{wynik}",
    }


GENERATORY = {
    "Dodawanie i odejmowanie": dodawanie_i_odejmowanie,
    "Mnożenie i dzielenie w pamięci": mnozenie_i_dzielenie_w_pamieci,
    "Dzielenie z resztą": dzielenie_z_reszta,
    "Kolejność wykonywania działań": kolejnosc_dzialan,
}
