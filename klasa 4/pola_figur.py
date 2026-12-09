import random

from rozwiazania import roz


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
            "rozwiazanie": roz(
                "Pole prostokąta to iloczyn długości jego dwóch sąsiednich boków: $P = a \\cdot b$. "
                "Wynik podajemy w jednostkach kwadratowych.",
                "P = a \\cdot b",
                f"P = {a}\\text{{ {j}}} \\cdot {b}\\text{{ {j}}} = {a * b}\\text{{ {j}}}^2",
            ),
        }
    a = random.randint(2, 16)
    j = random.choice(["cm", "m", "dm"])
    return {
        "temat": "Pole prostokąta i kwadratu",
        "polecenie": "Oblicz pole kwadratu o boku:",
        "tresc_latex": f"a = {a}\\text{{ {j}}}",
        "odpowiedz_latex": f"{a * a}\\text{{ {j}}}^2",
        "rozwiazanie": roz(
            "Kwadrat ma wszystkie boki równe, więc jego pole to bok razy bok: $P = a \\cdot a = a^2$. "
            "Wynik podajemy w jednostkach kwadratowych.",
            "P = a \\cdot a",
            f"P = {a}\\text{{ {j}}} \\cdot {a}\\text{{ {j}}} = {a * a}\\text{{ {j}}}^2",
        ),
    }


def jednostki_pola():
    if random.choice([True, False]):
        cm2 = random.randint(1, 20) * 100
        return {
            "temat": "Jednostki pola",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{cm2}\\text{{ cm}}^2 = \\dots\\text{{ dm}}^2",
            "odpowiedz_latex": f"{cm2 // 100}\\text{{ dm}}^2",
            "rozwiazanie": roz(
                "Pamiętamy, że $1\\text{ dm}^2 = 100\\text{ cm}^2$. Zamieniamy mniejszą jednostkę (cm²) "
                "na większą (dm²), więc liczbę dzielimy przez 100.",
                "1\\text{ dm}^2 = 100\\text{ cm}^2",
                f"{cm2} : 100 = {cm2 // 100}",
                f"{cm2}\\text{{ cm}}^2 = {cm2 // 100}\\text{{ dm}}^2",
            ),
        }
    m2 = random.randint(1, 15)
    return {
        "temat": "Jednostki pola",
        "polecenie": "Zamień jednostkę pola:",
        "tresc_latex": f"{m2}\\text{{ m}}^2 = \\dots\\text{{ dm}}^2",
        "odpowiedz_latex": f"{m2 * 100}\\text{{ dm}}^2",
        "rozwiazanie": roz(
            "Pamiętamy, że $1\\text{ m}^2 = 100\\text{ dm}^2$. Zamieniamy większą jednostkę (m²) "
            "na mniejszą (dm²), więc liczbę mnożymy przez 100.",
            "1\\text{ m}^2 = 100\\text{ dm}^2",
            f"{m2} \\cdot 100 = {m2 * 100}",
            f"{m2}\\text{{ m}}^2 = {m2 * 100}\\text{{ dm}}^2",
        ),
    }


GENERATORY = {
    "Pole prostokąta i kwadratu": pole_prostokata_i_kwadratu,
    "Jednostki pola": jednostki_pola,
}
