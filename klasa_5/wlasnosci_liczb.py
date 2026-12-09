"""Klasa 5, dział „Własności liczb naturalnych” — tematy w kolejności spisu treści podręcznika klasy 5."""
import math
import random

from collections import Counter

from rozwiazania import roz, slupek_rozkladu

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


def _lista(liczby) -> str:
    return ",\\ ".join(g(x) for x in liczby)


def _dzielenie_z_reszta(x: int, n: int) -> str:
    q, rs = divmod(x, n)
    return f"{g(x)} : {n} = {g(q)}" + ("" if rs == 0 else f"\\text{{ reszta }}{rs}")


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
    odpowiedz = ",\\ ".join(g(n * i) for i in range(1, k + 1))
    return _zadanie(T_WIELOKROTNOSCI, f"Wypisz {slowa} najmniejszych dodatnich wielokrotności liczby {n}:",
                    f"{n} \\rightarrow \\dots", odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(f"Wielokrotności liczby {n} dostajemy, mnożąc ją kolejno przez 1, 2, 3, …",
                                    *[f"{n} \\cdot {i} = {g(n * i)}" for i in range(1, k + 1)],
                                    f"\\text{{wielokrotności: }}{odpowiedz}"))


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
    odpowiedz = _odp_lista(prawdziwe)
    return _zadanie(T_WIELOKROTNOSCI, f"Wskaż wielokrotności liczby {n} spośród podanych:", _liczby_lista(liczby),
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(f"Liczba jest wielokrotnością {n}, gdy dzieli się przez {n} bez reszty. "
                                    "Dzielimy każdą z podanych liczb.",
                                    *[_dzielenie_z_reszta(x, n) for x in liczby],
                                    f"\\text{{wielokrotności {n}: }}{odpowiedz}"))


def _wiel_najblizsza(uzyte):
    n = random.randint(6, 25)
    m = random.randint(100, 900)
    if random.choice([True, False]):
        w = (m // n + 1) * n
        return _zadanie(T_WIELOKROTNOSCI, f"Podaj najmniejszą wielokrotność liczby {n}, która jest większa od {m}:",
                        f"{n} \\rightarrow \\dots", g(w), pelna_szerokosc=True,
                        rozwiazanie=roz(f"Dzielimy {m} przez {n}. Wynik dzielenia (bez reszty) mówi, ile razy {n} mieści się w {m}; "
                                        "szukana wielokrotność jest o jeden krok większa.",
                                        _dzielenie_z_reszta(m, n), f"{m // n + 1} \\cdot {n} = {g(w)}"))
    w = (m - 1) // n * n
    return _zadanie(T_WIELOKROTNOSCI, f"Podaj największą wielokrotność liczby {n}, która jest mniejsza od {m}:",
                    f"{n} \\rightarrow \\dots", g(w), pelna_szerokosc=True,
                    rozwiazanie=roz(f"Dzielimy {m - 1} przez {n} (szukana liczba ma być mniejsza od {m}). "
                                    "Wynik dzielenia (bez reszty) mówi, przez ile mnożymy.",
                                    _dzielenie_z_reszta(m - 1, n), f"{(m - 1) // n} \\cdot {n} = {g(w)}"))


def _wiel_ile(uzyte):
    n = random.randint(4, 15)
    m = random.randint(60, 200)
    q, rs = divmod(m - 1, n)
    return _zadanie(T_WIELOKROTNOSCI, f"Ile dodatnich wielokrotności liczby {n} jest mniejszych od {m}?",
                    f"{n} \\rightarrow \\dots", g(q), pelna_szerokosc=True,
                    rozwiazanie=roz(f"Wielokrotności {n} to {n}, {2 * n}, {3 * n}, … Dzielimy {m - 1} przez {n} — "
                                    "wynik bez reszty to liczba wielokrotności nie większych niż "
                                    f"{m - 1}, czyli mniejszych od {m}.",
                                    f"{m - 1} : {n} = {q}\\text{{ reszta }}{rs}",
                                    f"\\text{{liczba wielokrotności: }}{g(q)}"))


def _wiel_wspolne(uzyte):
    a, b = random.choice([(2, 3), (3, 4), (4, 6), (3, 5), (2, 5), (4, 5), (6, 8), (3, 6), (2, 7)])
    maks = random.choice([40, 50, 60])
    wsp = [x for x in range(1, maks + 1) if x % a == 0 and x % b == 0]
    odpowiedz = _odp_lista(wsp, "brak takich liczb")
    nww = math.lcm(a, b)
    return _zadanie(
        T_WIELOKROTNOSCI, f"Wypisz wspólne wielokrotności liczb {a} i {b} mniejsze od {maks + 1}:", f"{a},\\ {b} \\rightarrow \\dots",
        odpowiedz, pelna_szerokosc=True,
        rozwiazanie=roz(f"Wspólna wielokrotność dzieli się i przez {a}, i przez {b}. Najmniejsza taka liczba to {nww} "
                        f"(pierwsza wielokrotność większej liczby, która dzieli się przez drugą); kolejne to jej wielokrotności "
                        f"— aż do {maks}.",
                        f"\\text{{najmniejsza wspólna: }}{nww}", f"\\text{{wspólne wielokrotności: }}{odpowiedz}"),
    )


@temat
def wielokrotnosci(uzyte):
    w = wariant(uzyte, ["k", "w", "n", "i", "ws"])
    return {"k": _wiel_kolejne, "w": _wiel_wybierz, "n": _wiel_najblizsza, "i": _wiel_ile, "ws": _wiel_wspolne}[w](uzyte)


# ============================================================ Dzielniki
def _pary(n: int) -> list[str]:
    """Dzielniki parami: d · (n : d) = n, dla d nie większych od pierwiastka."""
    return [f"{d} \\cdot {n // d} = {n}" for d in dzielniki(n) if d * d <= n]


_SPOSOB_DZIELNIKI = ("Sprawdzamy kolejne liczby od 1 i dobieramy dzielniki parami: jeśli d dzieli n, "
                     "to dzieli je też n : d. Kończymy, gdy pary zaczynają się powtarzać.")


def _dz_wypisz(uzyte):
    n = random.choice([12, 14, 15, 16, 18, 20, 21, 24, 25, 28, 30, 32, 35, 36, 40, 42, 45, 48, 49, 50, 54, 56, 60, 64,
                       72, 80, 90, 100])
    odpowiedz = ",\\ ".join(str(d) for d in dzielniki(n))
    return _zadanie(T_DZIELNIKI, "Wypisz wszystkie dzielniki liczby:", f"{n} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_DZIELNIKI, *_pary(n), f"\\text{{dzielniki: }}{odpowiedz}"))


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
    odpowiedz = _odp_lista(sorted(prawdziwe))
    return _zadanie(T_DZIELNIKI, f"Wskaż dzielniki liczby {n} spośród podanych:", _liczby_lista(liczby),
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(f"Dzielimy {n} przez każdą z podanych liczb. Dzielnik to liczba, przy której nie ma reszty.",
                                    *[_dzielenie_z_reszta(n, x) for x in liczby],
                                    f"\\text{{dzielniki {n}: }}{odpowiedz}"))


def _dz_ile(uzyte):
    n = random.choice([10, 12, 16, 18, 20, 24, 28, 30, 36, 45, 48, 60])
    ds = dzielniki(n)
    odpowiedz = f"{len(ds)}\\quad ({', '.join(str(d) for d in ds)})"
    return _zadanie(T_DZIELNIKI, "Ile dzielników ma liczba? Wypisz je i policz:", f"{n} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_DZIELNIKI + " Na końcu liczymy wypisane dzielniki.", *_pary(n),
                                    f"\\text{{razem: }}{odpowiedz}"))


def _dz_parzyste(uzyte):
    n = random.choice([24, 30, 36, 40, 42, 48, 54, 56, 60, 72])
    pol = random.choice([("parzyste", 0), ("nieparzyste", 1)])
    ds = [d for d in dzielniki(n) if d % 2 == pol[1]]
    odpowiedz = ",\\ ".join(str(d) for d in ds)
    return _zadanie(T_DZIELNIKI, f"Wypisz wszystkie {pol[0]} dzielniki liczby {n}:", f"{n} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_DZIELNIKI + f" Potem wybieramy tylko dzielniki {pol[0]}.",
                                    f"\\text{{wszystkie dzielniki: }}{', '.join(str(d) for d in dzielniki(n))}",
                                    f"\\text{{{pol[0]}: }}{odpowiedz}"))


def _dz_wspolne(uzyte):
    a, b = random.choice([(12, 18), (16, 24), (20, 30), (18, 27), (24, 36), (15, 25), (28, 42), (30, 45), (32, 40)])
    wsp = [d for d in dzielniki(a) if b % d == 0]
    odpowiedz = ",\\ ".join(str(d) for d in wsp)
    return _zadanie(T_DZIELNIKI, f"Wypisz wszystkie wspólne dzielniki liczb {a} i {b}:", f"{a},\\ {b} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz("Wypisujemy dzielniki każdej z liczb, a potem wybieramy te, które występują w obu spisach.",
                                    f"\\text{{dzielniki {a}: }}{', '.join(str(d) for d in dzielniki(a))}",
                                    f"\\text{{dzielniki {b}: }}{', '.join(str(d) for d in dzielniki(b))}",
                                    f"\\text{{wspólne: }}{odpowiedz}"))


@temat
def dzielniki_liczby(uzyte):
    w = wariant(uzyte, ["w", "wy", "ile", "p", "ws"])
    return {"w": _dz_wypisz, "wy": _dz_wybierz, "ile": _dz_ile, "p": _dz_parzyste, "ws": _dz_wspolne}[w](uzyte)


# ============================================================ Cechy podzielności liczb
_CECHY = {
    2: "Liczba dzieli się przez 2, gdy jej ostatnia cyfra jest parzysta (0, 2, 4, 6, 8).",
    3: "Liczba dzieli się przez 3, gdy suma jej cyfr dzieli się przez 3.",
    4: "Liczba dzieli się przez 4, gdy dwie ostatnie cyfry tworzą liczbę podzielną przez 4 (albo są zerami).",
    5: "Liczba dzieli się przez 5, gdy jej ostatnią cyfrą jest 0 lub 5.",
    6: "Liczba dzieli się przez 6, gdy dzieli się i przez 2, i przez 3.",
    9: "Liczba dzieli się przez 9, gdy suma jej cyfr dzieli się przez 9.",
    10: "Liczba dzieli się przez 10, gdy jej ostatnią cyfrą jest 0.",
}


def _powod_cechy(x: int, k: int) -> str:
    """Co sprawdzamy w liczbie x dla cechy podzielności przez k (zapis LaTeX)."""
    suma = sum(int(c) for c in str(x))
    if k in (2, 5, 10):
        return f"\\text{{ostatnia cyfra: }}{x % 10}"
    if k == 4:
        return f"\\text{{dwie ostatnie cyfry: }}{x % 100:02d}"
    if k in (3, 9):
        return f"\\text{{suma cyfr: }}{suma}"
    return f"\\text{{ostatnia cyfra: }}{x % 10}\\text{{, suma cyfr: }}{suma}"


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
    odpowiedz = _odp_lista(prawdziwe)
    return _zadanie(T_CECHY, f"Wskaż liczby podzielne przez {k}:", _liczby_lista(liczby), odpowiedz,
                    pelna_szerokosc=True,
                    rozwiazanie=roz(_CECHY[k],
                                    *[f"{g(x)}:\\ {_powod_cechy(x, k)}\\ \\Rightarrow\\ "
                                      f"\\text{{{'tak' if x % k == 0 else 'nie'}}}" for x in liczby],
                                    f"\\text{{podzielne przez {k}: }}{odpowiedz}"))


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
    odpowiedz = ",\\ ".join(str(c) for c in pasujace)
    linie = []
    if k in (3, 9):
        s0 = sum(int(c) for i, c in enumerate(cyfry) if i != poz)
        linie.append(f"\\text{{suma pozostałych cyfr: }}{s0}")
        linie.append(f"\\text{{cyfra w okienku ma dać razem z nią wielokrotność {k}}}")
    elif poz == d - 1 or (k == 4 and poz == d - 2) or (k == 6):
        linie.append("\\text{sprawdzamy po kolei cyfry od 0 do 9}")
    else:
        linie.append("\\text{cyfra w okienku nie wpływa na cechę — pasuje każda}")
    linie.append(f"\\text{{pasujące cyfry: }}{odpowiedz}")
    return _zadanie(T_CECHY, f"Wpisz w okienko cyfrę tak, aby liczba była podzielna przez {k} (podaj wszystkie cyfry):",
                    tresc, odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_CECHY[k], *linie))


def _cp_ktore(uzyte):
    probne = [2, 3, 4, 5, 9, 10]
    while True:
        baza = random.choice([2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 20, 30, 36, 45])
        n = baza * random.randint(5, 9999 // baza)
        if n >= 100:
            break
    pasuja = [p for p in probne if n % p == 0]
    odpowiedz = _odp_lista(pasuja)
    return _zadanie(T_CECHY, "Przez które z liczb 2, 3, 4, 5, 9, 10 dzieli się podana liczba (bez dzielenia pisemnego)?",
                    f"{g(n)} \\rightarrow \\dots", odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz("Stosujemy cechy podzielności: przez 2, 5 i 10 patrzymy na ostatnią cyfrę, "
                                    "przez 4 na dwie ostatnie cyfry, a przez 3 i 9 na sumę cyfr.",
                                    *[f"{p}:\\ {_powod_cechy(n, p)}\\ \\Rightarrow\\ "
                                      f"\\text{{{'tak' if n % p == 0 else 'nie'}}}" for p in probne],
                                    f"\\text{{dzieli się przez: }}{odpowiedz}"))


def _cp_najmniejsza(uzyte):
    k = random.choice([3, 4, 6, 7, 9, 11, 12, 15])
    if random.choice([True, False]):
        w = (99 // k + 1) * k
        pol = f"Podaj najmniejszą liczbę trzycyfrową podzielną przez {k}:"
        rozw = roz(f"Najmniejsza liczba trzycyfrowa to 100. Dzielimy ją przez {k} i bierzemy następną wielokrotność.",
                   _dzielenie_z_reszta(100, k), f"{99 // k + 1} \\cdot {k} = {g(w)}")
    else:
        w = 999 // k * k
        pol = f"Podaj największą liczbę trzycyfrową podzielną przez {k}:"
        rozw = roz(f"Największa liczba trzycyfrowa to 999. Dzielimy ją przez {k} — wynik bez reszty mówi, "
                   "przez ile mnożymy.",
                   _dzielenie_z_reszta(999, k), f"{999 // k} \\cdot {k} = {g(w)}")
    return _zadanie(T_CECHY, pol, "\\dots", g(w), pelna_szerokosc=True, rozwiazanie=rozw)


def _cp_suma_cyfr(uzyte):
    """Liczba o podanej sumie cyfr podzielna przez 3 albo 9 — „tak/nie” z uzasadnieniem."""
    k = random.choice([3, 9])
    n = random.randint(1000, 99999)
    s = sum(int(c) for c in str(n))
    tak = n % k == 0
    odpowiedz = f"\\text{{{'tak' if tak else 'nie'}}}\\quad (\\text{{suma cyfr }}{s})"
    return _zadanie(T_CECHY, f"Sprawdź za pomocą sumy cyfr, czy liczba jest podzielna przez {k}:", f"{g(n)} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_CECHY[k],
                                    " + ".join(c for c in str(n)) + f" = {s}",
                                    f"{s} : {k} = {s // k}" + ("" if tak else f"\\text{{ reszta }}{s % k}"),
                                    odpowiedz))


@temat
def cechy_podzielnosci(uzyte):
    w = wariant(uzyte, ["w", "u", "k", "n", "s"])
    return {"w": _cp_wybierz, "u": _cp_uzupelnij, "k": _cp_ktore, "n": _cp_najmniejsza, "s": _cp_suma_cyfr}[w](uzyte)


# ============================================================ Liczby pierwsze i liczby złożone
_SPOSOB_PIERWSZE = ("Liczba pierwsza ma dokładnie dwa dzielniki: 1 i samą siebie. Liczba złożona ma ich więcej. "
                    "Szukamy dzielnika mniejszego od liczby — kolejno 2, 3, 5, 7…")


def _powod_pierwszosci(x: int) -> str:
    if czy_pierwsza(x):
        return f"{x}:\\ \\text{{brak dzielników poza 1 i }}{x}\\ \\Rightarrow\\ \\text{{pierwsza}}"
    d = next(d for d in range(2, x) if x % d == 0)
    return f"{x} = {d} \\cdot {x // d}\\ \\Rightarrow\\ \\text{{złożona}}"


def _lp_wybierz_pierwsze(uzyte):
    while True:
        pierwsze = random.sample(PIERWSZE_DO_100, random.randint(2, 4))
        zlozone = random.sample([x for x in range(4, 100) if not czy_pierwsza(x)], 8 - len(pierwsze) - 1)
        liczby = pierwsze + zlozone + [random.choice([1, 51, 57, 87, 91, 93])]
        if len(set(liczby)) == 8:
            break
    random.shuffle(liczby)
    ok = sorted(x for x in liczby if czy_pierwsza(x))
    odpowiedz = _odp_lista(ok)
    linie = ["1:\\ \\text{ma tylko jeden dzielnik — nie jest ani pierwsza, ani złożona}" if x == 1 else _powod_pierwszosci(x)
             for x in liczby]
    return _zadanie(T_PIERWSZE, "Wskaż liczby pierwsze spośród podanych:", _liczby_lista(liczby), odpowiedz,
                    pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_PIERWSZE, *linie, f"\\text{{liczby pierwsze: }}{odpowiedz}"))


def _lp_przedzial(uzyte):
    a = random.choice([1, 10, 20, 30, 40, 50, 60, 70, 80])
    b = a + random.choice([20, 30]) if a > 1 else random.choice([30, 40, 50])
    ok = [x for x in range(a, b + 1) if czy_pierwsza(x)]
    odpowiedz = ",\\ ".join(str(x) for x in ok)
    kandydaci = [x for x in range(max(a, 2), b + 1) if x in (2, 3, 5) or (x % 2 and x % 3 and x % 5)]
    return _zadanie(T_PIERWSZE, f"Wypisz wszystkie liczby pierwsze od {a} do {b}:", f"{a},\\ \\dots,\\ {b}",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz("Zostawiamy liczby, które nie dzielą się przez 2, 3 i 5 (poza nimi samymi). "
                                    "Resztę kandydatów sprawdzamy dzieleniem przez 7, 11, … aż do pierwiastka z liczby.",
                                    f"\\text{{kandydaci: }}{', '.join(str(x) for x in kandydaci)}",
                                    f"\\text{{liczby pierwsze: }}{odpowiedz}"))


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
    odpowiedz = ";\\ ".join(wynik)
    return _zadanie(T_PIERWSZE, "Wskaż liczby złożone i zapisz każdą jako iloczyn dwóch mniejszych liczb:",
                    _liczby_lista(liczby), odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_PIERWSZE, *[_powod_pierwszosci(x) for x in liczby],
                                    f"\\text{{liczby złożone: }}{odpowiedz}"))


def _lp_pz(uzyte):
    liczby = random.sample(range(11, 100), 5)
    wynik = ";\\ ".join(f"{x} - {'P' if czy_pierwsza(x) else 'Z'}" for x in liczby)
    return _zadanie(T_PIERWSZE, "Przy każdej liczbie wpisz P (pierwsza) albo Z (złożona):", _liczby_lista(liczby),
                    wynik, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_PIERWSZE, *[_powod_pierwszosci(x) for x in liczby],
                                    f"\\text{{odpowiedź: }}{wynik}"))


def _lp_uzasadnij(uzyte):
    x = random.choice([51, 57, 87, 91, 119, 133, 143, 161, 187, 209, 221, 247, 289])
    d = next(d for d in range(2, x) if x % d == 0)
    odpowiedz = f"\\text{{nie}}\\quad ({x} = {d} \\cdot {x // d})"
    return _zadanie(T_PIERWSZE, "Czy liczba jest pierwsza? Odpowiedź uzasadnij:", f"{x} \\rightarrow \\dots",
                    odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz("Wystarczy znaleźć jeden dzielnik różny od 1 i od samej liczby — wtedy liczba jest złożona. "
                                    "Sprawdzamy kolejno 2, 3, 5, 7, 11…",
                                    _dzielenie_z_reszta(x, d), odpowiedz))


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


_SPOSOB_ROZKLAD = ("Dzielimy liczbę przez najmniejszą liczbę pierwszą, przez którą się dzieli (2, 3, 5, 7, …), "
                   "wynik dzielimy dalej tak samo, aż dojdziemy do 1. Dzielniki zapisujemy po prawej stronie kreski.")


def _rozklad_zadanie(polecenie, n, czynniki, tresc):
    odpowiedz = (f"{zapis_iloczynu(czynniki)} = {zapis_potegowy(czynniki)}"
                 if len(set(czynniki)) < len(czynniki) else zapis_iloczynu(czynniki))
    return _zadanie(T_ROZKLAD, polecenie, tresc, odpowiedz, pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_ROZKLAD, f"{g(n)} = {odpowiedz}", slupek=slupek_rozkladu(n, czynniki)))


def _rz_rozloz(uzyte):
    czynniki = _liczba_z_czynnikow(12, 400, random.randint(3, 5))
    n = math.prod(czynniki)
    return _rozklad_zadanie("Rozłóż liczbę na czynniki pierwsze:", n, czynniki, f"{n} =")


def _rz_duza(uzyte):
    czynniki = _liczba_z_czynnikow(400, 1500, random.randint(4, 6))
    n = math.prod(czynniki)
    return _rozklad_zadanie("Rozłóż liczbę na czynniki pierwsze:", n, czynniki, f"{g(n)} =")


def _rz_odwrotne(uzyte):
    czynniki = _liczba_z_czynnikow(30, 900, random.randint(3, 5))
    n = math.prod(czynniki)
    linie, cur = [], czynniki[0]
    for c in czynniki[1:]:
        linie.append(f"{cur} \\cdot {c} = {g(cur * c)}")
        cur *= c
    return _zadanie(T_ROZKLAD, "Oblicz, jaka to liczba:", f"{zapis_iloczynu(czynniki)} =", g(n), pelna_szerokosc=True,
                    rozwiazanie=roz("Mnożymy czynniki po kolei: wynik każdego mnożenia mnożymy przez następny czynnik.", *linie))


def _rz_potegi(uzyte):
    czynniki = _liczba_z_czynnikow(40, 900, random.randint(4, 5))
    while len(set(czynniki)) == len(czynniki):
        czynniki = _liczba_z_czynnikow(40, 900, random.randint(4, 5))
    n = math.prod(czynniki)
    return _zadanie(T_ROZKLAD, "Zapisz liczbę w postaci iloczynu potęg liczb pierwszych:", f"{g(n)} =",
                    zapis_potegowy(czynniki), pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_ROZKLAD + " Takie same czynniki zapisujemy jako potęgi "
                                    "(np. 2 · 2 · 2 = 2³).",
                                    f"{g(n)} = {zapis_iloczynu(czynniki)}", f"{g(n)} = {zapis_potegowy(czynniki)}",
                                    slupek=slupek_rozkladu(n, czynniki)))


@temat
def rozklad_na_czynniki(uzyte):
    w = wariant(uzyte, ["r", "d", "o", "p"])
    return {"r": _rz_rozloz, "d": _rz_duza, "o": _rz_odwrotne, "p": _rz_potegi}[w](uzyte)


# ============================================================ Obliczanie NWD i NWW
def _rozklady_linie(*liczby) -> list[str]:
    return [f"{a} = {zapis_iloczynu(rozklad(a))}" for a in liczby]


def _wspolne_czynniki(*liczby) -> list[int]:
    wsp = Counter(rozklad(liczby[0]))
    for a in liczby[1:]:
        wsp &= Counter(rozklad(a))
    return sorted(wsp.elements())


def _nwd_dwie(uzyte):
    d = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15])
    x, y = random.sample(range(2, 13), 2)
    a, b = d * x, d * y
    w = math.gcd(a, b)
    wsp = _wspolne_czynniki(a, b)
    return _zadanie(T_NWD_NWW, "Oblicz największy wspólny dzielnik (NWD) liczb:", f"\\text{{NWD}}({a},\\ {b}) =",
                    g(w), pelna_szerokosc=True,
                    rozwiazanie=roz("Rozkładamy obie liczby na czynniki pierwsze. NWD to iloczyn czynników, "
                                    "które występują w obu rozkładach (wspólne czynniki bierzemy tyle razy, "
                                    "ile razy występują w obu).",
                                    *_rozklady_linie(a, b),
                                    f"\\text{{wspólne czynniki: }}{zapis_iloczynu(wsp) if wsp else 1}",
                                    f"\\text{{NWD}}({a},\\ {b}) = {g(w)}"))


def _nww_dwie(uzyte):
    a, b = random.sample(range(3, 31), 2)
    nwd, nww = math.gcd(a, b), math.lcm(a, b)
    return _zadanie(T_NWD_NWW, "Oblicz najmniejszą wspólną wielokrotność (NWW) liczb:", f"\\text{{NWW}}({a},\\ {b}) =",
                    g(nww), pelna_szerokosc=True,
                    rozwiazanie=roz("Korzystamy z zależności: NWW = (iloczyn liczb) : NWD. "
                                    "Najpierw szukamy NWD, rozkładając liczby na czynniki pierwsze.",
                                    *_rozklady_linie(a, b), f"\\text{{NWD}}({a},\\ {b}) = {nwd}",
                                    f"\\text{{NWW}}({a},\\ {b}) = {a} \\cdot {b} : {nwd} = {g(nww)}"))


def _nwd_i_nww(uzyte):
    a, b = random.sample(range(6, 61), 2)
    ra, rb = rozklad(a), rozklad(b)
    odpowiedz = (f"{a} = {zapis_iloczynu(ra)},\\ {b} = {zapis_iloczynu(rb)};\\ "
                 f"\\text{{NWD}} = {math.gcd(a, b)},\\ \\text{{NWW}} = {g(math.lcm(a, b))}")
    wsp = _wspolne_czynniki(a, b)
    wszystkie = sorted((Counter(ra) | Counter(rb)).elements())
    return _zadanie(
        T_NWD_NWW, "Oblicz NWD i NWW liczb, korzystając z rozkładu na czynniki pierwsze:",
        f"{a}\\text{{ i }}{b}", odpowiedz, pelna_szerokosc=True,
        rozwiazanie=roz("NWD to iloczyn wspólnych czynników obu rozkładów. NWW to iloczyn wszystkich czynników: "
                        "wspólne bierzemy raz (tyle razy, ile razy występują w liczbie, w której jest ich więcej), "
                        "a pozostałe z obu rozkładów dopisujemy.",
                        f"{a} = {zapis_iloczynu(ra)}", f"{b} = {zapis_iloczynu(rb)}",
                        f"\\text{{NWD}} = {zapis_iloczynu(wsp) if wsp else 1} = {math.gcd(a, b)}",
                        f"\\text{{NWW}} = {zapis_iloczynu(wszystkie)} = {g(math.lcm(a, b))}",
                        odpowiedz),
    )


def _nwd_trzy(uzyte):
    d = random.choice([2, 3, 4, 5, 6, 7, 8])
    x, y, z = random.sample(range(2, 10), 3)
    a, b, c = d * x, d * y, d * z
    wsp = _wspolne_czynniki(a, b, c)
    return _zadanie(T_NWD_NWW, "Oblicz największy wspólny dzielnik (NWD) trzech liczb:",
                    f"\\text{{NWD}}({a},\\ {b},\\ {c}) =", g(math.gcd(a, b, c)), pelna_szerokosc=True,
                    rozwiazanie=roz("Rozkładamy wszystkie trzy liczby na czynniki pierwsze. NWD to iloczyn czynników "
                                    "wspólnych dla wszystkich trzech liczb.",
                                    *_rozklady_linie(a, b, c),
                                    f"\\text{{wspólne czynniki: }}{zapis_iloczynu(wsp) if wsp else 1}",
                                    f"\\text{{NWD}}({a},\\ {b},\\ {c}) = {g(math.gcd(a, b, c))}"))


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
    wsp = _wspolne_czynniki(a, b)
    return _zadanie(T_NWD_NWW, "Czy liczby są względnie pierwsze (ich NWD wynosi 1)?", f"{a}\\text{{ i }}{b}", odp,
                    pelna_szerokosc=True,
                    rozwiazanie=roz("Liczby są względnie pierwsze, gdy nie mają wspólnych czynników pierwszych (NWD = 1). "
                                    "Rozkładamy obie liczby i porównujemy czynniki.",
                                    *_rozklady_linie(a, b),
                                    f"\\text{{wspólne czynniki: }}{zapis_iloczynu(wsp) if wsp else 'brak'}", odp))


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
