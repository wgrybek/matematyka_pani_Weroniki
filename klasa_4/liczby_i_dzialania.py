import random


def _rysuj_os_liczbowa(
    start_val: int,
    krok_podzialki: int,
    liczba_podzialek: int,
    idx_etykieta_1: int,
    idx_etykieta_2: int,
    idx_punkt_a: int,
) -> str:
    """Zwraca kod SVG osi liczbowej z równymi podziałkami, dwiema opisanymi wartościami i punktem A."""
    width = 310
    height = 68
    x_left = 18
    x_right = 286
    y_axis = 34
    tick_half = 6

    span = x_right - x_left
    step_px = span / max(1, liczba_podzialek)

    ticks_svg = []
    for i in range(liczba_podzialek + 1):
        x = x_left + i * step_px
        val = start_val + i * krok_podzialki
        ticks_svg.append(
            f'<line x1="{x:.1f}" y1="{y_axis - tick_half}" x2="{x:.1f}" y2="{y_axis + tick_half}" '
            f'stroke="#111827" stroke-width="1.4" />'
        )
        if i in (idx_etykieta_1, idx_etykieta_2):
            ticks_svg.append(
                f'<text x="{x:.1f}" y="{y_axis + 21}" text-anchor="middle" '
                f'font-size="13" fill="#111827" font-family="EB Garamond, Georgia, serif">{val}</text>'
            )

    x_a = x_left + idx_punkt_a * step_px
    punkt_a_svg = (
        f'<circle cx="{x_a:.1f}" cy="{y_axis}" r="4" fill="#111827" />'
        f'<text x="{x_a:.1f}" y="{y_axis - 11}" text-anchor="middle" '
        f'font-size="13" font-weight="bold" fill="#111827" font-family="EB Garamond, Georgia, serif">A</text>'
    )

    arrow_svg = (
        f'<line x1="{x_left - 8}" y1="{y_axis}" x2="{x_right + 14}" y2="{y_axis}" '
        f'stroke="#111827" stroke-width="1.5" />'
        f'<polygon points="{x_right + 18},{y_axis} {x_right + 9},{y_axis - 4.5} {x_right + 9},{y_axis + 4.5}" '
        f'fill="#111827" />'
    )

    return (
        f'<svg class="number-line-svg" viewBox="0 0 {width} {height}" '
        f'width="100%" height="{height}" xmlns="http://www.w3.org/2000/svg">'
        f'{arrow_svg}'
        f'{"".join(ticks_svg)}'
        f'{punkt_a_svg}'
        f'</svg>'
    )


def _wybierz_wariant(warianty: list[str], uzyte: set[str] | None = None) -> str:
    if uzyte is not None:
        wolne = [w for w in warianty if w not in uzyte]
        if not wolne:
            uzyte.clear()
            wolne = list(warianty)
        wybrany = random.choice(wolne)
        uzyte.add(wybrany)
        return wybrany
    return random.choice(warianty)


def _bez_powtorzen(fn, warianty: list[str]):
    uzyte: set[str] = set()

    def wrapper():
        return fn(uzyte)

    wrapper._warianty = warianty
    return wrapper


def rachunki_pamieciowe():
    tryb = random.choice(["dodawanie", "odejmowanie", "mnozenie", "dzielenie"])
    if tryb == "dodawanie":
        a = random.randint(25, 450)
        b = random.randint(25, 450)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} + {b} =",
            "odpowiedz_latex": f"{a + b}",
        }
    if tryb == "odejmowanie":
        a = random.randint(80, 650)
        b = random.randint(20, a - 10)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} - {b} =",
            "odpowiedz_latex": f"{a - b}",
        }
    if tryb == "mnozenie":
        a = random.randint(12, 85)
        b = random.randint(2, 9)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} \\cdot {b} =",
            "odpowiedz_latex": f"{a * b}",
        }
    wynik = random.randint(12, 95)
    dzielnik = random.randint(2, 9)
    return {
        "temat": "Rachunki pamięciowe",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{wynik * dzielnik} : {dzielnik} =",
        "odpowiedz_latex": f"{wynik}",
    }


def mnozenie_i_dzielenie_przez_10_100_1000():
    potega = random.choice([10, 100, 1000])
    if random.choice([True, False]):
        a = random.randint(12, 650)
        return {
            "temat": "Mnożenie i dzielenie przez 10, 100, 1000",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} \\cdot {potega} =",
            "odpowiedz_latex": f"{a * potega}",
        }
    wynik = random.randint(5, 240)
    dzielna = wynik * potega
    return {
        "temat": "Mnożenie i dzielenie przez 10, 100, 1000",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{dzielna} : {potega} =",
        "odpowiedz_latex": f"{wynik}",
    }


def o_ile_wiecej():
    a = random.randint(120, 900)
    roznica = random.randint(25, 350)
    return {
        "temat": "O ile więcej",
        "polecenie": "Oblicz liczbę o podaną wartość większą:",
        "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ więcej}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{a + roznica}",
    }


def o_ile_mniej():
    a = random.randint(250, 1200)
    roznica = random.randint(30, 220)
    return {
        "temat": "O ile mniej",
        "polecenie": "Oblicz liczbę o podaną wartość mniejszą:",
        "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ mniej}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{a - roznica}",
    }


def ile_razy_wiecej():
    a = random.randint(8, 80)
    krot = random.randint(2, 9)
    return {
        "temat": "Ile razy więcej",
        "polecenie": "Oblicz liczbę kilka razy większą:",
        "tresc_latex": f"\\text{{liczba }} {a}, \\quad {krot} \\text{{ razy więcej}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{a * krot}",
    }


def ile_razy_mniej():
    krot = random.randint(2, 9)
    wynik = random.randint(8, 90)
    a = wynik * krot
    return {
        "temat": "Ile razy mniej",
        "polecenie": "Oblicz liczbę kilka razy mniejszą:",
        "tresc_latex": f"\\text{{liczba }} {a}, \\quad {krot} \\text{{ razy mniej}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{wynik}",
    }


def kwadraty_i_szesciany():
    if random.choice([True, False]):
        a = random.randint(1, 15)
        return {
            "temat": "Kwadraty i sześciany liczb",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a}^2 =",
            "odpowiedz_latex": f"{a ** 2}",
        }
    a = random.randint(1, 10)
    return {
        "temat": "Kwadraty i sześciany liczb",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{a}^3 =",
        "odpowiedz_latex": f"{a ** 3}",
    }


def dzielenie_z_reszta():
    dzielnik = random.randint(3, 11)
    iloraz = random.randint(4, 24)
    reszta = random.randint(1, dzielnik - 1)
    dzielna = iloraz * dzielnik + reszta
    return {
        "temat": "Dzielenie z resztą",
        "polecenie": "Wykonaj dzielenie z resztą:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz} \\text{{ r. }} {reszta}",
    }


def _kolejnosc_dzialan(uzyte: set[str] | None = None):
    warianty = [
        "dod_odj",
        "mn_dz",
        "nawias_prosty",
        "mn_odj",
        "dod_mn_dod",
        "nawias_mn_dz",
        "dwa_iloczyny",
        "nawias_z_mn",
        "dwa_nawiasy",
        "potegi_roznica",
        "mn_potega_odj",
        "potega_dz_dod",
        "odj_potega_dz",
    ]
    w = _wybierz_wariant(warianty, uzyte)

    if w == "dod_odj":
        a = random.randint(25, 60)
        b = random.randint(8, a - 5)
        c = random.randint(5, 25)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a} - {b} + {c} =",
            "odpowiedz_latex": f"{a - b + c}",
        }

    if w == "mn_dz":
        dzielnik = random.randint(2, 6)
        iloraz = random.randint(4, 12)
        dzielna = dzielnik * iloraz
        mnoznik = random.randint(2, 5)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{dzielna} : {dzielnik} \\cdot {mnoznik} =",
            "odpowiedz_latex": f"{iloraz * mnoznik}",
        }

    if w == "nawias_prosty":
        if random.choice([True, False]):
            a = random.randint(10, 30)
            b = random.randint(3, a - 2)
            m = random.randint(2, 7)
            return {
                "temat": "Kolejność wykonywania działań",
                "polecenie": "Oblicz:",
                "tresc_latex": f"{m} \\cdot ({a} - {b}) =",
                "odpowiedz_latex": f"{m * (a - b)}",
            }
        dz = random.randint(2, 8)
        wynik_nawias = random.randint(6, 20)
        suma = dz * wynik_nawias
        a = random.randint(5, suma - 3)
        b = suma - a
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"({a} + {b}) : {dz} =",
            "odpowiedz_latex": f"{wynik_nawias}",
        }

    if w == "mn_odj":
        a = random.randint(2, 8)
        b = random.randint(6, 18)
        c = random.randint(3, a * b - 1)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a} \\cdot {b} - {c} =",
            "odpowiedz_latex": f"{a * b - c}",
        }

    if w == "dod_mn_dod":
        a = random.randint(20, 60)
        b = random.randint(2, 8)
        c = random.randint(2, 8)
        d = random.randint(1, 15)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a} - {b} \\cdot {c} + {d} =",
            "odpowiedz_latex": f"{a - b * c + d}",
        }

    if w == "nawias_mn_dz":
        dz = random.randint(2, 6)
        k = random.randint(2, 5)
        wynik_nawias = dz * random.randint(4, 14)
        a = random.randint(10, wynik_nawias - 5)
        b = wynik_nawias - a
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"({a} + {b}) : {dz} \\cdot {k} =",
            "odpowiedz_latex": f"{(wynik_nawias // dz) * k}",
        }

    if w == "dwa_iloczyny":
        a1, b1 = random.randint(3, 9), random.randint(3, 9)
        a2, b2 = random.randint(2, 8), random.randint(2, 8)
        p1, p2 = a1 * b1, a2 * b2
        if p1 >= p2:
            return {
                "temat": "Kolejność wykonywania działań",
                "polecenie": "Oblicz:",
                "tresc_latex": f"{a1} \\cdot {b1} - {a2} \\cdot {b2} =",
                "odpowiedz_latex": f"{p1 - p2}",
            }
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a1} \\cdot {b1} + {a2} \\cdot {b2} =",
            "odpowiedz_latex": f"{p1 + p2}",
        }

    if w == "nawias_z_mn":
        b = random.randint(2, 6)
        c = random.randint(2, 6)
        a = b * c + random.randint(4, 18)
        k = random.randint(2, 6)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{k} \\cdot ({a} - {b} \\cdot {c}) =",
            "odpowiedz_latex": f"{k * (a - b * c)}",
        }

    if w == "dwa_nawiasy":
        a = random.randint(12, 35)
        b = random.randint(3, a - 4)
        c = random.randint(2, 12)
        d = random.randint(2, 12)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"({a} - {b}) \\cdot ({c} + {d}) =",
            "odpowiedz_latex": f"{(a - b) * (c + d)}",
        }

    if w == "potegi_roznica":
        x = random.randint(3, 9)
        y = random.randint(2
