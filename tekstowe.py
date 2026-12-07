"""Wspólne narzędzia do zadań tekstowych (klasy 4, 5 i 6).

Zadanie tekstowe z przełącznika „Zadania tekstowe” to słownik jak każde inne zadanie generatora:
temat, polecenie, tresc_linie (kolejne linie treści), odpowiedz_latex.
Każdy temat ma kilka wariantów (różne historyjki); w jednej karcie warianty się nie powtarzają,
dopóki są niewykorzystane.
"""
import random
import re
from decimal import Decimal
from fractions import Fraction

POLECENIE = "Rozwiąż zadanie tekstowe:"
SZEROKOSC = 72  # PDF nie zawija linii, więc treść dzielimy sami
_NBSP = " "


def forma(n, jedna: str, kilka: str, wiele: str) -> str:
    """Poprawna forma po liczebniku: 1 godzina, 2 godziny, 5 godzin, 22 godziny, 12 godzin."""
    n = abs(int(n))
    if n == 1:
        return jedna
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return kilka
    return wiele


def o(n, jedna: str, kilka: str, wiele: str) -> str:
    """Liczba z odmienionym rzeczownikiem: o(22, 'piłka', 'piłki', 'piłek') -> '22 piłki'."""
    return f"{liczba(n)} {forma(n, jedna, kilka, wiele)}"


def jednostka_po(x, jedna: str, kilka: str, wiele: str, ulamek: str) -> str:
    """Rzeczownik po liczbie, także ułamkowej: 2 szklanki, 5 szklanek, 2 3/4 szklanki.
    Zwraca z odstępem na początku, gotowy do dopisania w odpowiedzi: jednostka_po(Fraction(11, 4), ...)."""
    x = Fraction(x)
    if x.denominator != 1:
        return f"\\text{{ {ulamek}}}"
    return f"\\text{{ {forma(int(x), jedna, kilka, wiele)}}}"


def odp(n, jedna: str, kilka: str, wiele: str) -> str:
    """Odpowiedź (LaTeX): liczba i odmieniony rzeczownik: odp(22, 'piłka', 'piłki', 'piłek') -> 22\\text{ piłki}."""
    return f"{liczba(n, True)}\\text{{ {forma(n, jedna, kilka, wiele)}}}"


def _decimal(x) -> Decimal:
    if isinstance(x, Decimal):
        return x
    if isinstance(x, int):
        return Decimal(x)
    if isinstance(x, Fraction):
        d = Decimal(x.numerator) / Decimal(x.denominator)
        if Fraction(d) != x:
            raise ValueError(f"{x} nie ma skończonego rozwinięcia dziesiętnego")
        return d
    raise TypeError(type(x))


def liczba(x, latex: bool = False) -> str:
    """Liczba z przecinkiem dziesiętnym (tekst); latex=True -> do wzoru ({,} i \\, co trzy cyfry od 10 000)."""
    s = format(_decimal(x).normalize(), "f")
    if s in ("-0", "-0.0"):
        s = "0"
    znak = "-" if s.startswith("-") else ""
    s = s.lstrip("-")
    calk, _, ulam = s.partition(".")
    if len(calk) >= 5:
        grupy = []
        while calk:
            grupy.insert(0, calk[-3:])
            calk = calk[:-3]
        calk = ("\\," if latex else _NBSP).join(grupy)
    if ulam:
        return f"{znak}{calk}{'{,}' if latex else ','}{ulam}"
    return f"{znak}{calk}"


def zl(x, latex: bool = False) -> str:
    """Kwota w złotych: pełne złote bez groszy, w przeciwnym razie dwa miejsca po przecinku (bez jednostki)."""
    d = _decimal(x)
    if d == d.to_integral_value():
        return liczba(d, latex)
    return liczba(d.quantize(Decimal("0.01")), latex)


def jedn(nazwa: str, potega: int = 0) -> str:
    """Jednostka w odpowiedzi (LaTeX): jedn('cm', 2) -> \\text{ cm}^2."""
    return f"\\text{{ {nazwa}}}" + (f"^{potega}" if potega else "")


def u(licznik: int, mianownik: int) -> str:
    """Ułamek w tekście zadania (zostanie zapisany jako \\frac)."""
    return f"⟦{licznik}/{mianownik}⟧"


def mieszana(x: Fraction) -> str:
    """Ułamek / liczba mieszana w tekście zadania (dla dodatniego ułamka)."""
    x = Fraction(x)
    cal, reszta = divmod(x.numerator, x.denominator)
    if reszta == 0:
        return str(cal)
    return f"⟦{cal}_{reszta}/{x.denominator}⟧" if cal else f"⟦{reszta}/{x.denominator}⟧"


def ulamek_tex(x: Fraction) -> str:
    """Ułamek / liczba mieszana jako LaTeX (do odpowiedzi)."""
    x = Fraction(x)
    cal, reszta = divmod(x.numerator, x.denominator)
    if reszta == 0:
        return str(cal)
    ul = f"\\frac{{{reszta}}}{{{x.denominator}}}"
    return f"{cal}{ul}" if cal else ul


def _marker_na_latex(m: re.Match) -> str:
    tresc = m.group(1)
    cal = ""
    if "_" in tresc:
        cal, tresc = tresc.split("_")
    l, mian = tresc.split("/")
    return f"{cal}\\frac{{{l}}}{{{mian}}}"


def _linia_na_latex(linia: str) -> str:
    czesci = re.split(r"(⟦[^⟧]*⟧)", linia)
    wynik = []
    for c in czesci:
        if not c:
            continue
        if c.startswith("⟦"):
            wynik.append(re.sub(r"⟦([^⟧]*)⟧", _marker_na_latex, c))
        else:
            wynik.append("\\text{" + c.replace("%", "\\%") + "}")
    return "".join(wynik)


def _dlugosc(linia: str) -> int:
    """Szerokość linii po zamianie ułamków na ich zapis (ułamek liczymy jako 5 znaków)."""
    return len(re.sub(r"⟦[^⟧]*⟧", "wwwww", linia))


def _zawin(tekst: str) -> list[str]:
    # textwrap liczy markery jako zwykłe słowa (bez spacji w środku), więc wystarczy podmienić długość
    slowa = tekst.split(" ")
    linie, biezaca = [], ""
    for s in slowa:
        proba = f"{biezaca} {s}" if biezaca else s
        if biezaca and _dlugosc(proba) > SZEROKOSC:
            linie.append(biezaca)
            biezaca = s
        else:
            biezaca = proba
    if biezaca:
        linie.append(biezaca)
    return linie


def zadanie(temat: str, tresc: str, pytanie: str, odpowiedz_latex: str) -> dict:
    """Składa słownik zadania. `tresc` i `pytanie` to zwykły tekst (ułamki przez u() / mieszana())."""
    linie = _zawin(tresc) + _zawin(pytanie)
    return {
        "temat": temat,
        "polecenie": POLECENIE,
        "pelna_szerokosc": True,
        "tresc_linie": [_linia_na_latex(l) for l in linie],
        "odpowiedz_latex": odpowiedz_latex,
    }


def wybierz(warianty: list, uzyte: set | None):
    """Losuje wariant, który nie był jeszcze użyty w tej karcie (gdy wszystkie były — zaczyna od nowa)."""
    if uzyte is None:
        return random.choice(warianty)
    wolne = [w for w in warianty if w.__name__ not in uzyte]
    if not wolne:
        uzyte.clear()
        wolne = list(warianty)
    w = random.choice(wolne)
    uzyte.add(w.__name__)
    return w


def fabryka(temat: str, warianty: list):
    """Zwraca funkcję `f(uzyte=None)` dająca zadanie tekstowe z danego tematu.
    Każdy wariant to funkcja bez argumentów zwracająca (tresc, pytanie, odpowiedz_latex)."""
    def f(uzyte=None):
        tresc, pytanie, odp = wybierz(warianty, uzyte)()
        return zadanie(temat, tresc, pytanie, odp)
    f.__name__ = "tekstowe_" + re.sub(r"\W+", "_", temat)
    return f


def losuj_imie_zenskie() -> str:
    return random.choice(["Ola", "Ania", "Kasia", "Zosia", "Basia", "Marta", "Julia", "Hania"])


def losuj_imie_meskie() -> str:
    return random.choice(["Kuba", "Tomek", "Piotr", "Marek", "Michał", "Antek", "Staś", "Olek"])
