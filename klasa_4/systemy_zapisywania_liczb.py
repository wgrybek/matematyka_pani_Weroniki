import random

SLOWNE_LICZBY = [
    (305, "trzysta pięć"),
    (1240, "tysiąc dwieście czterdzieści"),
    (4008, "cztery tysiące osiem"),
    (7560, "siedem tysięcy pięćset sześćdziesiąt"),
    (12305, "dwanaście tysięcy trzysta pięć"),
    (20450, "dwadzieścia tysięcy czterysta pięćdziesiąt"),
    (80090, "osiemdziesiąt tysięcy dziewięćdziesiąt"),
]

RZYMSKIE_PARY = [
    (1, "I"),
    (2, "II"),
    (3, "III"),
    (4, "IV"),
    (5, "V"),
    (6, "VI"),
    (7, "VII"),
    (8, "VIII"),
    (9, "IX"),
    (10, "X"),
    (12, "XII"),
    (14, "XIV"),
    (15, "XV"),
    (19, "XIX"),
    (20, "XX"),
    (24, "XXIV"),
    (29, "XXIX"),
    (30, "XXX"),
    (34, "XXXIV"),
    (39, "XXXIX"),
]


def zapis_cyframi_i_slowami():
    liczba, slownie = random.choice(SLOWNE_LICZBY)
    if random.choice([True, False]):
        return {
            "temat": "Zapis liczb cyframi i słowami",
            "polecenie": "Zapisz liczbę za pomocą cyfr:",
            "tresc_latex": f"\\text{{{slownie}}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{liczba}",
        }
    return {
        "temat": "Zapis liczb cyframi i słowami",
        "polecenie": "Zapisz liczbę słowami:",
        "tresc_latex": f"{liczba} \\rightarrow \\dots",
        "odpowiedz_latex": f"\\text{{{slownie}}}",
    }


def cyfry_w_systemie_dziesietnym():
    liczba = random.randint(1024, 98765)
    pozycje = [
        (0, "jedności"),
        (1, "dziesiątek"),
        (2, "setek"),
        (3, "tysięcy"),
        (4, "dziesiątek tysięcy"),
    ]
    idx, nazwa = random.choice(pozycje)
    s = str(liczba)
    cyfra = s[-1 - idx]
    return {
        "temat": "Cyfry w systemie dziesiętnym",
        "polecenie": f"Podaj cyfrę {nazwa} w podanej liczbie:",
        "tresc_latex": f"{liczba} \\rightarrow \\dots",
        "odpowiedz_latex": f"{cyfra}",
    }


def liczby_naturalne_i_porownywanie():
    if random.choice([True, False]):
        a = random.randint(100, 99999)
        b = random.randint(100, 99999)
        while b == a:
            b = random.randint(100, 99999)
        znak = "<" if a < b else ">"
        return {
            "temat": "Liczby naturalne i porównywanie",
            "polecenie": "Wstaw znak < lub >:",
            "tresc_latex": f"{a} \\quad \\square \\quad {b}",
            "odpowiedz_latex": f"{znak}",
        }
    n = random.randint(5, 500)
    return {
        "temat": "Liczby naturalne i porównywanie",
        "polecenie": "Podaj kolejną liczbę naturalną większą o 1:",
        "tresc_latex": f"{n} \\rightarrow \\dots",
        "odpowiedz_latex": f"{n + 1}",
    }


def jednostki_i_zadania_tekstowe():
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


def system_rzymski():
    liczba, rzymska = random.choice(RZYMSKIE_PARY)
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


def kalendarz_i_czas():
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
