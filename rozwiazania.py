"""Rozwiązania krok po kroku do zadań z generatora (okienko po kliknięciu przykładu na karcie).

Generator może dopisać do zadania klucz "rozwiazanie":
    {"sposob": "krótki opis sposobu (zwykły tekst; wzory między znakami $...$)",
     "obliczenia": ["linia LaTeX", "linia LaTeX", ...]}
Wynik w okienku jest zawsze brany z "odpowiedz_latex", więc rozwiązanie nie może się z nim rozjechać.
Ostatnia linia obliczeń powinna kończyć się tym samym wynikiem.
"""

_RZEDY = ["jedności", "dziesiątki", "setki", "tysiące", "dziesiątki tysięcy", "setki tysięcy"]


def roz(sposob: str, *obliczenia: str) -> dict:
    """Składa rozwiązanie: opis sposobu i linie obliczeń (LaTeX)."""
    return {"sposob": sposob, "obliczenia": [o for o in obliczenia if o]}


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
