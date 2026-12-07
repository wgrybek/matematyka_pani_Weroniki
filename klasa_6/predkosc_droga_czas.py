"""Klasa 6, dział: Prędkość, droga, czas."""
import random
from fractions import Fraction

from .wspolne import licz, j, czas_tekst


def _czas_h(minuty: int) -> str:
    """Czas w godzinach do zapisu w LaTeX-ie (np. 90 min -> 1{,}5)."""
    return licz(Fraction(minuty, 60))


def obliczanie_predkosci():
    wariant = random.choice(["kmh", "kmh", "ms", "mmin"])
    if wariant == "kmh":
        v = random.randint(4, 120)
        t = random.choice([Fraction(1), Fraction(2), Fraction(3), Fraction(4), Fraction(5), Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)])
        s = v * t
        return {"temat": "Obliczanie prędkości", "polecenie": "Oblicz prędkość:", "pelna_szerokosc": True,
                "tresc_latex": f"\\text{{droga}} = {licz(s)}{j('km')}, \\quad \\text{{czas}} = {licz(t)}{j('h')}, \\quad \\text{{prędkość}} = \\dots",
                "odpowiedz_latex": f"{v}{j('km/h')}"}
    if wariant == "ms":
        v = random.randint(2, 20)
        t = random.randint(5, 60)
        return {"temat": "Obliczanie prędkości", "polecenie": "Oblicz prędkość:", "pelna_szerokosc": True,
                "tresc_latex": f"\\text{{droga}} = {licz(v * t)}{j('m')}, \\quad \\text{{czas}} = {t}{j('s')}, \\quad \\text{{prędkość}} = \\dots",
                "odpowiedz_latex": f"{v}{j('m/s')}"}
    v = random.choice(range(20, 201, 5))
    t = random.randint(2, 30)
    return {"temat": "Obliczanie prędkości", "polecenie": "Oblicz prędkość:", "pelna_szerokosc": True,
            "tresc_latex": f"\\text{{droga}} = {licz(v * t)}{j('m')}, \\quad \\text{{czas}} = {t}{j('min')}, \\quad \\text{{prędkość}} = \\dots",
            "odpowiedz_latex": f"{v}{j('m/min')}"}


def obliczanie_drogi():
    if random.choice([True, False]):
        v = random.randint(4, 120)
        t = random.choice([Fraction(1), Fraction(2), Fraction(3), Fraction(4), Fraction(5), Fraction(1, 2), Fraction(3, 2), Fraction(5, 2), Fraction(7, 2)])
        return {"temat": "Obliczanie drogi", "polecenie": "Oblicz drogę:", "pelna_szerokosc": True,
                "tresc_latex": f"\\text{{prędkość}} = {v}{j('km/h')}, \\quad \\text{{czas}} = {licz(t)}{j('h')}, \\quad \\text{{droga}} = \\dots",
                "odpowiedz_latex": f"{licz(v * t)}{j('km')}"}
    v = random.choice(range(4, 121, 4))
    minuty = random.choice([15, 30, 45, 75, 90, 105, 150])
    s = Fraction(v * minuty, 60)
    return {"temat": "Obliczanie drogi", "polecenie": "Oblicz drogę:", "pelna_szerokosc": True,
            "tresc_latex": f"\\text{{prędkość}} = {v}{j('km/h')}, \\quad \\text{{czas}} = {minuty}{j('min')}, \\quad \\text{{droga}} = \\dots",
            "odpowiedz_latex": f"{licz(s)}{j('km')}"}


def obliczanie_czasu():
    v = random.choice(range(4, 121, 4))
    minuty = random.choice(range(15, 361, 15))
    s = Fraction(v * minuty, 60)
    return {"temat": "Obliczanie czasu", "polecenie": "Oblicz czas (podaj w godzinach i minutach):", "pelna_szerokosc": True,
            "tresc_latex": f"\\text{{droga}} = {licz(s)}{j('km')}, \\quad \\text{{prędkość}} = {v}{j('km/h')}, \\quad \\text{{czas}} = \\dots",
            "odpowiedz_latex": f"\\text{{{czas_tekst(minuty)}}}"}


def zamiana_jednostek_predkosci():
    if random.choice([True, False]):
        ms = random.choice([2, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30])
        return {"temat": "Zamiana jednostek prędkości", "polecenie": "Zamień jednostki prędkości:",
                "tresc_latex": f"{ms}{j('m/s')} = \\dots{j('km/h')}",
                "odpowiedz_latex": f"{licz(Fraction(ms * 36, 10))}{j('km/h')}"}
    kmh = random.choice([18, 36, 54, 72, 90, 108, 126, 144])
    return {"temat": "Zamiana jednostek prędkości", "polecenie": "Zamień jednostki prędkości:",
            "tresc_latex": f"{kmh}{j('km/h')} = \\dots{j('m/s')}",
            "odpowiedz_latex": f"{licz(Fraction(kmh * 10, 36))}{j('m/s')}"}


def zadanie_o_ruchu():
    wariant = random.choice(["spotkanie", "srednia", "oddalanie"])
    if wariant == "spotkanie":
        v1, v2 = random.choice([(20, 10), (15, 25), (30, 20), (40, 60), (12, 18), (45, 55), (5, 7)]), None
        v1, v2 = v1
        t = random.randint(2, 6)
        d = (v1 + v2) * t
        return {
            "temat": "Zadania o ruchu",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Odległość między miastami A i B wynosi {d} km. Jednocześnie z A do B wyjechał}}",
                f"\\text{{rowerzysta z prędkością {v1} km/h, a z B do A – drugi, z prędkością {v2} km/h.}}",
                "\\text{Po ilu godzinach się spotkają?}",
            ],
            "odpowiedz_latex": f"{t}{j('h')}",
        }
    if wariant == "srednia":
        while True:
            t1, t2 = random.randint(1, 4), random.randint(1, 4)
            if (t1 + t2) in (2, 4, 5, 8):
                break
        v1, v2 = random.randint(3, 8) * 2, random.randint(3, 8) * 2
        sr = Fraction(v1 * t1 + v2 * t2, t1 + t2)
        return {
            "temat": "Zadania o ruchu",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_linie": [
                f"\\text{{Turysta szedł przez {t1} h z prędkością {v1} km/h, a potem przez {t2} h z prędkością {v2} km/h.}}",
                "\\text{Oblicz jego średnią prędkość na całej trasie.}",
            ],
            "odpowiedz_latex": f"{licz(sr)}{j('km/h')}",
        }
    v1 = random.randint(15, 30)
    v2 = random.randint(4, 12)
    t = random.randint(2, 5)
    return {
        "temat": "Zadania o ruchu",
        "polecenie": "Rozwiąż zadanie:",
        "tresc_linie": [
            f"\\text{{Z tego samego miejsca w tym samym kierunku wyruszyli: rowerzysta (prędkość {v1} km/h)}}",
            f"\\text{{i pieszy (prędkość {v2} km/h). Jaka odległość będzie ich dzieliła po {t} h?}}",
        ],
        "odpowiedz_latex": f"{(v1 - v2) * t}{j('km')}",
    }


GENERATORY = {
    "Obliczanie prędkości": obliczanie_predkosci,
    "Obliczanie drogi": obliczanie_drogi,
    "Obliczanie czasu": obliczanie_czasu,
    "Zamiana jednostek prędkości": zamiana_jednostek_predkosci,
    "Zadania o ruchu": zadanie_o_ruchu,
}
