"""Klasa 6, dział: Wyrażenia algebraiczne i równania."""
import random
from fractions import Fraction

from .wspolne import licz, j, forma

ZMIENNE = ["x", "x", "x", "y", "a", "n"]


def _wyr(skladniki: list[tuple[int, str]]) -> str:
    """Składa wyrażenie z listy (współczynnik, zmienna); zmienna '' oznacza liczbę. Pomija zera."""
    czesci = []
    for wsp, zm in skladniki:
        if wsp == 0:
            continue
        if zm:
            cyfry = "" if abs(wsp) == 1 else str(abs(wsp))
            tekst = f"{cyfry}{zm}"
        else:
            tekst = str(abs(wsp))
        if not czesci:
            czesci.append(("-" if wsp < 0 else "") + tekst)
        else:
            czesci.append(f" {'-' if wsp < 0 else '+'} {tekst}")
    return "".join(czesci) if czesci else "0"


def _zbierz(skladniki: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Redukcja wyrazów podobnych: zmienne w kolejności pierwszego wystąpienia, liczba na końcu."""
    kolejnosc, sumy = [], {}
    for wsp, zm in skladniki:
        if zm not in sumy:
            sumy[zm] = 0
            kolejnosc.append(zm)
        sumy[zm] += wsp
    kolejnosc.sort(key=lambda z: z == "")
    return [(sumy[z], z) for z in kolejnosc]


# ------------------------------------------------------------ zapisywanie wyrażeń
def zapisywanie_wyrazen():
    z = random.choice(ZMIENNE)
    n = random.randint(2, 15)
    k = random.randint(2, 9)
    szablony = [
        (f"suma liczby {z} i {n}", f"{z} + {n}"),
        (f"liczba {z} zwiększona o {n}", f"{z} + {n}"),
        (f"liczba {z} zmniejszona o {n}", f"{z} - {n}"),
        (f"różnica liczby {n} i liczby {z}", f"{n} - {z}"),
        (f"różnica liczby {z} i liczby {n}", f"{z} - {n}"),
        (f"liczba o {n} większa od {z}", f"{z} + {n}"),
        (f"liczba o {n} mniejsza od {z}", f"{z} - {n}"),
        (f"iloczyn liczby {z} i {k}", f"{k}{z}"),
        (f"liczba {k} razy większa od {z}", f"{k}{z}"),
        (f"iloraz liczby {z} i {k}", f"{z} : {k}"),
        (f"liczba {z} podzielona przez {k}", f"{z} : {k}"),
        (f"połowa liczby {z}", f"{z} : 2"),
        (f"suma liczby {z} i jej {['dwukrotności', 'trzykrotności', 'czterokrotności', 'pięciokrotności'][k % 4]}",
         f"{z} + {[2, 3, 4, 5][k % 4]}{z}"),
        (f"Ania ma {z} lat, jej brat jest o {n} lat starszy. Ile lat ma brat?", f"{z} + {n}"),
        (f"Zeszyt kosztuje {z} zł. Ile zapłacimy za {k} takich zeszytów?", f"{k}{z}"),
        (f"W pudełku jest {z} cukierków. Ile ich będzie po dołożeniu {n} cukierków?", f"{z} + {n}"),
        (f"Bok kwadratu ma {z} cm. Ile wynosi jego obwód?", f"4{z}"),
        (f"Długość prostokąta to {z} cm, a szerokość jest o {n} cm mniejsza. Ile wynosi szerokość?", f"{z} - {n}"),
    ]
    opis, wyr = random.choice(szablony)
    return {
        "temat": "Zapisywanie wyrażeń algebraicznych",
        "polecenie": "Zapisz wyrażenie algebraiczne:",
        "tresc_linie": [f"\\text{{{opis[0].upper() + opis[1:]}}}"],
        "odpowiedz_latex": wyr,
    }


# ------------------------------------------------------------ wartość wyrażenia
def wartosc_wyrazenia():
    wariant = random.choice(["ax+b", "ax-b", "b-ax", "a(x+b)", "ax+cy", "ax-cy"])
    a, b, c = random.randint(2, 9), random.randint(1, 20), random.randint(2, 9)
    x = random.randint(-6, 12) if random.random() < 0.3 else random.randint(1, 12)
    y = random.randint(1, 9)
    if wariant == "ax+b":
        tresc, wynik, dane = f"{a}x + {b}", a * x + b, f"x = {x}"
    elif wariant == "ax-b":
        tresc, wynik, dane = f"{a}x - {b}", a * x - b, f"x = {x}"
    elif wariant == "b-ax":
        tresc, wynik, dane = f"{b} - {a}x", b - a * x, f"x = {x}"
    elif wariant == "a(x+b)":
        tresc, wynik, dane = f"{a}(x + {b})", a * (x + b), f"x = {x}"
    elif wariant == "ax+cy":
        tresc, wynik, dane = f"{a}x + {c}y", a * x + c * y, f"x = {x}, \\quad y = {y}"
    else:
        tresc, wynik, dane = f"{a}x - {c}y", a * x - c * y, f"x = {x}, \\quad y = {y}"
    return {
        "temat": "Obliczanie wartości wyrażeń algebraicznych",
        "polecenie": "Oblicz wartość wyrażenia dla podanych wartości zmiennych:",
        "tresc_latex": f"{tresc}, \\quad {dane}",
        "odpowiedz_latex": licz(wynik),
    }


# ------------------------------------------------------------ upraszczanie
def upraszczanie_wyrazen():
    wariant = random.choice(["same_x", "x_i_liczby", "x_i_liczby", "nawias", "dwie_zmienne"])
    zm = random.choice(["x", "a", "n"])
    if wariant == "same_x":
        while True:
            wsp = [random.randint(1, 9)] + [random.choice([-1, 1]) * random.randint(1, 9) for _ in range(random.randint(2, 3))]
            if sum(wsp) != 0:
                break
        zadanie = [(w, zm) for w in wsp]
    elif wariant == "x_i_liczby":
        while True:
            zadanie = [(random.randint(1, 9), zm), (random.choice([-1, 1]) * random.randint(1, 9), zm),
                       (random.randint(1, 15), ""), (random.choice([-1, 1]) * random.randint(1, 15), "")]
            random.shuffle(zadanie)
            if zadanie[0][0] > 0 and all(r[0] != 0 for r in _zbierz(zadanie)):
                break
        # po scaleniu wyrazów wynik ma być „prawdziwym” wyrażeniem
    elif wariant == "dwie_zmienne":
        while True:
            zadanie = [(random.randint(1, 9), "x"), (random.randint(1, 9), "y"),
                       (random.choice([-1, 1]) * random.randint(1, 9), "x"),
                       (random.choice([-1, 1]) * random.randint(1, 9), "y")]
            random.shuffle(zadanie)
            if zadanie[0][0] > 0 and all(r[0] != 0 for r in _zbierz(zadanie)):
                break
    else:
        a, b = random.randint(2, 6), random.randint(1, 9)
        s = random.choice([1, -1])
        c = random.randint(1, 8) * random.choice([1, -1])
        if a + c == 0:
            c += 1
        tresc = f"{a}({zm} {'+' if s > 0 else '-'} {b}) {'+' if c > 0 else '-'} {_wyr([(abs(c), zm)])}"
        return {
            "temat": "Upraszczanie wyrażeń algebraicznych",
            "polecenie": "Uprość wyrażenie:",
            "tresc_latex": f"{tresc} = \\dots",
            "odpowiedz_latex": _wyr([(a + c, zm), (a * b * s, "")]),
        }
    return {
        "temat": "Upraszczanie wyrażeń algebraicznych",
        "polecenie": "Uprość wyrażenie:",
        "tresc_latex": f"{_wyr(zadanie)} = \\dots",
        "odpowiedz_latex": _wyr(_zbierz(zadanie)),
    }


# ------------------------------------------------------------ równania
def _rownanie(var: str):
    """Zwraca (lewa strona jako tekst, funkcja liczącą lewą stronę, prawa strona, rozwiązanie).
    Rozwiązanie i prawa strona są zawsze dodatnimi liczbami naturalnymi."""
    while True:
        s = random.randint(1, 20)
        a, b = random.randint(2, 9), random.randint(1, 20)
        rodzaj = random.choice(["x+b", "x-b", "b-x", "ax", "x:a", "ax+b", "ax-b", "ax+b"])
        if rodzaj == "x+b":
            return f"{var} + {b}", (lambda v, b=b: v + b), s + b, s
        if rodzaj == "x-b":
            return f"{var} - {b}", (lambda v, b=b: v - b), s, s + b
        if rodzaj == "b-x":
            return f"{s + b} - {var}", (lambda v, c=s + b: c - v), b, s
        if rodzaj == "ax":
            return f"{a}{var}", (lambda v, a=a: a * v), a * s, s
        if rodzaj == "x:a":
            return f"{var} : {a}", (lambda v, a=a: Fraction(v, a)), s, a * s
        if rodzaj == "ax+b":
            return f"{a}{var} + {b}", (lambda v, a=a, b=b: a * v + b), a * s + b, s
        if a * s - b >= 1:
            return f"{a}{var} - {b}", (lambda v, a=a, b=b: a * v - b), a * s - b, s


def rozwiazywanie_rownan():
    var = random.choice(ZMIENNE)
    lewa, _, prawa, rozwiazanie = _rownanie(var)
    return {
        "temat": "Rozwiązywanie równań",
        "polecenie": "Rozwiąż równanie:",
        "tresc_latex": f"{lewa} = {prawa}",
        "odpowiedz_latex": f"{var} = {rozwiazanie}",
    }


def liczba_spelniajaca_rownanie():
    var = random.choice(ZMIENNE)
    lewa, f_lewa, prawa, s = _rownanie(var)
    # przy równaniu x : a = b sprawdzamy tylko wielokrotności a (wynik dzielenia ma być liczbą całkowitą)
    krok = int(lewa.split(":")[1]) if ":" in lewa else 1
    if random.choice([True, False]):
        proba = s
    else:
        proba = max(krok, s + krok * random.choice([-3, -2, -1, 1, 2, 3]))
    L = f_lewa(proba)
    spelnia = (L == prawa)
    return {
        "temat": "Liczba spełniająca równanie",
        "polecenie": "Sprawdź, czy podana liczba spełnia równanie (oblicz obie strony):",
        "tresc_latex": f"{lewa} = {prawa}, \\quad {var} = {proba}",
        "odpowiedz_latex": f"L = {licz(L)}, \\quad P = {prawa}, \\quad \\text{{{'tak' if spelnia else 'nie'}}}",
    }


def rownanie_z_tresci():
    wariant = random.choice(["dodam", "odejme", "pomnoze", "podziele", "dwa_dzialania", "zeszyty"])
    s = random.randint(2, 20)
    a, b = random.randint(2, 9), random.randint(2, 15)
    if wariant == "dodam":
        zdania, rown, wynik = f"Gdy do pewnej liczby dodam {b}, otrzymam {s + b}.", f"x + {b} = {s + b}", s
    elif wariant == "odejme":
        zdania, rown, wynik = f"Gdy od pewnej liczby odejmę {b}, otrzymam {s}.", f"x - {b} = {s}", s + b
    elif wariant == "pomnoze":
        zdania, rown, wynik = f"Gdy pewną liczbę pomnożę przez {a}, otrzymam {a * s}.", f"{a}x = {a * s}", s
    elif wariant == "podziele":
        zdania, rown, wynik = f"Gdy pewną liczbę podzielę przez {a}, otrzymam {s}.", f"x : {a} = {s}", a * s
    elif wariant == "dwa_dzialania":
        zdania, rown, wynik = (f"Gdy pewną liczbę pomnożę przez {a} i dodam {b}, otrzymam {a * s + b}.",
                               f"{a}x + {b} = {a * s + b}", s)
    else:
        cena = Fraction(random.randint(4, 24), 2)
        szt = random.randint(3, 8)
        return {
            "temat": "Równania z treści zadania",
            "polecenie": "Zapisz równanie i rozwiąż je:",
            "tresc_linie": [
                f"\\text{{Za {szt} {forma(szt, 'jednakowy zeszyt', 'jednakowe zeszyty', 'jednakowych zeszytów')} zapłacono {licz(cena * szt, latex=False)} zł.}}",
                "\\text{Ile kosztuje jeden zeszyt?}",
            ],
            "odpowiedz_latex": f"{szt}x = {licz(cena * szt)}, \\quad x = {licz(cena)}{j('zł')}",
        }
    return {
        "temat": "Równania z treści zadania",
        "polecenie": "Zapisz równanie i rozwiąż je (szukaną liczbę oznacz przez x):",
        "tresc_linie": [f"\\text{{{zdania}}}"],
        "odpowiedz_latex": f"{rown}, \\quad x = {wynik}",
    }


GENERATORY = {
    "Zapisywanie wyrażeń algebraicznych": zapisywanie_wyrazen,
    "Obliczanie wartości wyrażeń algebraicznych": wartosc_wyrazenia,
    "Upraszczanie wyrażeń algebraicznych": upraszczanie_wyrazen,
    "Liczba spełniająca równanie": liczba_spelniajaca_rownanie,
    "Rozwiązywanie równań": rozwiazywanie_rownan,
    "Równania z treści zadania": rownanie_z_tresci,
}
