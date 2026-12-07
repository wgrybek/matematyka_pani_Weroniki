"""Wspólne narzędzia dla generatorów klasy 6: zapis liczb, jednostki, odmiana po liczebniku."""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def forma(n, jedna: str, kilka: str, wiele: str) -> str:
    """Poprawna forma po liczebniku: 1 godzina, 2 godziny, 5 godzin, 22 godziny, 12 godzin."""
    n = abs(int(n))
    if n == 1:
        return jedna
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return kilka
    return wiele


def o(n, jedna: str, kilka: str, wiele: str) -> str:
    """Liczba z odmienionym rzeczownikiem: o(22, 'uczeń', 'uczniów', 'uczniów')."""
    return f"{n} {forma(n, jedna, kilka, wiele)}"


def na_decimal(x) -> Decimal:
    """Zamienia int / Decimal / Fraction o skończonym rozwinięciu na Decimal (dokładnie)."""
    if isinstance(x, Decimal):
        return x
    if isinstance(x, int):
        return Decimal(x)
    if isinstance(x, Fraction):
        d = Decimal(x.numerator) / Decimal(x.denominator)
        if Fraction(d) != x:
            raise ValueError(f"ułamek {x} nie ma skończonego rozwinięcia dziesiętnego")
        return d
    raise TypeError(type(x))


def _tekst_decimal(d: Decimal) -> str:
    d = d.normalize()
    s = format(d, "f")
    if s in ("-0", "-0.0"):
        s = "0"
    return s


def licz(x, latex: bool = True) -> str:
    """Liczba z przecinkiem dziesiętnym. latex=True -> w trybie matematycznym ({,}); False -> zwykły tekst.
    Liczby od 10 000 mają spacje (\\, w LaTeX-u) co trzy cyfry."""
    s = _tekst_decimal(na_decimal(x))
    znak = ""
    if s.startswith("-"):
        znak, s = "-", s[1:]
    calk, _, ulamek = s.partition(".")
    if len(calk) >= 5:
        grupy = []
        while calk:
            grupy.insert(0, calk[-3:])
            calk = calk[:-3]
        calk = ("\\," if latex else " ").join(grupy)
    if ulamek:
        return f"{znak}{calk}{'{,}' if latex else ','}{ulamek}"
    return f"{znak}{calk}"


def t(x) -> str:
    """Liczba do zwykłego tekstu (wewnątrz \\text{...})."""
    return licz(x, latex=False)


def j(jednostka: str, potega: int = 0) -> str:
    """Jednostka w LaTeX-u z odstępem: j('cm') -> \\text{ cm}; j('cm', 2) -> \\text{ cm}^2."""
    return f"\\text{{ {jednostka}}}" + (f"^{potega}" if potega else "")


def zaokraglij(x, miejsca: int) -> Decimal:
    """Zaokrąglenie „szkolne” (5 w górę) do podanej liczby miejsc po przecinku (może być ujemna: -1 = dziesiątki)."""
    d = na_decimal(x)
    krok = Decimal(1).scaleb(-miejsca)
    return d.quantize(krok, rounding=ROUND_HALF_UP)


def ulamek_tex(licznik: int, mianownik: int) -> str:
    return f"\\frac{{{licznik}}}{{{mianownik}}}"


def mieszana_tex(f: Fraction) -> str:
    """Liczba mieszana lub ułamek niewłaściwy/właściwy w LaTeX-u (dla dodatniego ułamka)."""
    cal, reszta = divmod(f.numerator, f.denominator)
    if reszta == 0:
        return str(cal)
    ul = ulamek_tex(reszta, f.denominator)
    return f"{cal}{ul}" if cal else ul


def czas_tekst(minuty: int) -> str:
    """Minuty -> '2 h 15 min' (bez zer)."""
    h, m = divmod(int(minuty), 60)
    if h and m:
        return f"{h} h {m} min"
    if h:
        return f"{h} h"
    return f"{m} min"


def godzina(minuty_od_polnocy: int) -> str:
    h, m = divmod(int(minuty_od_polnocy) % 1440, 60)
    return f"{h}:{m:02d}"
