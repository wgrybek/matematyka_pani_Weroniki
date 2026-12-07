"""Klasa 6, dział: Prędkość, droga, czas."""
import random
from fractions import Fraction

from .wspolne import licz, j, czas_tekst


def _czas_h(minuty: int) -> str:
    """Czas w godzinach do zapisu w LaTeX-ie (np. 90 min -> 1{,}5)."""
    return licz(Fraction(minuty, 60))


POL = "(wynik zapisz w podanej jednostce):"
_T = (Fraction(1), Fraction(2), Fraction(3), Fraction(4), Fraction(5), Fraction(1, 2), Fraction(3, 2), Fraction(5, 2))
_MINUTY = [15, 30, 45, 75, 90, 105, 150]


def _zad(temat: str, polecenie: str, linia: str, odpowiedz: str) -> dict:
    return {"temat": temat, "polecenie": polecenie, "pelna_szerokosc": True,
            "tresc_latex": linia, "odpowiedz_latex": odpowiedz}


def _d(slowo: str, wartosc: str, jedn: str) -> str:
    """„droga = 120 km” w LaTeX-u; wartosc='' daje miejsce do wpisania wyniku z jednostką."""
    return f"\\text{{{slowo}}} = {wartosc or chr(92) + 'dots'}{j(jedn)}"


def _wiersz(*czesci: str) -> str:
    return ", \\quad ".join(czesci)


def obliczanie_predkosci():
    """Jednostki: km, m, cm; h, min, s; wyniki w km/h, m/s, m/min, cm/s."""
    temat, pol = "Obliczanie prędkości", "Oblicz prędkość " + POL
    w = random.choice(["kmh", "kmh", "ms", "mmin", "cms", "kmmin", "m_min_ms"])
    if w == "kmh":
        v, t = random.randint(4, 120), random.choice(_T)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "km"), _d("czas", licz(t), "h"), _d("prędkość", "", "km/h")),
                    f"{v}{j('km/h')}")
    if w == "ms":
        v, t = random.randint(2, 20), random.randint(5, 60)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "m"), _d("czas", str(t), "s"), _d("prędkość", "", "m/s")),
                    f"{v}{j('m/s')}")
    if w == "mmin":
        v, t = random.choice(range(20, 201, 5)), random.randint(2, 30)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "m"), _d("czas", str(t), "min"), _d("prędkość", "", "m/min")),
                    f"{v}{j('m/min')}")
    if w == "cms":
        v, t = random.randint(2, 40), random.randint(3, 30)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "cm"), _d("czas", str(t), "s"), _d("prędkość", "", "cm/s")),
                    f"{v}{j('cm/s')}")
    if w == "kmmin":
        v, minuty = random.choice(range(4, 121, 4)), random.choice(_MINUTY)
        return _zad(temat, pol, _wiersz(_d("droga", licz(Fraction(v * minuty, 60)), "km"), _d("czas", str(minuty), "min"),
                                        _d("prędkość", "", "km/h")), f"{v}{j('km/h')}")
    v, t = random.randint(2, 20), random.randint(1, 8)
    return _zad(temat, pol, _wiersz(_d("droga", licz(v * 60 * t), "m"), _d("czas", str(t), "min"), _d("prędkość", "", "m/s")),
                f"{v}{j('m/s')}")


def obliczanie_drogi():
    """Prędkość i czas -> droga w km, m albo cm (czasem czas trzeba zamienić na inną jednostkę)."""
    temat, pol = "Obliczanie drogi", "Oblicz drogę " + POL
    w = random.choice(["kmh", "kmh_min", "ms", "mmin", "cms", "ms_min", "mmin_s"])
    if w == "kmh":
        v, t = random.randint(4, 120), random.choice(_T + (Fraction(7, 2),))
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "km/h"), _d("czas", licz(t), "h"), _d("droga", "", "km")),
                    f"{licz(v * t)}{j('km')}")
    if w == "kmh_min":
        v, minuty = random.choice(range(4, 121, 4)), random.choice(_MINUTY)
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "km/h"), _d("czas", str(minuty), "min"), _d("droga", "", "km")),
                    f"{licz(Fraction(v * minuty, 60))}{j('km')}")
    if w == "ms":
        v, t = random.randint(2, 20), random.randint(5, 60)
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "m/s"), _d("czas", str(t), "s"), _d("droga", "", "m")),
                    f"{licz(v * t)}{j('m')}")
    if w == "mmin":
        v, t = random.choice(range(20, 201, 5)), random.randint(2, 30)
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "m/min"), _d("czas", str(t), "min"), _d("droga", "", "m")),
                    f"{licz(v * t)}{j('m')}")
    if w == "cms":
        v, t = random.randint(2, 40), random.randint(3, 30)
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "cm/s"), _d("czas", str(t), "s"), _d("droga", "", "cm")),
                    f"{licz(v * t)}{j('cm')}")
    if w == "ms_min":
        v, t = random.randint(2, 15), random.randint(1, 8)
        return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "m/s"), _d("czas", str(t), "min"), _d("droga", "", "m")),
                    f"{licz(v * 60 * t)}{j('m')}")
    v, sek = random.choice(range(30, 181, 6)), random.choice(range(10, 121, 10))
    return _zad(temat, pol, _wiersz(_d("prędkość", str(v), "m/min"), _d("czas", str(sek), "s"), _d("droga", "", "m")),
                f"{licz(Fraction(v * sek, 60))}{j('m')}")


def obliczanie_czasu():
    """Droga i prędkość -> czas w h i min, min albo s (czasem trzeba zamienić jednostki)."""
    temat, pol = "Obliczanie czasu", "Oblicz czas " + POL
    w = random.choice(["kmh_hmin", "kmh_min", "ms", "mmin", "cms", "ms_min", "mmin_s"])
    if w == "kmh_hmin":
        v, minuty = random.choice(range(4, 121, 4)), random.choice(range(15, 361, 15))
        return _zad(temat, pol, _wiersz(_d("droga", licz(Fraction(v * minuty, 60)), "km"), _d("prędkość", str(v), "km/h"),
                                        "\\text{czas} = \\dots" + j("h") + " \\dots" + j("min")),
                    f"\\text{{{czas_tekst(minuty)}}}")
    if w == "kmh_min":
        v, minuty = random.choice(range(4, 121, 4)), random.choice(range(15, 181, 15))
        return _zad(temat, pol, _wiersz(_d("droga", licz(Fraction(v * minuty, 60)), "km"), _d("prędkość", str(v), "km/h"),
                                        _d("czas", "", "min")), f"{minuty}{j('min')}")
    if w == "ms":
        v, t = random.randint(2, 20), random.randint(5, 60)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "m"), _d("prędkość", str(v), "m/s"), _d("czas", "", "s")),
                    f"{t}{j('s')}")
    if w == "mmin":
        v, t = random.choice(range(20, 201, 5)), random.randint(2, 30)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "m"), _d("prędkość", str(v), "m/min"), _d("czas", "", "min")),
                    f"{t}{j('min')}")
    if w == "cms":
        v, t = random.randint(2, 40), random.randint(3, 30)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "cm"), _d("prędkość", str(v), "cm/s"), _d("czas", "", "s")),
                    f"{t}{j('s')}")
    if w == "ms_min":
        v, t = random.randint(2, 20), random.randint(1, 8)
        return _zad(temat, pol, _wiersz(_d("droga", licz(v * 60 * t), "m"), _d("prędkość", str(v), "m/s"), _d("czas", "", "min")),
                    f"{t}{j('min')}")
    v, t = random.choice(range(10, 101, 5)), random.randint(1, 6)
    return _zad(temat, pol, _wiersz(_d("droga", licz(v * t), "m"), _d("prędkość", str(v), "m/min"), _d("czas", "", "s")),
                f"{60 * t}{j('s')}")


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
