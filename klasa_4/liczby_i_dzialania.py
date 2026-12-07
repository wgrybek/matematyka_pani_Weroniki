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
        f"{arrow_svg}"
        f'{"".join(ticks_svg)}'
        f"{punkt_a_svg}"
        f"</svg>"
    )


def _losuj_unikalny(warianty: list[str], uzyte: set[str]) -> str:
    wolne = [w for w in warianty if w not in uzyte]
    if not wolne:
        uzyte.clear()
        wolne = list(warianty)
    wybrany = random.choice(wolne)
    uzyte.add(wybrany)
    return wybrany


def _forma(n: int, jedna: str, kilka: str, wiele: str) -> str:
    """Poprawna polska forma po liczebniku: 1 piłka, 2 piłki, 5 piłek, 12 piłek, 22 piłki, 101 piłek."""
    n = abs(n)
    if n == 1:
        return jedna
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return kilka
    return wiele


def _o(n: int, jedna: str, kilka: str, wiele: str) -> str:
    """Liczba razem z poprawnie odmienionym rzeczownikiem, np. _o(22, 'piłka', 'piłki', 'piłek') -> '22 piłki'."""
    return f"{n} {_forma(n, jedna, kilka, wiele)}"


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
    wariant = _losuj_unikalny(
        ["znajdz_liczbe", "o_ile_wieksza", "luka_wynik", "luka_roznica", "luka_podstawa"],
        o_ile_wiecej._uzyte,
    )
    if wariant == "znajdz_liczbe":
        roznica = random.randint(8, 150)
        podstawa = random.randint(25, 450)
        return {
            "temat": "O ile więcej",
            "polecenie": "Znajdź liczbę o podaną wartość większą:",
            "tresc_latex": f"\\text{{o {roznica} większą od {podstawa} }} \\rightarrow \\dots",
            "odpowiedz_latex": f"{podstawa + roznica}",
        }
    if wariant == "o_ile_wieksza":
        mniejsza = random.randint(25, 250)
        roznica = random.randint(8, 120)
        wieksza = mniejsza + roznica
        return {
            "temat": "O ile więcej",
            "polecenie": "Odpowiedz, o ile podana liczba jest większa:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{O ile liczba {wieksza} jest większa od liczby {mniejsza}?}}",
                "\\text{Odpowiedź: } \\dots",
            ],
            "odpowiedz_latex": f"{roznica}",
        }
    if wariant == "luka_wynik":
        podstawa = random.randint(20, 200)
        roznica = random.randint(6, 90)
        return {
            "temat": "O ile więcej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\square \\text{{ to o {roznica} więcej od {podstawa}}}",
            "odpowiedz_latex": f"{podstawa + roznica}",
        }
    if wariant == "luka_roznica":
        podstawa = random.randint(15, 150)
        roznica = random.randint(5, 70)
        wynik = podstawa + roznica
        return {
            "temat": "O ile więcej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\text{{{wynik} to o }} \\square \\text{{ więcej od {podstawa}}}",
            "odpowiedz_latex": f"{roznica}",
        }
    podstawa = random.randint(15, 150)
    roznica = random.randint(5, 70)
    wynik = podstawa + roznica
    return {
        "temat": "O ile więcej",
        "polecenie": "Uzupełnij brakującą liczbę:",
        "tresc_latex": f"\\text{{{wynik} to o {roznica} więcej od }} \\square",
        "odpowiedz_latex": f"{podstawa}",
    }


o_ile_wiecej._uzyte = set()


def o_ile_mniej():
    wariant = _losuj_unikalny(
        ["znajdz_liczbe", "o_ile_mniejsza", "luka_wynik", "luka_roznica", "luka_podstawa"],
        o_ile_mniej._uzyte,
    )
    if wariant == "znajdz_liczbe":
        roznica = random.randint(6, 120)
        podstawa = random.randint(roznica + 15, 500)
        return {
            "temat": "O ile mniej",
            "polecenie": "Znajdź liczbę o podaną wartość mniejszą:",
            "tresc_latex": f"\\text{{o {roznica} mniejszą od {podstawa} }} \\rightarrow \\dots",
            "odpowiedz_latex": f"{podstawa - roznica}",
        }
    if wariant == "o_ile_mniejsza":
        roznica = random.randint(7, 110)
        badana = random.randint(20, 220)
        wieksza = badana + roznica
        return {
            "temat": "O ile mniej",
            "polecenie": "Odpowiedz, o ile podana liczba jest mniejsza:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{O ile liczba {badana} jest mniejsza od liczby {wieksza}?}}",
                "\\text{Odpowiedź: } \\dots",
            ],
            "odpowiedz_latex": f"{roznica}",
        }
    if wariant == "luka_wynik":
        roznica = random.randint(4, 60)
        podstawa = random.randint(roznica + 10, 220)
        return {
            "temat": "O ile mniej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\square \\text{{ to o {roznica} mniej od {podstawa}}}",
            "odpowiedz_latex": f"{podstawa - roznica}",
        }
    if wariant == "luka_roznica":
        roznica = random.randint(4, 60)
        podstawa = random.randint(roznica + 10, 220)
        wynik = podstawa - roznica
        return {
            "temat": "O ile mniej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\text{{{wynik} to o }} \\square \\text{{ mniej od {podstawa}}}",
            "odpowiedz_latex": f"{roznica}",
        }
    roznica = random.randint(4, 60)
    podstawa = random.randint(roznica + 10, 220)
    wynik = podstawa - roznica
    return {
        "temat": "O ile mniej",
        "polecenie": "Uzupełnij brakującą liczbę:",
        "tresc_latex": f"\\text{{{wynik} to o {roznica} mniej od }} \\square",
        "odpowiedz_latex": f"{podstawa}",
    }


o_ile_mniej._uzyte = set()


def ile_razy_wiecej():
    wariant = _losuj_unikalny(
        ["znajdz_liczbe", "ile_razy_wieksza", "luka_wynik", "luka_krot", "luka_podstawa"],
        ile_razy_wiecej._uzyte,
    )
    if wariant == "znajdz_liczbe":
        krot = random.randint(2, 9)
        podstawa = random.randint(6, 75)
        return {
            "temat": "Ile razy więcej",
            "polecenie": "Znajdź liczbę kilka razy większą:",
            "tresc_latex": f"\\text{{{krot} razy większą od {podstawa} }} \\rightarrow \\dots",
            "odpowiedz_latex": f"{podstawa * krot}",
        }
    if wariant == "ile_razy_wieksza":
        krot = random.randint(2, 9)
        mniejsza = random.randint(5, 45)
        wieksza = mniejsza * krot
        return {
            "temat": "Ile razy więcej",
            "polecenie": "Odpowiedz, ile razy podana liczba jest większa:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Ile razy liczba {wieksza} jest większa od liczby {mniejsza}?}}",
                "\\text{Odpowiedź: } \\dots",
            ],
            "odpowiedz_latex": f"{krot}",
        }
    if wariant == "luka_wynik":
        krot = random.randint(2, 8)
        podstawa = random.randint(5, 40)
        return {
            "temat": "Ile razy więcej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\square \\text{{ to {krot} razy więcej niż {podstawa}}}",
            "odpowiedz_latex": f"{podstawa * krot}",
        }
    if wariant == "luka_krot":
        krot = random.randint(2, 8)
        podstawa = random.randint(5, 35)
        wynik = podstawa * krot
        return {
            "temat": "Ile razy więcej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\text{{{wynik} to }} \\square \\text{{ razy więcej niż {podstawa}}}",
            "odpowiedz_latex": f"{krot}",
        }
    krot = random.randint(2, 8)
    podstawa = random.randint(5, 35)
    wynik = podstawa * krot
    return {
        "temat": "Ile razy więcej",
        "polecenie": "Uzupełnij brakującą liczbę:",
        "tresc_latex": f"\\text{{{wynik} to {krot} razy więcej niż }} \\square",
        "odpowiedz_latex": f"{podstawa}",
    }


ile_razy_wiecej._uzyte = set()


def ile_razy_mniej():
    wariant = _losuj_unikalny(
        ["znajdz_liczbe", "ile_razy_mniejsza", "luka_wynik", "luka_krot", "luka_podstawa"],
        ile_razy_mniej._uzyte,
    )
    if wariant == "znajdz_liczbe":
        krot = random.randint(2, 9)
        wynik = random.randint(6, 75)
        podstawa = wynik * krot
        return {
            "temat": "Ile razy mniej",
            "polecenie": "Znajdź liczbę kilka razy mniejszą:",
            "tresc_latex": f"\\text{{{krot} razy mniejszą od {podstawa} }} \\rightarrow \\dots",
            "odpowiedz_latex": f"{wynik}",
        }
    if wariant == "ile_razy_mniejsza":
        krot = random.randint(2, 9)
        badana = random.randint(5, 45)
        wieksza = badana * krot
        return {
            "temat": "Ile razy mniej",
            "polecenie": "Odpowiedz, ile razy podana liczba jest mniejsza:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Ile razy liczba {badana} jest mniejsza od liczby {wieksza}?}}",
                "\\text{Odpowiedź: } \\dots",
            ],
            "odpowiedz_latex": f"{krot}",
        }
    if wariant == "luka_wynik":
        krot = random.randint(2, 8)
        wynik = random.randint(5, 40)
        podstawa = wynik * krot
        return {
            "temat": "Ile razy mniej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\square \\text{{ to {krot} razy mniej niż {podstawa}}}",
            "odpowiedz_latex": f"{wynik}",
        }
    if wariant == "luka_krot":
        krot = random.randint(2, 8)
        wynik = random.randint(5, 35)
        podstawa = wynik * krot
        return {
            "temat": "Ile razy mniej",
            "polecenie": "Uzupełnij brakującą liczbę:",
            "tresc_latex": f"\\text{{{wynik} to }} \\square \\text{{ razy mniej niż {podstawa}}}",
            "odpowiedz_latex": f"{krot}",
        }
    krot = random.randint(2, 8)
    wynik = random.randint(5, 35)
    podstawa = wynik * krot
    return {
        "temat": "Ile razy mniej",
        "polecenie": "Uzupełnij brakującą liczbę:",
        "tresc_latex": f"\\text{{{wynik} to {krot} razy mniej niż }} \\square",
        "odpowiedz_latex": f"{podstawa}",
    }


ile_razy_mniej._uzyte = set()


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


def kolejnosc_dzialan():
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
    w = _losuj_unikalny(warianty, kolejnosc_dzialan._uzyte)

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
        wynik_nawias = dz * random.randint(max(4, -(-15 // dz)), 14)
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
        y = random.randint(2, x - 1)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{x}^2 - {y}^2 =",
            "odpowiedz_latex": f"{x ** 2 - y ** 2}",
        }

    if w == "mn_potega_odj":
        m = random.randint(2, 6)
        b = random.randint(2, 4)
        odj = random.randint(1, m * (b**2) - 1)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{m} \\cdot {b}^2 - {odj} =",
            "odpowiedz_latex": f"{m * (b**2) - odj}",
        }

    if w == "potega_dz_dod":
        base, exp, dz = random.choice([(2, 3, 4), (2, 4, 8), (3, 2, 3), (4, 2, 8), (6, 2, 9)])
        dod = random.randint(3, 15)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{base}^{exp} : {dz} + {dod} =",
            "odpowiedz_latex": f"{(base**exp) // dz + dod}",
        }

    base, exp, dz = random.choice([(4, 3, 8), (2, 4, 4), (2, 3, 2), (3, 2, 3), (6, 2, 12)])
    iloraz = (base**exp) // dz
    pocz = iloraz + random.randint(3, 15)
    return {
        "temat": "Kolejność wykonywania działań",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{pocz} - {base}^{exp} : {dz} =",
        "odpowiedz_latex": f"{pocz - iloraz}",
    }


kolejnosc_dzialan._uzyte = set()


def os_liczbowa():
    schemat = random.choice(["krok_1", "krok_5", "krok_10", "krok_50"])
    liczba_podzialek = random.choice([6, 7, 8])

    if schemat == "krok_1":
        krok = 1
        start = random.choice([0, 1, 2, 5, 10])
    elif schemat == "krok_5":
        krok = 5
        start = random.choice([0, 5, 10, 20, 50])
    elif schemat == "krok_10":
        krok = 10
        start = random.choice([0, 10, 50, 100, 200])
    else:
        krok = 50
        start = random.choice([0, 50, 100, 200, 500])

    idx_1 = random.randint(0, 2)
    idx_2 = random.randint(idx_1 + 1, liczba_podzialek)

    mozliwe_a = [i for i in range(liczba_podzialek + 1) if i not in (idx_1, idx_2)]
    idx_a = random.choice(mozliwe_a)
    wartosc_a = start + idx_a * krok

    svg = _rysuj_os_liczbowa(
        start_val=start,
        krok_podzialki=krok,
        liczba_podzialek=liczba_podzialek,
        idx_etykieta_1=idx_1,
        idx_etykieta_2=idx_2,
        idx_punkt_a=idx_a,
    )

    return {
        "temat": "Oś liczbowa",
        "polecenie": "Odczytaj wartość punktu A na osi liczbowej:",
        "tresc_latex": "A = \\dots",
        "rysunek_svg": svg,
        "odpowiedz_latex": f"A = {wartosc_a}",
    }


def zadania_tekstowe():
    warianty = [
        "odcinki",
        "loteria",
        "pliki",
        "obnizka",
        "pudelka_pilek",
        "rzedy_krzesla",
        "rzedy_lawki",
        "rzedy_sadzonki",
        "bilety_rodzina",
        "bilety_wycieczka",
        "bilety_muzeum",
        "zuzycie_kredki",
        "zuzycie_koperty",
        "zuzycie_naklejki",
        "zuzycie_mazaki",
    ]
    w = _losuj_unikalny(warianty, zadania_tekstowe._uzyte)

    if w == "odcinki":
        razem = random.randint(120, 240)
        gotowe = random.randint(50, razem - 20)
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Zaplanowano {_o(razem, 'odcinek', 'odcinki', 'odcinków')} serialu przyrodniczego, a dotąd nakręcono już {_o(gotowe, 'odcinek', 'odcinki', 'odcinków')}.}}",
                "\\text{Ile jeszcze odcinków tego serialu musi powstać?}",
            ],
            "odpowiedz_latex": f"{razem - gotowe}",
        }

    if w == "loteria":
        cena_losu = random.choice([2, 3, 4, 5])
        ile_losow = random.randint(25, 80)
        zebrano = cena_losu * ile_losow
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Podczas szkolnej loterii jeden los kosztował {cena_losu} zł, a razem zebrano {zebrano} zł.}}",
                "\\text{Ile losów sprzedano podczas całej loterii?}",
            ],
            "odpowiedz_latex": f"{ile_losow}",
        }

    if w == "pliki":
        duzy = random.randint(60, 140)
        roznica = random.randint(12, 35)
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W pamięci komputera zapisano dwa pliki: duży zajmuje {duzy} MB, a mały o {roznica} MB mniej.}}",
                "\\text{Ile megabajtów pamięci zajmuje mniejszy plik?}",
            ],
            "odpowiedz_latex": f"{duzy - roznica}\\text{{ MB}}",
        }

    if w == "obnizka":
        cena = random.randint(80, 160)
        obnizka = random.randint(15, 45)
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Przed przeceną plecak kosztował {cena} zł, a po obniżce jego cena wynosi {cena - obnizka} zł.}}",
                "\\text{O ile złotych obniżono cenę tego plecaka?}",
            ],
            "odpowiedz_latex": f"{obnizka}\\text{{ zł}}",
        }

    if w == "pudelka_pilek":
        w_pudelku = random.choice([3, 4, 5, 6])
        ile_pilek = w_pudelku * random.randint(6, 12) + random.randint(1, w_pudelku - 1)
        potrzeba = (ile_pilek + w_pudelku - 1) // w_pudelku
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Do jednego pudełka można zapakować dokładnie {w_pudelku} {_forma(w_pudelku, 'piłkę tenisową', 'piłki tenisowe', 'piłek tenisowych')}.}}",
                f"\\text{{Ile takich pudełek potrzeba, aby zapakować {_o(ile_pilek, 'piłkę', 'piłki', 'piłek')}?}}",
            ],
            "odpowiedz_latex": f"{potrzeba}",
        }

    if w == "rzedy_krzesla":
        sztuki = random.randint(24, 65)
        w_rzadzie = random.randint(4, 9)
        pelne = sztuki // w_rzadzie
        reszta = sztuki % w_rzadzie
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na sali przygotowano {_o(sztuki, 'krzesło', 'krzesła', 'krzeseł')}, a w każdym pełnym rzędzie mieści się po {_o(w_rzadzie, 'krześle', 'krzesła', 'krzeseł')}.}}",
                "\\text{Ile pełnych rzędów uda się ułożyć i ile krzeseł zostanie?}",
            ],
            "odpowiedz_latex": f"{pelne}\\text{{ {_forma(pelne, 'rząd', 'rzędy', 'rzędów')}, reszta }}{reszta}",
        }

    if w == "rzedy_lawki":
        sztuki = random.randint(28, 70)
        w_rzadzie = random.randint(5, 9)
        pelne = sztuki // w_rzadzie
        reszta = sztuki % w_rzadzie
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W parku trzeba ustawić {_o(sztuki, 'ławkę', 'ławki', 'ławek')}. W każdym rzędzie mają stać po {w_rzadzie} ławek.}}",
                "\\text{Ile pełnych rzędów powstanie i ile ławek zostanie poza nimi?}",
            ],
            "odpowiedz_latex": f"{pelne}\\text{{ {_forma(pelne, 'rząd', 'rzędy', 'rzędów')}, reszta }}{reszta}",
        }

    if w == "rzedy_sadzonki":
        sztuki = random.randint(30, 80)
        w_rzadzie = random.randint(4, 8)
        pelne = sztuki // w_rzadzie
        reszta = sztuki % w_rzadzie
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Ogrodnik ma do posadzenia {_o(sztuki, 'sadzonkę', 'sadzonki', 'sadzonek')}, a w jednym rzędzie chce posadzić po {_o(w_rzadzie, 'sadzonkę', 'sadzonki', 'sadzonek')}.}}",
                "\\text{Ile pełnych rzędów posadzi i ile sadzonek mu zostanie?}",
            ],
            "odpowiedz_latex": f"{pelne}\\text{{ {_forma(pelne, 'rząd', 'rzędy', 'rzędów')}, reszta }}{reszta}",
        }

    if w == "bilety_rodzina":
        dorosli = random.randint(2, 6)
        cena_d = random.randint(18, 35)
        dzieci = random.randint(2, 6)
        cena_dz = random.randint(9, 20)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Rodzina kupiła {dorosli} {_forma(dorosli, 'bilet normalny', 'bilety normalne', 'biletów normalnych')} po {cena_d} zł oraz {dzieci} {_forma(dzieci, 'bilet ulgowy', 'bilety ulgowe', 'biletów ulgowych')} po {cena_dz} zł.}}",
                "\\text{Ile złotych zapłacono łącznie za wszystkie bilety?}",
            ],
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }

    if w == "bilety_wycieczka":
        dorosli = random.randint(2, 5)
        cena_d = random.randint(15, 30)
        dzieci = random.randint(8, 18)
        cena_dz = random.randint(10, 22)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na wyjazd kupiono {_o(dorosli, 'bilet', 'bilety', 'biletów')} dla opiekunów po {cena_d} zł oraz {_o(dzieci, 'bilet', 'bilety', 'biletów')} dla uczniów po {cena_dz} zł.}}",
                "\\text{Jaki jest łączny koszt zakupu wszystkich tych biletów?}",
            ],
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }

    if w == "bilety_muzeum":
        dorosli = random.randint(1, 4)
        cena_d = random.randint(20, 40)
        dzieci = random.randint(1, 5)
        cena_dz = random.randint(12, 24)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Do muzeum weszła grupa: {_o(dorosli, 'osoba dorosła', 'osoby dorosłe', 'osób dorosłych')} (bilet po {cena_d} zł) oraz {_o(dzieci, 'dziecko', 'dzieci', 'dzieci')} (bilet po {cena_dz} zł).}}",
                "\\text{Ile łącznie kosztowały bilety wstępu dla całej tej grupy?}",
            ],
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }

    if w == "zuzycie_kredki":
        ile_paczek = random.randint(4, 9)
        w_paczce = random.randint(12, 30)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(5, max(6, (razem * 3) // 4))
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W pracowni było {_o(ile_paczek, 'pudełko', 'pudełka', 'pudełek')} po {_o(w_paczce, 'kredkę', 'kredki', 'kredek')}, z których wykorzystano {_o(zuzyto, 'kredkę', 'kredki', 'kredek')}.}}",
                "\\text{Ile sztuk kredek zostało jeszcze w pracowni?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }

    if w == "zuzycie_koperty":
        ile_paczek = random.randint(3, 8)
        w_paczce = random.randint(15, 25)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(4, max(5, (razem * 3) // 4))
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W sekretariacie otwarto {_o(ile_paczek, 'paczkę', 'paczki', 'paczek')} po {_o(w_paczce, 'kopertę', 'koperty', 'kopert')}, a następnie wysłano {_o(zuzyto, 'list', 'listy', 'listów')} w tych kopertach.}}",
                "\\text{Ile czystych kopert pozostało jeszcze do wykorzystania?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }

    if w == "zuzycie_naklejki":
        ile_paczek = random.randint(4, 7)
        w_paczce = random.randint(10, 20)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(3, max(4, (razem * 3) // 4))
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Zosia miała {_o(ile_paczek, 'opakowanie', 'opakowania', 'opakowań')} po {_o(w_paczce, 'naklejkę', 'naklejki', 'naklejek')}, a na dekorację zeszytów zużyła {_o(zuzyto, 'naklejkę', 'naklejki', 'naklejek')}.}}",
                "\\text{Ile naklejek ma jeszcze Zosia?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }

    ile_paczek = random.randint(3, 6)
    w_paczce = random.randint(12, 24)
    razem = ile_paczek * w_paczce
    zuzyto = random.randint(4, max(5, (razem * 3) // 4))
    return {
        "temat": "Zadania tekstowe",
        "polecenie": "Rozwiąż zadanie tekstowe:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Na półce stało {_o(ile_paczek, 'pudełko', 'pudełka', 'pudełek')} po {_o(w_paczce, 'mazak', 'mazaki', 'mazaków')}, a uczniowie zabrali {_o(zuzyto, 'sztukę', 'sztuki', 'sztuk')}.}}",
            "\\text{Ile mazaków pozostało jeszcze w pudełkach?}",
        ],
        "odpowiedz_latex": f"{razem - zuzyto}",
    }


zadania_tekstowe._uzyte = set()


def _analiza_wzor(w: str) -> dict:
    if w == "wiek":
        roznica = random.randint(4, 15)
        za_lat = random.randint(5, 15)
        return {
            "tresc_linie": [
                f"\\text{{Krzysztof jest dzisiaj o {_o(roznica, 'rok', 'lata', 'lat')} starszy od swojej młodszej siostry Moniki.}}",
                f"\\text{{O ile lat Krzysztof będzie od niej starszy za {_o(za_lat, 'rok', 'lata', 'lat')}?}}",
            ],
            "odpowiedz_latex": f"\\text{{o {_o(roznica, 'rok', 'lata', 'lat')}}}",
        }

    if w == "kroki":
        kroki_a = random.randint(10, 15)
        kroki_j = kroki_a + random.randint(2, 5)
        if random.choice([True, False]):
            tresc_1 = (
                f"\\text{{Ania i Jurek mierzyli ten sam korytarz krokami: "
                f"Ania zrobiła {kroki_a} kroków, a Jurek {kroki_j}.}}"
            )
            odp = "\\text{Ania}"
        else:
            tresc_1 = (
                f"\\text{{Ania i Jurek mierzyli ten sam korytarz krokami: "
                f"Ania zrobiła {kroki_j} kroków, a Jurek {kroki_a}.}}"
            )
            odp = "\\text{Jurek}"
        return {
            "tresc_linie": [
                tresc_1,
                "\\text{Które z dzieci stawiało dłuższe kroki — Ania czy Jurek?}",
            ],
            "odpowiedz_latex": odp,
        }

    if w == "sztucce":
        lyzki = random.randint(14, 22)
        lyzeczki = random.randint(15, 24)
        widelce = random.randint(16, 25)
        noze = random.randint(12, 20)
        komplety = min(lyzki, lyzeczki, widelce, noze)
        return {
            "tresc_linie": [
                f"\\text{{W szufladzie przygotowano {_o(lyzki, 'łyżkę', 'łyżki', 'łyżek')}, {_o(lyzeczki, 'łyżeczkę', 'łyżeczki', 'łyżeczek')}, {_o(widelce, 'widelec', 'widelce', 'widelców')} oraz {_o(noze, 'nóż', 'noże', 'noży')}.}}",
                "\\text{Ilu osobom można podać pełny komplet składający się z tych czterech sztućców?}",
            ],
            "odpowiedz_latex": f"{komplety}",
        }

    if w == "kolejki":
        w_a = random.randint(1, 3)
        w_b = w_a + random.randint(1, 3)
        return {
            "tresc_linie": [
                "\\text{Na początku w kolejce do kasy A i do kasy B stało po tyle samo osób.}",
                f"\\text{{Z kasy A {_forma(w_a, 'odeszła', 'odeszły', 'odeszło')} {_o(w_a, 'osoba', 'osoby', 'osób')}, a z kasy B {_forma(w_b, 'odeszła', 'odeszły', 'odeszło')} {_o(w_b, 'osoba', 'osoby', 'osób')}. W której kolejce jest teraz więcej osób?}}",
            ],
            "odpowiedz_latex": "\\text{w kasie A}",
        }

    if w == "skarpetki":
        wiecej = random.randint(4, 10)
        przelozono = random.randint(1, 5)
        nowa_roznica = wiecej + 2 * przelozono
        return {
            "tresc_linie": [
                f"\\text{{W pierwszej szufladzie było o {_o(wiecej, 'parę', 'pary', 'par')} skarpetek więcej niż w drugiej.}}",
                f"\\text{{Przełożono {_o(przelozono, 'parę', 'pary', 'par')} z drugiej do pierwszej. O ile więcej par jest teraz w pierwszej szufladzie?}}",
            ],
            "odpowiedz_latex": f"\\text{{o {_o(nowa_roznica, 'parę', 'pary', 'par')}}}",
        }

    if w == "plansze":
        min_os = random.choice([2, 3])
        max_os = random.choice([5, 6])
        plansze = random.randint(2, 4)
        dzieci = max_os * plansze + random.randint(1, 3)
        return {
            "tresc_linie": [
                f"\\text{{W grę planszową Klamra mogą grać od {min_os} do {max_os} osób.}}",
                f"\\text{{Czy grupa {dzieci} dzieci może zagrać na {plansze} planszach w tę grę?}}",
            ],
            "odpowiedz_latex": f"\\text{{nie (maks. {_o(max_os * plansze, 'osoba', 'osoby', 'osób')})}}",
        }

    if w == "pieniadze":
        wiecej = random.randint(15, 35)
        wydal = random.randint(5, wiecej - 2)
        return {
            "tresc_linie": [
                f"\\text{{Kuba miał o {wiecej} zł więcej niż Adam, ale wydał {wydal} zł na blok i farby.}}",
                "\\text{Który z nich ma teraz więcej pieniędzy i o ile?}",
            ],
            "odpowiedz_latex": f"\\text{{Kuba, o {wiecej - wydal} zł więcej}}",
        }

    if w == "kasztany":
        odda = random.randint(1, 5)
        return {
            "tresc_linie": [
                "\\text{Podczas spaceru w parku Julek zebrał tyle samo kasztanów co jego siostra Nela.}",
                f"\\text{{Gdy wracali, oddał siostrze {_o(odda, 'kasztan', 'kasztany', 'kasztanów')}. O ile więcej kasztanów niż Julek ma teraz Nela?}}",
            ],
            "odpowiedz_latex": f"\\text{{o {_o(2 * odda, 'kasztan', 'kasztany', 'kasztanów')}}}",
        }

    if w == "wycieczka":
        uczniowie = random.choice([20, 24, 28])
        opiekunowie = random.randint(2, 4)
        pokoje_ucz = uczniowie // 4
        return {
            "tresc_linie": [
                f"\\text{{Klasa czwarta licząca {uczniowie} uczniów pojechała z {opiekunowie} opiekunami na wycieczkę.}}",
                "\\text{Uczniowie spali w pokojach 4-osobowych, a opiekunowie w 1-osobowych. Ile zajęto pokoi?}",
            ],
            "odpowiedz_latex": f"\\text{{{pokoje_ucz + opiekunowie} pokoi}}",
        }

    if w == "karty":
        start = random.randint(55, 85)
        podwojnych = random.randint(3, 6)
        od_janka = random.randint(2, 5)
        return {
            "tresc_linie": [
                f"\\text{{Michał miał {_o(start, 'kartę', 'karty', 'kart')}, w tym {_o(podwojnych, 'parę', 'pary', 'par')} takich samych kart; po jednej karcie z każdej pary oddał Jankowi.}}",
                f"\\text{{W zamian dostał od Janka {_o(od_janka, 'kartę', 'karty', 'kart')}. Ile kart ma teraz Michał?}}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(start - podwojnych + od_janka, 'karta', 'karty', 'kart')}}}",
        }

    if w == "kredki":
        w_pudelku = random.randint(12, 24)
        przel_1 = random.randint(2, 5)
        przel_2 = random.randint(2, 6)
        return {
            "tresc_linie": [
                f"\\text{{W trzech pudełkach (czerwonym, zielonym i niebieskim) było po {_o(w_pudelku, 'kredce', 'kredki', 'kredek')}.}}",
                f"\\text{{Przełożono {_o(przel_1, 'kredkę', 'kredki', 'kredek')} do zielonego i {przel_2} do niebieskiego. Ile jest razem kredek?}}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(3 * w_pudelku, 'kredka', 'kredki', 'kredek')}}}",
        }

    if w == "pytanie_wiek":
        roznica = random.randint(4, 10)
        return {
            "tresc_linie": [
                f"\\text{{Krzysztof ma o {_o(roznica, 'rok', 'lata', 'lat')} więcej niż Monika.}}",
                "\\text{Na które pytanie można odpowiedzieć: A) Kto jest starszy? B) Ile lat ma Krzysztof?}",
            ],
            "odpowiedz_latex": "\\text{tylko na pytanie A}",
        }

    if w == "pociag":
        wagony = random.randint(5, 9)
        miejsca = random.choice([40, 50, 60])
        return {
            "tresc_linie": [
                f"\\text{{Pociąg ma {wagony} wagonów, a w każdym jest {miejsca} miejsc siedzących.}}",
                "\\text{Ile wolnych miejsc jest teraz w pociągu?}",
            ],
            "odpowiedz_latex": "\\text{Brak informacji o zajętych miejscach. Nie ma możliwości odpowiedzi}",
        }

    if w == "ksiazki":
        polki = random.randint(3, 6)
        na_polce = random.randint(15, 28)
        przeczytane = random.randint(5, na_polce)
        return {
            "tresc_linie": [
                f"\\text{{Na regale {_forma(polki, 'znajduje się', 'znajdują się', 'znajduje się')} {_o(polki, 'półka', 'półki', 'półek')} po {_o(na_polce, 'książkę', 'książki', 'książek')}; Zosia przeczytała już {przeczytane} z nich.}}",
                "\\text{Ile książek stoi łącznie na całym regale?}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(polki * na_polce, 'książka', 'książki', 'książek')}}}",
        }

    if w == "bieg":
        czas1 = random.randint(42, 58)
        roznica = random.randint(2, 7)
        return {
            "tresc_linie": [
                f"\\text{{W biegu na 200 m Kuba miał czas {czas1} s, a Adam był o {roznica} s wolniejszy.}}",
                "\\text{Który zawodnik pobiegł szybciej i o ile sekund?}",
            ],
            "odpowiedz_latex": f"\\text{{Kuba, o {roznica} s}}",
        }

    if w == "owoce":
        jablka = random.randint(18, 36)
        gruszki = random.randint(12, 28)
        zepsute = random.randint(2, 6)
        return {
            "tresc_linie": [
                f"\\text{{W koszu było {_o(jablka, 'jabłko', 'jabłka', 'jabłek')} i {_o(gruszki, 'gruszka', 'gruszki', 'gruszek')}; uszkodzono {_o(zepsute, 'jabłko', 'jabłka', 'jabłek')}.}}",
                "\\text{Ile wszystkich owoców było na początku w koszu?}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(jablka + gruszki, 'owoc', 'owoce', 'owoców')}}}",
        }

    if w == "autobus":
        start = random.randint(14, 26)
        wsiadlo = random.randint(4, 10)
        wysiadlo = random.randint(2, start - 2)
        return {
            "tresc_linie": [
                f"\\text{{Autobus ruszył z {start} pasażerami; na przystanku {_forma(wsiadlo, 'wsiadła', 'wsiadły', 'wsiadło')} {_o(wsiadlo, 'osoba', 'osoby', 'osób')}, a {_forma(wysiadlo, 'wysiadła', 'wysiadły', 'wysiadło')} {_o(wysiadlo, 'osoba', 'osoby', 'osób')}.}}",
                "\\text{Ile osób jedzie teraz autobusem?}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(start + wsiadlo - wysiadlo, 'osoba', 'osoby', 'osób')}}}",
        }

    if w == "naklejki":
        strony = random.randint(6, 12)
        na_stronie = random.randint(4, 8)
        luzem = random.randint(3, 12)
        return {
            "tresc_linie": [
                f"\\text{{W albumie na {strony} stronach naklejono po {_o(na_stronie, 'naklejkę', 'naklejki', 'naklejek')}, a luzem {_forma(luzem, 'leży', 'leżą', 'leży')} jeszcze {_o(luzem, 'naklejka', 'naklejki', 'naklejek')}.}}",
                "\\text{Ile jest wszystkich naklejek?}",
            ],
            "odpowiedz_latex": f"\\text{{{_o(strony * na_stronie + luzem, 'naklejka', 'naklejki', 'naklejek')}}}",
        }

    if w == "skarbonki":
        roznica = random.randint(10, 30)
        wplacono = random.randint(5, 15)
        return {
            "tresc_linie": [
                f"\\text{{W pierwszej skarbonce jest o {roznica} zł więcej niż w drugiej; do obu dołożono po {wplacono} zł.}}",
                "\\text{O ile więcej jest teraz w pierwszej skarbonce?}",
            ],
            "odpowiedz_latex": f"\\text{{nadal o {roznica} zł więcej}}",
        }

    pedzle = random.randint(9, 18)
    farbki = random.randint(9, 18)
    kartki = random.randint(9, 18)
    return {
        "tresc_linie": [
            f"\\text{{Przygotowano {pedzle} pędzli, {farbki} pudełek farbek oraz {kartki} bloków rysunkowych.}}",
            "\\text{Dla ilu uczniów wystarczy pełnych zestawów (pędzel, farbki i blok)?}",
        ],
        "odpowiedz_latex": f"\\text{{{min(pedzle, farbki, kartki)} uczniów}}",
    }


def analiza_informacji():
    warianty = [
        "wiek",
        "kroki",
        "sztucce",
        "kolejki",
        "skarpetki",
        "plansze",
        "pieniadze",
        "kasztany",
        "wycieczka",
        "karty",
        "kredki",
        "pytanie_wiek",
        "pociag",
        "ksiazki",
        "bieg",
        "owoce",
        "autobus",
        "naklejki",
        "skarbonki",
        "zestawy_plastyczne",
    ]
    w = _losuj_unikalny(warianty, analiza_informacji._uzyte)
    dane = _analiza_wzor(w)
    return {
        "temat": "Analiza informacji",
        "polecenie": "Przeanalizuj informacje i odpowiedz:",
        "pelna_szerokosc": True,
        "tresc_linie": dane["tresc_linie"],
        "odpowiedz_latex": dane["odpowiedz_latex"],
    }


analiza_informacji._uzyte = set()


TEMATY_Z_ZADANIAMI_TEKSTOWYMI = {
    "Dzielenie z resztą",
    "Kolejność wykonywania działań",
    "Kwadraty i sześciany liczb",
    "O ile więcej",
    "O ile mniej",
    "Ile razy więcej",
    "Ile razy mniej",
}

_DODATKOWE_TEKSTOWE_UZYTE: dict[str, set[str]] = {
    temat: set() for temat in TEMATY_Z_ZADANIAMI_TEKSTOWYMI
}


def zadanie_tekstowe_dla_tematu(temat: str, uzyte: set[str] | None = None) -> dict | None:
    if temat not in TEMATY_Z_ZADANIAMI_TEKSTOWYMI:
        return None

    pul_uzytych = uzyte if uzyte is not None else _DODATKOWE_TEKSTOWE_UZYTE.setdefault(temat, set())

    if temat == "Dzielenie z resztą":
        w = _losuj_unikalny(
            [
                "jablka_pudelka",
                "ksiazki_polki",
                "uczniowie_druzyny",
                "sadzonki_rzedy",
                "koperty_paczki",
                "cukierki_torby",
            ],
            pul_uzytych,
        )
        if w == "jablka_pudelka":
            sztuki = random.randint(25, 75)
            w_pudelku = random.randint(4, 9)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Do pudełek pakujemy po {_o(w_pudelku, 'jabłko', 'jabłka', 'jabłek')}. Mamy {_o(sztuki, 'jabłko', 'jabłka', 'jabłek')}.}}",
                    "\\text{Ile pełnych pudełek uda się zapakować i ile jabłek zostanie?}",
                ],
                "odpowiedz_latex": f"{sztuki // w_pudelku}\\text{{ {_forma(sztuki // w_pudelku, 'pudełko', 'pudełka', 'pudełek')}, reszta }}{sztuki % w_pudelku}",
            }
        if w == "ksiazki_polki":
            ksiazki = random.randint(35, 95)
            na_polce = random.randint(6, 12)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Na jednej półce mieści się dokładnie {na_polce} książek. Do ustawienia mamy {_o(ksiazki, 'książkę', 'książki', 'książek')}.}}",
                    "\\text{Ile pełnych półek uda się zapełnić i ile książek zostanie?}",
                ],
                "odpowiedz_latex": f"{ksiazki // na_polce}\\text{{ {_forma(ksiazki // na_polce, 'półka', 'półki', 'półek')}, reszta }}{ksiazki % na_polce}",
            }
        if w == "uczniowie_druzyny":
            uczniowie = random.randint(26, 68)
            w_druzynie = random.randint(5, 8)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Na zawody przyszło {uczniowie} uczniów. Tworzymy drużyny po {w_druzynie} osób.}}",
                    "\\text{Ile powstanie pełnych drużyn i ile osób będzie rezerwowych?}",
                ],
                "odpowiedz_latex": f"{uczniowie // w_druzynie}\\text{{ {_forma(uczniowie // w_druzynie, 'drużyna', 'drużyny', 'drużyn')}, reszta }}{uczniowie % w_druzynie}",
            }
        if w == "sadzonki_rzedy":
            sztuki = random.randint(32, 84)
            w_rzedzie = random.randint(5, 9)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W ogródku szkolnym posadzono {_o(sztuki, 'krzew', 'krzewy', 'krzewów')} w rzędach po {w_rzedzie} sztuk.}}",
                    "\\text{Ile powstało pełnych rzędów i ile krzewów zostało poza nimi?}",
                ],
                "odpowiedz_latex": f"{sztuki // w_rzedzie}\\text{{ {_forma(sztuki // w_rzedzie, 'rząd', 'rzędy', 'rzędów')}, reszta }}{sztuki % w_rzedzie}",
            }
        if w == "koperty_paczki":
            sztuki = random.randint(40, 110)
            w_paczce = random.randint(6, 12)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Do wysłania przygotowano {_o(sztuki, 'zaproszenie', 'zaproszenia', 'zaproszeń')}, a w jednej paczce mieści się {w_paczce} sztuk.}}",
                    "\\text{Ile pełnych paczek można ułożyć i ile zaproszeń zostanie?}",
                ],
                "odpowiedz_latex": f"{sztuki // w_paczce}\\text{{ {_forma(sztuki // w_paczce, 'paczka', 'paczki', 'paczek')}, reszta }}{sztuki % w_paczce}",
            }
        sztuki = random.randint(30, 80)
        w_torbie = random.randint(4, 9)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Rozdzielamy {_o(sztuki, 'bułeczkę', 'bułeczki', 'bułeczek')} do torebek po {_o(w_torbie, 'sztukę', 'sztuki', 'sztuk')} w każdej.}}",
                "\\text{Ile pełnych torebek będzie i ile bułeczek zostanie?}",
            ],
            "odpowiedz_latex": f"{sztuki // w_torbie}\\text{{ {_forma(sztuki // w_torbie, 'torebka', 'torebki', 'torebek')}, reszta }}{sztuki % w_torbie}",
        }

    if temat == "Kolejność wykonywania działań":
        w = _losuj_unikalny(
            [
                "zakupy_reszta",
                "paczki_dokupione",
                "trasa_odcinki",
                "bilety_razem",
                "karton_butelki_odjete",
                "kwiaty_wazy",
            ],
            pul_uzytych,
        )
        if w == "zakupy_reszta":
            cena_zeszytu = random.randint(4, 9)
            ile_zeszytow = random.randint(2, 5)
            cena_dlugopisu = random.randint(3, 8)
            banknot = random.choice([50, 100])
            koszt = cena_zeszytu * ile_zeszytow + cena_dlugopisu
            if koszt >= banknot:
                banknot = 100
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Kupiono {_o(ile_zeszytow, 'zeszyt', 'zeszyty', 'zeszytów')} po {cena_zeszytu} zł oraz długopis za {cena_dlugopisu} zł.}}",
                    f"\\text{{Zapłacono banknotem {banknot} zł. Ile złotych reszty należy się kupującemu?}}",
                ],
                "odpowiedz_latex": f"{banknot - koszt}\\text{{ zł}}",
            }
        if w == "paczki_dokupione":
            paczki = random.randint(3, 6)
            w_paczce = random.randint(8, 15)
            luzem = random.randint(4, 12)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Na stole {_forma(paczki, 'leży', 'leżą', 'leży')} {_o(paczki, 'paczka', 'paczki', 'paczek')} po {_o(w_paczce, 'bułkę', 'bułki', 'bułek')} oraz {_o(luzem, 'bułka', 'bułki', 'bułek')} luzem.}}",
                    "\\text{Ile łącznie bułek znajduje się na stole?}",
                ],
                "odpowiedz_latex": f"{paczki * w_paczce + luzem}",
            }
        if w == "trasa_odcinki":
            dni_1 = random.randint(3, 6)
            km_1 = random.randint(6, 14)
            dni_2 = random.randint(2, 5)
            km_2 = random.randint(5, 12)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Wędrowiec szedł przez {dni_1} dni po {km_1} km dziennie, a następnie przez {dni_2} dni po {km_2} km dziennie.}}",
                    "\\text{Ile kilometrów przeszedł łącznie w ciągu tych wszystkich dni?}",
                ],
                "odpowiedz_latex": f"{dni_1 * km_1 + dni_2 * km_2}\\text{{ km}}",
            }
        if w == "bilety_razem":
            szt_1 = random.randint(2, 5)
            cena_1 = random.randint(12, 25)
            szt_2 = random.randint(2, 5)
            cena_2 = random.randint(8, 18)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Kupiono {_o(szt_1, 'bilet', 'bilety', 'biletów')} po {cena_1} zł oraz {_o(szt_2, 'bilet', 'bilety', 'biletów')} po {cena_2} zł.}}",
                    "\\text{Ile złotych zapłacono łącznie za wszystkie te bilety?}",
                ],
                "odpowiedz_latex": f"{szt_1 * cena_1 + szt_2 * cena_2}\\text{{ zł}}",
            }
        if w == "karton_butelki_odjete":
            kartonow = random.randint(3, 6)
            w_kartonie = random.randint(6, 12)
            zuzyto = random.randint(3, kartonow * w_kartonie - 2)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W magazynie było {_o(kartonow, 'karton', 'kartony', 'kartonów')} po {_o(w_kartonie, 'butelkę', 'butelki', 'butelek')} wody, a wydano {_o(zuzyto, 'butelkę', 'butelki', 'butelek')}.}}",
                    "\\text{Ile butelek wody zostało w magazynie?}",
                ],
                "odpowiedz_latex": f"{kartonow * w_kartonie - zuzyto}",
            }
        wazonow = random.randint(3, 6)
        w_wazonie = random.randint(5, 10)
        dodatkowo = random.randint(4, 12)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W sali ustawiono {_o(wazonow, 'wazon', 'wazony', 'wazonów')} po {_o(w_wazonie, 'kwiat', 'kwiaty', 'kwiatów')} w każdym oraz {_o(dodatkowo, 'kwiat', 'kwiaty', 'kwiatów')} w dzbanku.}}",
                "\\text{Ile jest wszystkich kwiatów?}",
            ],
            "odpowiedz_latex": f"{wazonow * w_wazonie + dodatkowo}",
        }

    if temat == "Kwadraty i sześciany liczb":
        w = _losuj_unikalny(
            [
                "pole_dzialki",
                "objetosc_klocka",
                "pole_kafelka",
                "objetosc_pudelka",
                "pole_chustki",
                "objetosc_kostki",
            ],
            pul_uzytych,
        )
        if w == "pole_dzialki":
            bok = random.randint(3, 12)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Działka ma kształt kwadratu o boku długości {bok} m.}}",
                    "\\text{Jakie jest pole tej działki?}",
                ],
                "odpowiedz_latex": f"{bok ** 2}\\text{{ m}}^2",
            }
        if w == "objetosc_klocka":
            krawedz = random.randint(2, 8)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Klocki mają kształt sześcianu o krawędzi długości {krawedz} cm.}}",
                    "\\text{Jaka jest objętość jednego takiego klocka?}",
                ],
                "odpowiedz_latex": f"{krawedz ** 3}\\text{{ cm}}^3",
            }
        if w == "pole_kafelka":
            bok = random.randint(10, 15)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Kafelek ma kształt kwadratu o boku długości {bok} cm.}}",
                    "\\text{Jakie jest pole tego kafelka?}",
                ],
                "odpowiedz_latex": f"{bok ** 2}\\text{{ cm}}^2",
            }
        if w == "objetosc_pudelka":
            krawedz = random.randint(2, 6)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Szkatułka ma kształt sześcianu o krawędzi długości {krawedz} dm.}}",
                    "\\text{Jaka jest objętość tej szkatułki?}",
                ],
                "odpowiedz_latex": f"{krawedz ** 3}\\text{{ dm}}^3",
            }
        if w == "pole_chustki":
            bok = random.randint(4, 14)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Chusta ma kształt kwadratu o boku długości {bok} cm.}}",
                    "\\text{Jakie jest pole tej chusty?}",
                ],
                "odpowiedz_latex": f"{bok ** 2}\\text{{ cm}}^2",
            }
        krawedz = random.randint(2, 7)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Kostka do gry ma kształt sześcianu o krawędzi długości {krawedz} cm.}}",
                "\\text{Jaka jest objętość tej kostki?}",
            ],
            "odpowiedz_latex": f"{krawedz ** 3}\\text{{ cm}}^3",
        }

    if temat == "O ile więcej":
        w = _losuj_unikalny(
            [
                "ksiazki_strony",
                "dystans_bieg",
                "punkty_mecz",
                "wzrost_drzewa",
                "cena_kurtki",
                "uczniowie_szkola",
            ],
            pul_uzytych,
        )
        if w == "ksiazki_strony":
            mniejsza = random.randint(40, 180)
            roznica = random.randint(15, 95)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Pierwsza książka ma {_o(mniejsza + roznica, 'stronę', 'strony', 'stron')}, a druga {_o(mniejsza, 'stronę', 'strony', 'stron')}.}}",
                    "\\text{O ile więcej stron ma pierwsza książka od drugiej?}",
                ],
                "odpowiedz_latex": f"{roznica}",
            }
        if w == "dystans_bieg":
            mniejsza = random.randint(120, 350)
            roznica = random.randint(25, 140)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Pierwszy rowerzysta przejechał {mniejsza + roznica} m, a drugi {mniejsza} m.}}",
                    "\\text{O ile więcej metrów przejechał pierwszy rowerzysta od drugiego?}",
                ],
                "odpowiedz_latex": f"{roznica}\\text{{ m}}",
            }
        if w == "punkty_mecz":
            mniejsza = random.randint(35, 95)
            roznica = random.randint(8, 35)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Drużyna niebieskich zdobyła {_o(mniejsza + roznica, 'punkt', 'punkty', 'punktów')}, a drużyna czerwonych {_o(mniejsza, 'punkt', 'punkty', 'punktów')}.}}",
                    "\\text{O ile więcej punktów zdobyła drużyna niebieskich?}",
                ],
                "odpowiedz_latex": f"{roznica}",
            }
        if w == "wzrost_drzewa":
            mniejsza = random.randint(180, 420)
            roznica = random.randint(30, 150)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Dąb w parku ma {mniejsza + roznica} cm wysokości, a rosnąca obok brzoza {mniejsza} cm.}}",
                    "\\text{O ile centymetrów wyższy jest dąb od brzozy?}",
                ],
                "odpowiedz_latex": f"{roznica}\\text{{ cm}}",
            }
        if w == "cena_kurtki":
            mniejsza = random.randint(90, 220)
            roznica = random.randint(20, 85)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Kurtka zimowa kosztuje {mniejsza + roznica} zł, a bluza {mniejsza} zł.}}",
                    "\\text{O ile złotych droższa jest kurtka od bluzy?}",
                ],
                "odpowiedz_latex": f"{roznica}\\text{{ zł}}",
            }
        mniejsza = random.randint(140, 320)
        roznica = random.randint(25, 110)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W szkole podstawowej jest {mniejsza + roznica} uczniów, a w przedszkolu {mniejsza} dzieci.}}",
                "\\text{O ile więcej jest uczniów w szkole niż dzieci w przedszkolu?}",
            ],
            "odpowiedz_latex": f"{roznica}",
        }

    if temat == "O ile mniej":
        w = _losuj_unikalny(
            [
                "plecak_piornik",
                "temperatura_noc",
                "czas_pociag",
                "waga_paczka",
                "pojemnosc_dzbanek",
                "dlugosc_lina",
            ],
            pul_uzytych,
        )
        if w == "plecak_piornik":
            roznica = random.randint(12, 80)
            mniejsza = random.randint(35, 160)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Plecak kosztuje {mniejsza + roznica} zł, a piórnik jest o {roznica} zł tańszy.}}",
                    "\\text{Ile kosztuje piórnik?}",
                ],
                "odpowiedz_latex": f"{mniejsza}\\text{{ zł}}",
            }
        if w == "temperatura_noc":
            roznica = random.randint(4, 12)
            mniejsza = random.randint(6, 18)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W południe temperatura wynosiła {mniejsza + roznica}°C, a w nocy była o {roznica}°C niższa.}}",
                    "\\text{Jaka temperatura była w nocy?}",
                ],
                "odpowiedz_latex": f"{mniejsza}^\\circ\\text{{C}}",
            }
        if w == "czas_pociag":
            roznica = random.randint(15, 55)
            mniejsza = random.randint(45, 140)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Przejazd autobusem trwa {_o(mniejsza + roznica, 'minutę', 'minuty', 'minut')}, a pociągiem o {_o(roznica, 'minutę', 'minuty', 'minut')} krócej.}}",
                    "\\text{Ile minut trwa przejazd pociągiem?}",
                ],
                "odpowiedz_latex": f"{mniejsza}\\text{{ min}}",
            }
        if w == "waga_paczka":
            roznica = random.randint(150, 650)
            mniejsza = random.randint(400, 1500)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Pierwsza paczka waży {mniejsza + roznica} g, a druga jest o {roznica} g lżejsza.}}",
                    "\\text{Ile gramów waży druga paczka?}",
                ],
                "odpowiedz_latex": f"{mniejsza}\\text{{ g}}",
            }
        if w == "pojemnosc_dzbanek":
            roznica = random.randint(200, 700)
            mniejsza = random.randint(500, 1400)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W bańce zmieści się {mniejsza + roznica} ml wody, a w dzbanku o {roznica} ml mniej.}}",
                    "\\text{Ile mililitrów wody mieści się w dzbanku?}",
                ],
                "odpowiedz_latex": f"{mniejsza}\\text{{ ml}}",
            }
        roznica = random.randint(15, 65)
        mniejsza = random.randint(50, 180)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Grubsza lina ma {mniejsza + roznica} m długości, a cieńsza jest o {roznica} m krótsza.}}",
                "\\text{Ile metrów długości ma cieńsza lina?}",
            ],
            "odpowiedz_latex": f"{mniejsza}\\text{{ m}}",
        }

    if temat == "Ile razy więcej":
        w = _losuj_unikalny(
            [
                "skrzynki_waga",
                "cena_zestaw",
                "strony_czytanie",
                "dlugosc_wstazka",
                "uczniowie_klasy",
                "cena_kawa",
            ],
            pul_uzytych,
        )
        if w == "skrzynki_waga":
            krot = random.randint(2, 6)
            mniejsza = random.randint(10, 35)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W pierwszej skrzynce jest {mniejsza * krot} kg ziemniaków, a w drugiej {mniejsza} kg.}}",
                    "\\text{Ile razy więcej ziemniaków jest w pierwszej skrzynce niż w drugiej?}",
                ],
                "odpowiedz_latex": f"{krot}",
            }
        if w == "cena_zestaw":
            krot = random.randint(2, 5)
            mniejsza = random.randint(12, 40)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Gra planszowa kosztuje {mniejsza * krot} zł, a talia kart {mniejsza} zł.}}",
                    "\\text{Ile razy droższa jest gra planszowa od talii kart?}",
                ],
                "odpowiedz_latex": f"{krot}",
            }
        if w == "strony_czytanie":
            krot = random.randint(2, 6)
            mniejsza = random.randint(8, 25)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{W tym tygodniu przeczytano {_o(mniejsza * krot, 'stronę', 'strony', 'stron')} książki, a w poprzednim {_o(mniejsza, 'stronę', 'strony', 'stron')}.}}",
                    "\\text{Ile razy więcej stron przeczytano w tym tygodniu niż w poprzednim?}",
                ],
                "odpowiedz_latex": f"{krot}",
            }
        if w == "dlugosc_wstazka":
            krot = random.randint(2, 7)
            mniejsza = random.randint(6, 24)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Niebieska wstążka ma {mniejsza * krot} cm długości, a żółta {mniejsza} cm.}}",
                    "\\text{Ile razy dłuższa jest wstążka niebieska od żółtej?}",
                ],
                "odpowiedz_latex": f"{krot}",
            }
        if w == "uczniowie_klasy":
            krot = random.randint(2, 4)
            mniejsza = random.randint(7, 14)
            return {
                "temat": temat,
                "polecenie": "Rozwiąż zadanie tekstowe:",
                "pelna_szerokosc": True,
                "tresc_linie": [
                    f"\\text{{Na kółko matematyczne zapisało się {mniejsza * krot} uczniów, a na kółko szachowe {mniejsza} uczniów.}}",
                    "\\text{Ile razy więcej uczniów zapisało się na kółko matematyczne niż na szachowe?}",
                ],
                "odpowiedz_latex": f"{krot}",
            }
        krot = random.randint(2, 5)
        mniejsza = random.randint(8, 22)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Duży słoik miodu kosztuje {mniejsza * krot} zł, a mały słoik {mniejsza} zł.}}",
                "\\text{Ile razy droższy jest duży słoik miodu od małego?}",
            ],
            "odpowiedz_latex": f"{krot}",
        }

    w = _losuj_unikalny(
        [
            "bracia_naklejki",
            "oszczednosci_kasa",
            "koraliki_sznurek",
            "karton_butelki",
            "cena_zeszyt",
            "strony_opowiadanie",
        ],
        pul_uzytych,
    )
    if w == "bracia_naklejki":
        krot = random.randint(2, 6)
        mniejsza = random.randint(8, 30)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Starszy brat ma {_o(mniejsza * krot, 'naklejkę', 'naklejki', 'naklejek')}, a młodszy {krot} razy mniej.}}",
                "\\text{Ile naklejek ma młodszy brat?}",
            ],
            "odpowiedz_latex": f"{mniejsza}",
        }
    if w == "oszczednosci_kasa":
        krot = random.randint(2, 5)
        mniejsza = random.randint(15, 50)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na koncie oszczędnościowym jest {mniejsza * krot} zł, a w skarbonce {krot} razy mniej.}}",
                "\\text{Ile złotych znajduje się w skarbonce?}",
            ],
            "odpowiedz_latex": f"{mniejsza}\\text{{ zł}}",
        }
    if w == "koraliki_sznurek":
        krot = random.randint(2, 6)
        mniejsza = random.randint(7, 25)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na dłuższym sznurku nawleczono {_o(mniejsza * krot, 'koralik', 'koraliki', 'koralików')}, a na krótszym {krot} razy mniej.}}",
                "\\text{Ile koralików nawleczono na krótszy sznurek?}",
            ],
            "odpowiedz_latex": f"{mniejsza}",
        }
    if w == "karton_butelki":
        krot = random.randint(2, 5)
        mniejsza = random.randint(6, 20)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W dużym koszu zebrano {_o(mniejsza * krot, 'szyszkę', 'szyszki', 'szyszek')}, a w małym {krot} razy mniej.}}",
                "\\text{Ile szyszek zebrano w małym koszu?}",
            ],
            "odpowiedz_latex": f"{mniejsza}",
        }
    if w == "cena_zeszyt":
        krot = random.randint(2, 4)
        mniejsza = random.randint(4, 15)
        return {
            "temat": temat,
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Piórnik kosztuje {mniejsza * krot} zł, a długopis {krot} razy mniej.}}",
                "\\text{Ile kosztuje długopis?}",
            ],
            "odpowiedz_latex": f"{mniejsza}\\text{{ zł}}",
        }
    krot = random.randint(2, 5)
    mniejsza = random.randint(6, 24)
    return {
        "temat": temat,
        "polecenie": "Rozwiąż zadanie tekstowe:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Cała książka ma {_o(mniejsza * krot, 'stronę', 'strony', 'stron')}, a krótsza książeczka {krot} razy mniej.}}",
            "\\text{Ile stron ma krótsza książeczka?}",
        ],
        "odpowiedz_latex": f"{mniejsza}",
    }


GENERATORY = {
    "Rachunki pamięciowe": rachunki_pamieciowe,
    "Mnożenie i dzielenie przez 10, 100, 1000": mnozenie_i_dzielenie_przez_10_100_1000,
    "O ile więcej": o_ile_wiecej,
    "O ile mniej": o_ile_mniej,
    "Ile razy więcej": ile_razy_wiecej,
    "Ile razy mniej": ile_razy_mniej,
    "Kwadraty i sześciany liczb": kwadraty_i_szesciany,
    "Dzielenie z resztą": dzielenie_z_reszta,
    "Kolejność wykonywania działań": kolejnosc_dzialan,
    "Oś liczbowa": os_liczbowa,
    "Zadania tekstowe": zadania_tekstowe,
    "Analiza informacji": analiza_informacji,
}
