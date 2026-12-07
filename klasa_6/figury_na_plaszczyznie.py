"""Klasa 6, dział: Figury na płaszczyźnie (kąty, trójkąty, czworokąty, obwody)."""
import random
from decimal import Decimal

from .wspolne import licz, j


def _k(x: int) -> str:
    """Kąt w trybie matematycznym: 65^\\circ."""
    return f"{x}^\\circ"


def rodzaj_kata():
    rodzaj = random.choice(["ostry", "ostry", "prosty", "rozwarty", "rozwarty", "półpełny", "pełny", "wklęsły"])
    miara = {
        "ostry": lambda: random.randint(1, 89),
        "prosty": lambda: 90,
        "rozwarty": lambda: random.randint(91, 179),
        "półpełny": lambda: 180,
        "pełny": lambda: 360,
        "wklęsły": lambda: random.randint(181, 359),
    }[rodzaj]()
    return {
        "temat": "Rodzaje kątów",
        "polecenie": "Podaj rodzaj kąta o danej mierze (ostry, prosty, rozwarty, półpełny, wklęsły lub pełny):",
        "tresc_latex": f"{_k(miara)}",
        "odpowiedz_latex": f"\\text{{{rodzaj}}}",
    }


def katy_przylegle_lub_wierzcholkowe():
    a = random.choice([x for x in range(20, 161) if x != 90])
    if random.choice([True, False]):
        return {
            "temat": "Kąty przyległe i wierzchołkowe",
            "polecenie": "Kąty α i β są przyległe. Oblicz miarę kąta β:",
            "tresc_latex": f"\\alpha = {_k(a)}, \\quad \\beta = \\dots",
            "odpowiedz_latex": _k(180 - a),
        }
    return {
        "temat": "Kąty przyległe i wierzchołkowe",
        "polecenie": "Kąty α i β są wierzchołkowe. Oblicz miarę kąta β:",
        "tresc_latex": f"\\alpha = {_k(a)}, \\quad \\beta = \\dots",
        "odpowiedz_latex": _k(a),
    }


def katy_przylegle_i_wierzcholkowe():
    return random.choice([katy_przylegle_lub_wierzcholkowe, dwie_proste_przecinajace_sie])()


def dwie_proste_przecinajace_sie():
    a = random.choice([x for x in range(15, 166) if x != 90])
    return {
        "temat": "Kąty przyległe i wierzchołkowe",
        "polecenie": "Dwie proste przecięły się. Jeden z czterech kątów ma podaną miarę. Oblicz miary pozostałych trzech:",
        "tresc_latex": f"{_k(a)}",
        "odpowiedz_latex": f"{_k(a)}, \\quad {_k(180 - a)}, \\quad {_k(180 - a)}",
    }


def suma_katow_trojkata():
    while True:
        a = random.randint(20, 100)
        b = random.randint(20, 100)
        c = 180 - a - b
        if c >= 15:
            break
    return {
        "temat": "Suma kątów w trójkącie",
        "polecenie": "Oblicz miarę trzeciego kąta trójkąta:",
        "tresc_latex": f"\\alpha = {_k(a)}, \\quad \\beta = {_k(b)}, \\quad \\gamma = \\dots",
        "odpowiedz_latex": _k(c),
    }


def rodzaj_trojkata():
    rodzaj = random.choice(["ostrokątny", "prostokątny", "rozwartokątny"])
    while True:
        if rodzaj == "prostokątny":
            a = random.randint(15, 75)
            katy = [90, a, 90 - a]
        elif rodzaj == "rozwartokątny":
            g = random.randint(95, 150)
            a = random.randint(10, 180 - g - 10)
            katy = [g, a, 180 - g - a]
        else:
            a = random.randint(45, 85)
            b = random.randint(45, 85)
            katy = [a, b, 180 - a - b]
            if not 30 <= katy[2] <= 85:
                continue
        break
    random.shuffle(katy)
    return {
        "temat": "Rodzaje trójkątów",
        "polecenie": "Określ rodzaj trójkąta (ostrokątny, prostokątny lub rozwartokątny) o danych kątach:",
        "tresc_latex": f"{_k(katy[0])}, \\quad {_k(katy[1])}, \\quad {_k(katy[2])}",
        "odpowiedz_latex": f"\\text{{{rodzaj}}}",
    }


def trojkat_rownoramienny():
    if random.choice([True, False]):
        g = random.choice(range(20, 141, 2))
        p = (180 - g) // 2
        return {
            "temat": "Trójkąt równoramienny",
            "polecenie": "Trójkąt jest równoramienny. Oblicz miary pozostałych kątów:",
            "tresc_latex": f"\\text{{kąt między ramionami: }}{_k(g)}",
            "odpowiedz_latex": f"\\text{{kąty przy podstawie: }}{_k(p)}\\text{{ i }}{_k(p)}",
        }
    p = random.randint(25, 80)
    return {
        "temat": "Trójkąt równoramienny",
        "polecenie": "Trójkąt jest równoramienny. Oblicz miary pozostałych kątów:",
        "tresc_latex": f"\\text{{kąt przy podstawie: }}{_k(p)}",
        "odpowiedz_latex": f"\\text{{drugi kąt przy podstawie: }}{_k(p)}\\text{{, kąt między ramionami: }}{_k(180 - 2 * p)}",
    }


def suma_katow_czworokata():
    while True:
        a, b, c = (random.randint(45, 130) for _ in range(3))
        d = 360 - a - b - c
        if 30 <= d <= 170:
            break
    return {
        "temat": "Suma kątów w czworokącie",
        "polecenie": "Oblicz miarę czwartego kąta czworokąta:",
        "tresc_latex": f"{_k(a)}, \\quad {_k(b)}, \\quad {_k(c)}, \\quad \\dots",
        "odpowiedz_latex": _k(d),
    }


def katy_rownolegloboku():
    a = random.randint(35, 85)
    return {
        "temat": "Kąty w równoległoboku",
        "polecenie": "Jeden z kątów równoległoboku jest ostry i ma podaną miarę. Oblicz pozostałe kąty:",
        "tresc_latex": f"{_k(a)}",
        "odpowiedz_latex": f"{_k(180 - a)}, \\quad {_k(a)}, \\quad {_k(180 - a)}",
    }


def promien_i_srednica():
    r = random.randint(2, 45)
    if random.choice([True, False]):
        jed = random.choice(["cm", "dm", "m"])
        return {
            "temat": "Promień i średnica okręgu",
            "polecenie": "Oblicz średnicę okręgu o promieniu:",
            "tresc_latex": f"r = {r}{j(jed)}",
            "odpowiedz_latex": f"{2 * r}{j(jed)}",
        }
    jed = random.choice(["cm", "dm", "m"])
    return {
        "temat": "Promień i średnica okręgu",
        "polecenie": "Oblicz promień okręgu o średnicy:",
        "tresc_latex": f"d = {2 * r}{j(jed)}",
        "odpowiedz_latex": f"{r}{j(jed)}",
    }


def obwody_wielokatow():
    jed = random.choice(["cm", "dm", "m"])
    wariant = random.choice(["rownoramienny", "prostokat", "romb", "rownoleglobok", "foremny", "rownoboczny"])
    if wariant == "rownoramienny":
        a = random.randint(4, 20)
        b = random.randint(2, 2 * a - 1)
        return {"temat": "Obwody wielokątów", "polecenie": "Oblicz obwód trójkąta równoramiennego o ramieniu a i podstawie b:",
                "tresc_latex": f"a = {a}{j(jed)}, \\quad b = {b}{j(jed)}",
                "odpowiedz_latex": f"{2 * a + b}{j(jed)}"}
    if wariant == "prostokat":
        a, b = random.randint(3, 25), random.randint(3, 25)
        return {"temat": "Obwody wielokątów", "polecenie": "Oblicz obwód prostokąta o bokach a i b:",
                "tresc_latex": f"a = {a}{j(jed)}, \\quad b = {b}{j(jed)}",
                "odpowiedz_latex": f"{2 * (a + b)}{j(jed)}"}
    if wariant == "romb":
        a = Decimal(random.randint(20, 150)) / 10
        return {"temat": "Obwody wielokątów", "polecenie": "Oblicz obwód rombu o boku:",
                "tresc_latex": f"a = {licz(a)}{j(jed)}",
                "odpowiedz_latex": f"{licz(4 * a)}{j(jed)}"}
    if wariant == "rownoleglobok":
        a, b = random.randint(4, 30), random.randint(3, 20)
        return {"temat": "Obwody wielokątów", "polecenie": "Oblicz obwód równoległoboku o bokach a i b:",
                "tresc_latex": f"a = {a}{j(jed)}, \\quad b = {b}{j(jed)}",
                "odpowiedz_latex": f"{2 * (a + b)}{j(jed)}"}
    if wariant == "rownoboczny":
        a = Decimal(random.randint(20, 200)) / 10
        return {"temat": "Obwody wielokątów", "polecenie": "Oblicz obwód trójkąta równobocznego o boku:",
                "tresc_latex": f"a = {licz(a)}{j(jed)}",
                "odpowiedz_latex": f"{licz(3 * a)}{j(jed)}"}
    n, nazwa = random.choice([(5, "pięciokąta"), (6, "sześciokąta"), (8, "ośmiokąta")])
    a = random.randint(2, 15)
    return {"temat": "Obwody wielokątów", "polecenie": f"Oblicz obwód {nazwa} foremnego o boku:",
            "tresc_latex": f"a = {a}{j(jed)}",
            "odpowiedz_latex": f"{n * a}{j(jed)}"}


GENERATORY = {
    "Rodzaje kątów": rodzaj_kata,
    "Kąty przyległe i wierzchołkowe": katy_przylegle_i_wierzcholkowe,
    "Suma kątów w trójkącie": suma_katow_trojkata,
    "Rodzaje trójkątów": rodzaj_trojkata,
    "Trójkąt równoramienny": trojkat_rownoramienny,
    "Suma kątów w czworokącie": suma_katow_czworokata,
    "Kąty w równoległoboku": katy_rownolegloboku,
    "Promień i średnica okręgu": promien_i_srednica,
    "Obwody wielokątów": obwody_wielokatow,
}
