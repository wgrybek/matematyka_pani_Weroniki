import random

from rozwiazania import roz


def suma_krawedzi():
    if random.choice([True, False]):
        a = random.randint(2, 12)
        return {
            "temat": "Krawędzie i ściany brył",
            "polecenie": "Oblicz łączną długość wszystkich krawędzi sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}\\text{{ cm}}",
            "odpowiedz_latex": f"{12 * a}\\text{{ cm}}",
            "rozwiazanie": roz(
                "Sześcian ma 12 krawędzi i wszystkie są jednakowej długości, więc mnożymy długość jednej krawędzi przez 12.",
                "12 \\cdot a",
                f"12 \\cdot {a}\\text{{ cm}} = {12 * a}\\text{{ cm}}",
            ),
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
        "rozwiazanie": roz(
            "Prostopadłościan ma 12 krawędzi: po 4 krawędzie o każdej z trzech długości $a$, $b$, $c$. "
            "Dlatego dodajemy trzy długości i mnożymy sumę przez 4.",
            "4 \\cdot (a + b + c)",
            f"{a} + {b} + {c} = {a + b + c}",
            f"4 \\cdot {a + b + c}\\text{{ cm}} = {suma}\\text{{ cm}}",
        ),
    }


def pole_powierzchni_calkowitej():
    if random.choice([True, False]):
        a = random.randint(2, 10)
        return {
            "temat": "Pole powierzchni brył",
            "polecenie": "Oblicz pole powierzchni całkowitej sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}\\text{{ cm}}",
            "odpowiedz_latex": f"{6 * a * a}\\text{{ cm}}^2",
            "rozwiazanie": roz(
                "Sześcian ma 6 jednakowych ścian — kwadratów o boku $a$. Pole jednej ściany to $a \\cdot a$, "
                "a pole całej powierzchni to 6 takich pól.",
                f"\\text{{pole jednej ściany: }}{a} \\cdot {a} = {a * a}\\text{{ cm}}^2",
                f"6 \\cdot {a * a}\\text{{ cm}}^2 = {6 * a * a}\\text{{ cm}}^2",
            ),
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
        "rozwiazanie": roz(
            "Prostopadłościan ma 6 ścian — trzy pary jednakowych prostokątów. Obliczamy pola trzech różnych ścian, "
            "dodajemy je i mnożymy przez 2.",
            "P = 2 \\cdot (a \\cdot b + a \\cdot c + b \\cdot c)",
            f"a \\cdot b = {a} \\cdot {b} = {a * b}",
            f"a \\cdot c = {a} \\cdot {c} = {a * c}",
            f"b \\cdot c = {b} \\cdot {c} = {b * c}",
            f"P = 2 \\cdot ({a * b} + {a * c} + {b * c}) = 2 \\cdot {a * b + a * c + b * c} = {pc}\\text{{ cm}}^2",
        ),
    }


GENERATORY = {
    "Krawędzie i ściany brył": suma_krawedzi,
    "Pole powierzchni brył": pole_powierzchni_calkowitej,
}
