"""Tematy klasy 4 dopisane po przeglądzie podręcznika GWO „Matematyka z plusem 4” (wyd. 2024).

Każdy generator zwraca zadanie w tym samym formacie co reszta generatora
(temat, polecenie, tresc_latex, odpowiedz_latex, rozwiazanie), bez rysunków — same liczby i opisy słowne.
`NOWE_TEMATY` = {dział: {temat: generator}}; łączy je `klasa_4/__init__.py`.
"""
from decimal import Decimal
from fractions import Fraction
from math import gcd
import random

from rozwiazania import (
    kolumny,
    roz,
    slupek_dzielenia,
    slupek_mnozenia,
    slupek_sumy,
)
from tekstowe import forma


# ------------------------------------------------------------------ pomocnicze
def _g(n: int) -> str:
    """Liczba naturalna do wzoru: od 10 000 w górę z cienką spacją co trzy cyfry."""
    s = str(n)
    if len(s) < 5:
        return s
    grupy = []
    while s:
        grupy.append(s[-3:])
        s = s[:-3]
    return "\\,".join(reversed(grupy))


def _u(l: int, m: int) -> str:
    return f"\\frac{{{l}}}{{{m}}}"


def _mx(c: int, l: int, m: int) -> str:
    """Liczba mieszana (albo sam ułamek, gdy c = 0)."""
    return f"{c}\\frac{{{l}}}{{{m}}}" if c else _u(l, m)


def _fr_tex(f: Fraction) -> str:
    """Ułamek z Fraction: liczba naturalna, liczba mieszana albo ułamek właściwy."""
    c, r = divmod(f.numerator, f.denominator)
    if r == 0:
        return str(c)
    return _mx(c, r, f.denominator)


def _dec(d: Decimal) -> str:
    """Ułamek dziesiętny z przecinkiem, bez końcowych zer."""
    return format(d.normalize(), "f").replace(".", ",")


def _dec_cyfr(d: Decimal, n: int) -> str:
    """Ułamek dziesiętny z dokładnie n cyframi po przecinku."""
    return f"{d:.{n}f}".replace(".", ",")


def _txt(s: str) -> str:
    return f"\\text{{{s}}}"


def _skracanie(licznik: int, mianownik: int) -> list[str]:
    """Linia ze skróceniem ułamka (puste, gdy się nie da)."""
    g = gcd(licznik, mianownik)
    if g == 1:
        return []
    l, m = licznik // g, mianownik // g
    return [f"{_txt(f'skracam przez {g}: ')}{_u(licznik, m * g)} = {_u(l, m) if m > 1 else l}"]


# ------------------------------------------------------------------ DZIAŁANIA PISEMNE
def mnozenie_przez_zera_na_koncu():
    wariant = random.choice(["jeden", "jeden", "oba"])
    if wariant == "jeden":
        a = random.randint(112, 987)
        b = random.choice([20, 30, 40, 50, 60, 70, 80, 90, 200, 300, 400, 500, 600, 700, 800, 900])
        zera = len(str(b)) - 1
        baza = b // 10 ** zera
        iloczyn_bazy = a * baza
        wynik = a * b
        linie = [
            f"{_txt('mnożę bez zer: ')}{a} \\cdot {baza} = {iloczyn_bazy}",
            f"{_txt(f'dopisuję {zera} {forma(zera, chr(122) + chr(101) + chr(114) + chr(111), chr(122) + chr(101) + chr(114) + chr(97), chr(122) + chr(101) + chr(114))}: ')}{_g(iloczyn_bazy)}{'0' * zera} = {_g(wynik)}",
        ]
        return {
            "temat": "Mnożenie przez liczby z zerami na końcu",
            "polecenie": "Oblicz pisemnie:",
            "tresc_latex": f"{a} \\cdot {b} =",
            "odpowiedz_latex": _g(wynik),
            "rozwiazanie": roz(
                "Mnożymy tak, jakby w drugim czynniku nie było zer na końcu, a potem dopisujemy te zera do wyniku.",
                *linie,
                slupek=slupek_mnozenia(a, b),
            ),
        }
    x = random.randint(12, 98)
    y = random.randint(2, 9)
    zx, zy = random.randint(1, 2), random.randint(1, 2)
    a, b = x * 10 ** zx, y * 10 ** zy
    zera = zx + zy
    return {
        "temat": "Mnożenie przez liczby z zerami na końcu",
        "polecenie": "Oblicz (zera na końcu obu czynników):",
        "tresc_latex": f"{_g(a)} \\cdot {_g(b)} =",
        "odpowiedz_latex": _g(a * b),
        "rozwiazanie": roz(
            "Gdy oba czynniki mają zera na końcu, mnożymy je bez zer, a potem dopisujemy do wyniku wszystkie zera z obu liczb.",
            f"{_txt('bez zer: ')}{x} \\cdot {y} = {x * y}",
            f"{_txt(f'zer razem: {zx} + {zy} = {zera}, więc ')}{x * y}{'0' * zera} = {_g(a * b)}",
        ),
    }


def mnozenie_przez_liczby_trzycyfrowe():
    a = random.randint(112, 987)
    b = random.randint(112, 987)
    if random.choice([True, False]) and a >= 1000 // 3:
        b = random.choice([101, 102, 103, 104, 105, 106, 107, 108, 109, 203, 205, 306, 407])
    wynik = a * b
    return {
        "temat": "Mnożenie przez liczby wielocyfrowe",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": f"{a} \\cdot {b} =",
        "odpowiedz_latex": _g(wynik),
        "rozwiazanie": roz(
            "Mnożymy przez kolejne cyfry drugiego czynnika: najpierw przez jedności, potem przez dziesiątki "
            "(wynik przesuwamy o jedno miejsce w lewo), potem przez setki (o dwa miejsca). Na końcu dodajemy wyniki częściowe. "
            "Gdy w drugim czynniku jest zero, jego wiersz pomijamy, ale następny przesuwamy o tyle miejsc, ile trzeba.",
            slupek=slupek_mnozenia(a, b),
        ),
    }


def dzielenie_pisemne_z_reszta():
    dzielnik = random.randint(2, 9)
    iloraz = random.randint(35, 420)
    reszta = random.randint(1, dzielnik - 1)
    dzielna = dzielnik * iloraz + reszta
    return {
        "temat": "Dzielenie pisemne z resztą",
        "polecenie": "Wykonaj dzielenie pisemne z resztą i sprawdź wynik:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz}{_txt(f' r {reszta}')}",
        "rozwiazanie": roz(
            "Dzielimy od lewej strony. Reszta zawsze jest mniejsza od dzielnika. "
            "Sprawdzenie: iloraz razy dzielnik plus reszta daje dzielną.",
            f"{_txt('sprawdzenie: ')}{iloraz} \\cdot {dzielnik} + {reszta} = {iloraz * dzielnik} + {reszta} = {dzielna}",
            slupek=slupek_dzielenia(dzielna, dzielnik),
        ),
    }


def dodawanie_kilku_liczb_pisemnie():
    ile = random.choice([3, 3, 4])
    liczby = [random.randint(16, 980) for _ in range(ile - 1)] + [random.randint(1000, 4800)]
    random.shuffle(liczby)
    wynik = sum(liczby)
    return {
        "temat": "Dodawanie kilku liczb pisemnie",
        "polecenie": "Oblicz pisemnie:",
        "tresc_latex": " + ".join(str(x) for x in liczby) + " =",
        "odpowiedz_latex": _g(wynik),
        "rozwiazanie": roz(
            "Wszystkie liczby podpisujemy tak, żeby jedności były pod jednościami, dziesiątki pod dziesiątkami itd. "
            "Dodajemy kolumnami od prawej strony; nadwyżkę ponad 9 przenosimy do następnej kolumny.",
            slupek=slupek_sumy(*liczby),
        ),
    }


# ------------------------------------------------------------------ UŁAMKI ZWYKŁE
_LICZNIK_SLOWNIE = {1: "jedna", 2: "dwie", 3: "trzy", 4: "cztery", 5: "pięć", 6: "sześć", 7: "siedem", 8: "osiem", 9: "dziewięć"}
# mianownik: (l. poj. – dla licznika 1, mianownik – dla 2–4, dopełniacz – dla 5 i więcej)
_MIANOWNIK_SLOWNIE = {
    3: ("trzecia", "trzecie", "trzecich"),
    4: ("czwarta", "czwarte", "czwartych"),
    5: ("piąta", "piąte", "piątych"),
    6: ("szósta", "szóste", "szóstych"),
    7: ("siódma", "siódme", "siódmych"),
    8: ("ósma", "ósme", "ósmych"),
    9: ("dziewiąta", "dziewiąte", "dziewiątych"),
    10: ("dziesiąta", "dziesiąte", "dziesiątych"),
}


def _ulamek_slowami(l: int, m: int) -> str:
    if m == 2:
        return "jedna druga"
    jedna, kilka, wiele = _MIANOWNIK_SLOWNIE[m]
    mian = jedna if l == 1 else (kilka if l <= 4 else wiele)
    return f"{_LICZNIK_SLOWNIE[l]} {mian}"


def ulamek_czesc_calosci():
    wariant = random.choice(["zamalowane", "niezamalowane", "slownie", "z_ulamka"])
    if wariant in ("zamalowane", "niezamalowane"):
        m = random.randint(3, 12)
        n = random.randint(1, m - 1)
        if wariant == "zamalowane":
            return {
                "temat": "Ułamek jako część całości",
                "polecenie": f"Prostokąt podzielono na {m} {forma(m, 'równą część', 'równe części', 'równych części')}, a {n} z nich zamalowano. Jaką część prostokąta zamalowano? Zapisz ułamkiem.",
                "tresc_latex": "",
                "odpowiedz_latex": _u(n, m),
                "rozwiazanie": roz(
                    "Mianownik mówi, na ile równych części podzielono całość, a licznik — ile takich części bierzemy.",
                    f"{_txt('mianownik: ')}{m}{_txt(', licznik: ')}{n}",
                    f"{_u(n, m)}",
                ),
            }
        return {
            "temat": "Ułamek jako część całości",
            "polecenie": f"Prostokąt podzielono na {m} {forma(m, 'równą część', 'równe części', 'równych części')}, a {n} z nich zamalowano. Jaką część prostokąta NIE zamalowano? Zapisz ułamkiem.",
            "tresc_latex": "",
            "odpowiedz_latex": _u(m - n, m),
            "rozwiazanie": roz(
                "Niezamalowane części to wszystkie części bez zamalowanych. Mianownik się nie zmienia, licznik to liczba niezamalowanych części.",
                f"{m} - {n} = {m - n}",
                f"{_u(n, m)} + {_u(m - n, m)} = {_u(m, m)} = 1",
                f"{_u(m - n, m)}",
            ),
        }
    if wariant == "slownie":
        m = random.randint(3, 10)
        l = random.randint(1, min(m - 1, 9))
        if random.choice([True, False]):
            return {
                "temat": "Ułamek jako część całości",
                "polecenie": "Zapisz ułamek zwykły, który czytamy:",
                "tresc_latex": _txt(_ulamek_slowami(l, m)),
                "odpowiedz_latex": _u(l, m),
                "rozwiazanie": roz(
                    "Liczebnik główny to licznik, a liczebnik porządkowy (trzecia, czwarte, piątych…) to mianownik.",
                    f"{_txt('licznik: ')}{l}{_txt(', mianownik: ')}{m}",
                    _u(l, m),
                ),
            }
        return {
            "temat": "Ułamek jako część całości",
            "polecenie": "Zapisz słowami, jak czytamy ułamek:",
            "tresc_latex": _u(l, m),
            "odpowiedz_latex": _txt(_ulamek_slowami(l, m)),
            "rozwiazanie": roz(
                "Licznik czytamy jak zwykłą liczbę (jedna, dwie, trzy, …), a mianownik jako liczebnik porządkowy (trzecia, czwarte, piątych…).",
                f"{_txt('licznik: ')}{l}{_txt(', mianownik: ')}{m}",
                _txt(_ulamek_slowami(l, m)),
            ),
        }
    # z_ulamka: ułamek właściwy ma licznik mniejszy od mianownika
    m = random.randint(3, 12)
    l = random.randint(1, m - 1)
    return {
        "temat": "Ułamek jako część całości",
        "polecenie": f"W ułamku {_u(l, m)} podaj licznik i mianownik. Ile równych części ma całość, a ile z nich bierzemy?",
        "tresc_latex": "",
        "odpowiedz_latex": _txt(f"całość ma {m} {forma(m, 'część', 'części', 'części')}, bierzemy {l}"),
        "rozwiazanie": roz(
            "Mianownik (liczba pod kreską) to liczba równych części całości, licznik (liczba nad kreską) to liczba wziętych części.",
            f"{_txt('mianownik: ')}{m}{_txt(', licznik: ')}{l}",
        ),
    }


def rozszerzanie_ulamkow():
    m = random.randint(2, 9)
    l = random.randint(1, m + 3)
    k = random.randint(2, 9)
    if random.choice([True, False]):
        return {
            "temat": "Rozszerzanie ułamków",
            "polecenie": f"Rozszerz ułamek przez {k}:",
            "tresc_latex": f"{_u(l, m)} = \\dots",
            "odpowiedz_latex": _u(l * k, m * k),
            "rozwiazanie": roz(
                "Rozszerzanie ułamka to pomnożenie licznika i mianownika przez tę samą liczbę różną od zera. Wartość ułamka się nie zmienia.",
                f"{_u(l, m)} = \\frac{{{l} \\cdot {k}}}{{{m} \\cdot {k}}} = {_u(l * k, m * k)}",
            ),
        }
    return {
        "temat": "Rozszerzanie ułamków",
        "polecenie": "Uzupełnij brakujący licznik:",
        "tresc_latex": f"{_u(l, m)} = \\frac{{\\dots}}{{{m * k}}}",
        "odpowiedz_latex": f"{l * k}",
        "rozwiazanie": roz(
            "Sprawdzamy, przez jaką liczbę pomnożono mianownik. Przez tę samą liczbę mnożymy licznik.",
            f"{m} \\cdot {k} = {m * k}\\;\\Rightarrow\\;{_txt('mnożono przez ')}{k}",
            f"{l} \\cdot {k} = {l * k}",
            f"{_u(l, m)} = {_u(l * k, m * k)}",
        ),
    }


def skracanie_ulamkow():
    while True:
        m = random.randint(2, 9)
        l = random.randint(1, m + 2)
        if gcd(l, m) == 1:
            break
    k = random.randint(2, 9)
    if random.choice([True, False]):
        return {
            "temat": "Skracanie ułamków",
            "polecenie": "Skróć ułamek do postaci nieskracalnej:",
            "tresc_latex": f"{_u(l * k, m * k)} = \\dots",
            "odpowiedz_latex": _u(l, m) if m > 1 else str(l),
            "rozwiazanie": roz(
                "Skracanie ułamka to podzielenie licznika i mianownika przez tę samą liczbę różną od zera. "
                "Dzielimy przez największą liczbę, przez którą dzielą się obie liczby.",
                f"{_txt('licznik i mianownik dzielą się przez ')}{k}",
                f"{_u(l * k, m * k)} = \\frac{{{l * k} : {k}}}{{{m * k} : {k}}} = {_u(l, m)}",
            ),
        }
    return {
        "temat": "Skracanie ułamków",
        "polecenie": "Uzupełnij brakujący licznik:",
        "tresc_latex": f"{_u(l * k, m * k)} = \\frac{{\\dots}}{{{m}}}",
        "odpowiedz_latex": f"{l}",
        "rozwiazanie": roz(
            "Sprawdzamy, przez jaką liczbę podzielono mianownik. Przez tę samą liczbę dzielimy licznik.",
            f"{m * k} : {k} = {m}\\;\\Rightarrow\\;{_txt('dzielono przez ')}{k}",
            f"{l * k} : {k} = {l}",
            f"{_u(l * k, m * k)} = {_u(l, m)}",
        ),
    }


def porownywanie_ulamkow():
    wariant = random.choice(["ten_sam_mianownik", "ten_sam_licznik", "z_polowa", "z_jednoscia", "kolejnosc"])
    if wariant == "ten_sam_mianownik":
        m = random.randint(3, 15)
        a, b = random.sample(range(1, m + 3), 2)
        znak = "<" if a < b else ">"
        return {
            "temat": "Porównywanie ułamków",
            "polecenie": "Wstaw znak <, > lub =:",
            "tresc_latex": f"{_u(a, m)} \\quad [KROK] \\quad {_u(b, m)}",
            "odpowiedz_latex": znak,
            "rozwiazanie": roz(
                "Gdy ułamki mają ten sam mianownik, większy jest ten, który ma większy licznik.",
                f"{_txt('mianowniki są równe, porównuję liczniki: ')}{a} {znak} {b}",
                f"{_u(a, m)} {znak} {_u(b, m)}",
            ),
        }
    if wariant == "ten_sam_licznik":
        l = random.randint(1, 9)
        m1, m2 = random.sample(range(l + 1, l + 12), 2)
        znak = "<" if Fraction(l, m1) < Fraction(l, m2) else ">"
        return {
            "temat": "Porównywanie ułamków",
            "polecenie": "Wstaw znak <, > lub =:",
            "tresc_latex": f"{_u(l, m1)} \\quad [KROK] \\quad {_u(l, m2)}",
            "odpowiedz_latex": znak,
            "rozwiazanie": roz(
                "Gdy ułamki mają ten sam licznik, większy jest ten, który ma MNIEJSZY mianownik "
                "(całość podzielono na mniej części, więc każda część jest większa).",
                f"{_txt('liczniki są równe, porównuję mianowniki: ')}{m1} {'>' if m1 > m2 else '<'} {m2}",
                f"{_u(l, m1)} {znak} {_u(l, m2)}",
            ),
        }
    if wariant == "z_polowa":
        m = random.choice([5, 7, 9, 11, 13, 4, 6, 8, 10, 12])
        l = random.choice([x for x in range(1, m) if 2 * x != m])
        znak = "<" if 2 * l < m else ">"
        pol = str(m // 2) if m % 2 == 0 else f"{m // 2}{{,}}5"
        return {
            "temat": "Porównywanie ułamków",
            "polecenie": "Wstaw znak <, > lub = (porównaj z połową):",
            "tresc_latex": f"{_u(l, m)} \\quad [KROK] \\quad \\frac{{1}}{{2}}",
            "odpowiedz_latex": znak,
            "rozwiazanie": roz(
                "Połowa mianownika to liczba, z którą porównujemy licznik: jeśli licznik jest mniejszy, ułamek jest mniejszy od połowy; "
                "jeśli większy — większy od połowy.",
                f"{_txt('połowa mianownika: ')}{m} : 2 = {pol}",
                f"{l} {znak} {pol}\\;\\Rightarrow\\;{_u(l, m)} {znak} \\frac{{1}}{{2}}",
            ),
        }
    if wariant == "z_jednoscia":
        m = random.randint(3, 12)
        l = random.choice([x for x in range(1, 2 * m) if x != m])
        znak = "<" if l < m else ">"
        return {
            "temat": "Porównywanie ułamków",
            "polecenie": "Wstaw znak <, > lub = (porównaj z jedynką):",
            "tresc_latex": f"{_u(l, m)} \\quad [KROK] \\quad 1",
            "odpowiedz_latex": znak,
            "rozwiazanie": roz(
                "Ułamek, w którym licznik jest mniejszy od mianownika, jest mniejszy od 1; "
                "gdy licznik jest większy od mianownika, ułamek jest większy od 1.",
                f"1 = {_u(m, m)}",
                f"{l} {znak} {m}\\;\\Rightarrow\\;{_u(l, m)} {znak} 1",
            ),
        }
    m = random.randint(5, 14)
    trzy = sorted(random.sample(range(1, m), 3))
    mieszane = trzy[:]
    random.shuffle(mieszane)
    return {
        "temat": "Porównywanie ułamków",
        "polecenie": "Ustaw ułamki w kolejności od najmniejszego do największego:",
        "tresc_latex": ", \\quad ".join(_u(x, m) for x in mieszane),
        "odpowiedz_latex": " < ".join(_u(x, m) for x in trzy),
        "rozwiazanie": roz(
            "Wszystkie ułamki mają ten sam mianownik, więc wystarczy ustawić liczniki od najmniejszego do największego.",
            f"{_txt('liczniki: ')}{', '.join(str(x) for x in trzy)}",
            " < ".join(_u(x, m) for x in trzy),
        ),
    }


def liczba_mieszana_na_niewlasciwy():
    m = random.randint(2, 10)
    c = random.randint(1, 9)
    l = random.randint(1, m - 1)
    licz = c * m + l
    return {
        "temat": "Liczby mieszane na ułamki niewłaściwe",
        "polecenie": "Zamień liczbę mieszaną na ułamek niewłaściwy:",
        "tresc_latex": f"{_mx(c, l, m)} = \\dots",
        "odpowiedz_latex": _u(licz, m),
        "rozwiazanie": roz(
            "Całości mnożymy przez mianownik i dodajemy licznik. Wynik to nowy licznik, a mianownik zostaje ten sam.",
            f"{c} \\cdot {m} + {l} = {c * m} + {l} = {licz}",
            f"{_mx(c, l, m)} = {_u(licz, m)}",
        ),
    }


def ulamek_jako_dzielenie():
    wariant = random.choice(["na_ulamek", "z_ulamka", "mieszana", "z_mieszana_liczba"])
    if wariant == "na_ulamek":
        m = random.randint(3, 12)
        l = random.randint(1, m - 1)
        return {
            "temat": "Ułamek jako wynik dzielenia",
            "polecenie": "Zapisz wynik dzielenia w postaci ułamka:",
            "tresc_latex": f"{l} : {m} =",
            "odpowiedz_latex": _u(l, m),
            "rozwiazanie": roz(
                "Kreska ułamkowa oznacza dzielenie: dzielną zapisujemy w liczniku, a dzielnik w mianowniku.",
                f"{l} : {m} = {_u(l, m)}",
            ),
        }
    if wariant == "z_ulamka":
        m = random.randint(3, 12)
        l = random.randint(1, m - 1)
        return {
            "temat": "Ułamek jako wynik dzielenia",
            "polecenie": "Zapisz ułamek w postaci dzielenia:",
            "tresc_latex": f"{_u(l, m)} = \\dots",
            "odpowiedz_latex": f"{l} : {m}",
            "rozwiazanie": roz(
                "Kreska ułamkowa oznacza dzielenie: licznik dzielimy przez mianownik.",
                f"{_u(l, m)} = {l} : {m}",
            ),
        }
    if wariant == "mieszana":
        m = random.randint(3, 9)
        c = random.randint(1, 9)
        r = random.randint(1, m - 1)
        licz = c * m + r
        return {
            "temat": "Ułamek jako wynik dzielenia",
            "polecenie": "Podziel z resztą i zapisz wynik jako liczbę mieszaną:",
            "tresc_latex": f"{licz} : {m} =",
            "odpowiedz_latex": _mx(c, r, m),
            "rozwiazanie": roz(
                "Dzielimy z resztą. Iloraz to całości, reszta to licznik ułamka, a dzielnik to mianownik.",
                f"{licz} : {m} = {c}{_txt(f' reszta {r}')}",
                f"{licz} : {m} = {_mx(c, r, m)}",
            ),
        }
    m = random.randint(3, 9)
    c = random.randint(1, 9)
    r = random.randint(1, m - 1)
    licz = c * m + r
    return {
        "temat": "Ułamek jako wynik dzielenia",
        "polecenie": "Zamień ułamek niewłaściwy na liczbę mieszaną (podziel licznik przez mianownik):",
        "tresc_latex": f"{_u(licz, m)} = \\dots",
        "odpowiedz_latex": _mx(c, r, m),
        "rozwiazanie": roz(
            "Licznik dzielimy przez mianownik z resztą. Iloraz to całości, reszta to nowy licznik, mianownik zostaje.",
            f"{licz} : {m} = {c}{_txt(f' reszta {r}')}",
            f"{_u(licz, m)} = {_mx(c, r, m)}",
        ),
    }


def _calosci_i_reszta(licz: int, m: int):
    """Z ułamka (licz/m) robi (całości, licznik, mianownik) po skróceniu; linie rozwiązania."""
    linie = []
    g = gcd(licz % m if licz % m else licz, m) if licz % m else 1
    c, r = divmod(licz, m)
    if r == 0:
        return c, 0, 1, linie
    if g > 1:
        # skracamy tylko część ułamkową
        pass
    g = gcd(r, m)
    mm = m
    if g > 1:
        linie.append(f"{_txt(f'skracam część ułamkową przez {g}: ')}{_u(r, m)} = {_u(r // g, m // g)}")
        r, mm = r // g, m // g
    return c, r, mm, linie


def dodawanie_i_odejmowanie_liczb_mieszanych():
    wariant = random.choice(["dod", "dod_przenoszenie", "odej", "odej_pozyczanie", "od_calosci"])
    m = random.randint(3, 10)
    if wariant == "dod":
        c1, c2 = random.randint(1, 9), random.randint(1, 9)
        l1 = random.randint(1, m - 2)
        l2 = random.randint(1, m - 1 - l1)
        licz = l1 + l2
        cc, rr, mm, linie = _calosci_i_reszta(licz, m)
        return {
            "temat": "Dodawanie i odejmowanie liczb mieszanych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_mx(c1, l1, m)} + {_mx(c2, l2, m)} =",
            "odpowiedz_latex": _mx(c1 + c2, rr, mm),
            "rozwiazanie": roz(
                "Osobno dodajemy całości i osobno ułamki o tym samym mianowniku (liczniki dodajemy, mianownik zostaje). "
                "Wynik skracamy, jeśli się da.",
                f"{_txt('całości: ')}{c1} + {c2} = {c1 + c2}",
                f"{_txt('ułamki: ')}{_u(l1, m)} + {_u(l2, m)} = {_u(licz, m)}",
                *linie,
                f"{_mx(c1, l1, m)} + {_mx(c2, l2, m)} = {_mx(c1 + c2, rr, mm)}",
            ),
        }
    if wariant == "dod_przenoszenie":
        c1, c2 = random.randint(1, 9), random.randint(1, 9)
        l1 = random.randint(m // 2 + 1, m - 1)
        l2 = random.randint(m - l1 + 1, m - 1)
        licz = l1 + l2  # >= m + 1? zawsze > m
        cc, rr, mm, linie = _calosci_i_reszta(licz, m)
        calosci = c1 + c2 + cc
        wynik = _mx(calosci, rr, mm) if rr else str(calosci)
        return {
            "temat": "Dodawanie i odejmowanie liczb mieszanych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_mx(c1, l1, m)} + {_mx(c2, l2, m)} =",
            "odpowiedz_latex": wynik,
            "rozwiazanie": roz(
                "Dodajemy osobno całości i osobno ułamki. Gdy suma ułamków jest większa od 1 (ułamek niewłaściwy), "
                "wyłączamy z niej całości i dodajemy je do wyniku.",
                f"{_txt('całości: ')}{c1} + {c2} = {c1 + c2}",
                f"{_txt('ułamki: ')}{_u(l1, m)} + {_u(l2, m)} = {_u(licz, m)} = {_mx(licz // m, licz % m, m)}",
                f"{c1 + c2} + {licz // m} = {c1 + c2 + licz // m}",
                *linie,
                f"{_mx(c1, l1, m)} + {_mx(c2, l2, m)} = {wynik}",
            ),
        }
    if wariant == "odej":
        c1 = random.randint(3, 12)
        c2 = random.randint(1, c1 - 1)
        l2 = random.randint(1, m - 2)
        l1 = random.randint(l2 + 1, m - 1)
        licz = l1 - l2
        cc, rr, mm, linie = _calosci_i_reszta(licz, m)
        calosci = c1 - c2
        wynik = _mx(calosci, rr, mm)
        return {
            "temat": "Dodawanie i odejmowanie liczb mieszanych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_mx(c1, l1, m)} - {_mx(c2, l2, m)} =",
            "odpowiedz_latex": wynik,
            "rozwiazanie": roz(
                "Osobno odejmujemy całości i osobno ułamki o tym samym mianowniku (liczniki odejmujemy, mianownik zostaje).",
                f"{_txt('całości: ')}{c1} - {c2} = {c1 - c2}",
                f"{_txt('ułamki: ')}{_u(l1, m)} - {_u(l2, m)} = {_u(licz, m)}",
                *linie,
                f"{_mx(c1, l1, m)} - {_mx(c2, l2, m)} = {wynik}",
            ),
        }
    if wariant == "odej_pozyczanie":
        c1 = random.randint(3, 12)
        c2 = random.randint(1, c1 - 1)
        l1 = random.randint(1, m - 2)
        l2 = random.randint(l1 + 1, m - 1)
        # pożyczamy jedną całość: c1 l1/m = (c1-1) (l1+m)/m
        nowy_licz = l1 + m
        licz = nowy_licz - l2
        calosci = c1 - 1 - c2
        cc, rr, mm, linie = _calosci_i_reszta(licz, m)
        calosci += cc
        wynik = _mx(calosci, rr, mm) if rr else str(calosci)
        return {
            "temat": "Dodawanie i odejmowanie liczb mieszanych",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{_mx(c1, l1, m)} - {_mx(c2, l2, m)} =",
            "odpowiedz_latex": wynik,
            "rozwiazanie": roz(
                "Ułamek odjemnej jest mniejszy od ułamka odjemnika, więc „pożyczamy” jedną całość i zamieniamy ją na ułamek o tym samym mianowniku.",
                f"{_mx(c1, l1, m)} = {_mx(c1 - 1, nowy_licz, m)}\\quad{_txt(f'(1 = {m}/{m})')}",
                f"{_txt('całości: ')}{c1 - 1} - {c2} = {c1 - 1 - c2}",
                f"{_txt('ułamki: ')}{_u(nowy_licz, m)} - {_u(l2, m)} = {_u(licz, m)}",
                *([f"{_u(licz, m)} = {_mx(licz // m, licz % m, m)}"] if licz >= m else []),
                *linie,
                f"{_mx(c1, l1, m)} - {_mx(c2, l2, m)} = {wynik}",
            ),
        }
    # od całości: n - l/m  albo n - c l/m
    n = random.randint(2, 10)
    l = random.randint(1, m - 1)
    licz = m - l
    cc, rr, mm, linie = _calosci_i_reszta(licz, m)
    wynik = _mx(n - 1, rr, mm)
    return {
        "temat": "Dodawanie i odejmowanie liczb mieszanych",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{n} - {_u(l, m)} =",
        "odpowiedz_latex": wynik,
        "rozwiazanie": roz(
            "Od liczby naturalnej odejmujemy ułamek tak: jedną całość zamieniamy na ułamek o tym samym mianowniku.",
            f"{n} = {n - 1} + 1 = {_mx(n - 1, m, m)}",
            f"{_u(m, m)} - {_u(l, m)} = {_u(licz, m)}",
            *linie,
            f"{n} - {_u(l, m)} = {wynik}",
        ),
    }


_MIARY_ULAMKOW = [
    # (nazwa małej: l.poj., l.mn. 2-4, l.mn. 5+), dopełniacz większej, ile małych w większej
    (("minuta", "minuty", "minut"), "godziny", 60),
    (("godzina", "godziny", "godzin"), "doby", 24),
    (("doba", "doby", "dób"), "tygodnia", 7),
    (("miesiąc", "miesiące", "miesięcy"), "roku", 12),
    (("milimetr", "milimetry", "milimetrów"), "centymetra", 10),
    (("centymetr", "centymetry", "centymetrów"), "metra", 100),
    (("dekagram", "dekagramy", "dekagramów"), "kilograma", 100),
]


def ulamek_jako_czesc_miary():
    (j, k, w), wieksza, ile = random.choice(_MIARY_ULAMKOW)
    n = random.randint(1, ile - 1)
    nazwa = forma(n, j, k, w)
    return {
        "temat": "Ułamek jako część miary",
        "polecenie": f"Jaką częścią {wieksza} jest {n} {nazwa}? Zapisz ułamkiem (skróć, jeśli się da).",
        "tresc_latex": "",
        "odpowiedz_latex": _fr_tex(Fraction(n, ile)),
        "rozwiazanie": roz(
            f"W jednej jednostce większej mieści się {ile} jednostek mniejszych. "
            "Ułamek zapisujemy tak: licznik to liczba jednostek mniejszych, mianownik — ile ich jest w całości.",
            f"{_u(n, ile)}",
            *_skracanie(n, ile),
        ),
    }


def ulamek_na_osi_liczbowej():
    wariant = random.choice(["od_zera", "od_calkowitej", "ktory_punkt"])
    m = random.randint(3, 10)
    if wariant == "od_zera":
        k = random.randint(1, m - 1)
        return {
            "temat": "Ułamki na osi liczbowej",
            "polecenie": f"Odcinek jednostkowy na osi (od 0 do 1) podzielono na {m} {forma(m, 'równą część', 'równe części', 'równych części')}. "
            f"Jaką liczbę oznacza punkt leżący na {k}. kresce za zerem?",
            "tresc_latex": "",
            "odpowiedz_latex": _u(k, m),
            "rozwiazanie": roz(
                "Mianownik to liczba równych części odcinka jednostkowego, a licznik mówi, którą kreskę liczymy od zera.",
                f"{_txt('mianownik: ')}{m}{_txt(', licznik: ')}{k}",
                _u(k, m),
            ),
        }
    if wariant == "od_calkowitej":
        c = random.randint(1, 8)
        k = random.randint(1, m - 1)
        return {
            "temat": "Ułamki na osi liczbowej",
            "polecenie": f"Odcinek osi między liczbami {c} i {c + 1} podzielono na {m} {forma(m, 'równą część', 'równe części', 'równych części')}. "
            f"Jaką liczbę oznacza punkt leżący na {k}. kresce za liczbą {c}?",
            "tresc_latex": "",
            "odpowiedz_latex": _mx(c, k, m),
            "rozwiazanie": roz(
                "Punkt leży między dwiema liczbami całkowitymi, więc to liczba mieszana: całości to mniejsza z nich, "
                "a ułamek mówi, którą kreskę liczymy od niej.",
                f"{_txt('całości: ')}{c}{_txt(', ułamek: ')}{_u(k, m)}",
                _mx(c, k, m),
            ),
        }
    k = random.randint(1, m - 1)
    return {
        "temat": "Ułamki na osi liczbowej",
        "polecenie": f"Odcinek jednostkowy podzielono na {m} {forma(m, 'równą część', 'równe części', 'równych części')}. Na której kresce za zerem trzeba zaznaczyć liczbę {_u(k, m)}?",
        "tresc_latex": "",
        "odpowiedz_latex": _txt(f"na {k}. kresce"),
        "rozwiazanie": roz(
            "Licznik ułamka mówi, którą kreskę liczymy od zera, a mianownik — na ile części podzielono odcinek jednostkowy.",
            f"{_txt('licznik: ')}{k}{_txt(', więc na ')}{k}{_txt('. kresce')}",
        ),
    }


# ------------------------------------------------------------------ UŁAMKI DZIESIĘTNE
_NAZWY_RZEDOW = [
    ("dziesiątek", 10, 1),
    ("jedności", 1, 0),
    ("części dziesiątych", None, 1),
    ("części setnych", None, 2),
    ("części tysięcznych", None, 3),
]


def cyfry_w_ulamku_dziesietnym():
    calosc = random.randint(10, 99)
    po = random.randint(100, 999)
    liczba = f"{calosc},{po}"
    cyfry_calosc = str(calosc)
    cyfry_po = str(po)
    rzedy = [
        ("dziesiątek", cyfry_calosc[0]),
        ("jedności", cyfry_calosc[1]),
        ("części dziesiątych", cyfry_po[0]),
        ("części setnych", cyfry_po[1]),
        ("części tysięcznych", cyfry_po[2]),
    ]
    nazwa, cyfra = random.choice(rzedy)
    return {
        "temat": "Cyfry w ułamku dziesiętnym",
        "polecenie": f"Podaj cyfrę {nazwa} w liczbie {liczba}.",
        "tresc_latex": "",
        "odpowiedz_latex": cyfra,
        "rozwiazanie": roz(
            "Przed przecinkiem są jedności, dziesiątki, setki…, a po przecinku kolejno: części dziesiąte, setne, tysięczne.",
            f"{_txt(f'liczba {liczba}: dziesiątki ')}{cyfry_calosc[0]}{_txt(', jedności ')}{cyfry_calosc[1]}{_txt(', dziesiąte ')}{cyfry_po[0]}{_txt(', setne ')}{cyfry_po[1]}{_txt(', tysięczne ')}{cyfry_po[2]}",
            f"{_txt(f'cyfra {nazwa}: ')}{cyfra}",
        ),
    }


def _losuj_dwa_dziesietne():
    """Dwie liczby, które łatwo pomylić: różnią się dopiero na dalszych miejscach po przecinku."""
    c = random.randint(0, 40)
    p1 = random.randint(1, 3)
    cyfry1 = "".join(random.choice("0123456789") for _ in range(p1))
    if not cyfry1.strip("0"):
        cyfry1 = cyfry1[:-1] + str(random.randint(1, 9))
    a = Decimal(f"{c}.{cyfry1}")
    cyfry2 = list(cyfry1)
    # zmiana jednej cyfry albo dopisanie cyfry
    if random.choice([True, False]) and len(cyfry2) > 0:
        i = random.randrange(len(cyfry2))
        cyfry2[i] = str(random.randint(0, 9))
    else:
        cyfry2.append(str(random.randint(0, 9)))
    if len(cyfry2) > 3:
        cyfry2 = cyfry2[:3]
    b = Decimal(f"{c}.{''.join(cyfry2)}")
    if random.choice([True, False]):
        a, b = b, a
    return a, b


def porownywanie_ulamkow_dziesietnych():
    if random.choice(["dwie", "dwie", "trzy"]) == "dwie":
        a, b = _losuj_dwa_dziesietne()
        znak = "<" if a < b else (">" if a > b else "=")
        n = max(-a.as_tuple().exponent, -b.as_tuple().exponent)
        pa, pb = _dec_cyfr(a, n), _dec_cyfr(b, n)
        return {
            "temat": "Porównywanie ułamków dziesiętnych",
            "polecenie": "Wstaw znak <, > lub =:",
            "tresc_latex": f"{_txt(_dec_cyfr(a, -a.as_tuple().exponent))} \\quad [KROK] \\quad {_txt(_dec_cyfr(b, -b.as_tuple().exponent))}",
            "odpowiedz_latex": znak,
            "rozwiazanie": roz(
                "Dopisujemy zera, żeby obie liczby miały tyle samo cyfr po przecinku, i porównujemy cyfry po kolei od lewej: "
                "najpierw całości, potem części dziesiąte, setne, tysięczne. Więcej cyfr po przecinku wcale nie znaczy „większa liczba”.",
                f"{_txt(pa)} \\quad {_txt('i')} \\quad {_txt(pb)}",
                f"{_txt(pa)} {znak} {_txt(pb)}",
            ),
        }
    c = random.randint(0, 20)
    cyfry = random.sample(["1", "2", "3", "4", "5", "6", "7", "8", "9"], 3)
    liczby = sorted({Decimal(f"{c}.{cyfry[0]}"), Decimal(f"{c}.{cyfry[0]}{cyfry[1]}"), Decimal(f"{c}.{cyfry[1]}"), Decimal(f"{c}.{cyfry[2]}{cyfry[0]}")})
    mieszane = liczby[:]
    random.shuffle(mieszane)
    return {
        "temat": "Porównywanie ułamków dziesiętnych",
        "polecenie": "Ustaw liczby w kolejności od najmniejszej do największej:",
        "tresc_latex": ";\\quad ".join(_txt(_dec(x)) for x in mieszane),
        "odpowiedz_latex": " < ".join(_txt(_dec(x)) for x in liczby),
        "rozwiazanie": roz(
            "Dopisujemy zera, żeby wszystkie liczby miały tyle samo cyfr po przecinku, i porównujemy po kolei od lewej.",
            "\\quad ".join(_txt(_dec_cyfr(x, 2)) for x in mieszane),
            " < ".join(_txt(_dec_cyfr(x, 2)) for x in liczby),
            " < ".join(_txt(_dec(x)) for x in liczby),
        ),
    }


def rozne_zapisy_ulamka_dziesietnego():
    wariant = random.choice(["dopisz_zera", "usun_zera", "naturalna"])
    if wariant == "dopisz_zera":
        n = random.randint(1, 2)
        extra = random.randint(1, 2)
        d = Decimal(f"{random.randint(0, 30)}.{random.randint(1, 9)}{random.randint(1, 9) if n == 2 else ''}")
        po = n
        cel = po + extra
        return {
            "temat": "Różne zapisy ułamka dziesiętnego",
            "polecenie": f"Zapisz liczbę z {cel} cyframi po przecinku (bez zmiany wartości):",
            "tresc_latex": f"{_txt(_dec_cyfr(d, po))} = \\dots",
            "odpowiedz_latex": _txt(_dec_cyfr(d, cel)),
            "rozwiazanie": roz(
                "Dopisanie zer na końcu po przecinku nie zmienia wartości liczby (tak jak rozszerzanie ułamka).",
                f"{_txt(_dec_cyfr(d, po))} = {_txt(_dec_cyfr(d, cel))}",
            ),
        }
    if wariant == "usun_zera":
        d = Decimal(f"{random.randint(0, 30)}.{random.randint(1, 9)}")
        z = random.randint(1, 3)
        zapis = _dec_cyfr(d, 1) + "0" * z
        return {
            "temat": "Różne zapisy ułamka dziesiętnego",
            "polecenie": "Zapisz liczbę w najprostszej postaci (bez zbędnych zer na końcu):",
            "tresc_latex": f"{_txt(zapis)} = \\dots",
            "odpowiedz_latex": _txt(_dec(d)),
            "rozwiazanie": roz(
                "Zera na końcu po przecinku można pominąć. Nie wolno pomijać zer przed ostatnią cyfrą różną od zera "
                "(0,05 to nie to samo co 0,5).",
                f"{_txt(zapis)} = {_txt(_dec(d))}",
            ),
        }
    n = random.randint(2, 99)
    miejsc = random.randint(1, 2)
    return {
        "temat": "Różne zapisy ułamka dziesiętnego",
        "polecenie": f"Zapisz liczbę naturalną jako ułamek dziesiętny z {miejsc} {forma(miejsc, 'cyfrą', 'cyframi', 'cyframi')} po przecinku:",
        "tresc_latex": f"{n} = \\dots",
        "odpowiedz_latex": _txt(f"{n},{'0' * miejsc}"),
        "rozwiazanie": roz(
            "Każdą liczbę naturalną można zapisać jako ułamek dziesiętny: stawiamy przecinek i dopisujemy zera.",
            f"{n} = {_txt(f'{n},{chr(48) * miejsc}')}",
        ),
    }


_DWUMIANOWANE = [
    # (jednostka duża, mała, ile małych w dużej, liczba miejsc po przecinku, wzór formy małej: (1, 2-4, 5+))
    ("m", "cm", 100, 2),
    ("km", "m", 1000, 3),
    ("cm", "mm", 10, 1),
    ("kg", "dag", 100, 2),
    ("kg", "g", 1000, 3),
    ("t", "kg", 1000, 3),
    ("zł", "gr", 100, 2),
]


def wyrazenia_dwumianowane_na_ulamek():
    duza, mala, ile, miejsc = random.choice(_DWUMIANOWANE)
    d = random.randint(1, 9)
    m = random.choice([x for x in range(1, ile) if duza == "zł" or x % 10])
    wynik = Decimal(d) + Decimal(m) / Decimal(ile)
    pelny = _dec_cyfr(wynik, miejsc)
    if random.choice([True, False]):
        return {
            "temat": "Wyrażenia dwumianowane i ułamki dziesiętne",
            "polecenie": f"Zapisz w {duza} jako ułamek dziesiętny:",
            "tresc_latex": f"{d}\\text{{ {duza} }}{m}\\text{{ {mala}}} = \\dots\\text{{ {duza}}}",
            "odpowiedz_latex": f"{_txt(f'{pelny} {duza}')}",
            "rozwiazanie": roz(
                f"1 {mala} = {_dec(Decimal(1) / Decimal(ile))} {duza}, więc część „{mala}” to ułamek dziesiętny z {miejsc} "
                f"{forma(miejsc, 'cyfrą', 'cyframi', 'cyframi')} po przecinku. Brakujące miejsca wypełniamy zerami z przodu.",
                f"{m}\\text{{ {mala} }}= {_txt(_dec_cyfr(Decimal(m) / Decimal(ile), miejsc))}\\text{{ {duza}}}",
                f"{d}\\text{{ {duza} }}{m}\\text{{ {mala} }}= {_txt(f'{pelny} {duza}')}",
            ),
        }
    return {
        "temat": "Wyrażenia dwumianowane i ułamki dziesiętne",
        "polecenie": f"Zapisz w {duza} i {mala}:",
        "tresc_latex": f"{_txt(pelny)}\\text{{ {duza}}} = \\dots\\text{{ {duza} }}\\dots\\text{{ {mala}}}",
        "odpowiedz_latex": f"{d}\\text{{ {duza} }}{m}\\text{{ {mala}}}",
        "rozwiazanie": roz(
            f"Część całkowita to {duza}. Cyfry po przecinku ({miejsc} {forma(miejsc, 'miejsce', 'miejsca', 'miejsc')}) to {mala} — "
            "bez zer z przodu.",
            f"{_txt('przed przecinkiem: ')}{d}\\text{{ {duza}}}{_txt(', po przecinku: ')}{_txt(pelny.split(',')[1])}",
            f"{_txt(f'{pelny} {duza} = ')}{d}\\text{{ {duza} }}{m}\\text{{ {mala}}}",
        ),
    }


def dodawanie_dziesietnych_rozna_liczba_miejsc():
    wariant = random.choice(["dod", "odej", "od_naturalnej"])
    if wariant == "od_naturalnej":
        n = random.randint(2, 30)
        po = random.randint(1, 3)
        d = Decimal(f"0.{random.randint(1, 10 ** po - 1):0{po}d}")
        wynik = Decimal(n) - d
        return {
            "temat": "Dodawanie i odejmowanie — różna liczba miejsc po przecinku",
            "polecenie": "Oblicz pisemnie (dopisz zera):",
            "tresc_latex": f"{n} - {_txt(_dec_cyfr(d, po))} =",
            "odpowiedz_latex": _txt(_dec(wynik)),
            "rozwiazanie": roz(
                "Do liczby naturalnej dopisujemy przecinek i tyle zer, ile cyfr po przecinku ma druga liczba. "
                "Potem odejmujemy, przecinek pod przecinkiem.",
                f"{n} = {_txt(_dec_cyfr(Decimal(n), po))}",
                kolumny(_dec_cyfr(Decimal(n), po), "-", _dec_cyfr(d, po), _dec_cyfr(wynik, po)),
                f"{n} - {_txt(_dec_cyfr(d, po))} = {_txt(_dec(wynik))}",
            ),
        }
    p1, p2 = random.sample([1, 2, 3], 2)
    a = Decimal(f"{random.randint(1, 85)}.{random.randint(1, 10 ** p1 - 1):0{p1}d}")
    b = Decimal(f"{random.randint(1, 60)}.{random.randint(1, 10 ** p2 - 1):0{p2}d}")
    n = max(p1, p2)
    if wariant == "odej":
        if a < b:
            a, b = b, a
        p1, p2 = (-a.as_tuple().exponent, -b.as_tuple().exponent)
        wynik = a - b
        znak, slowo = "-", "odejmujemy"
    else:
        wynik = a + b
        znak, slowo = "+", "dodajemy"
    pa, pb = -a.as_tuple().exponent, -b.as_tuple().exponent
    n = max(pa, pb)
    return {
        "temat": "Dodawanie i odejmowanie — różna liczba miejsc po przecinku",
        "polecenie": "Oblicz pisemnie (dopisz zera, przecinek pod przecinkiem):",
        "tresc_latex": f"{_txt(_dec_cyfr(a, pa))} {znak} {_txt(_dec_cyfr(b, pb))} =",
        "odpowiedz_latex": _txt(_dec(wynik)),
        "rozwiazanie": roz(
            f"Liczby mają różną liczbę cyfr po przecinku, więc dopisujemy zera ({n} {forma(n, 'miejsce', 'miejsca', 'miejsc')} po przecinku), "
            f"podpisujemy przecinek pod przecinkiem i {slowo} jak liczby naturalne.",
            f"{_txt(_dec_cyfr(a, pa))} = {_txt(_dec_cyfr(a, n))}\\quad {_txt(_dec_cyfr(b, pb))} = {_txt(_dec_cyfr(b, n))}",
            kolumny(_dec_cyfr(a, n), znak, _dec_cyfr(b, n), _dec_cyfr(wynik, n)),
            f"{_txt(_dec_cyfr(a, pa))} {znak} {_txt(_dec_cyfr(b, pb))} = {_txt(_dec(wynik))}",
        ),
    }


_LADNE_DZIESIETNE = ["0.5", "0.2", "0.4", "0.6", "0.8", "0.25", "0.75", "0.05", "0.35", "0.04", "0.12", "0.45", "1.5", "2.25", "3.6", "4.75", "0.125", "0.375", "1.2", "2.4", "5.04", "0.08", "6.8"]


def ulamek_dziesietny_na_zwykly():
    s = random.choice(_LADNE_DZIESIETNE)
    d = Decimal(s)
    miejsc = len(s.split(".")[1])
    mian = 10 ** miejsc
    licz_calosc = int(d * mian)  # licznik całej liczby jako ułamka niewłaściwego
    c, r = divmod(licz_calosc, mian)
    zapis0 = _mx(c, r, mian)
    f = Fraction(licz_calosc, mian)
    wynik = _fr_tex(f)
    linie = [f"{_txt(_dec_cyfr(d, miejsc))} = {zapis0}"]
    g = gcd(r, mian)
    if g > 1:
        rr = r // g
        mm = mian // g
        linie.append(f"{_txt(f'skracam część ułamkową przez {g}: ')}{_u(r, mian)} = {_u(rr, mm)}")
    return {
        "temat": "Ułamek dziesiętny na ułamek zwykły",
        "polecenie": "Zapisz w postaci ułamka zwykłego lub liczby mieszanej (skróć, jeśli się da):",
        "tresc_latex": f"{_txt(_dec_cyfr(d, miejsc))} = \\dots",
        "odpowiedz_latex": wynik,
        "rozwiazanie": roz(
            f"Po przecinku {miejsc} {forma(miejsc, 'cyfra', 'cyfry', 'cyfr')}, więc mianownik to {mian}. "
            "Cyfry po przecinku (bez zer z przodu) to licznik, a liczba przed przecinkiem — całości. Potem skracamy.",
            *linie,
            f"{_txt(_dec_cyfr(d, miejsc))} = {wynik}",
        ),
    }


# ------------------------------------------------------------------ FIGURY GEOMETRYCZNE
def rodzaje_katow():
    def nazwa(x: int) -> str:
        if x < 90:
            return "ostry"
        if x == 90:
            return "prosty"
        if x < 180:
            return "rozwarty"
        if x == 180:
            return "półpełny"
        if x < 360:
            return "wklęsły"
        return "pełny"

    if random.choice([True, False]):
        x = random.choice([random.randint(5, 85), 90, random.randint(95, 175), 180, random.randint(185, 355), 360])
        return {
            "temat": "Rodzaje kątów",
            "polecenie": "Jaki to kąt (ostry, prosty, rozwarty, półpełny, wklęsły czy pełny)?",
            "tresc_latex": f"{x}^\\circ",
            "odpowiedz_latex": _txt(nazwa(x)),
            "rozwiazanie": roz(
                "Ostry < 90°, prosty = 90°, rozwarty między 90° a 180°, półpełny = 180°, wklęsły między 180° a 360°, pełny = 360°.",
                f"{x}^\\circ{_txt(f' — kąt {nazwa(x)}')}",
            ),
        }
    kat = random.choice(["ostre", "rozwarte"])
    pasujace = [random.randint(10, 85) for _ in range(2)] if kat == "ostre" else [random.randint(95, 175) for _ in range(2)]
    inne = [90, 180] + ([random.randint(95, 175)] if kat == "ostre" else [random.randint(10, 85)])
    wszystkie = pasujace + inne
    random.shuffle(wszystkie)
    odp = sorted(x for x in wszystkie if nazwa(x) == ("ostry" if kat == "ostre" else "rozwarty"))
    return {
        "temat": "Rodzaje kątów",
        "polecenie": f"Wypisz miary kątów {kat} spośród podanych:",
        "tresc_latex": ",\\quad ".join(f"{x}^\\circ" for x in wszystkie),
        "odpowiedz_latex": ",\\quad ".join(f"{x}^\\circ" for x in odp),
        "rozwiazanie": roz(
            "Kąt ostry ma mniej niż 90°. Kąt rozwarty ma więcej niż 90° i mniej niż 180°.",
            *[f"{x}^\\circ{_txt(f' — {nazwa(x)}')}" for x in wszystkie],
        ),
    }


def okrag_i_kolo():
    wariant = random.choice(["r_na_d", "d_na_r", "polozenie"])
    j = random.choice(["cm", "dm", "m"])
    if wariant == "r_na_d":
        r = random.randint(2, 40)
        return {
            "temat": "Okrąg i koło",
            "polecenie": "Oblicz średnicę koła o podanym promieniu:",
            "tresc_latex": f"r = {r}\\text{{ {j}}}",
            "odpowiedz_latex": f"{2 * r}\\text{{ {j}}}",
            "rozwiazanie": roz(
                "Średnica to cięciwa przechodząca przez środek koła. Jest dwa razy dłuższa od promienia.",
                "d = 2 \\cdot r",
                f"d = 2 \\cdot {r}\\text{{ {j} }}= {2 * r}\\text{{ {j}}}",
            ),
        }
    if wariant == "d_na_r":
        r = random.randint(2, 40)
        return {
            "temat": "Okrąg i koło",
            "polecenie": "Oblicz promień koła o podanej średnicy:",
            "tresc_latex": f"d = {2 * r}\\text{{ {j}}}",
            "odpowiedz_latex": f"{r}\\text{{ {j}}}",
            "rozwiazanie": roz(
                "Promień jest dwa razy krótszy od średnicy, więc średnicę dzielimy przez 2.",
                "r = d : 2",
                f"r = {2 * r}\\text{{ {j} }}: 2 = {r}\\text{{ {j}}}",
            ),
        }
    r = random.randint(3, 15)
    x = random.choice([r, random.randint(1, r - 1), random.randint(r + 1, r + 10)])
    if x == r:
        odp = "na okręgu"
        opis = "równa się promieniowi, więc punkt leży na okręgu"
    elif x < r:
        odp = "wewnątrz koła"
        opis = "jest mniejsza od promienia, więc punkt leży wewnątrz koła"
    else:
        odp = "na zewnątrz koła"
        opis = "jest większa od promienia, więc punkt leży na zewnątrz koła"
    return {
        "temat": "Okrąg i koło",
        "polecenie": f"Okrąg ma promień {r} {j}. Punkt P jest oddalony od jego środka o {x} {j}. "
        "Gdzie leży punkt P: na okręgu, wewnątrz koła czy na zewnątrz koła?",
        "tresc_latex": "",
        "odpowiedz_latex": _txt(odp),
        "rozwiazanie": roz(
            "Porównujemy odległość punktu od środka z promieniem: równa — punkt na okręgu, mniejsza — wewnątrz koła, większa — na zewnątrz.",
            f"{x}\\text{{ {j} }}{'=' if x == r else ('<' if x < r else '>')}\\; {r}\\text{{ {j}}}",
            _txt(f"odległość {opis}"),
        ),
    }


_WIELOKATY = {3: "trójkąt", 4: "czworokąt", 5: "pięciokąt", 6: "sześciokąt", 7: "siedmiokąt", 8: "ośmiokąt", 9: "dziewięciokąt", 10: "dziesięciokąt"}


def _elementy_wielokata(n: int) -> dict:
    return {
        "boki": forma(n, "bok", "boki", "boków"),
        "kąty": forma(n, "kąt", "kąty", "kątów"),
        "wierzchołki": forma(n, "wierzchołek", "wierzchołki", "wierzchołków"),
    }


def wielokaty():
    n = random.randint(3, 10)
    nazwa = _WIELOKATY[n]
    el = _elementy_wielokata(n)
    if random.choice([True, False]):
        co = random.choice(["boków", "kątów", "wierzchołków"])
        return {
            "temat": "Wielokąty",
            "polecenie": f"Ile {co} ma {nazwa}?",
            "tresc_latex": "",
            "odpowiedz_latex": str(n),
            "rozwiazanie": roz(
                "Nazwa wielokąta mówi, ile ma kątów. W każdym wielokącie liczba boków jest równa liczbie kątów i liczbie wierzchołków.",
                _txt(f"{nazwa} ma {n} {el['kąty']}, więc też {n} {el['boki']} i {n} {el['wierzchołki']}"),
            ),
        }
    co = random.choice(["boki", "kąty", "wierzchołki"])
    return {
        "temat": "Wielokąty",
        "polecenie": f"Jak nazywa się wielokąt, który ma {n} {el[co]}?",
        "tresc_latex": "",
        "odpowiedz_latex": _txt(nazwa),
        "rozwiazanie": roz(
            "Nazwa wielokąta pochodzi od liczby jego kątów (trójkąt, czworokąt, pięciokąt, …). "
            "Liczba boków, kątów i wierzchołków jest taka sama.",
            f"{n}{_txt(f' → {nazwa}')}",
        ),
    }



def dlugosc_lamanej():
    ile = random.choice([3, 3, 4])
    litery = "ABCDE"[: ile + 1]
    odcinki = []
    for i in range(ile):
        mm = random.randint(12, 98)
        odcinki.append(mm)
    opisy = []
    for i, mm in enumerate(odcinki):
        nazwa = f"|{litery[i]}{litery[i + 1]}|"
        cm, r = divmod(mm, 10)
        if random.choice([True, False]) and r:
            opisy.append((nazwa, f"{cm}\\text{{ cm }}{r}\\text{{ mm}}"))
        else:
            opisy.append((nazwa, f"{mm}\\text{{ mm}}"))
    suma = sum(odcinki)
    cm, r = divmod(suma, 10)
    return {
        "temat": "Długość łamanej",
        "polecenie": f"Łamana {litery} składa się z {ile} odcinków. Oblicz jej długość i zapisz wynik w centymetrach i milimetrach.",
        "tresc_latex": ",\\quad ".join(f"{n} = {o}" for n, o in opisy),
        "odpowiedz_latex": f"{suma}\\text{{ mm}} = {cm}\\text{{ cm }}{r}\\text{{ mm}}" if r else f"{suma}\\text{{ mm}} = {cm}\\text{{ cm}}",
        "rozwiazanie": roz(
            "Długość łamanej to suma długości jej odcinków. Wszystkie długości zamieniamy na milimetry (1 cm = 10 mm) i dodajemy.",
            *[f"{n} = {mm}\\text{{ mm}}" for (n, _), mm in zip(opisy, odcinki)],
            " + ".join(str(x) for x in odcinki) + f" = {suma}\\text{{ mm}}",
            f"{suma}\\text{{ mm}} = {cm}\\text{{ cm }}{r}\\text{{ mm}}" if r else f"{suma}\\text{{ mm}} = {cm}\\text{{ cm}}",
        ),
    }


def skala():
    wariant = random.choice(["rzeczywista", "plan_metry", "na_planie", "powiekszenie"])
    if wariant == "rzeczywista":
        n = random.choice([2, 5, 10, 20, 50, 100, 200])
        x = random.randint(2, 25)
        cm = x * n
        if cm >= 100 and cm % 100 == 0:
            odp = f"{cm}\\text{{ cm}} = {cm // 100}\\text{{ m}}"
        else:
            odp = f"{cm}\\text{{ cm}}"
        return {
            "temat": "Skala",
            "polecenie": f"Odcinek na rysunku w skali 1 : {n} ma {x} cm. Jaką długość ma ten odcinek w rzeczywistości?",
            "tresc_latex": "",
            "odpowiedz_latex": odp,
            "rozwiazanie": roz(
                f"Skala 1 : {n} oznacza, że rzeczywiste wymiary są {n} razy większe niż na rysunku. Mnożymy długość z rysunku przez {n}.",
                f"{x} \\cdot {n} = {cm}\\text{{ cm}}",
                *([f"{cm}\\text{{ cm}} = {cm // 100}\\text{{ m}}"] if cm >= 100 and cm % 100 == 0 else []),
            ),
        }
    if wariant == "plan_metry":
        n = random.choice([100, 200, 500, 1000])
        x = random.randint(2, 18)
        cm = x * n
        m = cm // 100
        return {
            "temat": "Skala",
            "polecenie": f"Na planie w skali 1 : {n} odległość między dwoma budynkami wynosi {x} cm. Ile metrów jest między nimi w rzeczywistości?",
            "tresc_latex": "",
            "odpowiedz_latex": f"{m}\\text{{ m}}",
            "rozwiazanie": roz(
                f"1 cm na planie to {n} cm w rzeczywistości. Mnożymy odległość z planu przez {n} i zamieniamy centymetry na metry (1 m = 100 cm).",
                f"{x} \\cdot {n} = {cm}\\text{{ cm}}",
                f"{cm}\\text{{ cm}} : 100 = {m}\\text{{ m}}",
            ),
        }
    if wariant == "na_planie":
        n = random.choice([100, 200, 500, 1000])
        x = random.randint(2, 18)
        m = x * n // 100
        return {
            "temat": "Skala",
            "polecenie": f"Rzeczywista odległość wynosi {m} m. Ile centymetrów ma odcinek, który ją przedstawia na planie w skali 1 : {n}?",
            "tresc_latex": "",
            "odpowiedz_latex": f"{x}\\text{{ cm}}",
            "rozwiazanie": roz(
                f"Rzeczywiste {m} m zamieniamy na centymetry, a potem dzielimy przez {n} (na planie wymiary są {n} razy mniejsze).",
                f"{m}\\text{{ m }}= {m * 100}\\text{{ cm}}",
                f"{m * 100} : {n} = {x}\\text{{ cm}}",
            ),
        }
    n = random.choice([2, 3, 4, 5, 10])
    rzecz = random.randint(2, 12)
    na_rys = rzecz * n
    return {
        "temat": "Skala",
        "polecenie": f"Mały owad narysowano w skali {n} : 1 (powiększenie). Na rysunku ma {na_rys} mm. Jaką długość ma w rzeczywistości?",
        "tresc_latex": "",
        "odpowiedz_latex": f"{rzecz}\\text{{ mm}}",
        "rozwiazanie": roz(
            f"Skala {n} : 1 oznacza powiększenie: rysunek jest {n} razy większy od rzeczywistego przedmiotu. Długość z rysunku dzielimy przez {n}.",
            f"{na_rys} : {n} = {rzecz}\\text{{ mm}}",
        ),
    }


# ------------------------------------------------------------------ POLA FIGUR
def pole_i_obwod_prostokata():
    a = random.randint(2, 20)
    b = random.choice([x for x in range(2, 20) if x != a])
    j = random.choice(["cm", "dm", "m"])
    return {
        "temat": "Pole i obwód prostokąta",
        "polecenie": "Oblicz pole i obwód prostokąta (pole to nie to samo co obwód!):",
        "tresc_latex": f"a = {a}\\text{{ {j}}}, \\quad b = {b}\\text{{ {j}}}",
        "odpowiedz_latex": f"P = {a * b}\\text{{ {j}}}^2, \\quad O = {2 * (a + b)}\\text{{ {j}}}",
        "rozwiazanie": roz(
            "Pole to liczba jednostkowych kwadratów w figurze: $P = a \\cdot b$ (jednostki kwadratowe). "
            "Obwód to suma długości boków: $O = 2 \\cdot (a + b)$ (zwykłe jednostki długości).",
            f"P = {a} \\cdot {b} = {a * b}\\text{{ {j}}}^2",
            f"O = 2 \\cdot ({a} + {b}) = 2 \\cdot {a + b} = {2 * (a + b)}\\text{{ {j}}}",
        ),
    }


def brakujacy_bok_prostokata():
    if random.choice([True, False]):
        a = random.randint(2, 18)
        b = random.randint(2, 18)
        p = a * b
        j = random.choice(["cm", "dm", "m"])
        return {
            "temat": "Brakujący bok prostokąta",
            "polecenie": "Pole prostokąta i jeden z jego boków są podane. Oblicz długość drugiego boku:",
            "tresc_latex": f"P = {p}\\text{{ {j}}}^2, \\quad a = {a}\\text{{ {j}}}, \\quad b = \\dots",
            "odpowiedz_latex": f"{b}\\text{{ {j}}}",
            "rozwiazanie": roz(
                "Pole prostokąta to $P = a \\cdot b$, więc drugi bok obliczamy, dzieląc pole przez znany bok.",
                "b = P : a",
                f"b = {p} : {a} = {b}\\text{{ {j}}}",
            ),
        }
    a = random.randint(2, 18)
    b = random.randint(2, 18)
    o = 2 * (a + b)
    j = random.choice(["cm", "dm", "m"])
    return {
        "temat": "Brakujący bok prostokąta",
        "polecenie": "Obwód prostokąta i jeden z jego boków są podane. Oblicz długość drugiego boku:",
        "tresc_latex": f"O = {o}\\text{{ {j}}}, \\quad a = {a}\\text{{ {j}}}, \\quad b = \\dots",
        "odpowiedz_latex": f"{b}\\text{{ {j}}}",
        "rozwiazanie": roz(
            "Obwód to $O = 2 \\cdot a + 2 \\cdot b$. Najpierw odejmujemy dwa znane boki, potem resztę dzielimy przez 2.",
            f"2 \\cdot {a} = {2 * a}",
            f"{o} - {2 * a} = {o - 2 * a}",
            f"b = {o - 2 * a} : 2 = {b}\\text{{ {j}}}",
        ),
    }


def pole_w_roznych_jednostkach():
    a_cm = random.randint(2, 15)
    b_mm = random.choice([5, 10, 15, 20, 25, 30, 40, 45, 60])
    p_mm2 = (a_cm * 10) * b_mm
    return {
        "temat": "Pole prostokąta — różne jednostki",
        "polecenie": "Oblicz pole prostokąta w milimetrach kwadratowych (najpierw zamień na tę samą jednostkę):",
        "tresc_latex": f"a = {a_cm}\\text{{ cm}}, \\quad b = {b_mm}\\text{{ mm}}",
        "odpowiedz_latex": f"{_g(p_mm2)}\\text{{ mm}}^2",
        "rozwiazanie": roz(
            "Długość i szerokość muszą być w tej samej jednostce. Zamieniamy centymetry na milimetry (1 cm = 10 mm) i mnożymy.",
            f"a = {a_cm}\\text{{ cm }}= {a_cm * 10}\\text{{ mm}}",
            f"P = {a_cm * 10} \\cdot {b_mm} = {_g(p_mm2)}\\text{{ mm}}^2",
        ),
    }


def ary_i_hektary():
    wariant = random.choice(["m2_na_a", "a_na_m2", "ha_na_m2", "ha_na_a", "dzialka"])
    if wariant == "m2_na_a":
        a = random.randint(2, 60)
        return {
            "temat": "Ary i hektary",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{_g(a * 100)}\\text{{ m}}^2 = \\dots\\text{{ a}}",
            "odpowiedz_latex": f"{a}\\text{{ a}}",
            "rozwiazanie": roz(
                "Ar to pole kwadratu o boku 10 m, więc $1\\text{ a} = 100\\text{ m}^2$. Zamieniamy mniejszą jednostkę na większą — dzielimy przez 100.",
                f"{_g(a * 100)} : 100 = {a}",
            ),
        }
    if wariant == "a_na_m2":
        a = random.randint(2, 60)
        return {
            "temat": "Ary i hektary",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{a}\\text{{ a}} = \\dots\\text{{ m}}^2",
            "odpowiedz_latex": f"{_g(a * 100)}\\text{{ m}}^2",
            "rozwiazanie": roz(
                "Ar to pole kwadratu o boku 10 m, więc $1\\text{ a} = 100\\text{ m}^2$. Zamieniamy większą jednostkę na mniejszą — mnożymy przez 100.",
                f"{a} \\cdot 100 = {_g(a * 100)}",
            ),
        }
    if wariant == "ha_na_m2":
        h = random.randint(2, 30)
        return {
            "temat": "Ary i hektary",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{h}\\text{{ ha}} = \\dots\\text{{ m}}^2",
            "odpowiedz_latex": f"{_g(h * 10000)}\\text{{ m}}^2",
            "rozwiazanie": roz(
                "Hektar to pole kwadratu o boku 100 m, więc $1\\text{ ha} = 100 \\cdot 100\\text{ m}^2 = 10\\,000\\text{ m}^2$.",
                f"{h} \\cdot 10\\,000 = {_g(h * 10000)}",
            ),
        }
    if wariant == "ha_na_a":
        h = random.randint(2, 30)
        return {
            "temat": "Ary i hektary",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{h}\\text{{ ha}} = \\dots\\text{{ a}}",
            "odpowiedz_latex": f"{h * 100}\\text{{ a}}",
            "rozwiazanie": roz(
                "Hektar to 100 arów: $1\\text{ ha} = 100\\text{ a}$ (bo $10\\,000\\text{ m}^2 : 100\\text{ m}^2 = 100$).",
                f"{h} \\cdot 100 = {h * 100}",
            ),
        }
    a = random.choice([20, 25, 30, 40, 50, 60, 80])
    b = random.choice([10, 20, 25, 30, 40, 50])
    p = a * b
    return {
        "temat": "Ary i hektary",
        "polecenie": f"Działka ma kształt prostokąta o bokach {a} m i {b} m. Oblicz jej pole w metrach kwadratowych i w arach.",
        "tresc_latex": "",
        "odpowiedz_latex": f"{_g(p)}\\text{{ m}}^2" + (f" = {p // 100}\\text{{ a}}" if p % 100 == 0 else ""),
        "rozwiazanie": roz(
            "Pole prostokąta to bok razy bok. Potem zamieniamy metry kwadratowe na ary (1 a = 100 m²).",
            f"P = {a} \\cdot {b} = {_g(p)}\\text{{ m}}^2",
            f"{_g(p)} : 100 = {p // 100}{'' if p % 100 == 0 else ',' + str(p % 100)}\\text{{ a}}",
        ),
    }


def jednostki_pola_mm_cm_m():
    tryb = random.choice(["cm2_mm2", "mm2_cm2", "m2_cm2", "cm2_m2"])
    if tryb == "cm2_mm2":
        x = random.randint(2, 60)
        return {
            "temat": "Jednostki pola — mm², cm², m²",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{x}\\text{{ cm}}^2 = \\dots\\text{{ mm}}^2",
            "odpowiedz_latex": f"{x * 100}\\text{{ mm}}^2",
            "rozwiazanie": roz(
                "$1\\text{ cm} = 10\\text{ mm}$, więc $1\\text{ cm}^2 = 10 \\cdot 10 = 100\\text{ mm}^2$. Zamieniamy na mniejszą jednostkę — mnożymy przez 100.",
                f"{x} \\cdot 100 = {x * 100}",
            ),
        }
    if tryb == "mm2_cm2":
        x = random.randint(2, 60)
        return {
            "temat": "Jednostki pola — mm², cm², m²",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{_g(x * 100)}\\text{{ mm}}^2 = \\dots\\text{{ cm}}^2",
            "odpowiedz_latex": f"{x}\\text{{ cm}}^2",
            "rozwiazanie": roz(
                "$1\\text{ cm}^2 = 100\\text{ mm}^2$. Zamieniamy na większą jednostkę — dzielimy przez 100.",
                f"{_g(x * 100)} : 100 = {x}",
            ),
        }
    if tryb == "m2_cm2":
        x = random.randint(2, 15)
        return {
            "temat": "Jednostki pola — mm², cm², m²",
            "polecenie": "Zamień jednostkę pola:",
            "tresc_latex": f"{x}\\text{{ m}}^2 = \\dots\\text{{ cm}}^2",
            "odpowiedz_latex": f"{_g(x * 10000)}\\text{{ cm}}^2",
            "rozwiazanie": roz(
                "$1\\text{ m} = 100\\text{ cm}$, więc $1\\text{ m}^2 = 100 \\cdot 100 = 10\\,000\\text{ cm}^2$. Mnożymy przez 10 000.",
                f"{x} \\cdot 10\\,000 = {_g(x * 10000)}",
            ),
        }
    x = random.randint(2, 15)
    return {
        "temat": "Jednostki pola — mm², cm², m²",
        "polecenie": "Zamień jednostkę pola:",
        "tresc_latex": f"{_g(x * 10000)}\\text{{ cm}}^2 = \\dots\\text{{ m}}^2",
        "odpowiedz_latex": f"{x}\\text{{ m}}^2",
        "rozwiazanie": roz(
            "$1\\text{ m}^2 = 10\\,000\\text{ cm}^2$. Zamieniamy na większą jednostkę — dzielimy przez 10 000.",
            f"{_g(x * 10000)} : 10\\,000 = {x}",
        ),
    }


def pole_figury_zlozonej():
    if random.choice([True, False]):
        a, b = random.randint(8, 20), random.randint(6, 14)
        k = random.randint(2, min(a, b) - 2)
        return {
            "temat": "Pole figury złożonej",
            "polecenie": f"Z prostokątnej kartki o wymiarach {a} cm × {b} cm wycięto z rogu kwadrat o boku {k} cm. Oblicz pole pozostałej części.",
            "tresc_latex": "",
            "odpowiedz_latex": f"{a * b - k * k}\\text{{ cm}}^2",
            "rozwiazanie": roz(
                "Od pola całej kartki odejmujemy pole wyciętego kwadratu.",
                f"{_txt('kartka: ')}{a} \\cdot {b} = {a * b}\\text{{ cm}}^2",
                f"{_txt('kwadrat: ')}{k} \\cdot {k} = {k * k}\\text{{ cm}}^2",
                f"{a * b} - {k * k} = {a * b - k * k}\\text{{ cm}}^2",
            ),
        }
    a1, b1 = random.randint(3, 12), random.randint(2, 9)
    a2, b2 = random.randint(2, 10), random.randint(2, 8)
    return {
        "temat": "Pole figury złożonej",
        "polecenie": f"Figura składa się z dwóch prostokątów, które się nie nakładają: jeden ma wymiary {a1} cm × {b1} cm, a drugi {a2} cm × {b2} cm. Oblicz pole figury.",
        "tresc_latex": "",
        "odpowiedz_latex": f"{a1 * b1 + a2 * b2}\\text{{ cm}}^2",
        "rozwiazanie": roz(
            "Pole figury złożonej to suma pól jej części.",
            f"{a1} \\cdot {b1} = {a1 * b1}\\text{{ cm}}^2",
            f"{a2} \\cdot {b2} = {a2 * b2}\\text{{ cm}}^2",
            f"{a1 * b1} + {a2 * b2} = {a1 * b1 + a2 * b2}\\text{{ cm}}^2",
        ),
    }


# ------------------------------------------------------------------ PROSTOPADŁOŚCIANY I SZEŚCIANY
def sciany_i_krawedzie_prostopadloscianu():
    wariant = random.choice(["elementy", "kwadraty", "krawedzie", "sciany_o_polu"])
    if wariant == "elementy":
        bryla = random.choice(["prostopadłościan", "sześcian"])
        czego, ile = random.choice([("ścian", 6), ("krawędzi", 12), ("wierzchołków", 8)])
        return {
            "temat": "Elementy prostopadłościanu i sześcianu",
            "polecenie": f"Ile {czego} ma {bryla}?",
            "tresc_latex": "",
            "odpowiedz_latex": str(ile),
            "rozwiazanie": roz(
                "Prostopadłościan i sześcian mają po 6 ścian (prostokąty lub kwadraty), 12 krawędzi (odcinki) i 8 wierzchołków (punkty).",
                f"{_txt(f'{bryla} ma {ile} {czego}')}",
            ),
        }
    if wariant == "kwadraty":
        a = random.randint(2, 9)
        c = random.choice([x for x in range(2, 12) if x != a])
        return {
            "temat": "Elementy prostopadłościanu i sześcianu",
            "polecenie": f"Prostopadłościan ma wymiary {a} cm × {a} cm × {c} cm. Ile jego ścian jest kwadratami?",
            "tresc_latex": "",
            "odpowiedz_latex": "2",
            "rozwiazanie": roz(
                "Ściana jest kwadratem, gdy oba jej wymiary są równe. Tu dwa wymiary są jednakowe, więc kwadratami są dwie ściany "
                "(dolna i górna); cztery pozostałe to prostokąty o wymiarach niebędących kwadratami.",
                f"{a} \\times {a}{_txt(' — kwadrat (2 ściany)')}",
                f"{a} \\times {c}{_txt(' — prostokąt (4 ściany)')}",
            ),
        }
    if wariant == "krawedzie":
        a, b, c = random.sample(range(2, 12), 3)
        wybrana = random.choice([a, b, c])
        return {
            "temat": "Elementy prostopadłościanu i sześcianu",
            "polecenie": f"Prostopadłościan ma wymiary {a} cm × {b} cm × {c} cm. Ile jego krawędzi ma długość {wybrana} cm?",
            "tresc_latex": "",
            "odpowiedz_latex": "4",
            "rozwiazanie": roz(
                "Prostopadłościan ma 12 krawędzi: po 4 krawędzie o każdym z trzech wymiarów (gdy wymiary są różne).",
                f"{_txt(f'4 krawędzie mają {wybrana} cm')}",
            ),
        }
    a, b, c = random.sample(range(2, 11), 3)
    x, y = random.choice([(a, b), (a, c), (b, c)])
    return {
        "temat": "Elementy prostopadłościanu i sześcianu",
        "polecenie": f"Prostopadłościan ma wymiary {a} cm × {b} cm × {c} cm. Ile jego ścian ma pole {x * y} cm²?",
        "tresc_latex": "",
        "odpowiedz_latex": "2",
        "rozwiazanie": roz(
            "Ściany prostopadłościanu występują w trzech parach jednakowych prostokątów. Szukamy pary wymiarów, których iloczyn daje podane pole.",
            f"{x} \\cdot {y} = {x * y}{_txt(' — takie pole mają dwie ściany (przeciwległe)')}",
        ),
    }


def szescian_krawedz_i_pole():
    a = random.randint(2, 12)
    if random.choice([True, False]):
        pc = 6 * a * a
        return {
            "temat": "Sześcian — krawędź i pole powierzchni",
            "polecenie": f"Pole powierzchni całkowitej sześcianu wynosi {pc} cm². Oblicz długość jego krawędzi.",
            "tresc_latex": "",
            "odpowiedz_latex": f"{a}\\text{{ cm}}",
            "rozwiazanie": roz(
                "Sześcian ma 6 jednakowych ścian. Pole powierzchni dzielimy przez 6 — to pole jednej ściany. "
                "Krawędź to liczba, która pomnożona przez siebie daje pole ściany.",
                f"{pc} : 6 = {a * a}\\text{{ cm}}^2",
                f"{a} \\cdot {a} = {a * a}\\;\\Rightarrow\\;a = {a}\\text{{ cm}}",
            ),
        }
    suma = 12 * a
    return {
        "temat": "Sześcian — krawędź i pole powierzchni",
        "polecenie": f"Suma długości wszystkich krawędzi sześcianu wynosi {suma} cm. Oblicz pole powierzchni całkowitej tego sześcianu.",
        "tresc_latex": "",
        "odpowiedz_latex": f"{6 * a * a}\\text{{ cm}}^2",
        "rozwiazanie": roz(
            "Sześcian ma 12 jednakowych krawędzi, więc jedną krawędź obliczamy, dzieląc sumę przez 12. "
            "Potem liczymy pole jednej ściany i mnożymy przez 6.",
            f"a = {suma} : 12 = {a}\\text{{ cm}}",
            f"{_txt('ściana: ')}{a} \\cdot {a} = {a * a}\\text{{ cm}}^2",
            f"P = 6 \\cdot {a * a} = {6 * a * a}\\text{{ cm}}^2",
        ),
    }


def pole_powierzchni_rozne_jednostki():
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    c_dm = random.randint(1, 4)
    c = c_dm * 10
    pc = 2 * (a * b + a * c + b * c)
    return {
        "temat": "Pole powierzchni — różne jednostki",
        "polecenie": "Oblicz pole powierzchni całkowitej prostopadłościanu (najpierw zamień wszystkie wymiary na centymetry):",
        "tresc_latex": f"{a}\\text{{ cm}} \\times {b}\\text{{ cm}} \\times {c_dm}\\text{{ dm}}",
        "odpowiedz_latex": f"{pc}\\text{{ cm}}^2",
        "rozwiazanie": roz(
            "Wszystkie wymiary muszą być w tej samej jednostce. Zamieniamy decymetry na centymetry (1 dm = 10 cm), "
            "liczymy pola trzech różnych ścian, dodajemy je i mnożymy przez 2.",
            f"{c_dm}\\text{{ dm }}= {c}\\text{{ cm}}",
            f"{a} \\cdot {b} = {a * b},\\quad {a} \\cdot {c} = {a * c},\\quad {b} \\cdot {c} = {b * c}",
            f"P = 2 \\cdot ({a * b} + {a * c} + {b * c}) = 2 \\cdot {a * b + a * c + b * c} = {pc}\\text{{ cm}}^2",
        ),
    }


# ------------------------------------------------------------------ rejestr
def _z_zapasem_miejsca(generator):
    """Zadania z długą treścią (np. kilka liczb w rzędzie) dostają całą szerokość wiersza na karcie."""

    def opakowany(*args, **kwargs):
        zad = generator(*args, **kwargs)
        if len(zad.get("tresc_latex", "")) > 38:
            zad["pelna_szerokosc"] = True
        return zad

    opakowany.__name__ = generator.__name__
    opakowany.__doc__ = generator.__doc__
    return opakowany


_SUROWE = {
    "Działania pisemne": {
        "Dodawanie kilku liczb pisemnie": dodawanie_kilku_liczb_pisemnie,
        "Mnożenie przez liczby z zerami na końcu": mnozenie_przez_zera_na_koncu,
        "Mnożenie przez liczby wielocyfrowe": mnozenie_przez_liczby_trzycyfrowe,
        "Dzielenie pisemne z resztą": dzielenie_pisemne_z_reszta,
    },
    "Ułamki zwykłe": {
        "Ułamek jako część całości": ulamek_czesc_calosci,
        "Ułamki na osi liczbowej": ulamek_na_osi_liczbowej,
        "Porównywanie ułamków": porownywanie_ulamkow,
        "Rozszerzanie ułamków": rozszerzanie_ulamkow,
        "Skracanie ułamków": skracanie_ulamkow,
        "Liczby mieszane na ułamki niewłaściwe": liczba_mieszana_na_niewlasciwy,
        "Ułamek jako wynik dzielenia": ulamek_jako_dzielenie,
        "Dodawanie i odejmowanie liczb mieszanych": dodawanie_i_odejmowanie_liczb_mieszanych,
        "Ułamek jako część miary": ulamek_jako_czesc_miary,
    },
    "Ułamki dziesiętne": {
        "Cyfry w ułamku dziesiętnym": cyfry_w_ulamku_dziesietnym,
        "Ułamek dziesiętny na ułamek zwykły": ulamek_dziesietny_na_zwykly,
        "Wyrażenia dwumianowane i ułamki dziesiętne": wyrazenia_dwumianowane_na_ulamek,
        "Różne zapisy ułamka dziesiętnego": rozne_zapisy_ulamka_dziesietnego,
        "Porównywanie ułamków dziesiętnych": porownywanie_ulamkow_dziesietnych,
        "Dodawanie i odejmowanie — różna liczba miejsc po przecinku": dodawanie_dziesietnych_rozna_liczba_miejsc,
    },
    "Figury i ich pola": {
        "Rodzaje kątów": rodzaje_katow,
        "Wielokąty": wielokaty,
        "Okrąg i koło": okrag_i_kolo,
        "Długość łamanej": dlugosc_lamanej,
        "Skala": skala,
        "Pole i obwód prostokąta": pole_i_obwod_prostokata,
        "Brakujący bok prostokąta": brakujacy_bok_prostokata,
        "Pole prostokąta — różne jednostki": pole_w_roznych_jednostkach,
        "Jednostki pola — mm², cm², m²": jednostki_pola_mm_cm_m,
        "Ary i hektary": ary_i_hektary,
        "Pole figury złożonej": pole_figury_zlozonej,
    },
    "Prostopadłościany i sześciany": {
        "Elementy prostopadłościanu i sześcianu": sciany_i_krawedzie_prostopadloscianu,
        "Sześcian — krawędź i pole powierzchni": szescian_krawedz_i_pole,
        "Pole powierzchni — różne jednostki": pole_powierzchni_rozne_jednostki,
    },
}


NOWE_TEMATY = {
    dzial: {temat: _z_zapasem_miejsca(g) for temat, g in tematy.items()}
    for dzial, tematy in _SUROWE.items()
}
