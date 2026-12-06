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


def o_ile_i_ile_razy_wiecej_mniej():
    tryb = random.choice(["o_ile_wiecej", "o_ile_mniej", "ile_razy_wiecej", "ile_razy_mniej"])
    if tryb == "o_ile_wiecej":
        a = random.randint(120, 900)
        roznica = random.randint(25, 350)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę o podaną wartość większą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ więcej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a + roznica}",
        }
    if tryb == "o_ile_mniej":
        a = random.randint(250, 1200)
        roznica = random.randint(30, 220)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę o podaną wartość mniejszą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ mniej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a - roznica}",
        }
    if tryb == "ile_razy_wiecej":
        a = random.randint(8, 80)
        krot = random.randint(2, 9)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę kilka razy większą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\quad {krot} \\text{{ razy więcej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a * krot}",
        }
    krot = random.randint(2, 9)
    wynik = random.randint(8, 90)
    a = wynik * krot
    return {
        "temat": "O ile i ile razy więcej lub mniej",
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


def kolejnosc_dzialan():
    wariant = random.choice(["nawias", "mnozenie", "dzielenie_potega"])
    if wariant == "nawias":
        a = random.randint(3, 15)
        b = random.randint(2, 12)
        c = random.randint(2, 8)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz zgodnie z kolejnością działań:",
            "tresc_latex": f"({a} + {b}) \\cdot {c} =",
            "odpowiedz_latex": f"{(a + b) * c}",
        }
    if wariant == "mnozenie":
        a = random.randint(15, 70)
        b = random.randint(2, 9)
        c = random.randint(3, 9)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz zgodnie z kolejnością działań:",
            "tresc_latex": f"{a} + {b} \\cdot {c} =",
            "odpowiedz_latex": f"{a + b * c}",
        }
    k = random.randint(2, 8)
    dzielnik = random.randint(2, 6)
    iloraz = random.randint(4, 15)
    dzielna = dzielnik * iloraz
    return {
        "temat": "Kolejność wykonywania działań",
        "polecenie": "Oblicz zgodnie z kolejnością działań:",
        "tresc_latex": f"{dzielna} : {dzielnik} + {k}^2 =",
        "odpowiedz_latex": f"{iloraz + k ** 2}",
    }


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
    scenariusz = random.choice(["paczki", "bilety", "karton"])
    if scenariusz == "paczki":
        ile_paczek = random.randint(4, 9)
        w_paczce = random.randint(12, 30)
        zuzyto = random.randint(5, ile_paczek * w_paczce // 2)
        wynik = ile_paczek * w_paczce - zuzyto
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_latex": f"\\text{{{ile_paczek} pudełek po {w_paczce} szt., zużyto {zuzyto} szt. — zostało: }} \\dots",
            "odpowiedz_latex": f"{wynik}",
        }
    if scenariusz == "bilety":
        dorosli = random.randint(2, 5)
        cena_d = random.randint(18, 35)
        dzieci = random.randint(2, 6)
        cena_dz = random.randint(10, 20)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Oblicz łączny koszt biletów:",
            "tresc_latex": f"\\text{{{dorosli} dorosłych po {cena_d} zł oraz {dzieci} dzieci po {cena_dz} zł}} = \\dots\\text{{ zł}}",
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }
    sztuki = random.randint(24, 60)
    w_rzadzie = random.randint(4, 8)
    pelne = sztuki // w_rzadzie
    reszta = sztuki % w_rzadzie
    return {
        "temat": "Zadania tekstowe",
        "polecenie": "Ile pełnych rzędów można ułożyć i ile sztuk zostanie?",
        "tresc_latex": f"\\text{{{sztuki} krzeseł, po {w_rzadzie} w rzędzie}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{pelne} \\text{{ rzędy, reszty }} {reszta}",
    }


GENERATORY = {
    "Rachunki pamięciowe": rachunki_pamieciowe,
    "Mnożenie i dzielenie przez 10, 100, 1000": mnozenie_i_dzielenie_przez_10_100_1000,
    "O ile i ile razy więcej lub mniej": o_ile_i_ile_razy_wiecej_mniej,
    "Kwadraty i sześciany liczb": kwadraty_i_szesciany,
    "Dzielenie z resztą": dzielenie_z_reszta,
    "Kolejność wykonywania działań": kolejnosc_dzialan,
    "Oś liczbowa": os_liczbowa,
    "Zadania tekstowe": zadania_tekstowe,
}
