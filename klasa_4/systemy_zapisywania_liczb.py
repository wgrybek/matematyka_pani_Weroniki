import random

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


def zapis_cyframi_i_slowami(uzyte: set[str] | None = None):
    if uzyte is None:
        uzyte = zapis_cyframi_i_slowami._uzyte

    tryb = _losuj_unikalny(["cyframi", "slownie"], uzyte)
    wariant = _losuj_unikalny(
        ["tysiace", "zera_w_srodku", "miliony"],
        uzyte,
    )

    liczba, slownie = _losuj_niepowtarzalna_liczbe(wariant, uzyte)

    if tryb == "cyframi":
        return {
            "temat": "Zapis liczb cyframi i słowami",
            "polecenie": "Zapisz cyframi podaną liczbę:",
            "tresc_latex": f"\\text{{{slownie}}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{liczba}",
        }
    return {
        "temat": "Zapis liczb cyframi i słowami",
        "polecenie": "Przeczytaj podaną liczbę i zapisz ją słownie:",
        "tresc_latex": f"{liczba} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{slownie}}}",
    }


zapis_cyframi_i_slowami._uzyte = set()


def cyfry_w_systemie_dziesietnym(uzyte: set[str] | None = None):
    if uzyte is None:
        uzyte = cyfry_w_systemie_dziesietnym._uzyte

    pozycje = [
        (0, "jedności"),
        (1, "dziesiątek"),
        (2, "setek"),
        (3, "tysięcy"),
        (4, "dziesiątek tysięcy"),
    ]
    idx, nazwa = random.choice(pozycje)
    # liczba musi mieć tyle cyfr, żeby pytana pozycja istniała
    liczba = random.randint(10000 if idx == 4 else 1024, 98765)
    s = str(liczba)
    cyfra = s[-1 - idx]
    return {
        "temat": "Cyfry w systemie dziesiętnym",
        "polecenie": f"Podaj cyfrę {nazwa} w podanej liczbie:",
        "tresc_latex": f"{liczba} \\rightarrow \\dots",
        "odpowiedz_latex": f"{cyfra}",
    }


cyfry_w_systemie_dziesietnym._uzyte = set()


def liczby_naturalne_i_porownywanie(uzyte: set[str] | None = None):
    if random.choice([True, False]):
        a = random.randint(100, 99999)
        b = random.randint(100, 99999)
        while b == a:
            b = random.randint(100, 99999)
        znak = "<" if a < b else ">"
        return {
            "temat": "Liczby naturalne i porównywanie",
            "polecenie": "Wstaw znak < lub >:",
            "tresc_latex": f"{a} \\quad [KROK] \\quad {b}",
            "odpowiedz_latex": f"{znak}",
        }
    n = random.randint(5, 500)
    return {
        "temat": "Liczby naturalne i porównywanie",
        "polecenie": "Podaj kolejną liczbę naturalną większą o 1:",
        "tresc_latex": f"{n} \\rightarrow \\dots",
        "odpowiedz_latex": f"{n + 1}",
    }


def jednostki_i_zadania_tekstowe(uzyte: set[str] | None = None):
    tryb = random.choice(["zl_gr", "dlugosc", "masa", "zadanie_jednostki"])
    if tryb == "zl_gr":
        zl = random.randint(1, 25)
        gr = random.randint(5, 95)
        return {
            "temat": "Jednostki monetarne, długości i masy",
            "polecenie": "Zamień na grosze:",
            "tresc_latex": f"{zl}\\text{{ zł }} {gr}\\text{{ gr}} = \\dots\\text{{ gr}}",
            "odpowiedz_latex": f"{zl * 100 + gr}\\text{{ gr}}",
        }
    if tryb == "dlugosc":
        m = random.randint(2, 20)
        cm = random.randint(5, 95)
        return {
            "temat": "Jednostki monetarne, długości i masy",
            "polecenie": "Zamień na centymetry:",
            "tresc_latex": f"{m}\\text{{ m }} {cm}\\text{{ cm}} = \\dots\\text{{ cm}}",
            "odpowiedz_latex": f"{m * 100 + cm}\\text{{ cm}}",
        }
    if tryb == "masa":
        kg = random.randint(2, 15)
        dag = random.randint(10, 90)
        return {
            "temat": "Jednostki monetarne, długości i masy",
            "polecenie": "Zamień na dekagramy:",
            "tresc_latex": f"{kg}\\text{{ kg }} {dag}\\text{{ dag}} = \\dots\\text{{ dag}}",
            "odpowiedz_latex": f"{kg * 100 + dag}\\text{{ dag}}",
        }
    kg = random.randint(2, 8)
    porcja = random.choice([200, 250, 500])
    ile_porcji = (kg * 1000) // porcja
    return {
        "temat": "Jednostki monetarne, długości i masy",
        "polecenie": "Ile torebek po podanej masie można napełnić?",
        "tresc_latex": f"\\text{{mąka: {kg} kg, torebki po {porcja} g}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{ile_porcji}",
    }


def system_rzymski(uzyte: set[str] | None = None):
    if uzyte is None:
        uzyte = system_rzymski._uzyte

    liczba, rzymska = _losuj_niepowtarzalna_rzymska(uzyte)
    if random.choice([True, False]):
        return {
            "temat": "System rzymski",
            "polecenie": "Zapisz liczbę w systemie rzymskim:",
            "tresc_latex": f"{liczba} \\rightarrow \\dots",
            "odpowiedz_latex": f"\\text{{{rzymska}}}",
        }
    return {
        "temat": "System rzymski",
        "polecenie": "Odczytaj liczbę zapisaną rzymskimi znakami:",
        "tresc_latex": f"\\text{{{rzymska}}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{liczba}",
    }


system_rzymski._uzyte = set()


def kalendarz_i_czas(uzyte: set[str] | None = None):
    if random.choice([True, False]):
        rok1 = random.randint(1950, 2015)
        rok2 = rok1 + random.randint(5, 55)
        return {
            "temat": "Kalendarz i zegar",
            "polecenie": "Oblicz upływ czasu (w latach):",
            "tresc_latex": f"\\text{{od {rok1} r. do {rok2} r.}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{rok2 - rok1}\\text{{ lat}}",
        }
    h1 = random.randint(7, 16)
    min1 = random.choice([0, 15, 20, 30, 45])
    czas_min = random.choice([25, 35, 45, 50, 75, 90])
    razem = h1 * 60 + min1 + czas_min
    h2 = (razem // 60) % 24
    min2 = razem % 60
    return {
        "temat": "Kalendarz i zegar",
        "polecenie": "Która godzina będzie po upływie podanego czasu?",
        "tresc_latex": f"\\text{{godz. {h1:02d}:{min1:02d} + {czas_min} min}} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{h2:02d}:{min2:02d}}}",
    }


GENERATORY = {
    "Zapis liczb cyframi i słowami": zapis_cyframi_i_slowami,
    "Cyfry w systemie dziesiętnym": cyfry_w_systemie_dziesietnym,
    "Liczby naturalne i porównywanie": liczby_naturalne_i_porownywanie,
    "Jednostki monetarne, długości i masy": jednostki_i_zadania_tekstowe,
    "System rzymski": system_rzymski,
    "Kalendarz i zegar": kalendarz_i_czas,
}


def generuj_zestaw(tematy: list[str], liczba_zadan: int) -> list[dict]:
    tematyczne = [t for t in tematy if t in GENERATORY]
    if not tematyczne or liczba_zadan <= 0:
        return []

    zadania = []
    nr = 1
    uzyte_sesji: set[str] = set()
    for temat in tematyczne:
        gen = GENERATORY[temat]
        for _ in range(liczba_zadan):
            zad = gen(uzyte_sesji)
            for _ in range(25):
                if zad["tresc_latex"] not in uzyte_sesji:
                    break
                zad = gen(uzyte_sesji)
            uzyte_sesji.add(zad["tresc_latex"])
            zad["nr"] = nr
            zadania.append(zad)
            nr += 1

    return zadania
