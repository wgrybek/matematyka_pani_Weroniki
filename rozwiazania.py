"""Rozwiązania krok po kroku do zadań z generatora (okienko po kliknięciu przykładu na karcie).

Generator może dopisać do zadania klucz "rozwiazanie":
    {"sposob": "krótki opis sposobu (zwykły tekst; wzory między znakami $...$)",
     "obliczenia": ["linia LaTeX", "linia LaTeX", ...]}
Wynik w okienku jest zawsze brany z "odpowiedz_latex", więc rozwiązanie nie może się z nim rozjechać.
Ostatnia linia obliczeń powinna kończyć się tym samym wynikiem.
"""

_RZEDY = ["jedności", "dziesiątki", "setki", "tysiące", "dziesiątki tysięcy", "setki tysięcy"]


def roz(sposob: str, *obliczenia: str, slupek=None) -> dict:
    """Składa rozwiązanie: opis sposobu (może być pusty), linie obliczeń (LaTeX) i zapis pisemny „w słupku”.

    slupek: tekst z funkcji slupek_*, albo lista par (podpis, tekst), gdy działań jest kilka.
    """
    wynik = {"sposob": sposob, "obliczenia": [o for o in obliczenia if o]}
    if slupek:
        wynik["slupek"] = [("", slupek)] if isinstance(slupek, str) else list(slupek)
    return wynik


def dz(x) -> str:
    """Liczba z przecinkiem do wzoru: '12.5' lub Decimal -> 12{,}5 (bez końcowych zer, jeśli nie trzeba)."""
    return str(x).replace(".", "{,}")


def _znaki(s: str) -> list[str]:
    return ["{,}" if c in ",." else c for c in str(s)]


def kolumny(a: str, znak: str, b: str, wynik: str) -> str:
    """Działanie w słupku (dodawanie / odejmowanie): cyfry jedna pod drugą, kreska, wynik."""
    wiersze = [_znaki(a), _znaki(b), _znaki(wynik)]
    n = max(len(w) for w in wiersze)
    cele = [[""] * (n - len(w)) + w for w in wiersze]
    w1 = " & " + " & ".join(cele[0])
    w2 = f"{znak} & " + " & ".join(cele[1])
    w3 = " & " + " & ".join(cele[2])
    return r"\begin{array}{r" + "r" * n + "}" + w1 + r" \\ " + w2 + r" \\ \hline " + w3 + r"\end{array}"


def rzad(i: int) -> str:
    return _RZEDY[i] if i < len(_RZEDY) else f"rząd {i + 1}"


def kroki_dodawania(a: int, b: int) -> list[str]:
    """Dodawanie pisemne: kolejne rzędy od jedności, z przeniesieniem."""
    sa, sb = str(a)[::-1], str(b)[::-1]
    linie = []
    przen = 0
    for i in range(max(len(sa), len(sb))):
        x = int(sa[i]) if i < len(sa) else 0
        y = int(sb[i]) if i < len(sb) else 0
        s = x + y + przen
        zapis = f"{x} + {y}" + (f" + {przen}" if przen else "")
        if s >= 10:
            linie.append(f"\\text{{{rzad(i)}: }}{zapis} = {s} \\;\\to\\; \\text{{piszę }}{s % 10}\\text{{, 1 przenoszę}}")
            przen = 1
        else:
            linie.append(f"\\text{{{rzad(i)}: }}{zapis} = {s} \\;\\to\\; \\text{{piszę }}{s}")
            przen = 0
    if przen:
        linie.append(f"\\text{{na końcu: piszę przeniesione }}1")
    return linie


def kroki_odejmowania(a: int, b: int) -> list[str]:
    """Odejmowanie pisemne: od jedności, z pożyczaniem."""
    sa, sb = str(a)[::-1], str(b)[::-1]
    linie = []
    poz = 0  # ile pożyczono z poprzedniego rzędu
    for i in range(len(sa)):
        cyfra = int(sa[i])
        x = cyfra - poz
        y = int(sb[i]) if i < len(sb) else 0
        if i == len(sa) - 1 and x == 0 and y == 0 and len(sa) > 1:
            linie.append(f"\\text{{{rzad(i)}: po pożyczce zostało 0 — tej cyfry nie piszemy}}")
            continue
        if x < 0:
            # cyfra 0, z której już pożyczono: dziesiątka z następnego rzędu, minus 1 oddana wcześniej
            linie.append(
                f"\\text{{{rzad(i)}: z cyfry 0 już pożyczono, więc pożyczam dalej: }}10 - 1 = 9\\text{{, a }}9 - {y} = {9 - y}"
            )
            poz = 1
        elif x < y:
            linie.append(
                f"\\text{{{rzad(i)}: }}{x} \\lt {y}\\text{{, więc pożyczam 1 z następnego rzędu: }}{x + 10} - {y} = {x + 10 - y}"
            )
            poz = 1
        else:
            linie.append(f"\\text{{{rzad(i)}: }}{x} - {y} = {x - y}")
            poz = 0
    return linie


def kroki_mnozenia_przez_cyfre(a: int, c: int) -> list[str]:
    """Mnożenie liczby przez jedną cyfrę: od jedności, z przeniesieniem."""
    sa = str(a)[::-1]
    linie = []
    przen = 0
    for i in range(len(sa)):
        x = int(sa[i])
        p = x * c + przen
        zapis = f"{x} \\cdot {c}" + (f" + {przen}" if przen else "")
        if p >= 10:
            linie.append(f"\\text{{{rzad(i)}: }}{zapis} = {p} \\;\\to\\; \\text{{piszę }}{p % 10}\\text{{, przenoszę }}{p // 10}")
        else:
            linie.append(f"\\text{{{rzad(i)}: }}{zapis} = {p} \\;\\to\\; \\text{{piszę }}{p}")
        przen = p // 10
    if przen:
        linie.append(f"\\text{{na końcu piszę przeniesione }}{przen}")
    return linie


def kroki_dzielenia_przez_cyfre(dzielna: int, dzielnik: int) -> list[str]:
    """Dzielenie pisemne przez liczbę jednocyfrową: cyfra po cyfrze, z resztą."""
    linie = []
    reszta = 0
    zaczeto = False
    for c in str(dzielna):
        biezaca = reszta * 10 + int(c)
        q, reszta = divmod(biezaca, dzielnik)
        if not zaczeto and q == 0:
            continue
        zaczeto = True
        if reszta:
            linie.append(f"{biezaca} : {dzielnik} = {q}\\text{{, reszta }}{reszta}\\text{{ (znoszę następną cyfrę)}}")
        else:
            linie.append(f"{biezaca} : {dzielnik} = {q}\\text{{, reszta }}0")
    return linie


# ---------- zapis pisemny „w słupku” (tekst o stałej szerokości, pokazywany w okienku jako blok) ----------
# Każda cyfra zajmuje komórkę o szerokości 2 znaków (cyfra i spacja); z lewej zostaje margines na znak działania.

def _poz(wiersz: list, kol: int, tekst: str, ostatnia: bool = True) -> None:
    """Wpisuje cyfry tekstu do wiersza tak, by ostatnia cyfra wypadła w kolumnie `kol` (wyrównanie do prawej)."""
    start = kol - len(tekst) + 1
    for k, c in enumerate(tekst):
        idx = 2 + 2 * (start + k)
        while len(wiersz) <= idx:
            wiersz.append(" ")
        wiersz[idx] = c


def _znak(wiersz: list, kol: int, znak: str) -> None:
    """Znak działania tuż przed komórką `kol`."""
    idx = 2 + 2 * kol - 2
    while len(wiersz) <= idx:
        wiersz.append(" ")
    wiersz[idx] = znak


def _tekst(wiersz: list) -> str:
    return "".join(wiersz).rstrip()


def _kreska(od: int, do: int) -> str:
    """Kreska pod cyframi od kolumny `od` (razem ze znakiem przed nią) do kolumny `do`."""
    return " " * (2 * od) + "─" * (2 * (do - od) + 4 - 1)


def _slupek_dwoch(a: str, znak: str, b: str, wynik: str, przeniesienia: str = "") -> str:
    szer = max(len(a), len(b), len(wynik))
    ost = szer - 1
    linie = []
    if przeniesienia:
        w = []
        _poz(w, ost, przeniesienia.rjust(szer))  # patrz niżej: spacje zostają puste
        linie.append(_tekst(w))
    w = []
    _poz(w, ost, a)
    linie.append(_tekst(w))
    w = []
    _znak(w, ost - len(b) + 1, znak)
    _poz(w, ost, b)
    linie.append(_tekst(w))
    linie.append(_kreska(0, ost))
    w = []
    _poz(w, ost, wynik)
    linie.append(_tekst(w))
    return "\n".join(linie)


def slupek_dodawania(a: int, b: int) -> str:
    sa, sb = str(a)[::-1], str(b)[::-1]
    wynik = str(a + b)
    szer = len(wynik)
    przen = [" "] * szer  # przeniesienie wpisane nad kolumną, do której trafia
    p = 0
    for i in range(max(len(sa), len(sb))):
        s = (int(sa[i]) if i < len(sa) else 0) + (int(sb[i]) if i < len(sb) else 0) + p
        p = 1 if s >= 10 else 0
        if p and szer - 2 - i >= 0:
            przen[szer - 2 - i] = "1"
    return _slupek_dwoch(str(a), "+", str(b), wynik, "".join(przen) if "1" in przen else "")


def slupek_odejmowania(a: int, b: int) -> str:
    return _slupek_dwoch(str(a), "-", str(b), str(a - b))


def slupek_mnozenia(a: int, b: int) -> str:
    wynik = str(a * b)
    sa, sb = str(a), str(b)
    if len(sb) == 1 or b % 10 == 0:
        szer = max(len(sa), len(sb), len(wynik))
        ost = szer - 1
        linie = []
        w = []
        _poz(w, ost, sa); linie.append(_tekst(w))
        w = []
        _znak(w, ost - len(sb) + 1, "·"); _poz(w, ost, sb); linie.append(_tekst(w))
        linie.append(_kreska(0, ost))
        w = []
        _poz(w, ost, wynik); linie.append(_tekst(w))
        return "\n".join(linie)
    wiersze = [(int(c), str(a * int(c)), przes) for przes, c in enumerate(reversed(sb)) if c != "0"]
    szer = max([len(sa), len(sb), len(wynik)] + [len(p) + przes for _, p, przes in wiersze])
    ost = szer - 1
    linie = []
    w = []
    _poz(w, ost, sa); linie.append(_tekst(w))
    w = []
    _znak(w, ost - len(sb) + 1, "·"); _poz(w, ost, sb); linie.append(_tekst(w))
    linie.append(_kreska(0, ost))
    for n, (_, p, przes) in enumerate(wiersze):
        w = []
        _poz(w, ost - przes, p)
        if n == len(wiersze) - 1 and n > 0:
            _znak(w, ost - przes - len(p) + 1, "+")
        linie.append(_tekst(w))
    linie.append(_kreska(0, ost))
    w = []
    _poz(w, ost, wynik); linie.append(_tekst(w))
    return "\n".join(linie)


def slupek_sumy(*liczby: int) -> str:
    """Dodawanie kilku liczb w słupku, z przeniesieniami nad kolumnami."""
    napisy = [str(x) for x in liczby]
    wynik = str(sum(liczby))
    szer = len(wynik)
    ost = szer - 1
    przen = [" "] * szer
    p = 0
    for i in range(max(len(x) for x in napisy)):
        s = p + sum(int(x[::-1][i]) for x in napisy if i < len(x))
        p = s // 10
        if p and szer - 2 - i >= 0:
            przen[szer - 2 - i] = str(p)
    linie = []
    if any(c != " " for c in przen):
        w = []
        _poz(w, ost, "".join(przen))
        linie.append(_tekst(w))
    for n, x in enumerate(napisy):
        w = []
        if n == len(napisy) - 1:
            _znak(w, ost - len(x) + 1, "+")
        _poz(w, ost, x)
        linie.append(_tekst(w))
    linie.append(_kreska(0, ost))
    w = []
    _poz(w, ost, wynik); linie.append(_tekst(w))
    return "\n".join(linie)


def slupek_dzielenia(dzielna: int, dzielnik: int) -> str:
    cyfry = str(dzielna)
    n = len(cyfry)
    wiersz_iloraz: list = []
    kroki: list[str] = []
    cur = 0
    zaczeto = False
    reszta = 0
    for i, c in enumerate(cyfry):
        cur = reszta * 10 + int(c) if zaczeto else (cur * 10 + int(c))
        q, r = divmod(cur, dzielnik)
        if not zaczeto and q == 0:
            continue
        pierwszy = not zaczeto
        zaczeto = True
        _poz(wiersz_iloraz, i, str(q))
        if q > 0 or pierwszy:
            p = str(q * dzielnik)
            w = []
            _znak(w, i - len(p) + 1, "-"); _poz(w, i, p)
            kroki.append(_tekst(w))
            kroki.append(_kreska(i - len(p) + 1, i))
            reszta = r
            w = []
            if i < n - 1:
                _poz(w, i + 1, str(reszta * 10 + int(cyfry[i + 1])))
            else:
                _poz(w, i, str(reszta))
            kroki.append(_tekst(w))
        else:
            reszta = cur  # iloraz 0: bierzemy następną cyfrę
            if i < n - 1:
                w = []
                _poz(w, i + 1, str(reszta * 10 + int(cyfry[i + 1])))
                kroki.append(_tekst(w))
    w = []
    for k, c in enumerate(cyfry):
        _poz(w, k, c)
    linia = _tekst(w) + f" : {dzielnik}"
    return "\n".join([_tekst(wiersz_iloraz), linia] + kroki)


def slupek_rozkladu(n: int, czynniki: list[int]) -> str:
    """Rozkład na czynniki pierwsze w zapisie pionowym: liczba │ czynnik, aż do 1."""
    szer = len(str(n))
    linie, cur = [], n
    for p in czynniki:
        linie.append(f"{cur:>{szer}} │ {p}")
        cur //= p
    linie.append(f"{cur:>{szer}} │")
    return "\n".join(linie)
