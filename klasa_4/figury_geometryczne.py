import random


def obwod_prostokata_i_kwadratu():
    if random.choice([True, False]):
        a = random.randint(3, 25)
        b = random.randint(3, 25)
        jednostka = random.choice(["cm", "m", "dm"])
        obwod = 2 * (a + b)
        return {
            "temat": "Obwody prostokąta i kwadratu",
            "polecenie": "Oblicz obwód prostokąta o podanych bokach:",
            "tresc_latex": f"a = {a}\\text{{ {jednostka}}}, \\quad b = {b}\\text{{ {jednostka}}}",
            "odpowiedz_latex": f"{obwod}\\text{{ {jednostka}}}",
        }
    a = random.randint(4, 30)
    jednostka = random.choice(["cm", "m", "mm"])
    return {
        "temat": "Obwody prostokąta i kwadratu",
        "polecenie": "Oblicz obwód kwadratu o podanym boku:",
        "tresc_latex": f"a = {a}\\text{{ {jednostka}}}",
        "odpowiedz_latex": f"{4 * a}\\text{{ {jednostka}}}",
    }


def zamiana_jednostek_dlugosci():
    tryb = random.choice(["cm_na_mm", "m_na_cm", "km_na_m", "cm_na_m"])
    if tryb == "cm_na_mm":
        cm = random.randint(2, 45)
        return {
            "temat": "Jednostki długości",
            "polecenie": "Zamień jednostkę długości:",
            "tresc_latex": f"{cm}\\text{{ cm}} = \\dots\\text{{ mm}}",
            "odpowiedz_latex": f"{cm * 10}\\text{{ mm}}",
        }
    if tryb == "m_na_cm":
        m = random.randint(2, 25)
        return {
            "temat": "Jednostki długości",
            "polecenie": "Zamień jednostkę długości:",
            "tresc_latex": f"{m}\\text{{ m}} = \\dots\\text{{ cm}}",
            "odpowiedz_latex": f"{m * 100}\\text{{ cm}}",
        }
    if tryb == "km_na_m":
        km = random.randint(2, 18)
        return {
            "temat": "Jednostki długości",
            "polecenie": "Zamień jednostkę długości:",
            "tresc_latex": f"{km}\\text{{ km}} = \\dots\\text{{ m}}",
            "odpowiedz_latex": f"{km * 1000}\\text{{ m}}",
        }
    m = random.randint(1, 12)
    return {
        "temat": "Jednostki długości",
        "polecenie": "Zamień jednostkę długości:",
        "tresc_latex": f"{m * 100}\\text{{ cm}} = \\dots\\text{{ m}}",
        "odpowiedz_latex": f"{m}\\text{{ m}}",
    }


def brakujacy_kat_w_trojkacie():
    k1 = random.randint(25, 85)
    k2 = random.randint(25, 130 - k1)
    k3 = 180 - k1 - k2
    return {
        "temat": "Kąty w trójkącie",
        "polecenie": "Oblicz miarę trzeciego kąta trójkąta:",
        "tresc_latex": f"\\alpha = {k1}^\\circ, \\quad \\beta = {k2}^\\circ, \\quad \\gamma = \\dots",
        "odpowiedz_latex": f"{k3}^\\circ",
    }


GENERATORY = {
    "Obwody prostokąta i kwadratu": obwod_prostokata_i_kwadratu,
    "Jednostki długości": zamiana_jednostek_dlugosci,
    "Kąty w trójkącie": brakujacy_kat_w_trojkacie,
}
