import random


def suma_krawedzi():
    if random.choice([True, False]):
        a = random.randint(2, 12)
        return {
            "temat": "Krawędzie i ściany brył",
            "polecenie": "Oblicz łączną długość wszystkich krawędzi sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}\\text{{ cm}}",
            "odpowiedz_latex": f"{12 * a}\\text{{ cm}}",
        }
    a = random.randint(2, 10)
    b = random.randint(2, 10)
    c = random.randint(2, 10)
    suma = 4 * (a + b + c)
    return {
        "temat": "Krawędzie i ściany brył",
        "polecenie": "Oblicz łączną długość wszystkich krawędzi prostopadłościanu o wymiarach:",
        "tresc_latex": f"a = {a}\\text{{ cm}}, \\quad b = {b}\\text{{ cm}}, \\quad c = {c}\\text{{ cm}}",
        "odpowiedz_latex": f"{suma}\\text{{ cm}}",
    }


def pole_powierzchni_calkowitej():
    if random.choice([True, False]):
        a = random.randint(2, 10)
        return {
            "temat": "Pole powierzchni brył",
            "polecenie": "Oblicz pole powierzchni całkowitej sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}\\text{{ cm}}",
            "odpowiedz_latex": f"{6 * a * a}\\text{{ cm}}^2",
        }
    a = random.randint(2, 8)
    b = random.randint(2, 8)
    c = random.randint(2, 8)
    pc = 2 * (a * b + a * c + b * c)
    return {
        "temat": "Pole powierzchni brył",
        "polecenie": "Oblicz pole powierzchni całkowitej prostopadłościanu o wymiarach:",
        "tresc_latex": f"a = {a}\\text{{ cm}}, \\quad b = {b}\\text{{ cm}}, \\quad c = {c}\\text{{ cm}}",
        "odpowiedz_latex": f"{pc}\\text{{ cm}}^2",
    }


GENERATORY = {
    "Krawędzie i ściany brył": suma_krawedzi,
    "Pole powierzchni brył": pole_powierzchni_calkowitej,
}
