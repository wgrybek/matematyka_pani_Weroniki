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
        odj = random.randint(1, m * (b ** 2) - 1)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{m} \\cdot {b}^2 - {odj} =",
            "odpowiedz_latex": f"{m * (b ** 2) - odj}",
        }

    if w == "potega_dz_dod":
        # np. 2^3 : 4 + 9 lub 3^2 : 3 + 7
        base, exp, dz = random.choice([(2, 3, 4), (2, 4, 8), (3, 2, 3), (4, 2, 8), (6, 2, 9)])
        dod = random.randint(3, 15)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{base}^{exp} : {dz} + {dod} =",
            "odpowiedz_latex": f"{(base ** exp) // dz + dod}",
        }

    # odj_potega_dz: np. 10 - 4^3 : 8 lub 20 - 2^4 : 4
    base, exp, dz = random.choice([(4, 3, 8), (2, 4, 4), (2, 3, 2), (3, 2, 3), (6, 2, 12)])
    iloraz = (base ** exp) // dz
    pocz = iloraz + random.randint(3, 15)
    return {
        "temat": "Kolejność wykonywania działań",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{pocz} - {base}^{exp} : {dz} =",
        "odpowiedz_latex": f"{pocz - iloraz}",
    }


kolejnosc_dzialan = _bez_powtorzen(
    _kolejnosc_dzialan,
    [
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
    ],
)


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


def _rzedy_i_reszta(uzyte: set[str] | None = None):
    wariant = _wybierz_wariant(["krzesla", "lawki", "sadzonki"], uzyte)
    if wariant == "krzesla":
        sztuki = random.randint(24, 65)
        w_rzadzie = random.randint(4, 9)
        pelne = sztuki // w_rzadzie
        reszta = sztuki % w_rzadzie
        return {
            "temat": "Rzędy i reszta",
            "polecenie": "Ile pełnych rzędów można ułożyć i ile sztuk zostanie?",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na sali przygotowano {sztuki} krzeseł, a w każdym pełnym rzędzie mieści się po {w_rzadzie} krzeseł.}}",
                "\\text{Ile pełnych rzędów uda się ułożyć i ile krzeseł zostanie?}",
            ],
            "odpowiedz_latex": f"{pelne} \\text{{ rzędy, reszty }} {reszta}",
        }
    if wariant == "lawki":
        sztuki = random.randint(28, 70)
        w_rzadzie = random.randint(5, 9)
        pelne = sztuki // w_rzadzie
        reszta = sztuki % w_rzadzie
        return {
            "temat": "Rzędy i reszta",
            "polecenie": "Ile pełnych rzędów można ułożyć i ile sztuk zostanie?",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W parku ustawiono {sztuki} ławek w równych rzędach po {w_rzadzie} ławek w każdym.}}",
                "\\text{Ile powstało pełnych rzędów i ile ławek zostało poza nimi?}",
            ],
            "odpowiedz_latex": f"{pelne} \\text{{ rzędy, reszty }} {reszta}",
        }
    sztuki = random.randint(30, 80)
    w_rzadzie = random.randint(4, 8)
    pelne = sztuki // w_rzadzie
    reszta = sztuki % w_rzadzie
    return {
        "temat": "Rzędy i reszta",
        "polecenie": "Ile pełnych rzędów można ułożyć i ile sztuk zostanie?",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Ogrodnik ma do posadzenia {sztuki} sadzonek, a w jednym rzędzie chce posadzić po {w_rzadzie} sadzonek.}}",
            "\\text{Ile pełnych rzędów posadzi i ile sadzonek mu zostanie?}",
        ],
        "odpowiedz_latex": f"{pelne} \\text{{ rzędy, reszty }} {reszta}",
    }


def _koszt_biletow(uzyte: set[str] | None = None):
    wariant = _wybierz_wariant(["rodzina", "wycieczka", "muzeum"], uzyte)
    if wariant == "rodzina":
        dorosli = random.randint(2, 6)
        cena_d = random.randint(18, 35)
        dzieci = random.randint(2, 6)
        cena_dz = random.randint(9, 20)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Koszt biletów",
            "polecenie": "Oblicz łączny koszt biletów:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Rodzina kupiła {dorosli} bilety normalne po {cena_d} zł oraz {dzieci} bilety ulgowe po {cena_dz} zł.}}",
                "\\text{Ile złotych zapłacono łącznie za wszystkie bilety?}",
            ],
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }
    if wariant == "wycieczka":
        dorosli = random.randint(2, 5)
        cena_d = random.randint(15, 30)
        dzieci = random.randint(8, 18)
        cena_dz = random.randint(10, 22)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Koszt biletów",
            "polecenie": "Oblicz łączny koszt biletów:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na wyjazd kupiono {dorosli} bilety dla opiekunów po {cena_d} zł oraz {dzieci} biletów dla uczniów po {cena_dz} zł.}}",
                "\\text{Jaki jest łączny koszt zakupu wszystkich tych biletów?}",
            ],
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }
    dorosli = random.randint(1, 4)
    cena_d = random.randint(20, 40)
    dzieci = random.randint(1, 5)
    cena_dz = random.randint(12, 24)
    wynik = dorosli * cena_d + dzieci * cena_dz
    return {
        "temat": "Koszt biletów",
        "polecenie": "Oblicz łączny koszt biletów:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Do muzeum weszło {dorosli} dorosłych (bilet po {cena_d} zł) oraz {dzieci} dzieci (bilet po {cena_dz} zł).}}",
            "\\text{Ile łącznie kosztowały bilety wstępu dla całej tej grupy?}",
        ],
        "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
    }


def _pudelka_i_zuzycie(uzyte: set[str] | None = None):
    wariant = _wybierz_wariant(["kredki", "koperty", "naklejki", "mazaki"], uzyte)
    if wariant == "kredki":
        ile_paczek = random.randint(4, 9)
        w_paczce = random.randint(12, 30)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(5, max(6, (razem * 3) // 4))
        return {
            "temat": "Pudełka i zużycie",
            "polecenie": "Rozwiąż zadanie:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W pracowni było {ile_paczek} pudełek po {w_paczce} sztuk kredek, z których wykorzystano {zuzyto} sztuk.}}",
                "\\text{Ile sztuk kredek zostało jeszcze w pracowni?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }
    if wariant == "koperty":
        ile_paczek = random.randint(3, 8)
        w_paczce = random.randint(15, 25)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(4, max(5, (razem * 3) // 4))
        return {
            "temat": "Pudełka i zużycie",
            "polecenie": "Rozwiąż zadanie:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W sekretariacie otwarto {ile_paczek} paczek po {w_paczce} kopert, a następnie wysłano {zuzyto} listów w tych kopertach.}}",
                "\\text{Ile czystych kopert pozostało jeszcze do wykorzystania?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }
    if wariant == "naklejki":
        ile_paczek = random.randint(4, 7)
        w_paczce = random.randint(10, 20)
        razem = ile_paczek * w_paczce
        zuzyto = random.randint(3, max(4, (razem * 3) // 4))
        return {
            "temat": "Pudełka i zużycie",
            "polecenie": "Rozwiąż zadanie:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Zosia miała {ile_paczek} opakowań po {w_paczce} naklejek, a na dekorację zeszytów zużyła {zuzyto} naklejek.}}",
                "\\text{Ile naklejek ma jeszcze Zosia?}",
            ],
            "odpowiedz_latex": f"{razem - zuzyto}",
        }
    ile_paczek = random.randint(3, 6)
    w_paczce = random.randint(12, 24)
    razem = ile_paczek * w_paczce
    zuzyto = random.randint(4, max(5, (razem * 3) // 4))
    return {
        "temat": "Pudełka i zużycie",
        "polecenie": "Rozwiąż zadanie:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Na półce stało {ile_paczek} pudełek po {w_paczce} mazaków, a uczniowie zabrali {zuzyto} sztuk.}}",
            "\\text{Ile mazaków pozostało jeszcze w pudełkach?}",
        ],
        "odpowiedz_latex": f"{razem - zuzyto}",
    }


def _zadania_tekstowe(uzyte: set[str] | None = None):
    wariant = _wybierz_wariant(["odcinki", "loteria", "pliki", "obnizka", "pudelka_pilek"], uzyte)
    if wariant == "odcinki":
        razem = random.randint(120, 240)
        gotowe = random.randint(50, razem - 20)
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie tekstowe:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Zaplanowano {razem} odcinków serialu przyrodniczego, a dotąd nakręcono już {gotowe} odcinków.}}",
                "\\text{Ile jeszcze odcinków tego serialu musi powstać?}",
            ],
            "odpowiedz_latex": f"{razem - gotowe}",
        }
    if wariant == "loteria":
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
    if wariant == "pliki":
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
    if wariant == "obnizka":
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
    w_pudelku = random.choice([3, 4, 5, 6])
    ile_pilek = w_pudelku * random.randint(6, 12) + random.randint(1, w_pudelku - 1)
    potrzeba = (ile_pilek + w_pudelku - 1) // w_pudelku
    return {
        "temat": "Zadania tekstowe",
        "polecenie": "Rozwiąż zadanie tekstowe:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{Do jednego pudełka można zapakować dokładnie {w_pudelku} piłki tenisowe.}}",
            f"\\text{{Ile takich pudełek potrzeba, aby zapakować {ile_pilek} piłek?}}",
        ],
        "odpowiedz_latex": f"{potrzeba}",
    }


def _analiza_informacji(uzyte: set[str] | None = None):
    wariant = _wybierz_wariant(["wiek", "kroki", "sztucce", "kolejki", "skarpetki"], uzyte)
    if wariant == "wiek":
        roznica = random.randint(4, 15)
        za_lat = random.randint(5, 15)
        return {
            "temat": "Analiza informacji",
            "polecenie": "Przeanalizuj informacje i odpowiedz:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Krzysztof jest dzisiaj o {roznica} lat starszy od swojej młodszej siostry Moniki.}}",
                f"\\text{{O ile lat Krzysztof będzie od niej starszy za {za_lat} lat?}}",
            ],
            "odpowiedz_latex": f"\\text{{o {roznica} lat}}",
        }
    if wariant == "kroki":
        kroki_a = random.randint(10, 15)
        kroki_j = kroki_a + random.randint(2, 5)
        return {
            "temat": "Analiza informacji",
            "polecenie": "Przeanalizuj informacje i odpowiedz:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Ania i Jurek mierzyli ten sam korytarz krokami: Ania zrobiła {kroki_a} kroków, a Jurek {kroki_j}.}}",
                "\\text{Które z dzieci stawiało dłuższe kroki — Ania czy Jurek?}",
            ],
            "odpowiedz_latex": "\\text{Ania}",
        }
    if wariant == "sztucce":
        lyzki = random.randint(14, 22)
        lyzeczki = random.randint(15, 24)
        widelce = random.randint(16, 25)
        noze = random.randint(12, 20)
        komplety = min(lyzki, lyzeczki, widelce, noze)
        return {
            "temat": "Analiza informacji",
            "polecenie": "Przeanalizuj informacje i odpowiedz:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{W szufladzie przygotowano {lyzki} łyżek, {lyzeczki} łyżeczek, {widelce} widelców oraz {noze} noży.}}",
                "\\text{Ilu osobom można podać pełny komplet składający się z tych czterech sztućców?}",
            ],
            "odpowiedz_latex": f"{komplety}",
        }
    if wariant == "kolejki":
        w_a = random.randint(1, 3)
        w_b = w_a + random.randint(1, 2)
        return {
            "temat": "Analiza informacji",
            "polecenie": "Przeanalizuj informacje i odpowiedz:",
            "pelna_szerokosc": True,
            "tresc_linie": [
                f"\\text{{Na początku w kolejce do kasy A i do kasy B stało po tyle samo osób.}}",
                f"\\text{{Z kasy A odeszło {w_a} osób, a z kasy B odeszło {w_b} osób. W której kolejce jest teraz więcej osób?}}",
            ],
            "odpowiedz_latex": "\\text{w kasie A}",
        }
    wiecej = random.randint(4, 10)
    przelozono = random.randint(1, wiecej - 1)
    nowa_roznica = wiecej - 2 * przelozono
    return {
        "temat": "Analiza informacji",
        "polecenie": "Przeanalizuj informacje i odpowiedz:",
        "pelna_szerokosc": True,
        "tresc_linie": [
            f"\\text{{W pierwszej szufladzie było o {wiecej} par skarpetek więcej niż w drugiej.}}",
            f"\\text{{Przełożono {przelozono} par z pierwszej do drugiej. O ile więcej par jest teraz w pierwszej szufladzie?}}",
        ],
        "odpowiedz_latex": f"\\text{{o {nowa_roznica} par}}",
    }


rzedy_i_reszta = _bez_powtorzen(_rzedy_i_reszta, ["krzesla", "lawki", "sadzonki"])
koszt_biletow = _bez_powtorzen(_koszt_biletow, ["rodzina", "wycieczka", "muzeum"])
pudelka_i_zuzycie = _bez_powtorzen(_pudelka_i_zuzycie, ["kredki", "koperty", "naklejki", "mazaki"])
zadania_tekstowe = _bez_powtorzen(
    _zadania_tekstowe, ["odcinki", "loteria", "pliki", "obnizka", "pudelka_pilek"]
)
analiza_informacji = _bez_powtorzen(
    _analiza_informacji, ["wiek", "kroki", "sztucce", "kolejki", "skarpetki"]
)

GENERATORY = {
    "Rachunki pamięciowe": rachunki_pamieciowe,
    "Mnożenie i dzielenie przez 10, 100, 1000": mnozenie_i_dzielenie_przez_10_100_1000,
    "O ile i ile razy więcej lub mniej": o_ile_i_ile_razy_wiecej_mniej,
    "Kwadraty i sześciany liczb": kwadraty_i_szesciany,
    "Dzielenie z resztą": dzielenie_z_reszta,
    "Kolejność wykonywania działań": kolejnosc_dzialan,
    "Oś liczbowa": os_liczbowa,
    "Rzędy i reszta": rzedy_i_reszta,
    "Koszt biletów": koszt_biletow,
    "Pudełka i zużycie": pudelka_i_zuzycie,
    "Zadania tekstowe": zadania_tekstowe,
    "Analiza informacji": analiza_informacji,
}
