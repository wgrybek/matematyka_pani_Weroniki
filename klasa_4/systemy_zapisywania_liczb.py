import random

from tekstowe import forma as _forma, liczba as _liczba_tex

_JEDNOSCI = {
    0: "",
    1: "jeden",
    2: "dwa",
    3: "trzy",
    4: "cztery",
    5: "pięć",
    6: "sześć",
    7: "siedem",
    8: "osiem",
    9: "dziewięć",
}

_NASTKI = {
    10: "dziesięć",
    11: "jedenaście",
    12: "dwanaście",
    13: "trzynaście",
    14: "czternaście",
    15: "piętnaście",
    16: "szesnaście",
    17: "siedemnaście",
    18: "osiemnaście",
    19: "dziewiętnaście",
}

_DZIESIATKI = {
    20: "dwadzieścia",
    30: "trzydzieści",
    40: "czterdzieści",
    50: "pięćdziesiąt",
    60: "sześćdziesiąt",
    70: "siedemdziesiąt",
    80: "osiemdziesiąt",
    90: "dziewięćdziesiąt",
}

_SETKI = {
    100: "sto",
    200: "dwieście",
    300: "trzysta",
    400: "czterysta",
    500: "pięćset",
    600: "sześćset",
    700: "siedemset",
    800: "osiemset",
    900: "dziewięćset",
}

_RZYMSKIE_SYMBOLE = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]


def _losuj_unikalny(warianty: list[str], uzyte: set[str]) -> str:
    wolne = [w for w in warianty if w not in uzyte]
    if not wolne:
        for w in warianty:
            uzyte.discard(w)
        wolne = list(warianty)
    wybrany = random.choice(wolne)
    uzyte.add(wybrany)
    return wybrany


def _trzy_cyfry_slownie(n: int) -> str:
    if n == 0:
        return ""
    czesci: list[str] = []
    setki = (n // 100) * 100
    reszta = n % 100
    if setki:
        czesci.append(_SETKI[setki])
    if 10 <= reszta <= 19:
        czesci.append(_NASTKI[reszta])
    else:
        dziesiatki = (reszta // 10) * 10
        jednosci = reszta % 10
        if dziesiatki:
            czesci.append(_DZIESIATKI[dziesiatki])
        if jednosci:
            czesci.append(_JEDNOSCI[jednosci])
    return " ".join(czesci)


def _forma_grupy(wartosc: int, formy: tuple[str, str, str]) -> str:
    jedna, wiele_2_4, wiele_innych = formy
    if wartosc == 1:
        return jedna
    ost_dwie = wartosc % 100
    ost_jedna = wartosc % 10
    if 12 <= ost_dwie <= 14:
        return wiele_innych
    if ost_jedna in (2, 3, 4):
        return wiele_2_4
    return wiele_innych


def _liczba_slownie(n: int) -> str:
    if n == 0:
        return "zero"

    miliony = (n // 1_000_000) % 1000
    tysiace = (n // 1000) % 1000
    jednosci = n % 1000

    czesci: list[str] = []
    if miliony:
        if miliony == 1:
            czesci.append("jeden milion")
        else:
            czesci.append(
                f"{_trzy_cyfry_slownie(miliony)} {_forma_grupy(miliony, ('milion', 'miliony', 'milionów'))}"
            )
    if tysiace:
        if tysiace == 1:
            czesci.append("jeden tysiąc")
        else:
            czesci.append(
                f"{_trzy_cyfry_slownie(tysiace)} {_forma_grupy(tysiace, ('tysiąc', 'tysiące', 'tysięcy'))}"
            )
    if jednosci:
        czesci.append(_trzy_cyfry_slownie(jednosci))

    return " ".join(czesci).strip()


def _liczba_na_rzymskie(n: int) -> str:
    if n <= 0 or n > 3999:
        raise ValueError("Liczba rzymska musi mieścić się w zakresie 1..3999")
    wynik: list[str] = []
    pozostalo = n
    for wartosc, symbol in _RZYMSKIE_SYMBOLE:
        ile, pozostalo = divmod(pozostalo, wartosc)
        if ile:
            wynik.append(symbol * ile)
    return "".join(wynik)


def _kandydat_liczby(wariant: str) -> int:
    if wariant == "tysiace":
        t = random.randint(2, 999)
        j = random.choice([
            random.randint(11, 99),
            random.randint(111, 999),
            random.randint(1, 9),
        ])
        return t * 1000 + j
    if wariant == "zera_w_srodku":
        tys = random.choice([
            random.randint(1, 9) * 100 + random.randint(1, 9),
            random.randint(1, 9) * 10 + random.randint(1, 9),
        ])
        j = random.choice([
            random.randint(1, 9),
            random.randint(11, 99),
            random.randint(101, 299),
        ])
        return tys * 1000 + j

    m = random.choice([
        random.randint(1, 19),
        random.randint(21, 99),
        random.randint(111, 899),
    ])
    tryb_m = random.choice(["miliony_i_tysiace", "miliony_i_jednosci"])
    if tryb_m == "miliony_i_tysiace":
        t = random.choice([random.randint(11, 99), random.randint(101, 899)])
        return m * 1_000_000 + t * 1000
    j = random.choice([random.randint(11, 99), random.randint(101, 899)])
    return m * 1_000_000 + j


def _losuj_liczbe_dziesietna(wariant: str) -> int:
    for _ in range(80):
        n = _kandydat_liczby(wariant)
        if 1000 <= n <= 999_999_999 and str(n).count("0") <= 3:
            return n
    return random.randint(12_341, 89_765)


def _losuj_niepowtarzalna_liczbe(wariant: str, uzyte: set[str]) -> tuple[int, str]:
    liczba = _losuj_liczbe_dziesietna(wariant)
    for _ in range(60):
        if f"num:{liczba}" not in uzyte:
            break
        liczba = _losuj_liczbe_dziesietna(wariant)
    uzyte.add(f"num:{liczba}")
    return liczba, _liczba_slownie(liczba)


def _losuj_liczbe_rzymska(wariant: str) -> int:
    if wariant == "L_dziesiatki":
        # np. LV, LXVIII, LXXII, 73, 89, 54
        d = random.randint(5, 8) * 10
        j = random.choice([0, 2, 3, 4, 5, 8, 9])
        return d + j
    if wariant == "C_setki":
        # np. CXX, CCXXXV, CCCLII, 130, 234, 379
        s = random.randint(1, 3) * 100
        d = random.choice([0, 20, 30, 50, 70])
        j = random.choice([0, 2, 4, 5, 9])
        return max(100, s + d + j)
    if wariant == "D_setki":
        # np. DXXV, DCL, DCCCV, 529, 650, 777
        s = random.choice([500, 600, 700, 800])
        d = random.choice([0, 20, 50, 70])
        j = random.choice([0, 5, 7, 9])
        return s + d + j
    if wariant == "M_tysiace":
        # np. MMV, MDCXII, MCCVIII, 1512, 2014, 3755
        t = random.choice([1000, 2000, 3000])
        s = random.choice([0, 200, 500, 600, 700])
        d = random.choice([0, 10, 50])
        j = random.choice([0, 2, 4, 5, 8])
        return t + s + d + j
    if wariant == "XL_XC":
        # np. XLII, XLVIII, CXL, XCI, CXC, MCX, 44, 99, 145, 180, 540, 1595
        baza = random.choice([0, 100, 500, 1000, 1500])
        d = random.choice([40, 90])
        j = random.choice([0, 1, 2, 4, 5, 8, 9])
        return max(40, baza + d + j)

    # CD / CM / MCM — np. CDX, CDXXXI, CDIX, CML, MCMXX, MMMCML, 405, 450, 475, 930, 955, 1939
    t = random.choice([0, 1000, 2000, 3000])
    s = random.choice([400, 900])
    d = random.choice([0, 10, 20, 30, 50])
    j = random.choice([0, 1, 5, 9])
    return min(3999, max(400, t + s + d + j))


def _losuj_niepowtarzalna_rzymska(uzyte: set[str]) -> tuple[int, str]:
    wariant = _losuj_unikalny(
        ["L_dziesiatki", "C_setki", "D_setki", "M_tysiace", "XL_XC", "CD_CM"],
        uzyte,
    )
    liczba = _losuj_liczbe_rzymska(wariant)
    for _ in range(60):
        if f"rz:{liczba}" not in uzyte:
            break
        liczba = _losuj_liczbe_rzymska(wariant)
    uzyte.add(f"rz:{liczba}")
    return liczba, _liczba_na_rzymskie(liczba)


# ===========================================================================
# Tematy działu „Systemy zapisywania liczb” — kolejność i nazwy jak w spisie treści podręcznika
# (klasa 4, rozdział „Systemy zapisywania liczb”):
#   System dziesiątkowy · Porównywanie liczb naturalnych · Rachunki pamięciowe na dużych liczbach ·
#   Jednostki monetarne — złote i grosze · Jednostki długości · Jednostki masy · System rzymski ·
#   Z kalendarzem za pan brat · Godziny na zegarach
# Każdy generator ma postać f(uzyte=None): `uzyte` to zbiór, w którym generator zapamiętuje, co już
# wylosował na tej karcie (warianty zadań i treści zadań), żeby się nie powtarzały.
# ===========================================================================

T_DZIESIATKOWY = "System dziesiątkowy"
T_POROWNYWANIE = "Porównywanie liczb naturalnych"
T_PAMIEC = "Rachunki pamięciowe na dużych liczbach"
T_MONETARNE = "Jednostki monetarne — złote i grosze"
T_DLUGOSC = "Jednostki długości"
T_MASA = "Jednostki masy"
T_RZYMSKI = "System rzymski"
T_KALENDARZ = "Z kalendarzem za pan brat"
T_ZEGAR = "Godziny na zegarach"


def _g(n: int) -> str:
    """Liczba do wzoru: od 10 000 w górę z cienką spacją co trzy cyfry."""
    return _liczba_tex(n, True)


def _temat(funkcja):
    """Z funkcji `f(uzyte)` robi generator tematu: w jednej karcie treści zadań się nie powtarzają."""
    def generator(uzyte: set[str] | None = None):
        if uzyte is None:
            uzyte = set()
        klucz = ""
        for _ in range(40):
            zad = funkcja(uzyte)
            klucz = "zad:" + zad["tresc_latex"]
            if klucz not in uzyte:
                break
        uzyte.add(klucz)
        return zad
    generator.__name__ = funkcja.__name__
    return generator


# ------------------------------------------------------------------ System dziesiątkowy
def _zapis_cyframi_i_slowami(uzyte: set[str]):
    tryb = _losuj_unikalny(["cyframi", "slownie"], uzyte)
    wariant = _losuj_unikalny(["tysiace", "zera_w_srodku", "miliony"], uzyte)
    liczba, slownie = _losuj_niepowtarzalna_liczbe(wariant, uzyte)
    if tryb == "cyframi":
        return {
            "temat": T_DZIESIATKOWY,
            "polecenie": "Zapisz cyframi podaną liczbę:",
            "tresc_latex": f"\\text{{{slownie}}} \\rightarrow \\dots",
            "odpowiedz_latex": _g(liczba),
        }
    return {
        "temat": T_DZIESIATKOWY,
        "polecenie": "Przeczytaj podaną liczbę i zapisz ją słownie:",
        "tresc_latex": f"{_g(liczba)} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{slownie}}}",
    }


_NAZWY_POZYCJI = [
    (0, "jedności"),
    (1, "dziesiątek"),
    (2, "setek"),
    (3, "tysięcy"),
    (4, "dziesiątek tysięcy"),
]


def _cyfra_na_pozycji(uzyte: set[str]):
    idx, nazwa = random.choice(_NAZWY_POZYCJI)
    liczba = random.randint(10000 if idx == 4 else 1024, 98765)
    cyfra = str(liczba)[-1 - idx]
    return {
        "temat": T_DZIESIATKOWY,
        "polecenie": f"Podaj cyfrę {nazwa} w podanej liczbie:",
        "tresc_latex": f"{_g(liczba)} \\rightarrow \\dots",
        "odpowiedz_latex": cyfra,
    }


def _wartosc_cyfry(uzyte: set[str]):
    # cyfra niezerowa, która w liczbie występuje tylko raz (żeby pytanie było jednoznaczne)
    n, s, poz = 48273, "48273", 1
    for _ in range(200):
        d = random.randint(4, 6)
        kand = random.randint(10 ** (d - 1), 10 ** d - 1)
        sk = str(kand)
        p = random.randrange(d)
        if sk[p] != "0" and sk.count(sk[p]) == 1:
            n, s, poz = kand, sk, p
            break
    cyfra = s[poz]
    wartosc = int(cyfra) * 10 ** (len(s) - 1 - poz)
    return {
        "temat": T_DZIESIATKOWY,
        "polecenie": "Podaj wartość cyfry w podanej liczbie:",
        "tresc_latex": f"\\text{{cyfra }}{cyfra}\\text{{ w liczbie }}{_g(n)} \\rightarrow \\dots",
        "odpowiedz_latex": _g(wartosc),
    }


def _losuj_do_rozwiniecia() -> int:
    for _ in range(100):
        d = random.randint(4, 6)
        n = random.randint(10 ** (d - 1), 10 ** d - 1)
        if str(n).count("0") <= 2:
            return n
    return 40735


def _rozwiniecie(n: int) -> str:
    s = str(n)
    czesci = []
    for i, c in enumerate(s):
        if c == "0":
            continue
        p = 10 ** (len(s) - 1 - i)
        czesci.append(f"{c} \\cdot {_g(p)}" if p > 1 else c)
    return " + ".join(czesci)


def _zapis_rozwiniety(uzyte: set[str]):
    n = _losuj_do_rozwiniecia()
    return {
        "temat": T_DZIESIATKOWY,
        "polecenie": "Zapisz liczbę w postaci rozwiniętej:",
        "tresc_latex": f"{_g(n)} \\rightarrow \\dots",
        "odpowiedz_latex": _rozwiniecie(n),
    }


def _zapis_ze_skladnikow(uzyte: set[str]):
    n = _losuj_do_rozwiniecia()
    return {
        "temat": T_DZIESIATKOWY,
        "polecenie": "Zapisz liczbę cyframi:",
        "tresc_latex": f"{_rozwiniecie(n)} = \\dots",
        "odpowiedz_latex": _g(n),
    }


@_temat
def system_dziesiatkowy(uzyte: set[str]):
    wariant = _losuj_unikalny(
        ["sd:zapis", "sd:cyfra", "sd:wartosc", "sd:rozwiniecie", "sd:skladniki"], uzyte
    )
    return {
        "sd:zapis": _zapis_cyframi_i_slowami,
        "sd:cyfra": _cyfra_na_pozycji,
        "sd:wartosc": _wartosc_cyfry,
        "sd:rozwiniecie": _zapis_rozwiniety,
        "sd:skladniki": _zapis_ze_skladnikow,
    }[wariant](uzyte)


# ------------------------------------------------------------------ Porównywanie liczb naturalnych
def _losuj_n_cyfr(d: int) -> int:
    return random.randint(10 ** (d - 1), 10 ** d - 1)


def _znak(a: int, b: int) -> str:
    return "<" if a < b else (">" if a > b else "=")


def _pl_znak_bliskie(uzyte: set[str]):
    a = _losuj_n_cyfr(random.randint(4, 6))
    s = list(str(a))
    # druga liczba różni się od pierwszej tylko jedną lub dwiema cyframi
    for _ in range(random.randint(1, 2)):
        i = random.randrange(1, len(s))
        s[i] = str(random.randint(0, 9))
    b = int("".join(s))
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": "Wstaw znak <, > lub =:",
        "tresc_latex": f"{_g(a)} \\quad [KROK] \\quad {_g(b)}",
        "odpowiedz_latex": _znak(a, b),
    }


def _pl_znak_rozne_dlugosci(uzyte: set[str]):
    d = random.randint(3, 6)
    a = _losuj_n_cyfr(d)
    b = _losuj_n_cyfr(d + 1)
    if random.choice([True, False]):
        a, b = b, a
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": "Wstaw znak <, > lub =:",
        "tresc_latex": f"{_g(a)} \\quad [KROK] \\quad {_g(b)}",
        "odpowiedz_latex": _znak(a, b),
    }


def _pl_znak_rozwiniety(uzyte: set[str]):
    a = _losuj_do_rozwiniecia()
    b = a
    if random.random() < 0.65:  # w większości zadań liczby się różnią
        s = list(str(a))
        i = random.randrange(len(s))
        s[i] = str((int(s[i]) + random.randint(1, 9)) % 10)
        if s[0] == "0":
            s[0] = "1"
        b = int("".join(s))
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": "Wstaw znak <, > lub =:",
        "tresc_latex": f"{_rozwiniecie(a)} \\quad [KROK] \\quad {_g(b)}",
        "odpowiedz_latex": _znak(a, b),
    }


def _cztery_liczby() -> list[int]:
    d = random.randint(4, 5)
    baza = _losuj_n_cyfr(d - 2) * 100
    liczby: set[int] = set()
    while len(liczby) < 4:
        liczby.add(baza + (random.randint(0, 99) * random.choice([1, 1, 1, 10])) % 1000)
        if random.random() < 0.15:
            liczby.add(_losuj_n_cyfr(d - 1))
    wynik = list(liczby)[:4]
    random.shuffle(wynik)
    return wynik


def _pl_uporzadkuj(uzyte: set[str]):
    liczby = _cztery_liczby()
    rosnaco = random.choice([True, False])
    posortowane = sorted(liczby, reverse=not rosnaco)
    znak = "<" if rosnaco else ">"
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": (
            "Uporządkuj liczby od najmniejszej do największej:"
            if rosnaco
            else "Uporządkuj liczby od największej do najmniejszej:"
        ),
        "tresc_latex": ";\\quad ".join(_g(x) for x in liczby),
        "odpowiedz_latex": f" {znak} ".join(_g(x) for x in posortowane),
    }


def _pl_z_cyfr(uzyte: set[str]):
    k = random.randint(4, 5)
    cyfry = random.sample(range(10), k)
    if 0 not in cyfry and random.random() < 0.7:
        cyfry[0] = 0
    najwieksza = random.choice([True, False])
    if najwieksza:
        wynik = int("".join(str(c) for c in sorted(cyfry, reverse=True)))
        polecenie = "Zapisz największą liczbę z podanych cyfr (użyj każdej cyfry raz):"
    else:
        posortowane = sorted(cyfry)
        pierwsza = next(c for c in posortowane if c != 0)  # liczba nie może zaczynać się od zera
        posortowane.remove(pierwsza)
        wynik = int(str(pierwsza) + "".join(str(c) for c in posortowane))
        polecenie = "Zapisz najmniejszą liczbę z podanych cyfr (użyj każdej cyfry raz):"
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": polecenie,
        "tresc_latex": ",\\quad ".join(str(c) for c in cyfry) + " \\rightarrow \\dots",
        "odpowiedz_latex": _g(wynik),
    }


def _pl_sasiedzi(uzyte: set[str]):
    baza = random.randint(2, 98) * 10 ** random.choice([2, 3, 4])
    n = baza - random.choice([0, 1])
    return {
        "temat": T_POROWNYWANIE,
        "polecenie": "Podaj liczbę o 1 mniejszą i o 1 większą od podanej:",
        "tresc_latex": f"{_g(n)} \\rightarrow \\dots",
        "odpowiedz_latex": f"{_g(n - 1)}\\text{{ i }}{_g(n + 1)}",
    }


@_temat
def porownywanie_liczb_naturalnych(uzyte: set[str]):
    wariant = _losuj_unikalny(
        ["pl:bliskie", "pl:dlugosci", "pl:rozwiniety", "pl:uporzadkuj", "pl:cyfry", "pl:sasiedzi"],
        uzyte,
    )
    return {
        "pl:bliskie": _pl_znak_bliskie,
        "pl:dlugosci": _pl_znak_rozne_dlugosci,
        "pl:rozwiniety": _pl_znak_rozwiniety,
        "pl:uporzadkuj": _pl_uporzadkuj,
        "pl:cyfry": _pl_z_cyfr,
        "pl:sasiedzi": _pl_sasiedzi,
    }[wariant](uzyte)


# ------------------------------------------------------------------ Rachunki pamięciowe na dużych liczbach
def _rp_dodawanie():
    skala = random.choice([100, 1000])
    a, b = random.randint(11, 99) * skala, random.randint(11, 99) * skala
    return f"{_g(a)} + {_g(b)} =", _g(a + b), "Oblicz w pamięci:"


def _rp_odejmowanie():
    skala = random.choice([100, 1000])
    a = random.randint(21, 99) * skala
    b = random.randint(11, a // skala - 1) * skala
    return f"{_g(a)} - {_g(b)} =", _g(a - b), "Oblicz w pamięci:"


def _rp_mnozenie():
    if random.choice([True, False]):
        a = random.randint(2, 9) * random.choice([10, 100, 1000])
        b = random.randint(2, 9)
    else:
        a = random.randint(2, 9) * random.choice([10, 100])
        b = random.randint(2, 9) * 10
    if random.choice([True, False]):
        a, b = b, a
    return f"{_g(a)} \\cdot {_g(b)} =", _g(a * b), "Oblicz w pamięci:"


def _rp_dzielenie():
    if random.choice([True, False]):
        dzielnik = random.randint(2, 9)
        iloraz = random.randint(2, 9) * random.choice([10, 100])
    else:
        y = random.randint(2, 9)
        dzielnik = y * 10
        iloraz = random.randint(2, 9) * random.choice([1, 10])
        # np. 4 200 : 70 = 60
    dzielna = iloraz * dzielnik
    return f"{_g(dzielna)} : {_g(dzielnik)} =", _g(iloraz), "Oblicz w pamięci:"


def _rp_uzupelnianie():
    cel = random.choice([1000, 10000])
    krok = 10 if cel == 1000 else 100
    a = random.randint(1, cel // krok - 1) * krok
    return f"{_g(a)} + \\dots = {_g(cel)}", _g(cel - a), "Uzupełnij brakującą liczbę:"


@_temat
def rachunki_pamieciowe_na_duzych_liczbach(uzyte: set[str]):
    wariant = _losuj_unikalny(["rp:dodaj", "rp:odejmij", "rp:mnoz", "rp:dziel", "rp:uzupelnij"], uzyte)
    tresc, odp, polecenie = {
        "rp:dodaj": _rp_dodawanie,
        "rp:odejmij": _rp_odejmowanie,
        "rp:mnoz": _rp_mnozenie,
        "rp:dziel": _rp_dzielenie,
        "rp:uzupelnij": _rp_uzupelnianie,
    }[wariant]()
    return {
        "temat": T_PAMIEC,
        "polecenie": polecenie,
        "tresc_latex": tresc,
        "odpowiedz_latex": odp,
    }


# ------------------------------------------------------------------ Jednostki: pieniądze, długość, masa, czas
# układ = (większa jednostka, mniejsza jednostka, ile mniejszych w większej)
_ZL_GR = ("zł", "gr", 100)
_KM_M = ("km", "m", 1000)
_M_CM = ("m", "cm", 100)
_CM_MM = ("cm", "mm", 10)
_T_KG = ("t", "kg", 1000)
_KG_G = ("kg", "g", 1000)
_KG_DAG = ("kg", "dag", 100)
_DAG_G = ("dag", "g", 10)
_H_MIN = ("h", "min", 60)
_MIN_S = ("min", "s", 60)

_ZAKRES_N = {10: (2, 60), 60: (2, 24), 100: (2, 40), 1000: (2, 25)}


def _zapis_miary(mala: int, uklad) -> str:
    """Miara w dwóch jednostkach (LaTeX), bez zerowej części: 4 m 5 cm, 7 zł, 85 gr."""
    duza, nazwa_malej, k = uklad
    a, b = divmod(mala, k)
    if a and b:
        return f"{_g(a)}\\text{{ {duza} }}{b}\\text{{ {nazwa_malej}}}"
    if a:
        return f"{_g(a)}\\text{{ {duza}}}"
    return f"{b}\\text{{ {nazwa_malej}}}"


def _losuj_reszte(k: int) -> int:
    """Mniejsza część miary 1..k-1; często jednocyfrowa (np. 3 zł 5 gr = 305 gr — typowa pułapka)."""
    if k == 10:
        return random.randint(1, 9)
    if k == 60:
        return random.choice([random.randint(1, 9), random.randint(10, 59), random.randint(10, 59)])
    return random.choice([random.randint(1, k // 10 - 1), random.randint(k // 10, k - 1), random.randint(k // 10, k - 1)])


def _jed_pojedyncza(uklad):
    duza, mala, k = uklad
    n = random.randint(*_ZAKRES_N[k])
    if random.choice([True, False]):
        return (f"{_g(n)}\\text{{ {duza}}} = \\dots\\text{{ {mala}}}", f"{_g(n * k)}\\text{{ {mala}}}", "Zamień jednostki:")
    return (f"{_g(n * k)}\\text{{ {mala}}} = \\dots\\text{{ {duza}}}", f"{_g(n)}\\text{{ {duza}}}", "Zamień jednostki:")


def _jed_zlozona(uklad):
    duza, mala, k = uklad
    a = random.randint(2, 25)
    b = _losuj_reszte(k)
    return (f"{a}\\text{{ {duza} }}{b}\\text{{ {mala}}} = \\dots\\text{{ {mala}}}",
            f"{_g(a * k + b)}\\text{{ {mala}}}", "Zamień jednostki:")


def _jed_rozbij(uklad):
    duza, mala, k = uklad
    a = random.randint(1, 40)
    b = _losuj_reszte(k)
    n = a * k + b
    return (f"{_g(n)}\\text{{ {mala}}} = \\dots\\text{{ {duza} }}\\dots\\text{{ {mala}}}",
            _zapis_miary(n, uklad), "Zamień jednostki:")


def _jed_porownaj(uklad):
    duza, mala, k = uklad
    a = random.randint(1, 30)
    b = _losuj_reszte(k)
    n = a * k + b
    m = n + random.choice([0, 0, 1, -1, 10, -10, k // 10 if k > 10 else 1, -(k // 10 if k > 10 else 1)])
    if m <= 0:
        m = n
    return (f"{_zapis_miary(n, uklad)} \\quad [KROK] \\quad {_g(m)}\\text{{ {mala}}}",
            _znak(n, m), "Wstaw znak <, > lub =:")


def _jed_dodaj(uklad):
    duza, mala, k = uklad
    a1, a2 = random.randint(1, 15), random.randint(1, 15)
    b1 = _losuj_reszte(k)
    if random.random() < 0.6:   # z przekroczeniem: np. 70 gr + 80 gr
        b2 = random.randint(max(1, k - b1), k - 1)
    else:
        b2 = _losuj_reszte(k)
    v1, v2 = a1 * k + b1, a2 * k + b2
    return (f"{_zapis_miary(v1, uklad)} + {_zapis_miary(v2, uklad)} = \\dots",
            _zapis_miary(v1 + v2, uklad), "Oblicz:")


def _jed_odejmij(uklad):
    duza, mala, k = uklad
    a1 = random.randint(3, 20)
    a2 = random.randint(1, a1 - 1)
    b1 = random.choice([0, _losuj_reszte(k)])
    b2 = _losuj_reszte(k)
    v1, v2 = a1 * k + b1, a2 * k + b2
    if v1 <= v2:
        v1 = v2 + k
    return (f"{_zapis_miary(v1, uklad)} - {_zapis_miary(v2, uklad)} = \\dots",
            _zapis_miary(v1 - v2, uklad), "Oblicz:")


_WARIANTY_JEDNOSTEK = {
    "j:pojedyncza": _jed_pojedyncza,
    "j:zlozona": _jed_zlozona,
    "j:rozbij": _jed_rozbij,
    "j:porownaj": _jed_porownaj,
    "j:dodaj": _jed_dodaj,
    "j:odejmij": _jed_odejmij,
}


def _zadanie_jednostek(temat: str, uklady: list, uzyte: set[str], warianty: list[str] | None = None):
    nazwa = _losuj_unikalny(warianty or list(_WARIANTY_JEDNOSTEK), uzyte)
    klucze_ukladow = [f"u:{temat}:{i}" for i in range(len(uklady))]
    uklad = uklady[klucze_ukladow.index(_losuj_unikalny(klucze_ukladow, uzyte))]
    tresc, odp, polecenie = _WARIANTY_JEDNOSTEK[nazwa](uklad)
    return {
        "temat": temat,
        "polecenie": polecenie,
        "tresc_latex": tresc,
        "odpowiedz_latex": odp,
    }


@_temat
def jednostki_monetarne(uzyte: set[str]):
    return _zadanie_jednostek(T_MONETARNE, [_ZL_GR], uzyte)


@_temat
def jednostki_dlugosci(uzyte: set[str]):
    return _zadanie_jednostek(T_DLUGOSC, [_KM_M, _M_CM, _CM_MM], uzyte)


@_temat
def jednostki_masy(uzyte: set[str]):
    return _zadanie_jednostek(T_MASA, [_T_KG, _KG_G, _KG_DAG, _DAG_G], uzyte)


# ------------------------------------------------------------------ System rzymski
@_temat
def system_rzymski(uzyte: set[str]):
    liczba, rzymska = _losuj_niepowtarzalna_rzymska(uzyte)
    if random.choice([True, False]):
        return {
            "temat": T_RZYMSKI,
            "polecenie": "Zapisz liczbę w systemie rzymskim:",
            "tresc_latex": f"{liczba} \\rightarrow \\dots",
            "odpowiedz_latex": f"\\text{{{rzymska}}}",
        }
    return {
        "temat": T_RZYMSKI,
        "polecenie": "Odczytaj liczbę zapisaną rzymskimi znakami:",
        "tresc_latex": f"\\text{{{rzymska}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{liczba}",
    }


# ------------------------------------------------------------------ Z kalendarzem za pan brat
_MIESIACE = [
    ("styczeń", 31), ("luty", 28), ("marzec", 31), ("kwiecień", 30), ("maj", 31), ("czerwiec", 30),
    ("lipiec", 31), ("sierpień", 31), ("wrzesień", 30), ("październik", 31), ("listopad", 30), ("grudzień", 31),
]
_DNI_TYGODNIA = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]


def _losuj_miesiac(uzyte: set[str]) -> int:
    klucze = [f"mies:{i}" for i in range(12)]
    return klucze.index(_losuj_unikalny(klucze, uzyte))


def _kal_dni_miesiaca(uzyte: set[str]):
    i = _losuj_miesiac(uzyte)
    nazwa, dni = _MIESIACE[i]
    opis = nazwa
    if i == 1:
        if random.choice([True, False]):
            opis, dni = "luty w roku przestępnym", 29
        else:
            opis = "luty w roku nieprzestępnym"
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Podaj, ile dni ma miesiąc:",
        "tresc_latex": f"\\text{{{opis}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{dni}",
    }


def _kal_numer_miesiaca(uzyte: set[str]):
    i = _losuj_miesiac(uzyte)
    nazwa = _MIESIACE[i][0]
    if random.choice([True, False]):
        return {
            "temat": T_KALENDARZ,
            "polecenie": "Podaj numer miesiąca w roku:",
            "tresc_latex": f"\\text{{{nazwa}}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{i + 1}",
        }
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Podaj nazwę miesiąca o podanym numerze:",
        "tresc_latex": f"{i + 1} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{nazwa}}}",
    }


def _kal_rok_przestepny(uzyte: set[str]):
    przestepny = random.choice([True, False])
    rok = random.randint(1950, 2090)
    while (rok % 4 == 0) != przestepny:
        rok = random.randint(1950, 2090)
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Czy podany rok jest przestępny? Odpowiedz TAK lub NIE:",
        "tresc_latex": f"{rok} \\rightarrow \\dots",
        "odpowiedz_latex": "\\text{TAK}" if przestepny else "\\text{NIE}",
    }


def _kal_lata_miedzy(uzyte: set[str]):
    rok1 = random.randint(1950, 2015)
    ile = random.randint(5, 55)
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Oblicz, ile lat upłynęło:",
        "tresc_latex": f"\\text{{od {rok1} r. do {rok1 + ile} r.}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{ile}\\text{{ {_forma(ile, 'rok', 'lata', 'lat')}}}",
    }


def _kal_wiek_roku(uzyte: set[str]):
    rok = random.randint(1001, 2025)
    while rok % 100 == 0:
        rok = random.randint(1001, 2025)
    wiek = (rok - 1) // 100 + 1
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Do którego wieku należy podany rok? Zapisz wiek rzymskimi znakami:",
        "tresc_latex": f"{rok} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{_liczba_na_rzymskie(wiek)} wiek}}",
    }


def _kal_lata_wieku(uzyte: set[str]):
    wiek = random.randint(2, 21)
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Podaj, w jakich latach trwał podany wiek:",
        "tresc_latex": f"\\text{{{_liczba_na_rzymskie(wiek)} wiek}} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{od {(wiek - 1) * 100 + 1} do {wiek * 100} r.}}",
    }


def _kal_dzien_tygodnia(uzyte: set[str]):
    i = random.randrange(7)
    n = random.randint(8, 40)
    while n % 7 == 0:
        n = random.randint(8, 40)
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Jaki dzień tygodnia będzie po upływie podanej liczby dni?",
        "tresc_latex": f"\\text{{dziś: {_DNI_TYGODNIA[i]}; za {n} dni}} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{_DNI_TYGODNIA[(i + n) % 7]}}}",
        "pelna_szerokosc": True,
    }


def _kal_tygodnie(uzyte: set[str]):
    if random.choice([True, False]):
        n = random.randint(15, 80)
        while n % 7 == 0:
            n = random.randint(15, 80)
        t, r = divmod(n, 7)
        return {
            "temat": T_KALENDARZ,
            "polecenie": "Zamień dni na tygodnie i dni:",
            "tresc_latex": f"{n}\\text{{ dni}} = \\dots",
            "odpowiedz_latex": f"{t}\\text{{ {_forma(t, 'tydzień', 'tygodnie', 'tygodni')} i }}{r}\\text{{ {_forma(r, 'dzień', 'dni', 'dni')}}}",
        }
    t, r = random.randint(2, 12), random.randint(1, 6)
    return {
        "temat": T_KALENDARZ,
        "polecenie": "Zamień na dni:",
        "tresc_latex": f"{t}\\text{{ {_forma(t, 'tydzień', 'tygodnie', 'tygodni')} }}{r}\\text{{ {_forma(r, 'dzień', 'dni', 'dni')}}} = \\dots\\text{{ dni}}",
        "odpowiedz_latex": f"{t * 7 + r}\\text{{ dni}}",
    }


@_temat
def z_kalendarzem_za_pan_brat(uzyte: set[str]):
    wariant = _losuj_unikalny(
        ["k:dni", "k:numer", "k:przestepny", "k:lata", "k:wiek", "k:lata_wieku", "k:dzien", "k:tygodnie"],
        uzyte,
    )
    return {
        "k:dni": _kal_dni_miesiaca,
        "k:numer": _kal_numer_miesiaca,
        "k:przestepny": _kal_rok_przestepny,
        "k:lata": _kal_lata_miedzy,
        "k:wiek": _kal_wiek_roku,
        "k:lata_wieku": _kal_lata_wieku,
        "k:dzien": _kal_dzien_tygodnia,
        "k:tygodnie": _kal_tygodnie,
    }[wariant](uzyte)


# ------------------------------------------------------------------ Godziny na zegarach
def _zegar_hhmm(minuty: int) -> str:
    minuty %= 1440
    return f"{minuty // 60:02d}:{minuty % 60:02d}"


def _zeg_po_uplywie(uzyte: set[str]):
    start = random.randint(6, 21) * 60 + random.choice(range(0, 60, 5))
    d = random.choice(range(20, 200, 5))
    return {
        "temat": T_ZEGAR,
        "polecenie": "Która godzina będzie po upływie podanego czasu?",
        "tresc_latex": f"\\text{{godz. {_zegar_hhmm(start)}}} + {_zapis_miary(d, _H_MIN)} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{_zegar_hhmm(start + d)}}}",
    }


def _zeg_przed(uzyte: set[str]):
    d = random.choice(range(20, 200, 5))
    start = random.randint(d // 60 + 1, 22) * 60 + random.choice(range(0, 60, 5))
    return {
        "temat": T_ZEGAR,
        "polecenie": "Która godzina była podany czas wcześniej?",
        "tresc_latex": f"\\text{{godz. {_zegar_hhmm(start)}}} - {_zapis_miary(d, _H_MIN)} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{_zegar_hhmm(start - d)}}}",
    }


def _zeg_ile_czasu(uzyte: set[str]):
    start = random.randint(6, 18) * 60 + random.choice(range(0, 60, 5))
    d = random.choice(range(25, 300, 5))
    return {
        "temat": T_ZEGAR,
        "polecenie": "Oblicz, ile czasu upłynęło:",
        "tresc_latex": f"\\text{{od {_zegar_hhmm(start)} do {_zegar_hhmm(start + d)}}} \\rightarrow \\dots",
        "odpowiedz_latex": _zapis_miary(d, _H_MIN),
    }


def _zeg_na_24(uzyte: set[str]):
    h, m = random.randint(1, 11), random.choice(range(0, 60, 5))
    po_poludniu = random.choice([True, False])
    return {
        "temat": T_ZEGAR,
        "polecenie": "Zapisz godzinę w systemie 24-godzinnym:",
        "tresc_latex": f"\\text{{{h}:{m:02d} {'po południu' if po_poludniu else 'przed południem'}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{h + 12 if po_poludniu else h:02d}:{m:02d}}}",
    }


def _zeg_na_12(uzyte: set[str]):
    po_poludniu = random.choice([True, False])
    h = random.randint(13, 23) if po_poludniu else random.randint(1, 11)
    m = random.choice(range(0, 60, 5))
    h12 = h - 12 if po_poludniu else h
    return {
        "temat": T_ZEGAR,
        "polecenie": "Zapisz godzinę w systemie 12-godzinnym (dopisz: przed południem lub po południu):",
        "tresc_latex": f"\\text{{{h:02d}:{m:02d}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{h12}:{m:02d} {'po południu' if po_poludniu else 'przed południem'}}}",
    }


def _zeg_jednostki(uzyte: set[str]):
    return _zadanie_jednostek(T_ZEGAR, [_H_MIN, _MIN_S], uzyte)


@_temat
def godziny_na_zegarach(uzyte: set[str]):
    wariant = _losuj_unikalny(
        ["z:upyw", "z:przed", "z:ile", "z:24", "z:12", "z:jedn", "z:jedn2"], uzyte
    )
    return {
        "z:upyw": _zeg_po_uplywie,
        "z:przed": _zeg_przed,
        "z:ile": _zeg_ile_czasu,
        "z:24": _zeg_na_24,
        "z:12": _zeg_na_12,
        "z:jedn": _zeg_jednostki,
        "z:jedn2": _zeg_jednostki,
    }[wariant](uzyte)


GENERATORY = {
    T_DZIESIATKOWY: system_dziesiatkowy,
    T_POROWNYWANIE: porownywanie_liczb_naturalnych,
    T_PAMIEC: rachunki_pamieciowe_na_duzych_liczbach,
    T_MONETARNE: jednostki_monetarne,
    T_DLUGOSC: jednostki_dlugosci,
    T_MASA: jednostki_masy,
    T_RZYMSKI: system_rzymski,
    T_KALENDARZ: z_kalendarzem_za_pan_brat,
    T_ZEGAR: godziny_na_zegarach,
}


def generuj_zestaw(tematy: list[str], liczba_zadan: int) -> list[dict]:
    tematyczne = [t for t in tematy if t in GENERATORY]
    if not tematyczne or liczba_zadan <= 0:
        return []

    zadania = []
    nr = 1
    for temat in tematyczne:
        gen = GENERATORY[temat]
        uzyte_tematu: set[str] = set()
        for _ in range(liczba_zadan):
            zad = gen(uzyte_tematu)
            zad["nr"] = nr
            zadania.append(zad)
            nr += 1

    return zadania
