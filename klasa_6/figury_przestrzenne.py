"""Klasa 6, dział: Figury przestrzenne (graniastosłupy, ostrosłupy, prostopadłościan, objętość)."""
import random
from decimal import Decimal
from fractions import Fraction

from .wspolne import licz, j

_PODSTAWY = {3: "trójkąt", 4: "czworokąt", 5: "pięciokąt", 6: "sześciokąt", 7: "siedmiokąt", 8: "ośmiokąt"}


def elementy_bryl():
    n = random.choice(list(_PODSTAWY))
    p = _PODSTAWY[n]
    wariant = random.choice([
        ("graniastosłup", "wierzchołków", 2 * n), ("graniastosłup", "krawędzi", 3 * n),
        ("graniastosłup", "ścian", n + 2), ("graniastosłup", "ścian bocznych", n),
        ("ostrosłup", "wierzchołków", n + 1), ("ostrosłup", "krawędzi", 2 * n),
        ("ostrosłup", "ścian", n + 1), ("ostrosłup", "ścian bocznych", n),
    ])
    bryla, co, wynik = wariant
    return {
        "temat": "Elementy graniastosłupów i ostrosłupów",
        "polecenie": "Odpowiedz na pytanie:",
        "tresc_linie": [f"\\text{{Ile {co} ma {bryla}, którego podstawą jest {p}?}}"],
        "odpowiedz_latex": f"{wynik}",
    }


def suma_dlugosci_krawedzi():
    jed = random.choice(["cm", "dm", "m"])
    if random.choice([True, False]):
        a, b, c = (random.randint(2, 20) for _ in range(3))
        return {"temat": "Suma długości krawędzi", "polecenie": "Oblicz sumę długości wszystkich krawędzi prostopadłościanu o wymiarach:",
                "tresc_latex": f"{a}{j(jed)}, \\quad {b}{j(jed)}, \\quad {c}{j(jed)}",
                "odpowiedz_latex": f"{4 * (a + b + c)}{j(jed)}"}
    a = random.randint(2, 25)
    return {"temat": "Suma długości krawędzi", "polecenie": "Oblicz sumę długości wszystkich krawędzi sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}{j(jed)}",
            "odpowiedz_latex": f"{12 * a}{j(jed)}"}


def pole_powierzchni_prostopadloscianu():
    jed = random.choice(["cm", "dm", "m"])
    if random.choice([True, False]):
        a, b, c = (random.randint(2, 15) for _ in range(3))
        return {"temat": "Pole powierzchni prostopadłościanu i sześcianu",
                "polecenie": "Oblicz pole powierzchni całkowitej prostopadłościanu o wymiarach:",
                "tresc_latex": f"{a}{j(jed)}, \\quad {b}{j(jed)}, \\quad {c}{j(jed)}",
                "odpowiedz_latex": f"{2 * (a * b + b * c + a * c)}{j(jed, 2)}"}
    a = random.randint(2, 15)
    return {"temat": "Pole powierzchni prostopadłościanu i sześcianu",
            "polecenie": "Oblicz pole powierzchni całkowitej sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}{j(jed)}",
            "odpowiedz_latex": f"{6 * a * a}{j(jed, 2)}"}


def objetosc_prostopadloscianu():
    jed = random.choice(["cm", "dm", "m"])
    if random.choice([True, False]):
        a, b, c = (random.randint(2, 15) for _ in range(3))
        return {"temat": "Objętość prostopadłościanu i sześcianu",
                "polecenie": "Oblicz objętość prostopadłościanu o wymiarach:",
                "tresc_latex": f"{a}{j(jed)}, \\quad {b}{j(jed)}, \\quad {c}{j(jed)}",
                "odpowiedz_latex": f"{licz(a * b * c)}{j(jed, 3)}"}
    a = random.randint(2, 12)
    return {"temat": "Objętość prostopadłościanu i sześcianu",
            "polecenie": "Oblicz objętość sześcianu o krawędzi:",
            "tresc_latex": f"a = {a}{j(jed)}",
            "odpowiedz_latex": f"{licz(a ** 3)}{j(jed, 3)}"}


_OBJETOSCI = [("m³", "dm³", 1000), ("dm³", "cm³", 1000), ("l", "ml", 1000), ("dm³", "l", 1), ("cm³", "ml", 1),
              ("m³", "l", 1000)]


def _jo(nazwa: str) -> str:
    return j(nazwa[:-1], 3) if nazwa.endswith("³") else j(nazwa)


def jednostki_objetosci():
    duza, mala, f = random.choice(_OBJETOSCI)
    if random.choice([True, False]):
        x = random.choice([Decimal(random.randint(2, 99)), Decimal(random.randint(11, 999)) / 10,
                           Decimal(random.randint(101, 999)) / 100])
        return {"temat": "Jednostki objętości", "polecenie": "Zamień jednostki objętości:",
                "tresc_latex": f"{licz(x)}{_jo(duza)} = \\dots{_jo(mala)}",
                "odpowiedz_latex": f"{licz(x * f)}{_jo(mala)}"}
    x = Decimal(random.randint(11, 9999))
    return {"temat": "Jednostki objętości", "polecenie": "Zamień jednostki objętości:",
            "tresc_latex": f"{licz(x)}{_jo(mala)} = \\dots{_jo(duza)}",
            "odpowiedz_latex": f"{licz(x / f)}{_jo(duza)}"}


def objetosc_graniastoslupa():
    jed = random.choice(["cm", "dm", "m"])
    h = random.randint(2, 15)
    if random.choice([True, False]):
        pp = random.randint(6, 80)
        return {"temat": "Objętość graniastosłupa",
                "polecenie": "Oblicz objętość graniastosłupa o danym polu podstawy i wysokości:",
                "tresc_linie": [f"\\text{{pole podstawy: }}{pp}{j(jed, 2)}, \\quad \\text{{wysokość: }}{h}{j(jed)}"],
                "odpowiedz_latex": f"{licz(pp * h)}{j(jed, 3)}"}
    p, q = random.randint(3, 15), random.randint(3, 15)
    return {"temat": "Objętość graniastosłupa",
            "polecenie": "Podstawą graniastosłupa jest trójkąt prostokątny o przyprostokątnych p i q. Oblicz objętość graniastosłupa o wysokości H:",
            "tresc_latex": f"p = {p}{j(jed)}, \\quad q = {q}{j(jed)}, \\quad H = {h}{j(jed)}",
            "odpowiedz_latex": f"{licz(Fraction(p * q * h, 2))}{j(jed, 3)}"}


def pole_powierzchni_graniastoslupa():
    jed = random.choice(["cm", "dm", "m"])
    pp = random.randint(6, 60)
    ob = random.randint(10, 40)
    h = random.randint(2, 15)
    return {
        "temat": "Pole powierzchni graniastosłupa",
        "polecenie": "Oblicz pole powierzchni całkowitej graniastosłupa prostego:",
        "tresc_linie": [
            f"\\text{{pole podstawy: }}{pp}{j(jed, 2)}, \\quad \\text{{obwód podstawy: }}{ob}{j(jed)}, \\quad \\text{{wysokość: }}{h}{j(jed)}"
        ],
        "odpowiedz_latex": f"{2 * pp + ob * h}{j(jed, 2)}",
    }


def zadania_o_objetosci():
    wariant = random.choice(["akwarium", "poziom_wody", "wysokosc"])
    if wariant == "akwarium":
        a, b, c = random.randint(3, 10), random.randint(2, 8), random.randint(2, 8)
        return {
            "temat": "Zadania o objętości",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Akwarium ma kształt prostopadłościanu o wymiarach {a} dm, {b} dm i {c} dm.}}",
                "\\text{Ile litrów wody zmieści się w tym akwarium?}",
            ],
            "odpowiedz_latex": f"{a * b * c}{j('l')}",
        }
    if wariant == "poziom_wody":
        a, b, c = random.randint(4, 10), random.randint(3, 8), random.randint(5, 9)
        w = random.randint(2, c - 1)
        return {
            "temat": "Zadania o objętości",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Dno akwarium ma wymiary {a} dm i {b} dm, a jego wysokość to {c} dm. Woda sięga}}",
                f"\\text{{do wysokości {w} dm. Ile litrów wody jest w akwarium?}}",
            ],
            "odpowiedz_latex": f"{a * b * w}{j('l')}",
        }
    pp = random.randint(6, 40)
    h = random.randint(2, 15)
    return {
        "temat": "Zadania o objętości",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [
            f"\\text{{Objętość prostopadłościanu wynosi {pp * h} cm³, a pole jego podstawy {pp} cm².}}",
            "\\text{Oblicz wysokość tego prostopadłościanu.}",
        ],
        "odpowiedz_latex": f"{h}{j('cm')}",
    }


GENERATORY = {
    "Elementy graniastosłupów i ostrosłupów": elementy_bryl,
    "Suma długości krawędzi": suma_dlugosci_krawedzi,
    "Pole powierzchni prostopadłościanu i sześcianu": pole_powierzchni_prostopadloscianu,
    "Objętość prostopadłościanu i sześcianu": objetosc_prostopadloscianu,
    "Jednostki objętości": jednostki_objetosci,
    "Objętość graniastosłupa": objetosc_graniastoslupa,
    "Pole powierzchni graniastosłupa": pole_powierzchni_graniastoslupa,
    "Zadania o objętości": zadania_o_objetosci,
}
