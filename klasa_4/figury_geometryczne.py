import random

from rozwiazania import roz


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
            "rozwiazanie": roz(
                "Obwód to suma długości wszystkich boków. Prostokąt ma dwa boki długości $a$ i dwa boki długości $b$, "
                "więc $O = 2 \\cdot (a + b)$.",
                "O = 2 \\cdot (a + b)",
                f"a + b = {a} + {b} = {a + b}",
                f"O = 2 \\cdot {a + b}\\text{{ {jednostka}}} = {obwod}\\text{{ {jednostka}}}",
            ),
        }
    a = random.randint(4, 30)
    jednostka = random.choice(["cm", "m", "mm"])
    return {
        "temat": "Obwody prostokąta i kwadratu",
        "polecenie": "Oblicz obwód kwadratu o podanym boku:",
        "tresc_latex": f"a = {a}\\text{{ {jednostka}}}",
        "odpowiedz_latex": f"{4 * a}\\text{{ {jednostka}}}",
        "rozwiazanie": roz(
            "Kwadrat ma cztery jednakowe boki, więc obwód to cztery razy długość boku: $O = 4 \\cdot a$.",
            "O = 4 \\cdot a",
            f"O = 4 \\cdot {a}\\text{{ {jednostka}}} = {4 * a}\\text{{ {jednostka}}}",
        ),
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
            "rozwiazanie": roz(
                "Pamiętamy, że $1\\text{ cm} = 10\\text{ mm}$. Zamieniamy większą jednostkę na mniejszą, "
                "więc liczbę mnożymy przez 10.",
                "1\\text{ cm} = 10\\text{ mm}",
                f"{cm} \\cdot 10 = {cm * 10}",
                f"{cm}\\text{{ cm}} = {cm * 10}\\text{{ mm}}",
            ),
        }
    if tryb == "m_na_cm":
        m = random.randint(2, 25)
        return {
            "temat": "Jednostki długości",
            "polecenie": "Zamień jednostkę długości:",
            "tresc_latex": f"{m}\\text{{ m}} = \\dots\\text{{ cm}}",
            "odpowiedz_latex": f"{m * 100}\\text{{ cm}}",
            "rozwiazanie": roz(
                "Pamiętamy, że $1\\text{ m} = 100\\text{ cm}$. Zamieniamy większą jednostkę na mniejszą, "
                "więc liczbę mnożymy przez 100.",
                "1\\text{ m} = 100\\text{ cm}",
                f"{m} \\cdot 100 = {m * 100}",
                f"{m}\\text{{ m}} = {m * 100}\\text{{ cm}}",
            ),
        }
    if tryb == "km_na_m":
        km = random.randint(2, 18)
        return {
            "temat": "Jednostki długości",
            "polecenie": "Zamień jednostkę długości:",
            "tresc_latex": f"{km}\\text{{ km}} = \\dots\\text{{ m}}",
            "odpowiedz_latex": f"{km * 1000}\\text{{ m}}",
            "rozwiazanie": roz(
                "Pamiętamy, że $1\\text{ km} = 1000\\text{ m}$. Zamieniamy większą jednostkę na mniejszą, "
                "więc liczbę mnożymy przez 1000.",
                "1\\text{ km} = 1000\\text{ m}",
                f"{km} \\cdot 1000 = {km * 1000}",
                f"{km}\\text{{ km}} = {km * 1000}\\text{{ m}}",
            ),
        }
    m = random.randint(1, 12)
    return {
        "temat": "Jednostki długości",
        "polecenie": "Zamień jednostkę długości:",
        "tresc_latex": f"{m * 100}\\text{{ cm}} = \\dots\\text{{ m}}",
        "odpowiedz_latex": f"{m}\\text{{ m}}",
        "rozwiazanie": roz(
            "Pamiętamy, że $1\\text{ m} = 100\\text{ cm}$. Zamieniamy mniejszą jednostkę na większą, "
            "więc liczbę dzielimy przez 100.",
            "1\\text{ m} = 100\\text{ cm}",
            f"{m * 100} : 100 = {m}",
            f"{m * 100}\\text{{ cm}} = {m}\\text{{ m}}",
        ),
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
        "rozwiazanie": roz(
            "Suma miar kątów w każdym trójkącie wynosi $180^\\circ$. Dodajemy dwa znane kąty "
            "i odejmujemy ich sumę od $180^\\circ$.",
            "\\alpha + \\beta + \\gamma = 180^\\circ",
            f"\\alpha + \\beta = {k1}^\\circ + {k2}^\\circ = {k1 + k2}^\\circ",
            f"\\gamma = 180^\\circ - {k1 + k2}^\\circ = {k3}^\\circ",
        ),
    }


GENERATORY = {
    "Obwody prostokąta i kwadratu": obwod_prostokata_i_kwadratu,
    "Jednostki długości": zamiana_jednostek_dlugosci,
    "Kąty w trójkącie": brakujacy_kat_w_trojkacie,
}
