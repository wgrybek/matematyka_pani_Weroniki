"""Klasa 5, dział „Własności liczb naturalnych” — tematy w kolejności spisu treści podręcznika klasy 5."""
import math
import random

from .pomoce import g, temat, wariant

T_WIELOKROTNOSCI = "Wielokrotności"
T_DZIELNIKI = "Dzielniki"
T_CECHY = "Cechy podzielności liczb"
T_PIERWSZE = "Liczby pierwsze i liczby złożone"
T_ROZKLAD = "Rozkład liczby na czynniki pierwsze"
T_NWD_NWW = "Obliczanie NWD i NWW"

PIERWSZE_DO_100 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def dzielniki(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def czy_pierwsza(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def rozklad(n: int) -> list[int]:
    """Czynniki pierwsze liczby n, od najmniejszego (z powtórzeniami)."""
    wynik, d = [], 2
    while n > 1:
        while n % d == 0:
            wynik.append(d)
            n //= d
        d += 1
    return wynik


def zapis_potegowy(czynniki: list[int]) -> str:
    """[2, 2, 3, 5] -> '2^2 \\cdot 3 \\cdot 5' (wykładniki 2 i 3 w PDF jako ² i ³)."""
    czesci = []
    for p in sorted(set(czynniki)):
        k = czynniki.count(p)
        czesci.append(str(p) if k == 1 else (f"{p}^{k}" if k in (2, 3) else f"{p}^{{{k}}}"))
    return " \\cdot ".join(czesci)


def zapis_iloczynu(czynniki: list[int]) -> str:
    return " \\cdot ".join(str(c) for c in czynniki)


def _zadanie(tem, polecenie, tresc, odpowiedz, **dodatkowe):
    z = {"temat": tem, "polecenie": polecenie, "tresc_latex": tresc, "odpowiedz_latex": odpowiedz}
    z.update(dodatkowe)
    return z


def _liczby_lista(liczby) -> str:
    return ";\\quad ".join(g(x) for x in liczby)


def _odp_lista(liczby, brak: str = "żadna z podanych liczb") -> str:
    if not liczby:
        return f"\\text{{{brak}}}"
    return ",\\ ".join(g(x) for x in liczby)


# ============================================================ Wielokrotności
def _wiel_kolejne(uzyte):
    n = random.randint(2, 25)
    k = random.choice([4, 5, 6])
    slowa = {4: "cztery", 5: "pięć", 6: "sześć"}[k]
    return _zadanie(T_WIELOKROTNOSCI, f"Wypisz {slowa} najmniejszych dodatnich wielokrotności liczby {n}:",
                    f"{n} \\rightarrow \\dots", ",\\ ".join(g(n * i) for i in range(1, k + 1)), pelna_szerokosc=True)


def _wiel_wybierz(uzyte):
    n = random.choice([3, 4, 6, 7, 8, 9, 11, 12, 15])
    while True:
        liczby = set()
        while len(liczby) < 6:
            if random.random() < 0.4:
                liczby.add(n * random.randint(4, 40))
            else:
                liczby.add(random.randint(30, 400))
        prawdziwe = sorted(x for x in liczby if x % n == 0)
        if 1 <= len(prawdziwe) <= 3:
            break
    liczby = list(liczby)
    random.shuffle(liczby)
    return _zadanie(T_WIELOKROTNOSCI, f"Wskaż wielokrotności liczby {n} spośród podanych:", _liczby_lista(liczby),
                    _odp_lista(prawdziwe), pelna_szerokosc=True)


def _wiel_najblizsza(uzyte):
    n = random.randint(6, 25)
    m = random.randint(100, 900)
    if random.choice([True, False]):
        return _zadanie(T_WIELOKROTNOSCI, f"Podaj najmniejszą wielokrotność liczby {n}, która jest większa od {m}:",
                        f"{n} \\rightarrow \\dots", g((m // n + 1) * n), pelna_szerokosc=True)
    return _zadanie(T_WIELOKROTNOSCI, f"Podaj największą wielokrotność liczby {n}, która jest mniejsza od {m}:",
                    f"{n} \\rightarrow \\dots", g((m - 1) // n * n), pelna_szerokosc=True)


def _wiel_ile(uzyte):
    n = random.randint(4, 15)
    m = random.randint(60, 200)
    return _zadanie(T_WIELOKROTNOSCI, f"Ile dodatnich wielokrotności liczby {n} jest mniejszych od {m}?",
                    f"{n} \\rightarrow \\dots", g((m - 1) // n), pelna_szerokosc=True)


def _wiel_wspolne(uzyte):
    a, b = random.choice([(2, 3), (3, 4), (4, 6), (3, 5), (2, 5), (4, 5), (6, 8), (3, 6), (2, 7)])
    maks = random.choice([40, 50, 60])
    wsp = [x for x in range(1, maks + 1) if x % a == 0 and x % b == 0]
    return _zadanie(
        T_WIELOKROTNOSCI, f"Wypisz wspólne wielokrotności liczb {a} i {b} mniejsze od {maks + 1}:", f"{a},\\ {b} \\rightarrow \\dots",
        _odp_lista(wsp, "brak takich liczb"), pelna_szerokosc=True,
    )


@temat
def wielokrotnosci(uzyte):
    w = wariant(uzyte, ["k", "w", "n", "i", "ws"])
    return {"k": _wiel_kolejne, "w": _wiel_wybierz, "n": _wiel_najblizsza, "i": _wiel_ile, "ws": _wiel_wspolne}[w](uzyte)


# ============================================================ Dzielniki
def _dz_wypisz(uzyte):
    n = random.choice([12, 14, 15, 16, 18, 20, 21, 24, 25, 28, 30, 32, 35, 36, 40, 42, 45, 48, 49, 50, 54, 56, 60, 64,
                       72, 80, 90, 100])
    return _zadanie(T_DZIELNIKI, "Wypisz wszystkie dzielniki liczby:", f"{n} \\rightarrow \\dots",
                    ",\\ ".join(str(d) for d in dzielniki(n)), pelna_szerokosc=True)


def _dz_wybierz(uzyte):
    n = random.choice([24, 30, 36, 40, 42, 48, 54, 56, 60, 72, 84, 90, 96])
    ds = dzielniki(n)
    while True:
        prawdziwe = random.sample(ds[1:-1], random.randint(3, 4))
        falszywe = set()
        while len(falszywe) < 8 - len(prawdziwe):
            x = random.randint(2, n // 2 + 3)
            if n % x != 0:
                falszywe.add(x)
        liczby = prawdziwe + list(falszywe)
        if len(set(liczby)) == 8:
            break
    random.shuffle(liczby)
    return _zadanie(T_DZIELNIKI, f"Wskaż dzielniki liczby {n} spośród podanych:", _liczby_lista(liczby),
                    _odp_lista(sorted(prawdziwe)), pelna_szerokosc=True)


def _dz_ile(uzyte):
    n = random.choice([10, 12, 16, 18, 20, 24, 28, 30, 36, 45, 48, 60])
    ds = dzielniki(n)
    return _zadanie(T_DZIELNIKI, "Ile dzielników ma liczba? Wypisz je i policz:", f"{n} \\rightarrow \\dots",
                    f"{len(ds)}\\quad ({', '.join(str(d) for d in ds)})", pelna_szerokosc=True)


def _dz_parzyste(uzyte):
    n = random.choice([24, 30, 36, 40, 42, 48, 54, 56, 60, 72])
    pol = random.choice([("parzyste", 0), ("nieparzyste", 1)])
    ds = [d for d in dzielniki(n) if d % 2 == pol[1]]
    return _zadanie(T_DZIELNIKI, f"Wypisz wszystkie {pol[0]} dzielniki liczby {n}:", f"{n} \\rightarrow \\dots",
                    ",\\ ".join(str(d) for d in ds), pelna_szerokosc=True)


def _dz_wspolne(uzyte):
    a, b = random.choice([(12, 18), (16, 24), (20, 30), (18, 27), (24, 36), (15, 25), (28, 42), (30, 45), (32, 40)])
    wsp = [d for d in dzielniki(a) if b % d == 0]
    return _zadanie(T_DZIELNIKI, f"Wypisz wszystkie wspólne dzielniki liczb {a} i {b}:", f"{a},\\ {b} \\rightarrow \\dots",
                    ",\\ ".join(str(d) for d in wsp), pelna_szerokosc=True)


@temat
def dzielniki_liczby(uzyte):
    w = wariant(uzyte, ["w", "wy", "ile", "p", "ws"])
    return {"w": _dz_wypisz, "wy": _dz_wybierz, "ile": _dz_ile, "p": _dz_parzyste, "ws": _dz_wspolne}[w](uzyte)


# ============================================================ Cechy podzielności liczb
def _cp_wybierz(uzyte):
    k = random.choice([2, 3, 4, 5, 6, 9, 10])
    while True:
        liczby = set()
        while len(liczby) < 6:
            if random.random() < 0.4:
                liczby.add(k * random.randint(10 ** 2 // k + 1, 9999 // k))
            else:
                liczby.add(random.randint(100, 9999))
        prawdziwe = sorted(x for x in liczby if x % k == 0)
        if 1 <= len(prawdziwe) <= 4:
            break
    liczby = list(liczby)
    random.shuffle(liczby)
    return _zadanie(T_CECHY, f"Wskaż liczby podzielne przez {k}:", _liczby_lista(liczby), _odp_lista(prawdziwe),
                    pelna_szerokosc=True)


def _cp_uzupelnij(uzyte):
    k = random.choice([2, 3, 4, 5, 9, 10, 6])
    while True:
        d = random.randint(4, 5)
        cyfry = [str(random.randint(1, 9))] + [str(random.randint(0, 9)) for _ in range(d - 1)]
        poz = random.randrange(d)
        pasujace = []
        for c in range(10):
            if poz == 0 and c == 0:
                continue
            probka = cyfry[:]
            probka[poz] = str(c)
            if int("".join(probka)) % k == 0:
                pasujace.append(c)
        if 1 <= len(pasujace) <= 5:
            break
    tresc = "".join("\\square " if i == poz else c for i, c in enumerate(cyfry))
    return _zadanie(T_CECHY, f"Wpisz w okienko cyfrę tak, aby liczba była podzielna przez {k} (podaj wszystkie cyfry):",
                    tresc, ",\\ ".join(str(c) for c in pasujace), pelna_szerokosc=True)


def _cp_ktore(uzyte):
    probne = [2, 3, 4, 5, 9, 10]
    while True:
        baza = random.choice([2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 20, 30, 36, 45])
        n = baza * random.randint(5, 9999 // baza)
        if n >= 100:
            break
    pasuja = [p for p in probne if n % p == 0]
    return _zadanie(T_CECHY, "Przez które z liczb 2, 3, 4, 5, 9, 10 dzieli się podana liczba (bez dzielenia pisemnego)?",
                    f"{g(n)} \\rightarrow \\dots", _odp_lista(pasuja), pelna_szerokosc=True)


def _cp_najmniejsza(uzyte):
    k = random.choice([3, 4, 6, 7, 9, 11, 12, 15])
    if random.choice([True, False]):
        w = (99 // k + 1) * k
        pol = f"Podaj najmniejszą liczbę trzycyfrową podzielną przez {k}:"
    else:
        w = 999 // k * k
        pol = f"Podaj największą liczbę trzycyfrową podzielną przez {k}:"
    return _zadanie(T_CECHY, pol, "\\dots", g(w), pelna_szerokosc=True)


def _cp_suma_cyfr(uzyte):
    """Liczba o podanej sumie cyfr podzielna przez 3 albo 9 — „tak/nie” z uzasadnieniem."""
    k = random.choice([3, 9])
    n = random.randint(1000, 99999)
    s = sum(int(c) for c in str(n))
    tak = n % k == 0
    return _zadanie(T_CECHY, f"Sprawdź za pomocą sumy cyfr, czy liczba jest podzielna przez {k}:", f"{g(n)} \\rightarrow \\dots",
                    f"\\text{{{'tak' if tak else 'nie'}}}\\quad (\\text{{suma cyfr }}{s})", pelna_szerokosc=True)


@temat
def cechy_podzielnosci(uzyte):
    w = wariant(uzyte, ["w", "u", "k", "n", "s"])
    return {"w": _cp_wybierz, "u": _cp_uzupelnij, "k": _cp_ktore, "n": _cp_najmniejsza, "s": _cp_suma_cyfr}[w](uzyte)


# ============================================================ Liczby pierwsze i liczby złożone
def _lp_wybierz_pierwsze(uzyte):
    while True:
        pierwsze = random.sample(PIERWSZE_DO_100, random.randint(2, 4))
        zlozone = random.sample([x for x in range(4, 100) if not czy_pierwsza(x)], 8 - len(pierwsze) - 1)
        liczby = pierwsze + zlozone + [random.choice([1, 51, 57, 87, 91, 93])]
        if len(set(liczby)) == 8:
            break
    random.shuffle(liczby)
    ok = sorted(x for x in liczby if czy_pierwsza(x))
    return _zadanie(T_PIERWSZE, "Wskaż liczby pierwsze spośród podanych:", _liczby_lista(liczby), _odp_lista(ok),
                    pelna_szerokosc=True)


def _lp_przedzial(uzyte):
    a = random.choice([1, 10, 20, 30, 40, 50, 60, 70, 80])
    b = a + random.choice([20, 30]) if a > 1 else random.choice([30, 40, 50])
    ok = [x for x in range(a, b + 1) if czy_pierwsza(x)]
    return _zadanie(T_PIERWSZE, f"Wypisz wszystkie liczby pierwsze od {a} do {b}:", f"{a},\\ \\dots,\\ {b}",
                    ",\\ ".join(str(x) for x in ok), pelna_szerokosc=True)


def _lp_zlozone(uzyte):
    while True:
        zlozone = random.sample([x for x in range(8, 100) if not czy_pierwsza(x)], random.randint(2, 3))
        pierwsze = random.sample(PIERWSZE_DO_100, 6 - len(zlozone))
        liczby = zlozone + pierwsze
        if len(set(liczby)) == 6:
            break
    random.shuffle(liczby)
    wynik = []
    for x in sorted(zlozone):
        d = next(d for d in range(2, x) if x % d == 0)
        wynik.append(f"{x} = {d} \\cdot {x // d}")
    return _zadanie(T_PIERWSZE, "Wskaż liczby złożone i zapisz każdą jako iloczyn dwóch mniejszych liczb:",
                    _liczby_lista(liczby), ";\\ ".join(wynik), pelna_szerokosc=True)


def _lp_pz(uzyte):
    liczby = random.sample(range(11, 100), 5)
    wynik = ";\\ ".join(f"{x} - {'P' if czy_pierwsza(x) else 'Z'}" for x in liczby)
    return _zadanie(T_PIERWSZE, "Przy każdej liczbie wpisz P (pierwsza) albo Z (złożona):", _liczby_lista(liczby),
                    wynik, pelna_szerokosc=True)


def _lp_uzasadnij(uzyte):
    x = random.choice([51, 57, 87, 91, 119, 133, 143, 161, 187, 209, 221, 247, 289])
    d = next(d for d in range(2, x) if x % d == 0)
    return _zadanie(T_PIERWSZE, "Czy liczba jest pierwsza? Odpowiedź uzasadnij:", f"{x} \\rightarrow \\dots",
                    f"\\text{{nie}}\\quad ({x} = {d} \\cdot {x // d})", pelna_szerokosc=True)


@temat
def liczby_pierwsze_i_zlozone(uzyte):
    w = wariant(uzyte, ["w", "p", "z", "pz", "u"])
    return {"w": _lp_wybierz_pierwsze, "p": _lp_przedzial, "z": _lp_zlozone, "pz": _lp_pz, "u": _lp_uzasadnij}[w](uzyte)


# ============================================================ Rozkład liczby na czynniki pierwsze
def _liczba_z_czynnikow(min_n: int, max_n: int, ile_czynnikow: int) -> list[int]:
    while True:
        czynniki = sorted(random.choices([2, 2, 2, 3, 3, 5, 7, 11, 13], k=ile_czynnikow))
        n = math.prod(czynniki)
        if min_n <= n <= max_n:
            return czynniki


def _rz_rozloz(uzyte):
    czynniki = _liczba_z_czynnikow(12, 400, random.randint(3, 5))
    n = math.prod(czynniki)
    return _zadanie(T_ROZKLAD, "Rozłóż liczbę na czynniki pierwsze:", f"{n} =", f"{zapis_iloczynu(czynniki)} = {zapis_potegowy(czynniki)}"
                    if len(set(czynniki)) < len(czynniki) else zapis_iloczynu(czynniki), pelna_szerokosc=True)


def _rz_duza(uzyte):
    czynniki = _liczba_z_czynnikow(400, 1500, random.randint(4, 6))
    n = math.prod(czynniki)
    return _zadanie(T_ROZKLAD, "Rozłóż liczbę na czynniki pierwsze:", f"{g(n)} =", f"{zapis_iloczynu(czynniki)} = {zapis_potegowy(czynniki)}"
                    if len(set(czynniki)) < len(czynniki) else zapis_iloczynu(czynniki), pelna_szerokosc=True)


def _rz_odwrotne(uzyte):
    czynniki = _liczba_z_czynnikow(30, 900, random.randint(3, 5))
    n = math.prod(czynniki)
    return _zadanie(T_ROZKLAD, "Oblicz, jaka to liczba:", f"{zapis_iloczynu(czynniki)} =", g(n), pelna_szerokosc=True)


def _rz_potegi(uzyte):
    czynniki = _liczba_z_czynnikow(40, 900, random.randint(4, 5))
    while len(set(czynniki)) == len(czynniki):
        czynniki = _liczba_z_czynnikow(40, 900, random.randint(4, 5))
    n = math.prod(czynniki)
    return _zadanie(T_ROZKLAD, "Zapisz liczbę w postaci iloczynu potęg liczb pierwszych:", f"{g(n)} =",
                    zapis_potegowy(czynniki), pelna_szerokosc=True)


@temat
def rozklad_na_czynniki(uzyte):
    w = wariant(uzyte, ["r", "d", "o", "p"])
    return {"r": _rz_rozloz, "d": _rz_duza, "o": _rz_odwrotne, "p": _rz_potegi}[w](uzyte)


# ============================================================ Obliczanie NWD i NWW
def _nwd_dwie(uzyte):
    d = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15])
    x, y = random.sample(range(2, 13), 2)
    a, b = d * x, d * y
    return _zadanie(T_NWD_NWW, "Oblicz największy wspólny dzielnik (NWD) liczb:", f"\\text{{NWD}}({a},\\ {b}) =",
                    g(math.gcd(a, b)), pelna_szerokosc=True)


def _nww_dwie(uzyte):
    a, b = random.sample(range(3, 31), 2)
    return _zadanie(T_NWD_NWW, "Oblicz najmniejszą wspólną wielokrotność (NWW) liczb:", f"\\text{{NWW}}({a},\\ {b}) =",
                    g(math.lcm(a, b)), pelna_szerokosc=True)


def _nwd_i_nww(uzyte):
    a, b = random.sample(range(6, 61), 2)
    ra, rb = rozklad(a), rozklad(b)
    return _zadanie(
        T_NWD_NWW, "Oblicz NWD i NWW liczb, korzystając z rozkładu na czynniki pierwsze:",
        f"{a}\\text{{ i }}{b}", f"{a} = {zapis_iloczynu(ra)},\\ {b} = {zapis_iloczynu(rb)};\\ "
        f"\\text{{NWD}} = {math.gcd(a, b)},\\ \\text{{NWW}} = {g(math.lcm(a, b))}", pelna_szerokosc=True,
    )


def _nwd_trzy(uzyte):
    d = random.choice([2, 3, 4, 5, 6, 7, 8])
    x, y, z = random.sample(range(2, 10), 3)
    a, b, c = d * x, d * y, d * z
    return _zadanie(T_NWD_NWW, "Oblicz największy wspólny dzielnik (NWD) trzech liczb:",
                    f"\\text{{NWD}}({a},\\ {b},\\ {c}) =", g(math.gcd(a, b, c)), pelna_szerokosc=True)


def _wzgledne(uzyte):
    if random.choice([True, False]):
        while True:
            a, b = random.sample(range(4, 61), 2)
            if math.gcd(a, b) == 1:
                break
    else:
        d = random.choice([2, 3, 5, 7])
        a, b = d * random.randint(2, 9), d * random.randint(2, 9)
        if a == b:
            b += d
    nwd = math.gcd(a, b)
    odp = f"\\text{{tak}}\\quad (\\text{{NWD}} = 1)" if nwd == 1 else f"\\text{{nie}}\\quad (\\text{{NWD}} = {nwd})"
    return _zadanie(T_NWD_NWW, "Czy liczby są względnie pierwsze (ich NWD wynosi 1)?", f"{a}\\text{{ i }}{b}", odp,
                    pelna_szerokosc=True)


@temat
def nwd_i_nww(uzyte):
    w = wariant(uzyte, ["d", "w", "dw", "t", "wz"])
    return {"d": _nwd_dwie, "w": _nww_dwie, "dw": _nwd_i_nww, "t": _nwd_trzy, "wz": _wzgledne}[w](uzyte)


GENERATORY = {
    T_WIELOKROTNOSCI: wielokrotnosci,
    T_DZIELNIKI: dzielniki_liczby,
    T_CECHY: cechy_podzielnosci,
    T_PIERWSZE: liczby_pierwsze_i_zlozone,
    T_ROZKLAD: rozklad_na_czynniki,
    T_NWD_NWW: nwd_i_nww,
}
