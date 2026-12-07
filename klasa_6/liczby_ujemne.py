"""Klasa 6, dział: Liczby dodatnie i liczby ujemne (liczby całkowite i proste ułamki dziesiętne)."""
import random
from decimal import Decimal

from .wspolne import licz


def _p(x) -> str:
    """Liczba w nawiasie, gdy jest ujemna: -4 -> (-4)."""
    return f"({licz(x)})" if x < 0 else licz(x)


def _dec1() -> Decimal:
    return Decimal(random.randint(-90, 90)) / 10


def porownywanie_liczb():
    if random.random() < 0.7:
        a, b = random.randint(-20, 20), random.randint(-20, 20)
    else:
        a, b = _dec1(), _dec1()
    znak = "<" if a < b else (">" if a > b else "=")
    return {
        "temat": "Porównywanie liczb dodatnich i ujemnych",
        "polecenie": "Wstaw znak <, > lub =:",
        "tresc_latex": f"{licz(a)} \\quad [KROK] \\quad {licz(b)}",
        "odpowiedz_latex": znak,
    }


def porzadkowanie_liczb():
    n = random.randint(4, 5)
    liczby = random.sample(range(-15, 16), n)
    return {
        "temat": "Porównywanie liczb dodatnich i ujemnych",
        "polecenie": "Zapisz liczby w kolejności od najmniejszej do największej:",
        "tresc_latex": ", \\quad ".join(licz(x) for x in liczby),
        "odpowiedz_latex": ", \\quad ".join(licz(x) for x in sorted(liczby)),
    }


def liczby_przeciwne_i_modul():
    wariant = random.choice(["przeciwna", "modul", "suma_modulow", "dwie_liczby"])
    if wariant == "przeciwna":
        a = random.choice([x for x in range(-25, 26) if x != 0])
        return {"temat": "Liczby przeciwne i wartość bezwzględna",
                "polecenie": "Podaj liczbę przeciwną do danej:",
                "tresc_latex": f"{licz(a)}",
                "odpowiedz_latex": licz(-a)}
    if wariant == "modul":
        a = random.randint(-30, 30)
        return {"temat": "Liczby przeciwne i wartość bezwzględna",
                "polecenie": "Oblicz wartość bezwzględną liczby:",
                "tresc_latex": f"|{licz(a)}| = \\dots",
                "odpowiedz_latex": licz(abs(a))}
    if wariant == "suma_modulow":
        a, b = random.randint(-20, 20), random.randint(-20, 20)
        return {"temat": "Liczby przeciwne i wartość bezwzględna",
                "polecenie": "Oblicz wartość wyrażenia:",
                "tresc_latex": f"|{licz(a)}| + |{licz(b)}| = \\dots",
                "odpowiedz_latex": licz(abs(a) + abs(b))}
    a = random.randint(1, 30)
    return {"temat": "Liczby przeciwne i wartość bezwzględna",
            "polecenie": "Podaj wszystkie liczby, których wartość bezwzględna jest równa podanej liczbie:",
            "tresc_latex": f"{a}",
            "odpowiedz_latex": f"{-a}\\text{{ i }}{a}"}


def dodawanie_i_odejmowanie():
    if random.random() < 0.3:
        a, b = _dec1(), _dec1()
    else:
        a, b = random.randint(-20, 20), random.randint(-20, 20)
    if random.choice([True, False]):
        return {"temat": "Dodawanie i odejmowanie liczb dodatnich i ujemnych",
                "polecenie": "Oblicz:",
                "tresc_latex": f"{_p(a)} + {_p(b)} = \\dots",
                "odpowiedz_latex": licz(a + b)}
    return {"temat": "Dodawanie i odejmowanie liczb dodatnich i ujemnych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_p(a)} - {_p(b)} = \\dots",
            "odpowiedz_latex": licz(a - b)}


def mnozenie_i_dzielenie():
    a = random.choice([x for x in range(-12, 13) if abs(x) >= 2])
    b = random.choice([x for x in range(-12, 13) if abs(x) >= 2])
    if random.choice([True, False]):
        return {"temat": "Mnożenie i dzielenie liczb dodatnich i ujemnych",
                "polecenie": "Oblicz:",
                "tresc_latex": f"{_p(a)} \\cdot {_p(b)} = \\dots",
                "odpowiedz_latex": licz(a * b)}
    return {"temat": "Mnożenie i dzielenie liczb dodatnich i ujemnych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_p(a * b)} : {_p(b)} = \\dots",
            "odpowiedz_latex": licz(a)}


def kolejnosc_dzialan():
    a, b, c = (random.choice([x for x in range(-9, 10) if x != 0]) for _ in range(3))
    wariant = random.choice(["a+b*c", "(a-b)*c", "a*b-c", "(b*c):b+a", "a-b*c"])
    if wariant == "a+b*c":
        tresc, wynik = f"{_p(a)} + {_p(b)} \\cdot {_p(c)}", a + b * c
    elif wariant == "(a-b)*c":
        tresc, wynik = f"({_p(a)} - {_p(b)}) \\cdot {_p(c)}", (a - b) * c
    elif wariant == "a*b-c":
        tresc, wynik = f"{_p(a)} \\cdot {_p(b)} - {_p(c)}", a * b - c
    elif wariant == "(b*c):b+a":
        tresc, wynik = f"{_p(b * c)} : {_p(b)} + {_p(a)}", c + a
    else:
        tresc, wynik = f"{_p(a)} - {_p(b)} \\cdot {_p(c)}", a - b * c
    return {"temat": "Kolejność działań na liczbach dodatnich i ujemnych",
            "polecenie": "Oblicz, pamiętając o kolejności działań:",
            "tresc_latex": f"{tresc} = \\dots",
            "odpowiedz_latex": licz(wynik)}


def temperatura():
    wariant = random.choice(["wzrost", "spadek", "roznica"])
    if wariant == "roznica":
        niska = random.randint(-20, -1)
        wysoka = random.randint(1, 18)
        return {
            "temat": "Zadania o temperaturze",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Najniższa temperatura w ciągu doby wynosiła {niska}°C, a najwyższa {wysoka}°C.}}",
                "\\text{O ile stopni różniły się te temperatury?}",
            ],
            "odpowiedz_latex": f"{wysoka - niska}^\\circ\\text{{C}}",
        }
    start = random.randint(-15, 8)
    zmiana = random.randint(3, 15)
    if wariant == "wzrost":
        koniec = start + zmiana
        zdanie = f"\\text{{O godzinie 6.00 temperatura wynosiła {start}°C, a do południa wzrosła o {zmiana}°C.}}"
    else:
        koniec = start - zmiana
        zdanie = f"\\text{{O godzinie 6.00 temperatura wynosiła {start}°C, a do południa spadła o {zmiana}°C.}}"
    return {
        "temat": "Zadania o temperaturze",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [zdanie, "\\text{Ile wynosiła temperatura w południe?}"],
        "odpowiedz_latex": f"{koniec}^\\circ\\text{{C}}",
    }


GENERATORY = {
    "Porównywanie liczb dodatnich i ujemnych": lambda: random.choice([porownywanie_liczb, porzadkowanie_liczb])(),
    "Liczby przeciwne i wartość bezwzględna": liczby_przeciwne_i_modul,
    "Dodawanie i odejmowanie liczb dodatnich i ujemnych": dodawanie_i_odejmowanie,
    "Mnożenie i dzielenie liczb dodatnich i ujemnych": mnozenie_i_dzielenie,
    "Kolejność działań na liczbach dodatnich i ujemnych": kolejnosc_dzialan,
    "Zadania o temperaturze": temperatura,
}
