"""Klasa 5, dział „Liczby i działania” — tematy w kolejności spisu treści podręcznika klasy 5."""
import random
import re
import textwrap
from fractions import Fraction

from klasa_4.systemy_zapisywania_liczb import _liczba_slownie
from tekstowe import fabryka, forma, liczba as _liczba, o, odp

from rozwiazania import (roz, slupek_dodawania, slupek_dzielenia, slupek_mnozenia, slupek_odejmowania,
                         slupek_sumy)

from .pomoce import g, temat, wariant, zaokraglij, znak

T_ZAPIS = "Zapisywanie i porównywanie liczb"
T_DODAWANIE_PAMIEC = "Dodawanie i odejmowanie w pamięci"
T_MNOZENIE_PAMIEC = "Mnożenie i dzielenie w pamięci"
T_KOLEJNOSC = "Kolejność działań"
T_SZACOWANIE = "Szacowanie wyników działań"
T_PISEMNE_DOD = "Działania pisemne — dodawanie i odejmowanie"
T_PISEMNE_MNOZ = "Działania pisemne — mnożenie"
T_PISEMNE_DZIEL = "Działania pisemne — dzielenie"
T_TEKSTOWE = "Zadania tekstowe"


def _zadanie(tem: str, polecenie: str, tresc: str, odpowiedz: str, **dodatkowe) -> dict:
    z = {"temat": tem, "polecenie": polecenie, "tresc_latex": tresc, "odpowiedz_latex": odpowiedz}
    z.update(dodatkowe)
    return z


# ============================================================ Zapisywanie i porównywanie liczb
def _losuj_n_cyfr(d: int) -> int:
    return random.randint(10 ** (d - 1), 10 ** d - 1)


def _losuj_z_zerami(d: int) -> int:
    """Liczba d-cyfrowa; często z jedną trójką zer w środku (np. 304 000 215)."""
    s = str(_losuj_n_cyfr(d))
    if d >= 5 and random.random() < 0.5:
        i = random.randrange(1, d - 2)
        s = s[:i] + "000"[: min(3, d - i)] + s[i + 3:]
    return int(s)


def _zapis_cyframi(uzyte):
    n = _losuj_z_zerami(random.randint(6, 9))
    linie = [f"\\text{{{c}}}" for c in textwrap.wrap(_liczba_slownie(n), 62)]
    return {
        "rozwiazanie": roz(
            "Czytamy liczbę od lewej i zapisujemy ją grupami po trzy cyfry: osobno miliony, tysiące i jedności. "
            "Gdy w grupie brakuje jakiegoś rzędu, wpisujemy zero (np. „trzysta pięć” to 305, a „pięć” w grupie tysięcy to 005).",
            f"\\text{{zapis grupami: }}{g(n)}"),
        "temat": T_ZAPIS,
        "polecenie": "Zapisz cyframi podaną liczbę:",
        "tresc_linie": linie,
        "odpowiedz_latex": g(n),
    }


def _zapis_slownie(uzyte):
    n = _losuj_z_zerami(random.randint(5, 7))
    slownie = f"\\text{{{_liczba_slownie(n)}}}"
    return _zadanie(T_ZAPIS, "Zapisz słownie podaną liczbę:", f"{g(n)} \\rightarrow \\dots",
                    slownie, pelna_szerokosc=True,
                    rozwiazanie=roz("Dzielimy liczbę od prawej strony na grupy po trzy cyfry (jedności, tysiące, miliony) "
                                    "i czytamy po kolei każdą grupę razem z jej nazwą. Grupy złożone z samych zer pomijamy.",
                                    f"{g(n)} \\rightarrow {slownie}"))


def _rozwiniecie(uzyte):
    d = random.randint(5, 7)
    while True:
        n = _losuj_z_zerami(d)
        skladniki = [int(c) * 10 ** (d - 1 - i) for i, c in enumerate(str(n)) if c != "0"]
        if 3 <= len(skladniki) <= 5:
            break
    if random.choice([True, False]):
        return _zadanie(T_ZAPIS, "Zapisz liczbę, którą przedstawia suma:",
                        " + ".join(g(s) for s in skladniki) + " = \\dots", g(n), pelna_szerokosc=True,
                        rozwiazanie=roz("Każdy składnik wpisujemy na swoje miejsce w liczbie, a rzędy, których w sumie nie ma, "
                                        "uzupełniamy zerami.", " + ".join(g(s) for s in skladniki) + f" = {g(n)}"))
    return _zadanie(T_ZAPIS, "Zapisz podaną liczbę w postaci sumy jej rzędów (np. 2 305 = 2 000 + 300 + 5):",
                    f"{g(n)} = \\dots", " + ".join(g(s) for s in skladniki), pelna_szerokosc=True,
                    rozwiazanie=roz("Każdą cyfrę, która nie jest zerem, zapisujemy razem z jej rzędem: cyfrę mnożymy "
                                    "przez 1, 10, 100, 1 000… zależnie od miejsca. Zera pomijamy.",
                                    f"{g(n)} = " + " + ".join(g(s) for s in skladniki)))


def _porownaj_bliskie(uzyte):
    a = _losuj_n_cyfr(random.randint(5, 8))
    s = list(str(a))
    for _ in range(random.randint(1, 2)):
        i = random.randrange(1, len(s))
        s[i] = str(random.randint(0, 9))
    b = int("".join(s))
    return _zadanie(T_ZAPIS, "Wstaw znak <, > lub =:", f"{g(a)} \\quad [KROK] \\quad {g(b)}", znak(a, b),
                    rozwiazanie=roz("Najpierw porównujemy liczbę cyfr: liczba z większą liczbą cyfr jest większa. Gdy cyfr jest tyle samo, "
                                    "porównujemy cyfry od lewej strony, aż trafimy na pierwszą różną — ta liczba jest większa.",
                                    f"{g(a)} {znak(a, b)} {g(b)}\\text{{, więc wstawiamy znak }}{znak(a, b)}"))


def _porownaj_dlugosci(uzyte):
    d = random.randint(4, 8)
    a, b = _losuj_n_cyfr(d), _losuj_n_cyfr(d + 1)
    if random.choice([True, False]):
        a, b = b, a
    return _zadanie(T_ZAPIS, "Wstaw znak <, > lub =:", f"{g(a)} \\quad [KROK] \\quad {g(b)}", znak(a, b),
                    rozwiazanie=roz("Najpierw porównujemy liczbę cyfr: liczba z większą liczbą cyfr jest większa. Gdy cyfr jest tyle samo, "
                                    "porównujemy cyfry od lewej strony, aż trafimy na pierwszą różną — ta liczba jest większa.",
                                    f"\\text{{cyfr: }}{len(str(a))}\\text{{ i }}{len(str(b))}",
                                    f"{g(a)} {znak(a, b)} {g(b)}\\text{{, więc wstawiamy znak }}{znak(a, b)}"))


def _porownaj_rozwiniete(uzyte):
    d = random.randint(5, 7)
    a = _losuj_z_zerami(d)
    cyfry = [(int(c), d - 1 - i) for i, c in enumerate(str(a)) if c != "0"]
    suma = " + ".join(g(c * 10 ** p) for c, p in cyfry)
    b = a
    if random.random() < 0.7:
        s = list(str(a))
        i = random.randrange(1, d)
        s[i] = str((int(s[i]) + random.randint(1, 9)) % 10)
        b = int("".join(s))
    return _zadanie(T_ZAPIS, "Wstaw znak <, > lub =:", f"{suma} \\quad [KROK] \\quad {g(b)}", znak(a, b),
                    pelna_szerokosc=True,
                    rozwiazanie=roz("Najpierw zapisujemy sumę jako jedną liczbę, a potem porównujemy obie liczby: "
                                    "najpierw liczby cyfr, a gdy są równe — cyfry od lewej strony.",
                                    f"{suma} = {g(a)}", f"{g(a)} {znak(a, b)} {g(b)}\\text{{, więc wstawiamy znak }}{znak(a, b)}"))


def _uporzadkuj(uzyte):
    d = random.randint(5, 7)
    baza = random.randint(10 ** (d - 3), 10 ** (d - 2) - 1) * 100
    liczby = set()
    while len(liczby) < 4:
        liczby.add(baza + random.randint(0, 99) * random.choice([1, 1, 10, 100]))
        if random.random() < 0.2:
            liczby.add(_losuj_n_cyfr(d - 1))
    liczby = list(liczby)[:4]
    random.shuffle(liczby)
    rosnaco = random.choice([True, False])
    posortowane = sorted(liczby, reverse=not rosnaco)
    wynik = (" < " if rosnaco else " > ").join(g(x) for x in posortowane)
    return _zadanie(
        T_ZAPIS,
        "Uporządkuj liczby od najmniejszej do największej:" if rosnaco
        else "Uporządkuj liczby od największej do najmniejszej:",
        ";\\quad ".join(g(x) for x in liczby),
        wynik,
        pelna_szerokosc=True,
        rozwiazanie=roz("Porównujemy liczby parami: najpierw liczbę cyfr, a gdy jest taka sama — cyfry od lewej strony. "
                        + ("Wyszukujemy kolejno liczbę najmniejszą, potem następną, aż do największej."
                           if rosnaco else "Wyszukujemy kolejno liczbę największą, potem następną, aż do najmniejszej."),
                        wynik),
    )


def _z_cyfr(uzyte):
    k = random.randint(5, 6)
    cyfry = random.sample(range(10), k)
    if 0 not in cyfry and random.random() < 0.7:
        cyfry[0] = 0
    if random.choice([True, False]):
        wynik = int("".join(str(c) for c in sorted(cyfry, reverse=True)))
        pol = "Zapisz największą liczbę, używając każdej z podanych cyfr raz:"
    else:
        s = sorted(cyfry)
        pierwsza = next(c for c in s if c != 0)
        s.remove(pierwsza)
        wynik = int(str(pierwsza) + "".join(str(c) for c in s))
        pol = "Zapisz najmniejszą liczbę, używając każdej z podanych cyfr raz:"
    if "największą" in pol:
        sposob = "Największą liczbę dostaniemy, gdy cyfry ustawimy od największej do najmniejszej."
    else:
        sposob = ("Najmniejszą liczbę dostaniemy, ustawiając cyfry od najmniejszej do największej, ale liczba nie może "
                  "zaczynać się od zera — na początku wpisujemy więc najmniejszą cyfrę różną od zera.")
    return _zadanie(T_ZAPIS, pol, ",\\quad ".join(str(c) for c in cyfry) + " \\rightarrow \\dots", g(wynik),
                    rozwiazanie=roz(sposob, f"{g(wynik)}"))


@temat
def zapisywanie_i_porownywanie(uzyte):
    nazwy = ["zc", "zs", "roz", "pb", "pd", "pr", "up", "cy"]
    w = wariant(uzyte, nazwy)
    return {"zc": _zapis_cyframi, "zs": _zapis_slownie, "roz": _rozwiniecie, "pb": _porownaj_bliskie,
            "pd": _porownaj_dlugosci, "pr": _porownaj_rozwiniete, "up": _uporzadkuj, "cy": _z_cyfr}[w](uzyte)


# ============================================================ Dodawanie i odejmowanie w pamięci
def _bez_zer(n: int) -> tuple[int, int]:
    """Liczba bez końcowych zer i liczba tych zer."""
    k = 0
    while n % 10 == 0 and n > 0:
        n //= 10
        k += 1
    return n, k


def _zera(k: int) -> str:
    return f"{k} {forma(k, 'zero', 'zera', 'zer')}"


def _lancuch(start: int, operacje: list) -> tuple[list[str], int]:
    """Kolejne działania na jednej liczbie: operacje = [('*', 2), (':', 10)] → linie „a · 2 = b” i wynik."""
    linie, cur = [], start
    for znak_dz, n in operacje:
        nowy = cur * n if znak_dz == "*" else cur // n
        symbol = "\\cdot" if znak_dz == "*" else ":"
        linie.append(f"{g(cur)} {symbol} {g(n)} = {g(nowy)}")
        cur = nowy
    return linie, cur


def _pam_okragle(uzyte):
    jedn = random.choice([100, 1000, 10000])
    a = random.randint(12, 90) * jedn // 10 if jedn > 100 else random.randint(12, 90) * 10
    b = random.randint(11, 80) * jedn // 10 if jedn > 100 else random.randint(11, 80) * 10
    dodawanie = random.choice([True, False])
    if not dodawanie:
        a, b = max(a, b), min(a, b)
        if a == b:
            a += jedn
    w = a + b if dodawanie else a - b
    u = 1
    while a % (u * 10) == 0 and b % (u * 10) == 0:
        u *= 10
    zn = "+" if dodawanie else "-"
    sposob = ("Liczby okrągłe dodajemy (odejmujemy) tak jak liczby bez końcowych zer, a potem dopisujemy te zera do wyniku."
              if u > 1 else "Dodajemy (odejmujemy) osobno cyfry każdego rzędu.")
    return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci:", f"{g(a)} {zn} {g(b)} =", g(w),
                    rozwiazanie=roz(sposob, f"{g(a // u)} {zn} {g(b // u)} = {g(w // u)}",
                                    f"\\text{{dopisuję zera: }}{g(w)}"))


def _pam_bliskie_okraglej(uzyte):
    kr = random.choice([100, 1000])
    okragla = random.randint(2, 40) * kr
    skladnik = okragla + random.choice([-1, 1]) * random.choice([1, 2, 3, 4, 5])
    a = random.randint(300, 9000)
    dk = skladnik - okragla
    if random.choice([True, False]):
        wynik = a + skladnik
        posredni = a + okragla
        linie = [f"{g(a)} + {g(okragla)} = {g(posredni)}",
                 (f"{g(posredni)} + {dk} = {g(wynik)}" if dk > 0 else f"{g(posredni)} - {-dk} = {g(wynik)}")]
        return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci (zaokrąglij drugą liczbę):",
                        f"{g(a)} + {g(skladnik)} =", g(wynik),
                        rozwiazanie=roz(f"Liczba {g(skladnik)} jest bliska {g(okragla)}. Dodajemy liczbę okrągłą, "
                                        f"a potem poprawiamy wynik o różnicę {abs(dk)}.", *linie))
    a += skladnik
    wynik = a - skladnik
    posredni = a - okragla
    linie = [f"{g(a)} - {g(okragla)} = {g(posredni)}",
             (f"{g(posredni)} - {dk} = {g(wynik)}" if dk > 0 else f"{g(posredni)} + {-dk} = {g(wynik)}")]
    return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci (zaokrąglij drugą liczbę):",
                    f"{g(a)} - {g(skladnik)} =", g(wynik),
                    rozwiazanie=roz(f"Liczba {g(skladnik)} jest bliska {g(okragla)}. Odejmujemy liczbę okrągłą, "
                                    f"a potem poprawiamy wynik o różnicę {abs(dk)}.", *linie))


def _pam_do_tysiaca(uzyte):
    kr = random.choice([1000, 1000, 10000, 100])
    x = random.randint(1, kr // 10 - 1) * 10 + random.choice([0, 0, 5])
    if x >= kr:
        x = kr - 10
    return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci:", f"{g(kr)} - {g(x)} =", g(kr - x),
                    rozwiazanie=roz(f"Zamiast odejmować, pytamy: ile brakuje do {g(kr)}, jeśli mamy {g(x)}? "
                                    "Dopełniamy kolejne rzędy do pełnych dziesiątek, setek i tysięcy.",
                                    f"{g(x)} + {g(kr - x)} = {g(kr)}",
                                    f"{g(kr)} - {g(x)} = {g(kr - x)}"))


def _pam_trzy_skladniki(uzyte):
    a, b, c = (random.randint(1, 9) * 100 for _ in range(3))
    d = random.randint(1, 9) * 10
    s3 = a + b + c
    return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci:", f"{g(a)} + {g(b + d)} + {g(c)} =", g(a + b + d + c),
                    rozwiazanie=roz("Dodajemy w wygodnej kolejności: najpierw same setki, na końcu dziesiątki.",
                                    f"{g(a)} + {g(b)} + {g(c)} = {g(s3)}",
                                    f"{g(s3)} + {g(d)} = {g(s3 + d)}"))


def _pam_dwucyfrowe(uzyte):
    a, b = random.randint(26, 98), random.randint(17, 79)
    dz, j = b // 10 * 10, b % 10
    if random.choice([True, False]):
        return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci:", f"{a} + {b} =", g(a + b),
                        rozwiazanie=roz(f"Rozkładamy drugą liczbę na dziesiątki i jedności: {b} = {dz} + {j}. "
                                        "Dodajemy najpierw dziesiątki, potem jedności.",
                                        f"{a} + {dz} = {a + dz}", f"{a + dz} + {j} = {a + b}"))
    a, b = max(a, b), min(a, b)
    if a == b:
        a += 7
    dz, j = b // 10 * 10, b % 10
    return _zadanie(T_DODAWANIE_PAMIEC, "Oblicz w pamięci:", f"{a} - {b} =", g(a - b),
                    rozwiazanie=roz(f"Rozkładamy drugą liczbę na dziesiątki i jedności: {b} = {dz} + {j}. "
                                    "Odejmujemy najpierw dziesiątki, potem jedności.",
                                    f"{a} - {dz} = {a - dz}", f"{a - dz} - {j} = {a - b}"))


def _pam_brakujaca(uzyte):
    kr = random.choice([100, 1000])
    cel = random.randint(2, 20) * kr
    x = random.randint(1, cel // 100 - 1) * 100 if kr == 1000 else random.randint(1, cel // 10 - 1) * 10
    if random.choice([True, False]):
        return _zadanie(T_DODAWANIE_PAMIEC, "Wpisz w okienko brakującą liczbę:", f"{g(x)} + \\square = {g(cel)}",
                        g(cel - x),
                        rozwiazanie=roz("Brakujący składnik dostajemy, odejmując od sumy drugi składnik.",
                                        f"\\square = {g(cel)} - {g(x)} = {g(cel - x)}"))
    return _zadanie(T_DODAWANIE_PAMIEC, "Wpisz w okienko brakującą liczbę:", f"\\square - {g(x)} = {g(cel - x)}",
                    g(cel),
                    rozwiazanie=roz("Brakującą odjemną dostajemy, dodając do różnicy odjemnik.",
                                    f"\\square = {g(cel - x)} + {g(x)} = {g(cel)}"))


@temat
def dodawanie_i_odejmowanie_w_pamieci(uzyte):
    nazwy = ["ok", "bl", "do", "tr", "dw", "br"]
    w = wariant(uzyte, nazwy)
    return {"ok": _pam_okragle, "bl": _pam_bliskie_okraglej, "do": _pam_do_tysiaca, "tr": _pam_trzy_skladniki,
            "dw": _pam_dwucyfrowe, "br": _pam_brakujaca}[w](uzyte)


# ============================================================ Mnożenie i dzielenie w pamięci
def _mn_okragle(uzyte):
    a = random.randint(2, 9) * random.choice([10, 100, 1000])
    b = random.randint(2, 9) * random.choice([10, 100])
    if random.choice([True, False]):
        a = random.randint(2, 9) * 10
        b = random.randint(2, 9) * random.choice([10, 100])
    a0, ka = _bez_zer(a)
    b0, kb = _bez_zer(b)
    return _zadanie(T_MNOZENIE_PAMIEC, "Oblicz w pamięci:", f"{g(a)} \\cdot {g(b)} =", g(a * b),
                    rozwiazanie=roz("Mnożymy liczby bez końcowych zer, a potem dopisujemy do wyniku wszystkie zera "
                                    "z obu czynników.",
                                    f"{a0} \\cdot {b0} = {a0 * b0}",
                                    f"\\text{{dopisuję {_zera(ka + kb)}: }}{g(a * b)}"))


def _dz_okragle(uzyte):
    dzielnik = random.randint(2, 9) * random.choice([10, 100])
    iloraz = random.randint(2, 9) * random.choice([1, 10])
    n = dzielnik * iloraz
    p = 10 ** min(_bez_zer(n)[1], _bez_zer(dzielnik)[1])
    return _zadanie(T_MNOZENIE_PAMIEC, "Oblicz w pamięci:", f"{g(n)} : {g(dzielnik)} =", g(iloraz),
                    rozwiazanie=roz("Z dzielnej i dzielnika skreślamy tyle samo końcowych zer — iloraz się nie zmienia.",
                                    f"{g(n)} : {g(dzielnik)} = {g(n // p)} : {g(dzielnik // p)}",
                                    f"{g(n // p)} : {g(dzielnik // p)} = {g(iloraz)}"))


def _mn_sprytne(uzyte):
    tryb = random.choice(["25", "50", "15", "99", "11", "5"])
    if tryb == "25":
        a, b = 25, random.choice([4, 8, 12, 16, 20, 24, 32, 36, 40, 44])
    elif tryb == "50":
        a, b = 50, random.randint(2, 40)
    elif tryb == "15":
        a, b = 15, random.randint(4, 18)
    elif tryb == "99":
        a, b = random.choice([99, 101]), random.randint(3, 9)
    elif tryb == "11":
        a, b = 11, random.randint(12, 49)
    else:
        a, b = 5, random.randint(12, 96)
    c, n = a, b  # c — liczba „sprytna”, n — druga
    if tryb == "25":
        sposob = "25 to czwarta część ze 100: mnożymy drugą liczbę przez 100 i dzielimy przez 4."
        linie, _ = _lancuch(n, [("*", 100), (":", 4)])
    elif tryb == "50":
        sposob = "50 to połowa ze 100: mnożymy drugą liczbę przez 100 i dzielimy przez 2."
        linie, _ = _lancuch(n, [("*", 100), (":", 2)])
    elif tryb == "5":
        sposob = "5 to połowa z 10: mnożymy drugą liczbę przez 10 i dzielimy przez 2."
        linie, _ = _lancuch(n, [("*", 10), (":", 2)])
    elif tryb == "15":
        sposob = "15 = 10 + 5: liczymy 10 razy liczbę, 5 razy (to połowa z tego) i dodajemy."
        dziesiec = n * 10
        linie = [f"10 \\cdot {n} = {dziesiec}", f"5 \\cdot {n} = {dziesiec} : 2 = {dziesiec // 2}",
                 f"{dziesiec} + {dziesiec // 2} = {dziesiec + dziesiec // 2}"]
    elif tryb == "99":
        znak_p = "-" if c == 99 else "+"
        sposob = (f"{c} = 100 {'-' if c == 99 else '+'} 1: mnożymy przez 100, "
                  f"a potem {'odejmujemy' if c == 99 else 'dodajemy'} jeden raz drugą liczbę.")
        linie = [f"100 \\cdot {n} = {100 * n}", f"{100 * n} {znak_p} {n} = {c * n}"]
    else:
        sposob = "11 = 10 + 1: mnożymy przez 10 i dodajemy jeszcze raz drugą liczbę."
        linie = [f"10 \\cdot {n} = {10 * n}", f"{10 * n} + {n} = {11 * n}"]
    if random.choice([True, False]):
        a, b = b, a
    return _zadanie(T_MNOZENIE_PAMIEC, "Oblicz w pamięci (wybierz wygodny sposób):", f"{a} \\cdot {b} =", g(a * b),
                    rozwiazanie=roz(sposob, *linie))


_DZIELENIE_WYGODNE = {
    5: ("Dzielenie przez 5 to mnożenie przez 2 i dzielenie przez 10.", [("*", 2), (":", 10)]),
    25: ("Dzielenie przez 25 to mnożenie przez 4 i dzielenie przez 100.", [("*", 4), (":", 100)]),
    50: ("Dzielenie przez 50 to mnożenie przez 2 i dzielenie przez 100.", [("*", 2), (":", 100)]),
    4: ("Dzielenie przez 4 to dwa razy dzielenie przez 2.", [(":", 2), (":", 2)]),
    8: ("Dzielenie przez 8 to trzy razy dzielenie przez 2.", [(":", 2), (":", 2), (":", 2)]),
    20: ("Dzielenie przez 20 to dzielenie przez 10, a potem przez 2.", [(":", 10), (":", 2)]),
    12: ("12 = 4 · 3, więc dzielimy kolejno przez 4 i przez 3.", [(":", 4), (":", 3)]),
    15: ("15 = 5 · 3, więc dzielimy kolejno przez 5 i przez 3.", [(":", 5), (":", 3)]),
}


def _dz_wygodne(uzyte):
    d = random.choice([5, 25, 50, 4, 8, 20, 12, 15])
    iloraz = random.randint(6, 48)
    sposob, operacje = _DZIELENIE_WYGODNE[d]
    linie, _ = _lancuch(d * iloraz, operacje)
    return _zadanie(T_MNOZENIE_PAMIEC, "Oblicz w pamięci (wybierz wygodny sposób):",
                    f"{g(d * iloraz)} : {d} =", g(iloraz), rozwiazanie=roz(sposob, *linie))


def _mn_brakujacy(uzyte):
    a = random.randint(3, 9) * random.choice([1, 10, 100])
    b = random.randint(3, 12) * random.choice([1, 10])
    if random.choice([True, False]):
        return _zadanie(T_MNOZENIE_PAMIEC, "Wpisz w okienko brakującą liczbę:", f"\\square \\cdot {g(a)} = {g(a * b)}",
                        g(b),
                        rozwiazanie=roz("Brakujący czynnik dostajemy, dzieląc iloczyn przez drugi czynnik.",
                                        f"\\square = {g(a * b)} : {g(a)} = {g(b)}"))
    return _zadanie(T_MNOZENIE_PAMIEC, "Wpisz w okienko brakującą liczbę:", f"{g(a * b)} : \\square = {g(b)}",
                    g(a),
                    rozwiazanie=roz("Brakujący dzielnik dostajemy, dzieląc dzielną przez iloraz.",
                                    f"\\square = {g(a * b)} : {g(b)} = {g(a)}"))


@temat
def mnozenie_i_dzielenie_w_pamieci(uzyte):
    nazwy = ["mo", "do", "ms", "dw", "br"]
    w = wariant(uzyte, nazwy)
    return {"mo": _mn_okragle, "do": _dz_okragle, "ms": _mn_sprytne, "dw": _dz_wygodne, "br": _mn_brakujacy}[w](uzyte)


# ============================================================ Kolejność działań
_PRIORYTET = {"+": 1, "-": 1, "*": 2, "/": 2}
_SYMBOL = {"+": " + ", "-": " - ", "*": " \\cdot ", "/": " : "}


class _Wezel:
    """Wyrażenie: liczba albo działanie na dwóch podwyrażeniach."""

    def __init__(self, op=None, lewy=None, prawy=None, wartosc=None):
        self.op, self.lewy, self.prawy, self.wartosc = op, lewy, prawy, wartosc

    def prio(self) -> int:
        return 9 if self.op is None else _PRIORYTET[self.op]

    def tekst(self, nawiasy: bool = True) -> str:
        if self.op is None:
            return str(self.wartosc)
        l = self.lewy.tekst(nawiasy)
        p = self.prawy.tekst(nawiasy)
        if nawiasy:
            if self.lewy.prio() < self.prio():
                l = f"({l})"
            prawy_nawias = self.prawy.prio() < self.prio() or (
                self.prawy.prio() == self.prio() and self.op in "-/"
            )
            if prawy_nawias:
                p = f"({p})"
        return l + _SYMBOL[self.op] + p

    def ma_nawiasy(self) -> bool:
        return self.tekst(True) != self.tekst_bez_nawiasow()

    def tekst_bez_nawiasow(self) -> str:
        if self.op is None:
            return str(self.wartosc)
        return self.lewy.tekst_bez_nawiasow() + _SYMBOL[self.op] + self.prawy.tekst_bez_nawiasow()

    def operatory(self) -> list[str]:
        if self.op is None:
            return []
        return self.lewy.operatory() + [self.op] + self.prawy.operatory()


def _zbuduj(n_op: int):
    """Losowe wyrażenie z n_op działań; None, gdy wynik pośredni nie jest liczbą naturalną."""
    if n_op == 0:
        return _Wezel(wartosc=random.randint(2, 20))
    k = random.randint(0, n_op - 1)
    lewy, prawy = _zbuduj(k), _zbuduj(n_op - 1 - k)
    if lewy is None or prawy is None:
        return None
    op = random.choice("+-**//")
    a, b = lewy.wartosc, prawy.wartosc
    if op == "+":
        w = a + b
    elif op == "-":
        w = a - b
    elif op == "*":
        w = a * b
    else:
        if b == 0 or a % b != 0:
            return None
        w = a // b
    if w < 0 or w > 1500:
        return None
    return _Wezel(op, lewy, prawy, w)


def _wyrazenie(n_op: int, z_nawiasami: bool | None = None) -> _Wezel:
    for _ in range(20000):
        w = _zbuduj(n_op)
        if w is None:
            continue
        ops = w.operatory()
        if not (set(ops) & {"+", "-"} and set(ops) & {"*", "/"}) and not w.ma_nawiasy():
            continue  # kolejność nie ma znaczenia
        if z_nawiasami is True and not w.ma_nawiasy():
            continue
        if z_nawiasami is False and w.ma_nawiasy():
            continue
        if _wartosc_z_lewej(w.tekst(True)) == w.wartosc and random.random() < 0.7:
            continue  # wynik taki sam jak „po kolei” — mniej pouczające
        return w
    raise RuntimeError("nie udało się ułożyć wyrażenia")


def _wartosc_z_lewej(tekst: str):
    """Wartość wyrażenia liczona po kolei od lewej (bez pierwszeństwa) — tylko do wyboru zadań."""
    zamiana = tekst.replace("\\cdot", "*").replace(":", "/").replace("(", "").replace(")", "")
    token = zamiana.split()
    try:
        wynik = Fraction(int(token[0]))
        for i in range(1, len(token), 2):
            b = Fraction(int(token[i + 1]))
            wynik = {"+": wynik + b, "-": wynik - b, "*": wynik * b, "/": wynik / b}[token[i]]
        return wynik
    except (ValueError, ZeroDivisionError):
        return None


def _kroki_wyrazenia(tekst: str) -> list[str]:
    """Kolejne postacie wyrażenia po wykonaniu każdego działania (nawiasy, potem · i :, potem + i −)."""
    tok = re.findall(r"\d+|\\cdot|[-+:()]", tekst)

    def zapis(t):
        wynik = ""
        for x in t:
            if x == "(":
                wynik += "("
            elif x == ")":
                wynik = wynik.rstrip() + ") "
            else:
                wynik += x + " "
        return wynik.strip()

    def wykonaj(t, od, do):
        """Jedno działanie w t[od:do] (najpierw · i :, potem + i −, zawsze od lewej); zwraca nową listę."""
        for ops in ({"\\cdot", ":"}, {"+", "-"}):
            for i in range(od, do):
                if t[i] in ops:
                    a, b = int(t[i - 1]), int(t[i + 1])
                    w = {"\\cdot": a * b, ":": a // b if b else 0, "+": a + b, "-": a - b}[t[i]]
                    return t[:i - 1] + [str(w)] + t[i + 2:]
        return t

    linie = [zapis(tok)]
    while len(tok) > 1:
        if "(" in tok:
            o_ = max(i for i, x in enumerate(tok) if x == "(" and ")" in tok[i:])
            z_ = tok.index(")", o_)
            if z_ - o_ == 2:  # (liczba) → liczba
                tok = tok[:o_] + [tok[o_ + 1]] + tok[z_ + 1:]
            else:
                tok = wykonaj(tok, o_ + 1, z_)
                if tok[o_ + 2:o_ + 3] == [")"]:  # w nawiasie została jedna liczba — zdejmujemy nawias
                    tok = tok[:o_] + [tok[o_ + 1]] + tok[o_ + 3:]
        else:
            tok = wykonaj(tok, 0, len(tok))
        linie.append("= " + zapis(tok))
    return linie


_SPOSOB_KOLEJNOSC = ("Najpierw wykonujemy działania w nawiasach, potem mnożenie i dzielenie (od lewej do prawej), "
                     "a na końcu dodawanie i odejmowanie (od lewej do prawej). Po każdym działaniu przepisujemy wyrażenie.")


def _oblicz_wyrazenie(uzyte):
    w = _wyrazenie(random.choice([2, 3, 3, 4]), z_nawiasami=random.choice([True, False, None]))
    return _zadanie(T_KOLEJNOSC, "Oblicz, pamiętając o kolejności działań:", w.tekst(True) + " =", g(w.wartosc),
                    pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_KOLEJNOSC, *_kroki_wyrazenia(w.tekst(True))))


class _N:
    """Liczba naturalna do sprawdzania wyrażenia bez nawiasów: wynik pośredni ujemny albo ułamkowy → wyjątek."""

    def __init__(self, v):
        if v < 0 or v.denominator != 1:
            raise ValueError("wynik pośredni nie jest liczbą naturalną")
        self.v = Fraction(v)

    def __add__(self, o): return _N(self.v + o.v)
    def __sub__(self, o): return _N(self.v - o.v)
    def __mul__(self, o): return _N(self.v * o.v)
    def __truediv__(self, o): return _N(self.v / o.v)


def _wartosc_bez_nawiasow(w):
    """Wartość wyrażenia zapisanego bez nawiasów (z pierwszeństwem działań); None, gdy któryś krok wychodzi poza liczby naturalne."""
    wyr = w.tekst_bez_nawiasow().replace("\\cdot", "*").replace(":", "/")
    wyr = re.sub(r"(\d+)", r"_N(Fraction(\1))", wyr)
    try:
        return eval(wyr, {"_N": _N, "Fraction": Fraction}).v
    except (ValueError, ZeroDivisionError):
        return None


def _wstaw_nawiasy(uzyte):
    for _ in range(500):
        w = _wyrazenie(random.choice([2, 3]), z_nawiasami=True)
        bez = _wartosc_bez_nawiasow(w)
        if bez is not None and bez != w.wartosc:
            break
    odpowiedz = f"\\text{{np. }} {w.tekst(True)} = {g(w.wartosc)}"
    return _zadanie(T_KOLEJNOSC, "Wstaw nawiasy tak, aby równość była prawdziwa:",
                    f"{w.tekst_bez_nawiasow()} = {g(w.wartosc)}", odpowiedz,
                    pelna_szerokosc=True,
                    rozwiazanie=roz("Nawiasy zmieniają kolejność działań. Próbujemy je wstawić w różnych miejscach "
                                    "i liczymy wynik, aż wyjdzie liczba z zadania. Poniżej jedno z poprawnych ustawień, "
                                    "sprawdzone krok po kroku.",
                                    *_kroki_wyrazenia(w.tekst(True)), odpowiedz))


def _krok_po_kroku(uzyte):
    w = _wyrazenie(random.choice([3, 4]), z_nawiasami=True)
    return _zadanie(T_KOLEJNOSC, "Oblicz, zapisując kolejne kroki:", w.tekst(True) + " =", g(w.wartosc),
                    pelna_szerokosc=True,
                    rozwiazanie=roz(_SPOSOB_KOLEJNOSC, *_kroki_wyrazenia(w.tekst(True))))


@temat
def kolejnosc_dzialan(uzyte):
    w = wariant(uzyte, ["ob", "ob2", "wn", "kk"])
    return {"ob": _oblicz_wyrazenie, "ob2": _oblicz_wyrazenie, "wn": _wstaw_nawiasy, "kk": _krok_po_kroku}[w](uzyte)


# ============================================================ Szacowanie wyników działań
_NAZWY_RZEDOW = {10: "dziesiątek", 100: "setek", 1000: "tysięcy", 10000: "dziesiątek tysięcy"}


def _sz_zaokraglanie(uzyte):
    rzad = random.choice([10, 100, 1000, 10000])
    n = _losuj_n_cyfr(random.randint(len(str(rzad)) + 1, 7))
    cyfra = n // (rzad // 10) % 10
    decyzja = ("jest co najmniej 5, więc zwiększamy cyfrę rzędu zaokrąglania o 1" if cyfra >= 5
               else "jest mniejsza niż 5, więc cyfrę rzędu zaokrąglania zostawiamy")
    return _zadanie(T_SZACOWANIE, f"Zaokrąglij liczbę do {_NAZWY_RZEDOW[rzad]}:", f"{g(n)} \\rightarrow \\dots",
                    g(zaokraglij(n, rzad)),
                    rozwiazanie=roz(f"Patrzymy na cyfrę stojącą tuż za rzędem {_NAZWY_RZEDOW[rzad]}. Gdy jest to 0–4, "
                                    "zostawiamy cyfrę rzędu zaokrąglania, gdy 5–9 — zwiększamy ją o 1. "
                                    "Wszystkie cyfry za nią zamieniamy na zera.",
                                    f"\\text{{cyfra za rzędem: }}{cyfra}\\text{{ — {decyzja}}}",
                                    f"{g(n)} \\approx {g(zaokraglij(n, rzad))}"))


def _sz_suma_roznica(uzyte):
    rzad = random.choice([100, 1000])
    a = random.randint(2500, 99999) if rzad == 100 else random.randint(12000, 99999)
    b = random.randint(1200, 89999) if rzad == 100 else random.randint(3000, 79999)
    if random.choice([True, False]):
        wynik, znak_dz = a + b, "+"
        a2, b2 = zaokraglij(a, rzad), zaokraglij(b, rzad)
        przyblizony = a2 + b2
    else:
        a, b = max(a, b), min(a, b)
        if a == b:
            a += 500
        wynik, znak_dz = a - b, "-"
        a2, b2 = zaokraglij(a, rzad), zaokraglij(b, rzad)
        przyblizony = a2 - b2
    odpowiedz = f"{g(a2)} {znak_dz} {g(b2)} = {g(przyblizony)}\\quad \\text{{(dokładnie: }}{g(wynik)}\\text{{)}}"
    return _zadanie(
        T_SZACOWANIE,
        f"Oszacuj wynik, zaokrąglając obie liczby do {_NAZWY_RZEDOW[rzad]}:",
        f"{g(a)} {znak_dz} {g(b)} \\rightarrow \\dots",
        odpowiedz,
        pelna_szerokosc=True,
        rozwiazanie=roz(f"Zaokrąglamy każdą liczbę do {_NAZWY_RZEDOW[rzad]} i wykonujemy działanie na liczbach "
                        "zaokrąglonych. Wynik jest tylko przybliżony.",
                        f"{g(a)} \\approx {g(a2)}", f"{g(b)} \\approx {g(b2)}", odpowiedz),
    )


def _sz_iloczyn(uzyte):
    if random.choice([True, False]):
        a, b = random.randint(21, 98), random.randint(21, 98)
        opis = "obie liczby do dziesiątek"
        a2, b2 = zaokraglij(a, 10), zaokraglij(b, 10)
    else:
        a, b = random.randint(120, 980), random.randint(21, 98)
        opis = "pierwszą liczbę do setek, a drugą do dziesiątek"
        a2, b2 = zaokraglij(a, 100), zaokraglij(b, 10)
    odpowiedz = f"{g(a2)} \\cdot {g(b2)} = {g(a2 * b2)}\\quad \\text{{(dokładnie: }}{g(a * b)}\\text{{)}}"
    return _zadanie(
        T_SZACOWANIE, f"Oszacuj iloczyn, zaokrąglając {opis}:", f"{g(a)} \\cdot {g(b)} \\rightarrow \\dots",
        odpowiedz,
        pelna_szerokosc=True,
        rozwiazanie=roz(f"Zaokrąglamy czynniki ({opis}), a potem mnożemy liczby zaokrąglone: "
                        "mnożymy cyfry bez zer i dopisujemy zera.",
                        f"{g(a)} \\approx {g(a2)}", f"{g(b)} \\approx {g(b2)}", odpowiedz),
    )


def _sz_iloraz(uzyte):
    while True:
        d2 = random.choice([20, 30, 40, 50, 60, 70, 80, 90])
        q = random.randint(10, 99)
        if d2 * q % 100 == 0:
            break
    n2 = d2 * q
    n = n2 + random.randint(-49, 49)
    d = d2 + random.randint(-4, 4)
    return _zadanie(
        T_SZACOWANIE, "Oszacuj iloraz, zaokrąglając dzielną do setek, a dzielnik do dziesiątek:",
        f"{g(n)} : {g(d)} \\rightarrow \\dots", f"{g(n2)} : {g(d2)} = {g(q)}", pelna_szerokosc=True,
        rozwiazanie=roz("Zaokrąglamy dzielną do setek, a dzielnik do dziesiątek, tak aby dzielenie wyszło bez reszty.",
                        f"{g(n)} \\approx {g(n2)}", f"{g(d)} \\approx {g(d2)}", f"{g(n2)} : {g(d2)} = {g(q)}"),
    )


def _sz_ile_wyjdzie(uzyte):
    """Które z podanych oszacowań jest najbliższe wynikowi (bez liczenia dokładnie)."""
    a, b = random.randint(21, 98), random.randint(21, 98)
    dokladny = a * b
    prawidlowy = zaokraglij(a, 10) * zaokraglij(b, 10)
    zle = {prawidlowy // 10, prawidlowy * 10, prawidlowy + 2000 if prawidlowy < 4000 else prawidlowy - 2000}
    zle.discard(prawidlowy)
    opcje = [prawidlowy] + sorted(zle)[:2]
    random.shuffle(opcje)
    litery = ["A", "B", "C"]
    odpowiedz = (f"\\text{{{litery[opcje.index(prawidlowy)]}}}\\quad ({g(zaokraglij(a, 10))} \\cdot "
                 f"{g(zaokraglij(b, 10))} = {g(prawidlowy)};\\ \\text{{dokładnie: }}{g(dokladny)})")
    return {
        "rozwiazanie": roz("Zaokrąglamy oba czynniki do dziesiątek i mnożymy. Dokładny wynik będzie bliski "
                           "uzyskanemu iloczynowi, więc wybieramy tę propozycję, która jest najbliższa.",
                           f"{a} \\approx {g(zaokraglij(a, 10))}", f"{b} \\approx {g(zaokraglij(b, 10))}", odpowiedz),
        "temat": T_SZACOWANIE,
        "polecenie": "Nie licząc dokładnie, wskaż liczbę najbliższą wynikowi:",
        "tresc_linie": [
            f"{a} \\cdot {b}",
            ";\\quad ".join(f"\\text{{{l}. }}{g(x)}" for l, x in zip(litery, opcje)),
        ],
        "odpowiedz_latex": f"\\text{{{litery[opcje.index(prawidlowy)]}}}\\quad ({g(zaokraglij(a, 10))} \\cdot "
        f"{g(zaokraglij(b, 10))} = {g(prawidlowy)};\\ \\text{{dokładnie: }}{g(dokladny)})",
    }


@temat
def szacowanie_wynikow(uzyte):
    w = wariant(uzyte, ["za", "su", "il", "ir", "wy"])
    return {"za": _sz_zaokraglanie, "su": _sz_suma_roznica, "il": _sz_iloczyn, "ir": _sz_iloraz,
            "wy": _sz_ile_wyjdzie}[w](uzyte)


# ============================================================ Działania pisemne
def _dp_suma(uzyte):
    d1, d2 = random.randint(4, 6), random.randint(4, 6)
    a, b = _losuj_n_cyfr(d1), _losuj_n_cyfr(d2)
    return _zadanie(T_PISEMNE_DOD, "Oblicz pisemnie:", f"{g(a)} + {g(b)} =", g(a + b),
                    rozwiazanie=roz("", slupek=slupek_dodawania(a, b)))


def _dp_trzy(uzyte):
    a, b, c = (_losuj_n_cyfr(random.randint(3, 5)) for _ in range(3))
    return _zadanie(T_PISEMNE_DOD, "Oblicz pisemnie:", f"{g(a)} + {g(b)} + {g(c)} =", g(a + b + c),
                    pelna_szerokosc=True, rozwiazanie=roz("", slupek=slupek_sumy(a, b, c)))


def _dp_roznica(uzyte):
    d = random.randint(4, 7)
    a = _losuj_n_cyfr(d)
    b = random.randint(10 ** (d - 2), a - 1000 if a > 10 ** (d - 2) + 1000 else a - 1)
    return _zadanie(T_PISEMNE_DOD, "Oblicz pisemnie:", f"{g(a)} - {g(b)} =", g(a - b),
                    rozwiazanie=roz("", slupek=slupek_odejmowania(a, b)))


def _dp_roznica_zera(uzyte):
    d = random.randint(4, 7)
    a = random.randint(1, 9) * 10 ** (d - 1) + random.choice([0, 0, random.randint(0, 9) * 10 ** (d - 3)])
    b = random.randint(10 ** (d - 2), a - 1)
    return _zadanie(T_PISEMNE_DOD, "Oblicz pisemnie:", f"{g(a)} - {g(b)} =", g(a - b),
                    rozwiazanie=roz("", slupek=slupek_odejmowania(a, b)))


def _dp_sprawdzenie(uzyte):
    a = _losuj_n_cyfr(random.randint(5, 6))
    b = random.randint(1000, a - 1000)
    return _zadanie(
        T_PISEMNE_DOD, "Oblicz pisemnie, a potem sprawdź wynik dodawaniem:", f"{g(a)} - {g(b)} =",
        f"{g(a - b)}\\quad ({g(a - b)} + {g(b)} = {g(a)})", pelna_szerokosc=True,
        rozwiazanie=roz("", f"\\text{{sprawdzenie: }}{g(a - b)} + {g(b)} = {g(a)}",
                        slupek=slupek_odejmowania(a, b)),
    )


@temat
def dzialania_pisemne_dodawanie_odejmowanie(uzyte):
    w = wariant(uzyte, ["su", "tr", "ro", "rz", "sp"])
    return {"su": _dp_suma, "tr": _dp_trzy, "ro": _dp_roznica, "rz": _dp_roznica_zera, "sp": _dp_sprawdzenie}[w](uzyte)


def _mnoz_jednocyfrowa(uzyte):
    a, b = _losuj_n_cyfr(random.randint(3, 5)), random.randint(2, 9)
    return _zadanie(T_PISEMNE_MNOZ, "Oblicz pisemnie:", f"{g(a)} \\cdot {b} =", g(a * b),
                    rozwiazanie=roz("", slupek=slupek_mnozenia(a, b)))


def _mnoz_dwucyfrowa(uzyte):
    a, b = _losuj_n_cyfr(random.randint(3, 4)), random.randint(11, 99)
    return _zadanie(T_PISEMNE_MNOZ, "Oblicz pisemnie:", f"{g(a)} \\cdot {b} =", g(a * b),
                    rozwiazanie=roz("", slupek=slupek_mnozenia(a, b)))


def _mnoz_trzycyfrowa(uzyte):
    a, b = random.randint(112, 499), random.randint(112, 399)
    return _zadanie(T_PISEMNE_MNOZ, "Oblicz pisemnie:", f"{g(a)} \\cdot {g(b)} =", g(a * b),
                    rozwiazanie=roz("", slupek=slupek_mnozenia(a, b)))


def _mnoz_zera(uzyte):
    a = random.randint(12, 98) * random.choice([10, 100])
    b = random.randint(12, 98) * random.choice([1, 10]) if random.choice([True, False]) else random.randint(2, 9) * 10
    return _zadanie(T_PISEMNE_MNOZ, "Oblicz pisemnie (zwróć uwagę na zera):", f"{g(a)} \\cdot {g(b)} =", g(a * b),
                    rozwiazanie=roz("", slupek=slupek_mnozenia(a, b)))


def _mnoz_zero_w_srodku(uzyte):
    a = int(f"{random.randint(1, 9)}0{random.randint(1, 9)}") * random.choice([1, 1, 10])
    b = random.choice([random.randint(12, 99), random.randint(2, 9), int(f"{random.randint(1, 4)}0{random.randint(1, 9)}")])
    return _zadanie(T_PISEMNE_MNOZ, "Oblicz pisemnie:", f"{g(a)} \\cdot {g(b)} =", g(a * b),
                    rozwiazanie=roz("", slupek=slupek_mnozenia(a, b)))


@temat
def dzialania_pisemne_mnozenie(uzyte):
    w = wariant(uzyte, ["j", "d", "t", "z", "s"])
    return {"j": _mnoz_jednocyfrowa, "d": _mnoz_dwucyfrowa, "t": _mnoz_trzycyfrowa, "z": _mnoz_zera,
            "s": _mnoz_zero_w_srodku}[w](uzyte)


def _dziel_jednocyfrowy(uzyte):
    d = random.randint(2, 9)
    q = random.randint(1200, 99999 // d)
    return _zadanie(T_PISEMNE_DZIEL, "Wykonaj dzielenie pisemne:", f"{g(d * q)} : {d} =", g(q),
                    rozwiazanie=roz("", slupek=slupek_dzielenia(d * q, d)))


def _dziel_dwucyfrowy(uzyte):
    d = random.randint(11, 99)
    q = random.randint(12, 999)
    return _zadanie(T_PISEMNE_DZIEL, "Wykonaj dzielenie pisemne:", f"{g(d * q)} : {d} =", g(q),
                    rozwiazanie=roz("", slupek=slupek_dzielenia(d * q, d)))


def _dziel_z_zerem(uzyte):
    d = random.choice([random.randint(2, 9), random.randint(12, 48)])
    q = random.choice([
        int(f"{random.randint(1, 9)}0{random.randint(1, 9)}"),
        int(f"{random.randint(1, 9)}{random.randint(1, 9)}0{random.randint(1, 9)}"),
        int(f"{random.randint(1, 9)}00{random.randint(1, 9)}"),
    ])
    return _zadanie(T_PISEMNE_DZIEL, "Wykonaj dzielenie pisemne:", f"{g(d * q)} : {d} =", g(q),
                    rozwiazanie=roz("", slupek=slupek_dzielenia(d * q, d)))


def _dziel_z_reszta(uzyte):
    d = random.choice([random.randint(3, 9), random.randint(11, 45)])
    q = random.randint(25, 999)
    r = random.randint(1, d - 1)
    n = d * q + r
    return _zadanie(
        T_PISEMNE_DZIEL, "Wykonaj dzielenie pisemne i zapisz resztę (sprawdź wynik mnożeniem):", f"{g(n)} : {d} =",
        f"{g(q)}\\text{{ reszta }}{r}\\quad ({g(q)} \\cdot {d} + {r} = {g(n)})", pelna_szerokosc=True,
        rozwiazanie=roz("", f"\\text{{sprawdzenie: }}{g(q)} \\cdot {d} + {r} = {g(n)}", slupek=slupek_dzielenia(n, d)),
    )


@temat
def dzialania_pisemne_dzielenie(uzyte):
    w = wariant(uzyte, ["j", "d", "z", "r"])
    return {"j": _dziel_jednocyfrowy, "d": _dziel_dwucyfrowy, "z": _dziel_z_zerem, "r": _dziel_z_reszta}[w](uzyte)


# ============================================================ Zadania tekstowe
def _zakupy():
    a, p = random.randint(3, 9), random.choice([3, 4, 5, 6, 7, 8])
    b, q = random.randint(2, 6), random.choice([2, 3, 4, 5, 6])
    suma = a * p + b * q
    banknot = next(x for x in (50, 100, 200) if x > suma)
    return (f"Ola kupiła {o(a, 'zeszyt', 'zeszyty', 'zeszytów')} po {p} zł i "
            f"{o(b, 'długopis', 'długopisy', 'długopisów')} po {q} zł. Zapłaciła banknotem {banknot} zł.",
            "Ile złotych reszty dostała?", odp(banknot - suma, "złoty", "złote", "złotych"))


def _autokary():
    m = random.choice([40, 45, 48, 50, 52, 55])
    n = random.randint(3 * m + 1, 9 * m - 1)
    while n % m == 0:
        n += 1
    return (f"Uczestników wycieczki jest {_liczba(n)}. W jednym autokarze jest {o(m, 'miejsce', 'miejsca', 'miejsc')}.",
            "Ile autokarów trzeba zamówić, aby zmieścili się wszyscy uczestnicy?",
            odp(-(-n // m), "autokar", "autokary", "autokarów"))


def _ksiazka():
    strony = random.randint(240, 480)
    dzien = random.choice([12, 15, 18, 20, 24, 25])
    dni = random.randint(4, 9)
    while dzien * dni >= strony:
        dni -= 1
    return (f"Książka ma {o(strony, 'stronę', 'strony', 'stron')}. Marta czyta codziennie {o(dzien, 'stronę', 'strony', 'stron')}.",
            f"Ile stron zostanie jej do przeczytania po {dni} dniach?",
            odp(strony - dzien * dni, "strona", "strony", "stron"))


def _kino():
    rzedow, miejsc = random.randint(12, 25), random.randint(10, 18)
    sprzedano = random.randint(rzedow * miejsc // 2, rzedow * miejsc - 5)
    return (f"Sala kinowa ma {o(rzedow, 'rząd', 'rzędy', 'rzędów')} po {miejsc} miejsc. "
            f"Sprzedano {o(sprzedano, 'bilet', 'bilety', 'biletów')}.",
            "Ile miejsc jest wolnych?", odp(rzedow * miejsc - sprzedano, "miejsce", "miejsca", "miejsc"))


def _miasta():
    a = random.randint(1200, 4800) * 100
    b = random.randint(150, 950) * 100
    c = random.randint(20, min(120, a // 100 - 1)) * 100
    return (f"W mieście A mieszka {_liczba(a)} osób, w mieście B o {_liczba(b)} osób więcej niż w A, "
            f"a w mieście C o {_liczba(c)} osób mniej niż w A.",
            "Ile osób mieszka w tych trzech miastach razem?", odp(a + (a + b) + (a - c), "osoba", "osoby", "osób"))


def _oszczednosci():
    p = random.choice([15, 20, 25, 30, 40])
    cena = random.randint(600, 1500)
    ma = random.randint(50, 300)
    tygodnie = -(-(cena - ma) // p)
    return (f"Tomek chce kupić rower za {cena} zł. Ma już {ma} zł i odkłada co tydzień {p} zł.",
            "Ile tygodni musi odkładać pieniądze, żeby mieć na rower?",
            odp(tygodnie, "tydzień", "tygodnie", "tygodni"))


def _podroz():
    a, b, c = random.randint(180, 420), random.randint(30, 90), random.randint(20, 80)
    return (f"Pan Adam w poniedziałek przejechał {a} km, we wtorek o {b} km więcej, a w środę o {c} km mniej niż we wtorek.",
            "Ile kilometrów przejechał w ciągu tych trzech dni?",
            odp(a + (a + b) + (a + b - c), "kilometr", "kilometry", "kilometrów"))


def _naklejki():
    d = random.choice([6, 8, 9, 12])
    n = random.randint(100, 400)
    while n % d == 0:
        n += 1
    q, r = divmod(n, d)
    return (f"Ania ma {o(n, 'naklejkę', 'naklejki', 'naklejek')}. Układa je w albumie po {d} na każdej stronie.",
            "Ile stron zapełni w całości i ile naklejek zostanie?",
            f"{q}\\text{{ {forma(q, 'strona', 'strony', 'stron')} i }}{r}\\text{{ {forma(r, 'naklejka', 'naklejki', 'naklejek')}}}")


zadania_tekstowe = fabryka(T_TEKSTOWE, [_zakupy, _autokary, _ksiazka, _kino, _miasta, _oszczednosci, _podroz, _naklejki])

GENERATORY = {
    T_ZAPIS: zapisywanie_i_porownywanie,
    T_DODAWANIE_PAMIEC: dodawanie_i_odejmowanie_w_pamieci,
    T_MNOZENIE_PAMIEC: mnozenie_i_dzielenie_w_pamieci,
    T_KOLEJNOSC: kolejnosc_dzialan,
    T_SZACOWANIE: szacowanie_wynikow,
    T_PISEMNE_DOD: dzialania_pisemne_dodawanie_odejmowanie,
    T_PISEMNE_MNOZ: dzialania_pisemne_mnozenie,
    T_PISEMNE_DZIEL: dzialania_pisemne_dzielenie,
    T_TEKSTOWE: zadania_tekstowe,
}
