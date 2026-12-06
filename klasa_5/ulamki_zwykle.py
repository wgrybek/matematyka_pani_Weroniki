from fractions import Fraction
import math
import random


def latex_ulamek(u: Fraction, jako_liczba_mieszana: bool = True) -> str:
    """Zwraca kod LaTeX dla ułamka lub liczby mieszanej (bez znaków $)."""
    u = Fraction(u.numerator, u.denominator)
    znak = "-" if u < 0 else ""
    licznik_abs = abs(u.numerator)
    mianownik = u.denominator

    if mianownik == 1:
        return f"{znak}{licznik_abs}"

    calosci, reszta = divmod(licznik_abs, mianownik)
    if reszta == 0:
        return f"{znak}{calosci}"

    if jako_liczba_mieszana and calosci > 0:
        return f"{znak}{calosci}\\frac{{{reszta}}}{{{mianownik}}}"

    return f"{znak}\\frac{{{licznik_abs}}}{{{mianownik}}}"


def _zapis_zwykly_lub_mieszany(u: Fraction) -> str:
    """Pomocniczo zapisuje ułamek/liczbę mieszaną bez skracania do najprostszej, jeśli nie trzeba."""
    calosci, reszta = divmod(u.numerator, u.denominator)
    if u.denominator == 1 or reszta == 0:
        return f"{calosci}"
    if calosci > 0:
        return f"{calosci}\\frac{{{reszta}}}{{{u.denominator}}}"
    return f"\\frac{{{reszta}}}{{{u.denominator}}}"


def zamiana_na_mieszane():
    """Wyłączanie całości z ułamka niewłaściwego lub zamiana liczby mieszanej na ułamek niewłaściwy."""
    if random.choice([True, False]):
        mianownik = random.randint(3, 12)
        calosci = random.randint(1, 11)
        reszta = random.randint(1, mianownik - 1)
        licznik = calosci * mianownik + reszta
        ulamek = Fraction(licznik, mianownik)
        return {
            "temat": "Ułamki niewłaściwe i liczby mieszane",
            "polecenie": "Wyłącz całości z podanego ułamka:",
            "tresc_latex": f"\\frac{{{licznik}}}{{{mianownik}}} =",
            "odpowiedz_latex": latex_ulamek(ulamek, jako_liczba_mieszana=True),
        }

    mianownik = random.randint(3, 12)
    calosci = random.randint(2, 15)
    reszta = random.randint(1, mianownik - 1)
    licznik_niewlasciwy = calosci * mianownik + reszta
    return {
        "temat": "Ułamki niewłaściwe i liczby mieszane",
        "polecenie": "Zamień liczbę mieszaną na ułamek niewłaściwy:",
        "tresc_latex": f"{calosci}\\frac{{{reszta}}}{{{mianownik}}} =",
        "odpowiedz_latex": f"\\frac{{{licznik_niewlasciwy}}}{{{mianownik}}}",
    }


def ulamek_jako_dzielenie():
    """Zapis dzielenia jako ułamka lub ułamka jako ilorazu."""
    if random.choice([True, False]):
        a = random.randint(1, 30)
        b = random.randint(2, 16)
        return {
            "temat": "Ułamek jako dzielenie",
            "polecenie": "Zapisz podany iloraz jako ułamek:",
            "tresc_latex": f"{a} : {b} =",
            "odpowiedz_latex": f"\\frac{{{a}}}{{{b}}}",
        }

    a = random.randint(1, 25)
    b = random.randint(2, 16)
    return {
        "temat": "Ułamek jako dzielenie",
        "polecenie": "Zapisz podany ułamek za pomocą ilorazu:",
        "tresc_latex": f"\\frac{{{a}}}{{{b}}} =",
        "odpowiedz_latex": f"{a} : {b}",
    }


def skracanie_ulamkow():
    """Skracanie ułamków do postaci nieskracalnej."""
    mianownik_bazowy = random.randint(3, 12)
    licznik_bazowy = random.randint(1, mianownik_bazowy - 1)
    podstawa = Fraction(licznik_bazowy, mianownik_bazowy)
    k = random.randint(2, 9)

    licznik = podstawa.numerator * k
    mianownik = podstawa.denominator * k

    return {
        "temat": "Skracanie ułamków",
        "polecenie": "Skróć ułamek do postaci nieskracalnej:",
        "tresc_latex": f"\\frac{{{licznik}}}{{{mianownik}}} =",
        "odpowiedz_latex": latex_ulamek(podstawa, jako_liczba_mieszana=False),
    }


def wspolny_mianownik():
    """Sprowadzanie dwóch ułamków do wspólnego mianownika (NWW)."""
    m1 = random.randint(2, 12)
    m2 = random.randint(2, 12)
    while m2 == m1:
        m2 = random.randint(2, 12)

    l1 = random.randint(1, m1 - 1)
    l2 = random.randint(1, m2 - 1)
    nww = math.lcm(m1, m2)

    nowy_l1 = l1 * (nww // m1)
    nowy_l2 = l2 * (nww // m2)

    return {
        "temat": "Wspólny mianownik",
        "polecenie": "Sprowadź podane ułamki do wspólnego mianownika:",
        "tresc_latex": f"\\frac{{{l1}}}{{{m1}}} \\quad \\text{{oraz}} \\quad \\frac{{{l2}}}{{{m2}}}",
        "odpowiedz_latex": f"\\frac{{{nowy_l1}}}{{{nww}}} \\quad \\text{{oraz}} \\quad \\frac{{{nowy_l2}}}{{{nww}}}",
    }


def porownywanie_ulamkow():
    """Porównywanie ułamków (<, >, =)."""
    tryb = random.choice(["rowne", "wspolny_mianownik", "wspolny_licznik", "liczby_mieszane"])

    if tryb == "rowne":
        m = random.randint(3, 10)
        l = random.randint(1, m - 1)
        u = Fraction(l, m)
        k = random.randint(2, 5)
        a_tex = f"\\frac{{{u.numerator}}}{{{u.denominator}}}"
        b_tex = f"\\frac{{{u.numerator * k}}}{{{u.denominator * k}}}"
        znak = "="
    elif tryb == "wspolny_mianownik":
        m = random.randint(5, 25)
        l1, l2 = random.sample(range(1, m), 2)
        u1, u2 = Fraction(l1, m), Fraction(l2, m)
        a_tex = f"\\frac{{{l1}}}{{{m}}}"
        b_tex = f"\\frac{{{l2}}}{{{m}}}"
        znak = "<" if u1 < u2 else ">"
    elif tryb == "wspolny_licznik":
        l = random.randint(2, 12)
        m1, m2 = random.sample(range(l + 2, 32), 2)
        u1, u2 = Fraction(l, m1), Fraction(l, m2)
        a_tex = f"\\frac{{{l}}}{{{m1}}}"
        b_tex = f"\\frac{{{l}}}{{{m2}}}"
        znak = "<" if u1 < u2 else ">"
    else:
        c = random.randint(1, 6)
        m1, m2 = random.sample(range(4, 15), 2)
        r1 = random.randint(1, m1 - 1)
        r2 = random.randint(1, m2 - 1)
        u1 = Fraction(c * m1 + r1, m1)
        u2 = Fraction(c * m2 + r2, m2)
        while u1 == u2:
            r2 = random.randint(1, m2 - 1)
            u2 = Fraction(c * m2 + r2, m2)
        a_tex = f"{c}\\frac{{{r1}}}{{{m1}}}"
        b_tex = f"{c}\\frac{{{r2}}}{{{m2}}}"
        znak = "<" if u1 < u2 else ">"

    return {
        "temat": "Porównywanie ułamków",
        "polecenie": "Wstaw odpowiedni znak (<, > lub =):",
        "tresc_latex": f"{a_tex} \\quad \\square \\quad {b_tex}",
        "odpowiedz_latex": f"\\text{{Znak: }} {znak}",
    }


def dodawanie_ulamkow():
    """Dodawanie ułamków zwykłych i liczb mieszanych."""
    m1 = random.randint(2, 12)
    m2 = random.randint(2, 12)
    c1 = random.choice([0, 0, random.randint(1, 6)])
    c2 = random.choice([0, 0, random.randint(1, 6)])
    r1 = random.randint(1, m1 - 1)
    r2 = random.randint(1, m2 - 1)

    u1 = Fraction(c1 * m1 + r1, m1)
    u2 = Fraction(c2 * m2 + r2, m2)
    suma = u1 + u2

    t1 = f"{c1}\\frac{{{r1}}}{{{m1}}}" if c1 > 0 else f"\\frac{{{r1}}}{{{m1}}}"
    t2 = f"{c2}\\frac{{{r2}}}{{{m2}}}" if c2 > 0 else f"\\frac{{{r2}}}{{{m2}}}"

    return {
        "temat": "Dodawanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{t1} + {t2} =",
        "odpowiedz_latex": latex_ulamek(suma, jako_liczba_mieszana=True),
    }


def odejmowanie_ulamkow():
    """Odejmowanie ułamków i liczb mieszanych (wynik zawsze >= 0)."""
    m1 = random.randint(3, 12)
    m2 = random.randint(3, 12)
    c1 = random.randint(2, 12)
    c2 = random.randint(0, c1 - 1)
    r1 = random.randint(1, m1 - 1)
    r2 = random.randint(1, m2 - 1)

    u1 = Fraction(c1 * m1 + r1, m1)
    u2 = Fraction(c2 * m2 + r2, m2)
    if u1 < u2:
        u1, u2 = u2, u1

    roznica = u1 - u2

    return {
        "temat": "Odejmowanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{_zapis_zwykly_lub_mieszany(u1)} - {_zapis_zwykly_lub_mieszany(u2)} =",
        "odpowiedz_latex": latex_ulamek(roznica, jako_liczba_mieszana=True),
    }


def mnozenie_ulamkow():
    """Mnożenie ułamków i liczb mieszanych."""
    if random.choice([True, False]):
        c = random.randint(2, 8)
        m = random.randint(3, 10)
        c_m = random.randint(1, 5)
        r_m = random.randint(1, m - 1)
        u = Fraction(c_m * m + r_m, m)
        wynik = c * u
        tresc_latex = f"{c} \\cdot {c_m}\\frac{{{r_m}}}{{{m}}} ="
    else:
        m1, m2 = random.randint(3, 12), random.randint(3, 12)
        l1 = random.randint(1, m1 - 1)
        l2 = random.randint(1, m2 - 1)
        wynik = Fraction(l1, m1) * Fraction(l2, m2)
        tresc_latex = f"\\frac{{{l1}}}{{{m1}}} \\cdot \\frac{{{l2}}}{{{m2}}} ="

    return {
        "temat": "Mnożenie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": tresc_latex,
        "odpowiedz_latex": latex_ulamek(wynik, jako_liczba_mieszana=True),
    }


def dzielenie_ulamkow():
    """Dzielenie ułamków zwykłych i liczb mieszanych."""
    if random.choice([True, False]):
        m1, m2 = random.randint(3, 12), random.randint(3, 12)
        l1 = random.randint(1, m1 - 1)
        l2 = random.randint(1, m2 - 1)
        wynik = Fraction(l1, m1) / Fraction(l2, m2)
        tresc_latex = f"\\frac{{{l1}}}{{{m1}}} : \\frac{{{l2}}}{{{m2}}} ="
    else:
        m = random.randint(3, 10)
        l = random.randint(1, m - 1)
        c_m = random.randint(1, 4)
        r_m = random.randint(1, m - 1)
        u1 = Fraction(l, m)
        u2 = Fraction(c_m * m + r_m, m)
        wynik = u1 / u2
        tresc_latex = f"\\frac{{{l}}}{{{m}}} : {c_m}\\frac{{{r_m}}}{{{m}}} ="

    return {
        "temat": "Dzielenie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": tresc_latex,
        "odpowiedz_latex": latex_ulamek(wynik, jako_liczba_mieszana=True),
    }


GENERATORY = {
    "Ułamki niewłaściwe i liczby mieszane": zamiana_na_mieszane,
    "Ułamek jako dzielenie": ulamek_jako_dzielenie,
    "Skracanie ułamków": skracanie_ulamkow,
    "Wspólny mianownik": wspolny_mianownik,
    "Porównywanie ułamków": porownywanie_ulamkow,
    "Dodawanie ułamków": dodawanie_ulamkow,
    "Odejmowanie ułamków": odejmowanie_ulamkow,
    "Mnożenie ułamków": mnozenie_ulamkow,
    "Dzielenie ułamków": dzielenie_ulamkow,
}


def generuj_zestaw(tematy: list[str], liczba_zadan: int) -> list[dict]:
    """Generuje listę zadań rozdzielając liczbę zadań równo między wybrane tematy."""
    tematyczne = [t for t in tematy if t in GENERATORY]
    if not tematyczne or liczba_zadan <= 0:
        return []

    ile_tematow = len(tematyczne)
    baza, reszta = divmod(liczba_zadan, ile_tematow)

    zadania = []
    nr = 1
    for idx, temat in enumerate(tematyczne):
        ile_dla_tematu = baza + (1 if idx < reszta else 0)
        for _ in range(ile_dla_tematu):
            zad = GENERATORY[temat]()
            zad["nr"] = nr
            zadania.append(zad)
            nr += 1

    return zadania
