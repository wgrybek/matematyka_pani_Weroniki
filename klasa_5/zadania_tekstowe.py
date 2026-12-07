"""Klasa 5: zadania tekstowe do tematów z ułamków zwykłych (przełącznik „Zadania tekstowe”)."""
import math
import random
from fractions import Fraction

from tekstowe import fabryka, forma, o, u, mieszana, ulamek_tex, jedn, jednostka_po, losuj_imie_zenskie, losuj_imie_meskie


def _para_mianownikow(maks_nww: int = 24):
    while True:
        a, b = random.randint(2, 12), random.randint(2, 12)
        if a != b and math.lcm(a, b) <= maks_nww:
            return a, b


# ---------- Ułamki niewłaściwe i liczby mieszane
def _pizza():
    m = random.choice([4, 6, 8, 10, 12])
    cal = random.randint(1, 4)
    r = random.randint(1, m - 1)
    kawalki = cal * m + r
    return (f"Z jednej pizzy robimy {o(m, 'jednakowy kawałek', 'jednakowe kawałki', 'jednakowych kawałków')}. Na przyjęciu zjedzono {o(kawalki, 'kawałek', 'kawałki', 'kawałków')}.",
            "Ile pizz zjedzono? Zapisz wynik jako liczbę mieszaną.",
            ulamek_tex(Fraction(kawalki, m)) + jedn("pizzy"))


def _szklanki():
    m = random.choice([2, 3, 4, 5, 8])
    cal = random.randint(1, 5)
    r = random.randint(1, m - 1)
    return (f"Do przepisu na ciasto potrzeba {mieszana(Fraction(cal * m + r, m))} szklanki mąki.",
            "Zapisz tę ilość jako ułamek niewłaściwy.",
            f"\\frac{{{cal * m + r}}}{{{m}}}" + jedn("szklanki"))


def _litry():
    m = random.choice([3, 4, 5, 6, 10])
    cal = random.randint(2, 7)
    r = random.randint(1, m - 1)
    licznik = cal * m + r
    return (f"W zbiorniku jest {u(licznik, m)} litra wody.",
            "Ile pełnych litrów jest w zbiorniku i jaka część litra została? Zapisz jako liczbę mieszaną.",
            ulamek_tex(Fraction(licznik, m)) + jedn("l"))


# ---------- Ułamek jako dzielenie
def _czekolada():
    k, osoby = random.randint(2, 7), random.randint(3, 9)
    while math.gcd(k, osoby) != 1 or k > osoby:
        k, osoby = random.randint(2, 7), random.randint(3, 9)
    return (f"{k} {forma(k, 'jednakową tabliczkę', 'jednakowe tabliczki', 'jednakowych tabliczek')} czekolady dzielimy po równo między {osoby} {forma(osoby, 'osobę', 'osoby', 'osób')}.",
            "Jaką część tabliczki dostanie każda osoba?",
            f"\\frac{{{k}}}{{{osoby}}}" + jedn("tabliczki"))


def _wstazka():
    a, b = random.randint(5, 17), random.randint(3, 8)
    while a <= b or a % b == 0 or math.gcd(a, b) != 1:
        a, b = random.randint(5, 17), random.randint(3, 8)
    return (f"Wstążkę o długości {a} m pocięto na {o(b, 'równy kawałek', 'równe kawałki', 'równych kawałków')}.",
            "Jaką długość ma jeden kawałek? Zapisz wynik jako ułamek, a potem jako liczbę mieszaną.",
            f"\\frac{{{a}}}{{{b}}}" + jedn("m") + f" = {ulamek_tex(Fraction(a, b))}" + jedn("m"))


def _sok():
    l, k = random.randint(3, 11), random.randint(4, 9)
    while l % k == 0:
        l, k = random.randint(3, 11), random.randint(4, 9)
    return (f"{l} litrów soku rozlano równo do {k} dzbanków.",
            "Ile litrów soku jest w jednym dzbanku? Zapisz wynik jako ułamek.",
            ulamek_tex(Fraction(l, k)) + jedn("l"))


# ---------- Skracanie ułamków
def _klasa_wycieczka():
    while True:
        wszyscy = random.choice([20, 24, 25, 28, 30, 32, 36])
        jada = random.randint(4, wszyscy - 2)
        if math.gcd(jada, wszyscy) > 1:
            break
    f = Fraction(jada, wszyscy)
    return (f"Liczba uczniów w klasie wynosi {wszyscy}, a na wycieczkę jedzie {jada} z nich.",
            "Jaką część klasy stanowią uczestnicy wycieczki? Zapisz ułamek w najprostszej postaci.",
            ulamek_tex(f))


def _ksiazka_strony():
    while True:
        wszystkie = random.choice([60, 80, 90, 100, 120, 150, 200])
        przeczytane = random.randint(10, wszystkie - 10)
        if math.gcd(przeczytane, wszystkie) > 1:
            break
    return (f"Książka ma {wszystkie} stron. Ola przeczytała już {przeczytane} z nich.",
            "Jaką część książki przeczytała Ola? Skróć ułamek do postaci nieskracalnej.",
            ulamek_tex(Fraction(przeczytane, wszystkie)))


def _minuty():
    while True:
        minuty = random.randint(5, 55)
        if math.gcd(minuty, 60) > 1:
            break
    return (f"Przerwa na zajęciach trwała {o(minuty, 'minutę', 'minuty', 'minut')}.",
            "Jaką częścią godziny była ta przerwa? Zapisz ułamek w najprostszej postaci.",
            ulamek_tex(Fraction(minuty, 60)) + jedn("godziny"))


# ---------- Wspólny mianownik
def _dwa_ulamki(maks=24):
    while True:
        m1, m2 = _para_mianownikow(maks)
        l1, l2 = random.randint(1, m1 - 1), random.randint(1, m2 - 1)
        if Fraction(l1, m1) != Fraction(l2, m2):
            return l1, m1, l2, m2


def _wspolny_pizze():
    l1, m1, l2, m2 = _dwa_ulamki()
    n = math.lcm(m1, m2)
    return (f"Kuba zjadł {u(l1, m1)} pizzy, a Ania {u(l2, m2)} takiej samej pizzy.",
            "Zapisz obie części pizzy z takim samym (wspólnym) mianownikiem.",
            f"\\frac{{{l1 * n // m1}}}{{{n}}} \\text{{ i }} \\frac{{{l2 * n // m2}}}{{{n}}}")


def _wspolny_droga():
    l1, m1, l2, m2 = _dwa_ulamki()
    n = math.lcm(m1, m2)
    return (f"Rano turyści przeszli {u(l1, m1)} całej trasy, a po południu {u(l2, m2)} trasy.",
            "Sprowadź oba ułamki do wspólnego mianownika.",
            f"\\frac{{{l1 * n // m1}}}{{{n}}} \\text{{ i }} \\frac{{{l2 * n // m2}}}{{{n}}}")


# ---------- Porównywanie ułamków
def _porownaj_sok():
    while True:
        l1, m1, l2, m2 = _dwa_ulamki()
        if Fraction(l1, m1) != Fraction(l2, m2):
            break
    a, b = losuj_imie_zenskie(), losuj_imie_meskie()
    wiecej = a if Fraction(l1, m1) > Fraction(l2, m2) else b
    return (f"{a} wypiła {u(l1, m1)} litra soku, a {b} wypił {u(l2, m2)} litra soku.",
            "Kto wypił więcej soku?",
            f"\\text{{{wiecej}}}")


def _porownaj_ksiazka():
    while True:
        l1, m1, l2, m2 = _dwa_ulamki()
        if Fraction(l1, m1) != Fraction(l2, m2):
            break
    wiecej = "Michał" if Fraction(l1, m1) > Fraction(l2, m2) else "Julia"
    return (f"Michał przeczytał {u(l1, m1)} swojej książki, a Julia {u(l2, m2)} swojej książki. "
            "Książki mają tyle samo stron.",
            "Które z nich przeczytało większą część książki?",
            f"\\text{{{wiecej}}}")


def _porownaj_dzialki():
    while True:
        l1, m1, l2, m2 = _dwa_ulamki()
        if Fraction(l1, m1) != Fraction(l2, m2):
            break
    wiecej = "pierwsza" if Fraction(l1, m1) > Fraction(l2, m2) else "druga"
    return (f"Pierwsza działka ma {u(l1, m1)} hektara, a druga {u(l2, m2)} hektara.",
            "Która działka jest większa?",
            f"\\text{{{wiecej}}}")


# ---------- Dodawanie ułamków
def _dodaj_przepis():
    a, b = _para_mianownikow(20)
    l1, l2 = random.randint(1, a - 1), random.randint(1, b - 1)
    suma = Fraction(l1, a) + Fraction(l2, b)
    return (f"Do ciasta dodano {u(l1, a)} kg cukru i {u(l2, b)} kg mąki.",
            "Ile kilogramów składników dodano razem?",
            ulamek_tex(suma) + jedn("kg"))


def _dodaj_trasa():
    a, b = _para_mianownikow(20)
    c1, c2 = random.randint(1, 3), random.randint(1, 3)
    f1 = Fraction(c1 * a + random.randint(1, a - 1), a)
    f2 = Fraction(c2 * b + random.randint(1, b - 1), b)
    return (f"W piątek Piotr przejechał rowerem {mieszana(f1)} km, a w sobotę {mieszana(f2)} km.",
            "Ile kilometrów przejechał w te dwa dni?",
            ulamek_tex(f1 + f2) + jedn("km"))


def _dodaj_kubek():
    m = random.randint(4, 12)
    l1 = random.randint(1, m - 2)
    l2 = random.randint(1, m - l1 - 1)
    return (f"Zosia wypiła {u(l1, m)} litra herbaty, a potem jeszcze {u(l2, m)} litra.",
            "Ile litrów herbaty wypiła Zosia?",
            ulamek_tex(Fraction(l1 + l2, m)) + jedn("l"))


# ---------- Odejmowanie ułamków
def _odejmij_zbiornik():
    a, b = _para_mianownikow(24)
    while True:
        f1 = Fraction(random.randint(2, 6), 1) + Fraction(random.randint(1, a - 1), a)
        f2 = Fraction(random.randint(1, 2), 1) + Fraction(random.randint(1, b - 1), b)
        if f1 > f2:
            break
    return (f"W beczce było {mieszana(f1)} litra oleju. Zużyto {mieszana(f2)} litra.",
            "Ile litrów oleju zostało w beczce?",
            ulamek_tex(f1 - f2) + jedn("l"))


def _odejmij_czesc():
    m = random.randint(5, 12)
    l = random.randint(1, m - 1)
    return (f"Zosia miała całą tabliczkę czekolady. Zjadła {u(l, m)} tabliczki.",
            "Jaka część tabliczki została?",
            ulamek_tex(Fraction(m - l, m)))


def _odejmij_wstazka():
    a, b = _para_mianownikow(24)
    while True:
        f1 = Fraction(random.randint(2, 5), 1) + Fraction(random.randint(1, a - 1), a)
        f2 = Fraction(random.randint(1, 2), 1) + Fraction(random.randint(1, b - 1), b)
        if f1 > f2:
            break
    return (f"Sznurek miał {mieszana(f1)} m długości. Odcięto z niego {mieszana(f2)} m.",
            "Ile metrów sznurka zostało?",
            ulamek_tex(f1 - f2) + jedn("m"))


# ---------- Mnożenie ułamków
def _mnoz_porcje():
    m = random.randint(3, 8)
    l = random.randint(1, m - 1)
    n = random.randint(3, 9)
    return (f"Jedna porcja ciasta potrzebuje {u(l, m)} szklanki mleka.",
            f"Ile szklanek mleka potrzeba na {o(n, 'porcję', 'porcje', 'porcji')}?",
            ulamek_tex(Fraction(l * n, m)) + jednostka_po(Fraction(l * n, m), "szklanka", "szklanki", "szklanek", "szklanki"))


def _mnoz_ulamek_z_ulamka():
    while True:
        m1, m2 = random.randint(2, 8), random.randint(2, 8)
        l1, l2 = random.randint(1, m1 - 1), random.randint(1, m2 - 1)
        if (l1, m1) != (l2, m2):
            break
    return (f"Działka ma {u(l1, m1)} hektara. Ogród zajmuje {u(l2, m2)} tej działki.",
            "Ile hektara zajmuje ogród?",
            ulamek_tex(Fraction(l1, m1) * Fraction(l2, m2)) + jedn("ha"))


def _mnoz_jablka():
    m = random.choice([3, 4, 5, 6, 8])
    l = random.choice([x for x in range(1, m) if math.gcd(x, m) == 1])
    kg = random.randint(2, 6) * m
    return (f"Ola ma {kg} kg jabłek. Na przetwory przeznaczyła {u(l, m)} wszystkich jabłek.",
            "Ile kilogramów jabłek przeznaczyła na przetwory?",
            f"{kg * l // m}" + jedn("kg"))


# ---------- Dzielenie ułamków
def _dziel_kubki():
    m = random.choice([4, 5, 8, 10])
    pojemnosc = random.choice([2, 3, 4, 5])
    ile = random.randint(3, 9)
    cala = pojemnosc * ile
    return (f"W dzbanku jest {u(cala, m)} litra kompotu. Nalewamy go do kubków po {u(pojemnosc, m)} litra.",
            "Ile kubków uda się napełnić?",
            f"{ile}" + jedn(forma(ile, "kubek", "kubki", "kubków")))


def _dziel_wstazka():
    m = random.choice([3, 4, 5, 8, 10])
    kawalek = Fraction(random.randint(1, m - 1), m)
    ile = random.randint(3, 9)
    calosc = kawalek * ile
    return (f"Sznurek o długości {mieszana(calosc)} m pocięto na kawałki po {mieszana(kawalek)} m.",
            "Ile kawałków otrzymano?",
            f"{ile}" + jedn(forma(ile, "kawałek", "kawałki", "kawałków")))


def _dziel_na_czesci():
    m = random.choice([2, 3, 4, 5, 6, 8])
    l = random.randint(1, m - 1)
    n = random.randint(2, 6)
    return (f"Ania miała {u(l, m)} tabliczki czekolady i podzieliła ją równo na {o(n, 'część', 'części', 'części')}.",
            "Jaką część całej tabliczki stanowi jedna część?",
            ulamek_tex(Fraction(l, m * n)))


TEKSTOWE = {
    "Ułamki niewłaściwe i liczby mieszane": fabryka("Ułamki niewłaściwe i liczby mieszane", [_pizza, _szklanki, _litry]),
    "Ułamek jako dzielenie": fabryka("Ułamek jako dzielenie", [_czekolada, _wstazka, _sok]),
    "Skracanie ułamków": fabryka("Skracanie ułamków", [_klasa_wycieczka, _ksiazka_strony, _minuty]),
    "Wspólny mianownik": fabryka("Wspólny mianownik", [_wspolny_pizze, _wspolny_droga]),
    "Porównywanie ułamków": fabryka("Porównywanie ułamków", [_porownaj_sok, _porownaj_ksiazka, _porownaj_dzialki]),
    "Dodawanie ułamków": fabryka("Dodawanie ułamków", [_dodaj_przepis, _dodaj_trasa, _dodaj_kubek]),
    "Odejmowanie ułamków": fabryka("Odejmowanie ułamków", [_odejmij_zbiornik, _odejmij_czesc, _odejmij_wstazka]),
    "Mnożenie ułamków": fabryka("Mnożenie ułamków", [_mnoz_porcje, _mnoz_ulamek_z_ulamka, _mnoz_jablka]),
    "Dzielenie ułamków": fabryka("Dzielenie ułamków", [_dziel_kubki, _dziel_wstazka, _dziel_na_czesci]),
}
