from decimal import Decimal
import random


def _liczba_tekst(d: Decimal) -> str:
    """Zapis liczby z przecinkiem, bez końcowych zer i bez zapisu wykładniczego (np. 36140, nie 3,614E+4)."""
    return format(d.normalize(), "f").replace(".", ",")


def zamiana_na_ulamek_dziesietny():
    tryb = random.choice(["dziesiate", "setne", "tysieczne"])
    if tryb == "dziesiate":
        c = random.choice([0, 0, random.randint(1, 9)])
        d = random.randint(1, 9)
        dec = Decimal(f"{c}.{d}")
        u_tex = f"{c}\\frac{{{d}}}{{10}}" if c > 0 else f"\\frac{{{d}}}{{10}}"
    elif tryb == "setne":
        c = random.choice([0, 0, random.randint(1, 9)])
        s = random.randint(1, 99)
        dec = Decimal(f"{c}.{s:02d}")
        u_tex = f"{c}\\frac{{{s}}}{{100}}" if c > 0 else f"\\frac{{{s}}}{{100}}"
    else:
        c = random.choice([0, 0, random.randint(1, 5)])
        t = random.randint(1, 999)
        dec = Decimal(f"{c}.{t:03d}")
        u_tex = f"{c}\\frac{{{t}}}{{1000}}" if c > 0 else f"\\frac{{{t}}}{{1000}}"

    dec_str = f"{dec}".replace(".", ",")
    if random.choice([True, False]):
        return {
            "temat": "Zapis ułamka dziesiętnego",
            "polecenie": "Zapisz w postaci ułamka dziesiętnego:",
            "tresc_latex": f"{u_tex} = \\dots",
            "odpowiedz_latex": f"\\text{{{dec_str}}}",
        }
    return {
        "temat": "Zapis ułamka dziesiętnego",
        "polecenie": "Zapisz w postaci ułamka zwykłego lub liczby mieszanej:",
        "tresc_latex": f"\\text{{{dec_str}}} = \\dots",
        "odpowiedz_latex": f"{u_tex}",
    }


def dodawanie_i_odejmowanie_dziesietnych():
    a = Decimal(f"{random.randint(1, 35)}.{random.randint(1, 99):02d}")
    b = Decimal(f"{random.randint(1, 25)}.{random.randint(1, 99):02d}")
    if random.choice([True, False]):
        wynik = a + b
        znak = "+"
    else:
        if a < b:
            a, b = b, a
        wynik = a - b
        znak = "-"

    a_s = f"{a}".replace(".", ",")
    b_s = f"{b}".replace(".", ",")
    w_s = _liczba_tekst(wynik)
    return {
        "temat": "Dodawanie i odejmowanie ułamków dziesiętnych",
        "polecenie": "Oblicz:",
        "tresc_latex": f"\\text{{{a_s}}} {znak} \\text{{{b_s}}} =",
        "odpowiedz_latex": f"\\text{{{w_s}}}",
    }


def mnozenie_przez_10_100_1000():
    mnoznik = random.choice([10, 100, 1000])
    dec = Decimal(f"{random.randint(0, 45)}.{random.randint(1, 999):03d}")
    wynik = dec * mnoznik
    dec_s = _liczba_tekst(dec)
    wynik_s = _liczba_tekst(wynik)
    return {
        "temat": "Mnożenie przez 10, 100, 1000",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"\\text{{{dec_s}}} \\cdot {mnoznik} =",
        "odpowiedz_latex": f"\\text{{{wynik_s}}}",
    }


GENERATORY = {
    "Zapis ułamka dziesiętnego": zamiana_na_ulamek_dziesietny,
    "Dodawanie i odejmowanie ułamków dziesiętnych": dodawanie_i_odejmowanie_dziesietnych,
    "Mnożenie przez 10, 100, 1000": mnozenie_przez_10_100_1000,
}
