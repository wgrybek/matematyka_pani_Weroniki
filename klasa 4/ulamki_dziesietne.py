from decimal import Decimal
import random

from tekstowe import forma
from rozwiazania import kolumny, roz


def _liczba_tekst(d: Decimal) -> str:
    """Zapis liczby z przecinkiem, bez końcowych zer i bez zapisu wykładniczego (np. 36140, nie 3,614E+4)."""
    return format(d.normalize(), "f").replace(".", ",")


def zamiana_na_ulamek_dziesietny():
    tryb = random.choice(["dziesiate", "setne", "tysieczne"])
    if tryb == "dziesiate":
        c = random.choice([0, 0, random.randint(1, 9)])
        d = random.randint(1, 9)
        mian, cyfr, licznik = 10, 1, d
        dec = Decimal(f"{c}.{d}")
        u_tex = f"{c}\\frac{{{d}}}{{10}}" if c > 0 else f"\\frac{{{d}}}{{10}}"
    elif tryb == "setne":
        c = random.choice([0, 0, random.randint(1, 9)])
        s = random.randint(1, 99)
        mian, cyfr, licznik = 100, 2, s
        dec = Decimal(f"{c}.{s:02d}")
        u_tex = f"{c}\\frac{{{s}}}{{100}}" if c > 0 else f"\\frac{{{s}}}{{100}}"
    else:
        c = random.choice([0, 0, random.randint(1, 5)])
        t = random.randint(1, 999)
        mian, cyfr, licznik = 1000, 3, t
        dec = Decimal(f"{c}.{t:03d}")
        u_tex = f"{c}\\frac{{{t}}}{{1000}}" if c > 0 else f"\\frac{{{t}}}{{1000}}"

    dec_str = f"{dec}".replace(".", ",")
    ile_zer = f"\\text{{mianownik }}{mian}\\text{{ ma {cyfr} {forma(cyfr, 'zero', 'zera', 'zer')}, więc po przecinku będ{'zie' if cyfr == 1 else 'ą'} {cyfr} {forma(cyfr, 'cyfra', 'cyfry', 'cyfr')}}}"
    if random.choice([True, False]):
        wpisane = f"{licznik:0{cyfr}d}"
        uzupelnienie = (
            f"\\text{{licznik }}{licznik}\\text{{ ma za mało cyfr — uzupełniam zerami z przodu: }}{wpisane}"
            if len(str(licznik)) < cyfr
            else f"\\text{{licznik }}{licznik}\\text{{ ma dokładnie tyle cyfr, ile trzeba}}"
        )
        return {
            "temat": "Zapis ułamka dziesiętnego",
            "polecenie": "Zapisz w postaci ułamka dziesiętnego:",
            "tresc_latex": f"{u_tex} = \\dots",
            "odpowiedz_latex": f"\\text{{{dec_str}}}",
            "rozwiazanie": roz(
                "Liczba zer w mianowniku (10, 100, 1000) mówi, ile cyfr jest po przecinku. "
                "Licznik zapisujemy po przecinku, a całości — przed przecinkiem.",
                ile_zer,
                uzupelnienie,
                f"{u_tex} = \\text{{{dec_str}}}",
            ),
        }
    return {
        "temat": "Zapis ułamka dziesiętnego",
        "polecenie": "Zapisz w postaci ułamka zwykłego lub liczby mieszanej:",
        "tresc_latex": f"\\text{{{dec_str}}} = \\dots",
        "odpowiedz_latex": f"{u_tex}",
        "rozwiazanie": roz(
            "Patrzymy, ile cyfr jest po przecinku: jedna — mianownik 10, dwie — 100, trzy — 1000. "
            "Część po przecinku (bez zer na początku) to licznik, a liczba przed przecinkiem to całości.",
            f"\\text{{po przecinku {cyfr} {forma(cyfr, 'cyfra', 'cyfry', 'cyfr')}, więc mianownik to }}{mian}",
            f"\\text{{licznik to część po przecinku: }}{licznik}"
            + (f"\\text{{; całości: }}{c}" if c > 0 else ""),
            f"\\text{{{dec_str}}} = {u_tex}",
        ),
    }


def dodawanie_i_odejmowanie_dziesietnych():
    a = Decimal(f"{random.randint(1, 35)}.{random.randint(1, 99):02d}")
    b = Decimal(f"{random.randint(1, 25)}.{random.randint(1, 99):02d}")
    if random.choice([True, False]):
        wynik = a + b
        znak = "+"
        slowo = "dodajemy"
    else:
        if a < b:
            a, b = b, a
        wynik = a - b
        znak = "-"
        slowo = "odejmujemy"

    a_s = f"{a}".replace(".", ",")
    b_s = f"{b}".replace(".", ",")
    w_s = _liczba_tekst(wynik)
    w_pelny = f"{wynik:.2f}".replace(".", ",")
    return {
        "temat": "Dodawanie i odejmowanie ułamków dziesiętnych",
        "polecenie": "Oblicz:",
        "tresc_latex": f"\\text{{{a_s}}} {znak} \\text{{{b_s}}} =",
        "odpowiedz_latex": f"\\text{{{w_s}}}",
        "rozwiazanie": roz(
            f"Podpisujemy liczby tak, żeby przecinek był pod przecinkiem (setne pod setnymi, dziesiąte pod dziesiątymi). "
            f"Potem {slowo} jak liczby naturalne, od prawej strony, a w wyniku stawiamy przecinek dokładnie pod przecinkami.",
            kolumny(a_s, znak, b_s, w_pelny),
            f"\\text{{{a_s}}} {znak} \\text{{{b_s}}} = \\text{{{w_s}}}",
        ),
    }


def mnozenie_przez_10_100_1000():
    mnoznik = random.choice([10, 100, 1000])
    dec = Decimal(f"{random.randint(0, 45)}.{random.randint(1, 999):03d}")
    wynik = dec * mnoznik
    dec_s = _liczba_tekst(dec)
    wynik_s = _liczba_tekst(wynik)
    k = len(str(mnoznik)) - 1
    return {
        "temat": "Mnożenie przez 10, 100, 1000",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"\\text{{{dec_s}}} \\cdot {mnoznik} =",
        "odpowiedz_latex": f"\\text{{{wynik_s}}}",
        "rozwiazanie": roz(
            "Mnożąc przez 10 przesuwamy przecinek o 1 miejsce w prawo, przez 100 — o 2 miejsca, "
            "przez 1000 — o 3 miejsca. Gdy zabraknie cyfr, dopisujemy zera; zera na końcu po przecinku można pominąć.",
            f"{mnoznik}\\text{{ ma {k} {forma(k, 'zero', 'zera', 'zer')}, więc przesuwam przecinek o {k} {forma(k, 'miejsce', 'miejsca', 'miejsc')} w prawo}}",
            f"\\text{{{dec_s}}} \\cdot {mnoznik} = \\text{{{wynik_s}}}",
        ),
    }


GENERATORY = {
    "Zapis ułamka dziesiętnego": zamiana_na_ulamek_dziesietny,
    "Dodawanie i odejmowanie ułamków dziesiętnych": dodawanie_i_odejmowanie_dziesietnych,
    "Mnożenie przez 10, 100, 1000": mnozenie_przez_10_100_1000,
}
