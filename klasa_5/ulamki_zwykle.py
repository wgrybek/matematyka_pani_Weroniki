from fractions import Fraction
import math
import random


def formatuj_ulamek(ulamek: Fraction, jako_liczba_mieszana: bool = True) -> str:
    """Zamienia Fraction na czytelny zapis (np. 11/3 -> 3 2/3, 6/1 -> 6)."""
    ulamek = Fraction(ulamek.numerator, ulamek.denominator)
    calosci, reszta = divmod(abs(ulamek.numerator), ulamek.denominator)
    znak = "-" if ulamek < 0 else ""

    if reszta == 0:
        return f"{znak}{calosci}"

    if jako_liczba_mieszana and calosci > 0:
        return f"{znak}{calosci} {reszta}/{ulamek.denominator}"

    return f"{znak}{abs(ulamek.numerator)}/{ulamek.denominator}"


def zamiana_na_mieszane():
    """Wyłączanie całości z ułamka niewłaściwego lub zamiana liczby mieszanej."""
    if random.choice([True, False]):
        mianownik = random.randint(3, 12)
        calosci = random.randint(1, 9)
        reszta = random.randint(1, mianownik - 1)
        licznik = calosci * mianownik + reszta
        ulamek = Fraction(licznik, mianownik)
        return {
            "temat": "Ułamki niewłaściwe i liczby mieszane",
            "polecenie": "Wyłącz całości z ułamka:",
            "tresc": f"{licznik}/{mianownik}",
            "odpowiedz": formatuj_ulamek(ulamek, jako_liczba_mieszana=True),
        }

    mianownik = random.randint(3, 10)
    calosci = random.randint(2, 12)
    reszta = random.randint(1, mianownik - 1)
    licznik_niewlasciwy = calosci * mianownik + reszta
    return {
        "temat": "Ułamki niewłaściwe i liczby mieszane",
        "polecenie": "Zapisz liczbę mieszaną jako ułamek niewłaściwy:",
        "tresc": f"{calosci} {reszta}/{mianownik}",
        "odpowiedz": f"{licznik_niewlasciwy}/{mianownik}",
    }


def ulamek_jako_dzielenie():
    """Zamiana dzielenia na ułamek lub ułamka na iloraz."""
    if random.choice([True, False]):
        a = random.randint(1, 25)
        b = random.randint(2, 15)
        return {
            "temat": "Ułamek jako dzielenie",
            "polecenie": "Zapisz dzielenie w postaci ułamka:",
            "tresc": f"{a} : {b}",
            "odpowiedz": f"{a}/{b}",
        }

    a = random.randint(1, 20)
    b = random.randint(2, 15)
    return {
        "temat": "Ułamek jako dzielenie",
        "polecenie": "Zapisz ułamek jako dzielenie:",
        "tresc": f"{a}/{b}",
        "odpowiedz": f"{a} : {b}",
    }


def skracanie_ulamkow():
    """Skracanie ułamków do postaci nieskracalnej."""
    podstawa = Fraction(random.randint(1, 8), random.randint(2, 12))
    while podstawa.denominator <= podstawa.numerator:
        podstawa = Fraction(random.randint(1, 8), random.randint(3, 12))

    k = random.randint(2, 9)
    licznik = podstawa.numerator * k
    mianownik = podstawa.denominator * k
    return {
        "temat": "Skracanie ułamków",
        "polecenie": "Skróć ułamek do postaci nieskracalnej:",
        "tresc": f"{licznik}/{mianownik}",
        "odpowiedz": f"{podstawa.numerator}/{podstawa.denominator}",
    }


def wspolny_mianownik():
    """Sprowadzanie dwóch ułamków do wspólnego mianownika (NWW)."""
    m1 = random.randint(2, 12)
    m2 = random.randint(2, 12)
    while m2 == m1:
        m2 = random.randint(2, 12)

    u1 = Fraction(random.randint(1, m1 - 1), m1)
    u2 = Fraction(random.randint(1, m2 - 1), m2)
    nww = math.lcm(u1.denominator, u2.denominator)

    n1 = u1.numerator * (nww // u1.denominator)
    n2 = u2.numerator * (nww // u2.denominator)

    return {
        "temat": "Wspólny mianownik",
        "polecenie": "Sprowadź ułamki do wspólnego mianownika:",
        "tresc": f"{u1.numerator}/{u1.denominator}  oraz  {u2.numerator}/{u2.denominator}",
        "odpowiedz": f"{n1}/{nww}  oraz  {n2}/{nww}",
    }


def porownywanie_ulamkow():
    """Porównywanie ułamków (<, >, =)."""
    tryb = random.choice(["rowne", "wspolny_mianownik", "wspolny_licznik"])

    if tryb == "rowne":
        u = Fraction(random.randint(1, 6), random.randint(3, 10))
        k = random.randint(2, 5)
        a_str = f"{u.numerator}/{u.denominator}"
        b_str = f"{u.numerator * k}/{u.denominator * k}"
        znak = "="
    elif tryb == "wspolny_mianownik":
        m = random.randint(5, 25)
        l1, l2 = random.sample(range(1, m), 2)
        u1, u2 = Fraction(l1, m), Fraction(l2, m)
        a_str, b_str = f"{l1}/{m}", f"{l2}/{m}"
        znak = "<" if u1 < u2 else ">"
    else:
        l = random.randint(2, 12)
        m1, m2 = random.sample(range(l + 2, 30), 2)
        u1, u2 = Fraction(l, m1), Fraction(l, m2)
        a_str, b_str = f"{l}/{m1}", f"{l}/{m2}"
        znak = "<" if u1 < u2 else ">"

    return {
        "temat": "Porównywanie ułamków",
        "polecenie": "Wstaw odpowiedni znak (<, > lub =):",
        "tresc": f"{a_str}  ___  {b_str}",
        "odpowiedz": znak,
    }


def dodawanie_ulamkow():
    """Dodawanie ułamków zwykłych i liczb mieszanych."""
    m1 = random.randint(2, 12)
    m2 = random.randint(2, 12)
    c1 = random.choice([0, 0, random.randint(1, 5)])
    c2 = random.choice([0, 0, random.randint(1, 5)])
    r1 = random.randint(1, m1 - 1)
    r2 = random.randint(1, m2 - 1)

    u1 = Fraction(c1 * m1 + r1, m1)
    u2 = Fraction(c2 * m2 + r2, m2)
    suma = u1 + u2

    t1 = f"{c1} {r1}/{m1}" if c1 > 0 else f"{r1}/{m1}"
    t2 = f"{c2} {r2}/{m2}" if c2 > 0 else f"{r2}/{m2}"

    return {
        "temat": "Dodawanie ułamków",
        "polecenie": "Oblicz:",
        "tresc": f"{t1} + {t2} =",
        "odpowiedz": formatuj_ulamek(suma, jako_liczba_mieszana=True),
    }


def odejmowanie_ulamkow():
    """Odejmowanie ułamków z wynikiem zawsze >= 0."""
    m1 = random.randint(3, 12)
    m2 = random.randint(3, 12)
    c1 = random.randint(2, 10)
    c2 = random.randint(0, c1 - 1)
    r1 = random.randint(1, m1 - 1)
    r2 = random.randint(1, m2 - 1)

    u1 = Fraction(c1 * m1 + r1, m1)
    u2 = Fraction(c2 * m2 + r2, m2)
    if u1 < u2:
        u1, u2 = u2, u1

    roznica = u1 - u2

    def zapis(u: Fraction) -> str:
        c, r = divmod(u.numerator, u.denominator)
        if r == 0:
            return str(c)
        return f"{c} {r}/{u.denominator}" if c > 0 else f"{r}/{u.denominator}"

    return {
        "temat": "Odejmowanie ułamków",
        "polecenie": "Oblicz:",
        "tresc": f"{zapis(u1)} - {zapis(u2)} =",
        "odpowiedz": formatuj_ulamek(roznica, jako_liczba_mieszana=True),
    }


def mnozenie_ulamkow():
    """Mnożenie ułamków i liczb mieszanych."""
    if random.choice([True, False]):
        c = random.randint(2, 8)
        m = random.randint(3, 9)
        c_m = random.randint(1, 5)
        r_m = random.randint(1, m - 1)
        u = Fraction(c_m * m + r_m, m)
        wynik = c * u
        tresc = f"{c} · {c_m} {r_m}/{m} ="
    else:
        m1, m2 = random.randint(3, 10), random.randint(3, 10)
        u1 = Fraction(random.randint(1, m1 - 1), m1)
        u2 = Fraction(random.randint(1, m2 - 1), m2)
        wynik = u1 * u2
        tresc = f"{u1.numerator}/{u1.denominator} · {u2.numerator}/{u2.denominator} ="

    return {
        "temat": "Mnożenie ułamków",
        "polecenie": "Oblicz:",
        "tresc": tresc,
        "odpowiedz": formatuj_ulamek(wynik, jako_liczba_mieszana=True),
    }


def dzielenie_ulamkow():
    """Dzielenie ułamków zwykłych i liczb mieszanych."""
    m1, m2 = random.randint(3, 10), random.randint(3, 10)
    u1 = Fraction(random.randint(1, m1 - 1), m1)
    u2 = Fraction(random.randint(1, m2 - 1), m2)
    wynik = u1 / u2

    return {
        "temat": "Dzielenie ułamków",
        "polecenie": "Oblicz:",
        "tresc": f"{u1.numerator}/{u1.denominator} : {u2.numerator}/{u2.denominator} =",
        "odpowiedz": formatuj_ulamek(wynik, jako_liczba_mieszana=True),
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
    """Generuje listę zadań z wybranych tematów."""
    tematyczne = [t for t in tematy if t in GENERATORY]
    if not tematyczne:
        return []

    zadania = []
    for i in range(1, liczba_zadan + 1):
        temat = random.choice(tematyczne)
        zad = GENERATORY[temat]()
        zad["nr"] = i
        zadania.append(zad)
    return zadania
