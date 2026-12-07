"""Klasa 6, dział: Pola wielokątów (równoległobok, romb, trójkąt, trapez, jednostki pola)."""
import random
from decimal import Decimal
from fractions import Fraction

from .wspolne import licz, j


def _dl(polowki: bool = False) -> Fraction:
    """Długość boku: liczba naturalna (a przy `polowki` czasem z połówką)."""
    if polowki and random.random() < 0.3:
        return Fraction(random.randint(5, 49), 2)
    return Fraction(random.randint(2, 24))


def _jed():
    return random.choice(["cm", "dm", "m"])


def pole_rombu_lub_rownolegloboku():
    a, h, jed = _dl(True), _dl(True), _jed()
    wariant = random.choice(["rownoleglobok", "romb_wys", "romb_przekatne"])
    if wariant == "rownoleglobok":
        return {"temat": "Pole równoległoboku i rombu",
                "polecenie": "Oblicz pole równoległoboku o boku a i wysokości h opuszczonej na ten bok:",
                "tresc_latex": f"a = {licz(a)}{j(jed)}, \\quad h = {licz(h)}{j(jed)}",
                "odpowiedz_latex": f"{licz(a * h)}{j(jed, 2)}"}
    if wariant == "romb_wys":
        return {"temat": "Pole równoległoboku i rombu",
                "polecenie": "Oblicz pole rombu o boku a i wysokości h:",
                "tresc_latex": f"a = {licz(a)}{j(jed)}, \\quad h = {licz(h)}{j(jed)}",
                "odpowiedz_latex": f"{licz(a * h)}{j(jed, 2)}"}
    e, f = random.randint(2, 20), random.randint(2, 20)
    return {"temat": "Pole równoległoboku i rombu",
            "polecenie": "Oblicz pole rombu o przekątnych e i f:",
            "tresc_latex": f"e = {e}{j(jed)}, \\quad f = {f}{j(jed)}",
            "odpowiedz_latex": f"{licz(Fraction(e * f, 2))}{j(jed, 2)}"}


def pole_trojkata():
    a, h, jed = random.randint(3, 24), random.randint(2, 20), _jed()
    return {"temat": "Pole trójkąta",
            "polecenie": "Oblicz pole trójkąta o podstawie a i wysokości h opuszczonej na tę podstawę:",
            "tresc_latex": f"a = {a}{j(jed)}, \\quad h = {h}{j(jed)}",
            "odpowiedz_latex": f"{licz(Fraction(a * h, 2))}{j(jed, 2)}"}


def pole_trapezu():
    a, b, h, jed = random.randint(3, 20), random.randint(2, 18), random.randint(2, 15), _jed()
    a, b = max(a, b), min(a, b)
    if a == b:
        a += 2
    return {"temat": "Pole trapezu",
            "polecenie": "Oblicz pole trapezu o podstawach a i b oraz wysokości h:",
            "tresc_latex": f"a = {a}{j(jed)}, \\quad b = {b}{j(jed)}, \\quad h = {h}{j(jed)}",
            "odpowiedz_latex": f"{licz(Fraction((a + b) * h, 2))}{j(jed, 2)}"}


def brakujacy_wymiar():
    jed = _jed()
    wariant = random.choice(["rownoleglobok", "trojkat", "trapez"])
    if wariant == "rownoleglobok":
        a, h = random.randint(3, 25), random.randint(2, 18)
        return {"temat": "Brakujący wymiar figury",
                "polecenie": "Oblicz wysokość równoległoboku o danym polu i boku, na który opuszczono wysokość:",
                "tresc_latex": f"P = {a * h}{j(jed, 2)}, \\quad a = {a}{j(jed)}, \\quad h = \\dots",
                "odpowiedz_latex": f"{h}{j(jed)}"}
    if wariant == "trojkat":
        a = random.randint(3, 24)
        h = random.randint(2, 20)
        if a * h % 2:
            h += 1
        return {"temat": "Brakujący wymiar figury",
                "polecenie": "Oblicz wysokość trójkąta o danym polu i podstawie:",
                "tresc_latex": f"P = {a * h // 2}{j(jed, 2)}, \\quad a = {a}{j(jed)}, \\quad h = \\dots",
                "odpowiedz_latex": f"{h}{j(jed)}"}
    a, b = random.randint(5, 20), random.randint(2, 12)
    h = random.randint(2, 12)
    if (a + b) * h % 2:
        h += 1
    return {"temat": "Brakujący wymiar figury",
            "polecenie": "Oblicz wysokość trapezu o danym polu i podstawach:",
            "tresc_latex": f"P = {(a + b) * h // 2}{j(jed, 2)}, \\quad a = {a}{j(jed)}, \\quad b = {b}{j(jed)}, \\quad h = \\dots",
            "odpowiedz_latex": f"{h}{j(jed)}"}


_POLA = [("m²", "dm²", 100), ("dm²", "cm²", 100), ("m²", "cm²", 10000), ("a", "m²", 100), ("ha", "a", 100),
         ("ha", "m²", 10000), ("km²", "ha", 100)]


def _jedn_pola(nazwa: str) -> str:
    """cm² -> \\text{ cm}^2 (w trybie matematycznym)."""
    return j(nazwa.rstrip("²"), 2) if nazwa.endswith("²") else j(nazwa)


def jednostki_pola():
    duza, mala, f = random.choice(_POLA)
    if random.choice([True, False]):
        x = random.choice([Decimal(random.randint(2, 99)), Decimal(random.randint(11, 999)) / 10,
                           Decimal(random.randint(101, 999)) / 100])
        return {"temat": "Jednostki pola", "polecenie": "Zamień jednostki pola:",
                "tresc_latex": f"{licz(x)}{_jedn_pola(duza)} = \\dots{_jedn_pola(mala)}",
                "odpowiedz_latex": f"{licz(x * f)}{_jedn_pola(mala)}"}
    x = Decimal(random.randint(11, 9999))
    return {"temat": "Jednostki pola", "polecenie": "Zamień jednostki pola:",
            "tresc_latex": f"{licz(x)}{_jedn_pola(mala)} = \\dots{_jedn_pola(duza)}",
            "odpowiedz_latex": f"{licz(x / f)}{_jedn_pola(duza)}"}


def pole_figury_zlozonej():
    a, b, h = random.randint(8, 30), random.randint(4, 20), random.randint(2, 14)
    if b * h % 2:
        h += 1
    return {
        "temat": "Pole figury złożonej",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [
            f"\\text{{Działka ma kształt prostokąta o bokach {a} m i {b} m, do którego dołączono trójkąt}}",
            f"\\text{{o podstawie {b} m i wysokości {h} m. Oblicz pole całej działki.}}",
        ],
        "odpowiedz_latex": f"{a * b + b * h // 2}{j('m', 2)}",
    }


GENERATORY = {
    "Pole równoległoboku i rombu": pole_rombu_lub_rownolegloboku,
    "Pole trójkąta": pole_trojkata,
    "Pole trapezu": pole_trapezu,
    "Brakujący wymiar figury": brakujacy_wymiar,
    "Pole figury złożonej": pole_figury_zlozonej,
    "Jednostki pola": jednostki_pola,
}
