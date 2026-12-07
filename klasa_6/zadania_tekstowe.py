"""Zadania tekstowe dla przełącznika „Zadania tekstowe” — klasa 6.

TEKSTOWE = {temat: funkcja(uzyte=None)} — te same tematy, co w generatorach działów.
Dział „Ułamki zwykłe (powtórzenie z klasy 5)” korzysta z zadań klasy 5.
"""
import random
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

from tekstowe import fabryka, forma, o, u, jedn, liczba, zl, odp, losuj_imie_zenskie, losuj_imie_meskie
from klasa_5 import zadania_tekstowe as _kl5

D = Decimal
CIRC = "^\\circ"


def _dz(a, b=10):
    """Ułamek dziesiętny a/b (b = 10 lub 100)."""
    return D(a) / D(b)


def _ile(x, jedna, kilka, wiele, ulamek):
    """Liczba (też dziesiętna) z rzeczownikiem w tekście: 2 godziny, 5 godzin, 1,5 godziny."""
    x = D(x)
    if x == x.to_integral_value():
        return f"{liczba(x)} {forma(int(x), jedna, kilka, wiele)}"
    return f"{liczba(x)} {ulamek}"


def _temp(x):
    return f"{x}°C"


def _tl(x):
    """Temperatura do odpowiedzi (LaTeX)."""
    return f"{x}{CIRC}\\text{{C}}"


def _pr(n):
    """Procent w odpowiedzi (LaTeX)."""
    return f"{n}\\%"


def _zaokr(x, rzad):
    """Zaokrąglenie „w górę od 5” do rzędu (D('1000'), D('1'), D('0.1') ...)."""
    return (D(x) / rzad).to_integral_value(ROUND_HALF_UP) * rzad


def _godz_min(minuty):
    g, m = divmod(minuty, 60)
    return g, m


def _gm_tex(minuty):
    g, m = _godz_min(minuty)
    return f"{g}\\text{{ h }}{m}\\text{{ min}}"


def _zegar(minuty):
    return f"{minuty // 60 % 24}:{minuty % 60:02d}"


# ===================== Liczby naturalne i ułamki dziesiętne =====================
def _nat_sklep():
    n = random.choice([2000, 3000, 4000, 5000])
    a, b = random.randint(4, 12) * 100, random.randint(4, 12) * 100
    return (f"W kiosku przygotowano {liczba(n)} gazet. Rano sprzedano {liczba(a)}, a po południu {liczba(b)} gazet.",
            "Ile gazet zostało?",
            odp(n - a - b, "gazeta", "gazety", "gazet"))


def _nat_licznik():
    a, b = random.randint(20, 90) * 1000, random.randint(5, 25) * 500
    return (f"Licznik samochodu wskazywał {liczba(a)} km. W ciągu roku samochód przejechał jeszcze {liczba(b)} km.",
            "Ile kilometrów wskazywał licznik po roku?",
            f"{liczba(a + b, True)}" + jedn("km"))


def _dz_dodaj_zakupy():
    a, b = _dz(random.randint(120, 890), 100), _dz(random.randint(120, 890), 100)
    if random.random() < 0.5:
        return (f"Chleb kosztuje {zl(a)} zł, a ser {zl(b)} zł.",
                "Ile złotych zapłacimy za oba produkty?",
                zl(a + b, True) + jedn("zł"))
    a, b = max(a, b), min(a, b)
    return (f"Ser kosztuje {zl(a)} zł, a masło {zl(b)} zł.",
            "O ile złotych ser jest droższy od masła?",
            zl(a - b, True) + jedn("zł"))


def _dz_dodaj_dlugosc():
    a, b = _dz(random.randint(21, 89)), _dz(random.randint(21, 89))
    a, b = max(a, b), min(a, b)
    if random.random() < 0.5:
        return (f"Jeden kawałek sznurka ma {liczba(a)} m, a drugi {liczba(b)} m.",
                "Ile metrów sznurka jest razem?",
                liczba(a + b, True) + jedn("m"))
    return (f"Z deski o długości {liczba(a)} m odcięto kawałek o długości {liczba(b)} m.",
            "Ile metrów deski zostało?",
            liczba(a - b, True) + jedn("m"))


def _dz_dodaj_masa():
    a, b = _dz(random.randint(31, 99)), _dz(random.randint(11, 30))
    return (f"Plecak z książkami waży {liczba(a)} kg. Po wyjęciu zeszytów waży {liczba(a - b)} kg.",
            "Ile kilogramów ważą zeszyty?",
            liczba(b, True) + jedn("kg"))


def _dz_mnoz_cena():
    c = _dz(random.randint(15, 89))
    m = _dz(random.randint(11, 49))
    return (f"Kilogram jabłek kosztuje {zl(c)} zł. Kupiono {liczba(m)} kg jabłek.",
            "Ile złotych trzeba zapłacić?",
            zl(c * m, True) + jedn("zł"))


def _dz_mnoz_rura():
    c = _dz(random.randint(12, 49))
    m = _dz(random.randint(21, 59))
    return (f"Jeden metr rury waży {liczba(c)} kg. Kupiono kawałek rury o długości {liczba(m)} m.",
            "Ile kilogramów waży ten kawałek?",
            liczba(c * m, True) + jedn("kg"))


def _dz_dziel_wstazka():
    d = _dz(random.randint(2, 9))
    q = random.randint(3, 15)
    return (f"Wstążkę o długości {liczba(d * q)} m pocięto na kawałki po {liczba(d)} m.",
            "Ile kawałków otrzymano?",
            odp(q, "kawałek", "kawałki", "kawałków"))


def _dz_dziel_cena():
    c = _dz(random.randint(15, 89))
    m = _dz(random.randint(11, 49))
    return (f"Za {liczba(m)} kg śliwek zapłacono {zl(c * m)} zł.",
            "Ile kosztuje 1 kg śliwek?",
            zl(c, True) + jedn("zł"))


def _dz_dziel_butelki():
    k = random.randint(3, 9)
    c = _dz(random.randint(11, 39))
    return (f"Do {k} jednakowych butelek rozlano po równo {liczba(c * k)} l soku.",
            "Ile litrów soku jest w jednej butelce?",
            liczba(c, True) + jedn("l"))


def _dz10_mnoz():
    c = _dz(random.randint(120, 980), 100)
    k = random.choice([10, 100, 1000])
    return (f"Jeden długopis kosztuje {zl(c)} zł. Szkoła kupuje {o(k, 'długopis', 'długopisy', 'długopisów')}.",
            "Ile złotych zapłaci?",
            zl(c * k, True) + jedn("zł"))


def _dz10_dziel():
    c = _dz(random.randint(120, 980), 100)
    k = random.choice([10, 100, 1000])
    return (f"Za {o(k, 'zeszyt', 'zeszyty', 'zeszytów')} zapłacono {zl(c * k)} zł.",
            "Ile kosztuje jeden zeszyt?",
            zl(c, True) + jedn("zł"))


def _zamiana_na_dz():
    m = random.choice([2, 4, 5, 8, 10, 20, 25])
    l = random.randint(1, m - 1)
    return (f"W butelce jest {u(l, m)} litra wody.",
            "Zapisz tę pojemność w litrach jako ułamek dziesiętny.",
            liczba(D(l) / D(m), True) + jedn("l"))


def _zamiana_na_zwykly():
    f = Fraction(random.randint(1, 99), 100)
    while f.denominator == 1 or f.denominator > 25:
        f = Fraction(random.randint(1, 99), 100)
    return (f"Odległość między domami wynosi {liczba(D(f.numerator) / D(f.denominator))} km.",
            "Zapisz tę odległość jako ułamek zwykły nieskracalny.",
            f"\\frac{{{f.numerator}}}{{{f.denominator}}}" + jedn("km"))


def _porownaj_dz_dlugosc():
    z = random.choice([Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5),
                       Fraction(4, 5), Fraction(1, 8), Fraction(3, 8), Fraction(5, 8), Fraction(7, 8)])
    d = _dz(random.randint(5, 95), 100)
    while Fraction(d) == z:
        d = _dz(random.randint(5, 95), 100)
    return (f"Jedna taśma ma {u(z.numerator, z.denominator)} m, a druga {liczba(d)} m.",
            "Która taśma jest dłuższa?",
            "\\text{" + ("pierwsza" if z > Fraction(d) else "druga") + "}")


def _porownaj_dz_sok():
    z = random.choice([Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)])
    d = _dz(random.randint(1, 9))
    while Fraction(d) == z:
        d = _dz(random.randint(1, 9))
    ona, on = losuj_imie_zenskie(), losuj_imie_meskie()
    return (f"{ona} wypiła {u(z.numerator, z.denominator)} litra soku, a {on} {liczba(d)} litra.",
            "Kto wypił więcej soku?",
            "\\text{" + (ona if z > Fraction(d) else on) + "}")


def _ulamek_z_liczby_uczniowie():
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 8)
    return (f"W klasie jest {o(n, 'uczeń', 'uczniów', 'uczniów')}. {u(l, m)} uczniów biega w klubie sportowym.",
            "Ilu uczniów biega w klubie?",
            odp(n // m * l, "uczeń", "uczniów", "uczniów"))


def _ulamek_z_liczby_zaliczka():
    m = random.choice([2, 3, 4, 5, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(10, 60)
    return (f"Wycieczka kosztuje {n} zł. Zaliczka stanowi {u(l, m)} ceny wycieczki.",
            "Ile złotych wynosi zaliczka?",
            f"{n // m * l}" + jedn("zł"))


# ===================== Figury na płaszczyźnie =====================
def _kat_wierzcholkowy():
    a = random.choice([x for x in range(20, 161, 5) if x != 90])
    return (f"Dwie proste przecinają się. Jeden z utworzonych kątów ma miarę {a}°.",
            "Ile stopni ma kąt do niego wierzchołkowy?",
            f"{a}{CIRC}")


def _kat_przylegly():
    a = random.choice([x for x in range(20, 161, 5) if x != 90])
    return (f"Dwie proste przecinają się. Jeden z utworzonych kątów ma miarę {a}°.",
            "Ile stopni ma kąt do niego przyległy?",
            f"{180 - a}{CIRC}")


def _trojkat_dwa_katy():
    a, b = random.randint(25, 80), random.randint(25, 80)
    return (f"Dwa kąty trójkąta mają miary {a}° i {b}°.",
            "Ile stopni ma trzeci kąt?",
            f"{180 - a - b}{CIRC}")


def _trojkat_o_ile_wiekszy():
    a, d = random.randint(30, 60), random.randint(10, 30)
    return (f"Jeden kąt trójkąta ma {a}°, a drugi jest o {d}° większy od niego.",
            "Ile stopni ma trzeci kąt?",
            f"{180 - a - a - d}{CIRC}")


def _rodzaj_trojkata_boki():
    typ = random.choice(["równoboczny", "równoramienny", "różnoboczny"])
    if typ == "równoboczny":
        a = random.randint(3, 12)
        boki = [a, a, a]
    elif typ == "równoramienny":
        a = random.randint(4, 12)
        b = random.choice([x for x in range(2, 2 * a) if x != a])
        boki = [a, a, b]
        random.shuffle(boki)
    else:
        while True:
            boki = sorted(random.sample(range(3, 15), 3))
            if boki[0] + boki[1] > boki[2]:
                break
        random.shuffle(boki)
    return (f"Trójkąt ma boki długości {boki[0]} cm, {boki[1]} cm i {boki[2]} cm.",
            "Jakim trójkątem ze względu na długości boków jest ten trójkąt?",
            "\\text{" + typ + "}")


def _rodzaj_trojkata_katy():
    while True:
        a, b = random.randint(15, 100), random.randint(15, 100)
        c = 180 - a - b
        if c > 10:
            break
    k = [a, b, c]
    if 90 in k:
        typ = "prostokątny"
    elif max(k) > 90:
        typ = "rozwartokątny"
    else:
        typ = "ostrokątny"
    return (f"Kąty trójkąta mają miary {a}°, {b}° i {c}°.",
            "Jakim trójkątem ze względu na kąty jest ten trójkąt?",
            "\\text{" + typ + "}")


def _row_obwod():
    a = random.randint(5, 20)
    b = random.choice([x for x in range(2, 2 * a) if x != a])
    return (f"Trójkąt równoramienny ma ramię długości {a} cm i podstawę długości {b} cm.",
            "Ile centymetrów wynosi jego obwód?",
            f"{2 * a + b}" + jedn("cm"))


def _row_przy_podstawie():
    w = random.choice(range(20, 140, 2))
    return (f"W trójkącie równoramiennym kąt między ramionami ma {w}°.",
            "Ile stopni ma każdy z kątów przy podstawie?",
            f"{(180 - w) // 2}{CIRC}")


def _row_przy_wierzcholku():
    p = random.randint(25, 80)
    return (f"W trójkącie równoramiennym każdy z kątów przy podstawie ma {p}°.",
            "Ile stopni ma kąt między ramionami?",
            f"{180 - 2 * p}{CIRC}")


def _czworokat_trzy_katy():
    while True:
        a, b, c = random.randint(60, 120), random.randint(60, 120), random.randint(60, 120)
        if 360 - a - b - c > 20:
            break
    return (f"Trzy kąty czworokąta mają miary {a}°, {b}° i {c}°.",
            "Ile stopni ma czwarty kąt?",
            f"{360 - a - b - c}{CIRC}")


def _czworokat_dwa_proste():
    a = random.randint(50, 130)
    return (f"W czworokącie dwa kąty są proste, a trzeci ma {a}°.",
            "Ile stopni ma czwarty kąt?",
            f"{360 - 180 - a}{CIRC}")


def _row_kat_sasiedni():
    a = random.choice([x for x in range(30, 151, 5) if x != 90])
    return (f"Jeden kąt równoległoboku ma {a}°.",
            "Ile stopni ma kąt sąsiedni do niego?",
            f"{180 - a}{CIRC}")


def _row_pozostale():
    a = random.choice([x for x in range(30, 151, 5) if x != 90])
    return (f"Jeden kąt równoległoboku ma {a}°.",
            "Podaj miary pozostałych trzech kątów.",
            f"{a}{CIRC}\\text{{, }}{180 - a}{CIRC}\\text{{ i }}{180 - a}{CIRC}")


def _okrag_promien():
    r = random.randint(2, 40)
    return (f"Fontanna ma kształt koła o średnicy {2 * r} m.",
            "Ile metrów ma promień tego koła?",
            f"{r}" + jedn("m"))


def _okrag_srednica():
    r = random.randint(2, 40)
    return (f"Koło rowerowe ma promień {r} cm.",
            "Ile centymetrów ma średnica tego koła?",
            f"{2 * r}" + jedn("cm"))


def _okrag_monety():
    d, n = random.randint(2, 4), random.randint(4, 10)
    return (f"{o(n, 'monetę', 'monety', 'monet')} o średnicy {d} cm ułożono w jednym rzędzie, tak że każda dotyka następnej.",
            "Jaką długość ma ten rząd monet?",
            f"{d * n}" + jedn("cm"))


def _obwod_dzialka():
    a, b = random.randint(8, 60), random.randint(8, 60)
    return (f"Działka ma kształt prostokąta o bokach {a} m i {b} m. Cała działka jest ogrodzona siatką.",
            "Ile metrów siatki zużyto?",
            f"{2 * (a + b)}" + jedn("m"))


def _obwod_foremny():
    n, nazwa = random.choice([(5, "pięciokąta"), (6, "sześciokąta"), (8, "ośmiokąta")])
    a = random.randint(3, 15)
    return (f"Altana ma kształt {nazwa} foremnego o boku {a} m. Wokół niej układamy ścieżkę wzdłuż wszystkich boków.",
            "Jaką długość ma ta ścieżka?",
            f"{n * a}" + jedn("m"))


def _obwod_bok_foremny():
    n, nazwa = random.choice([(5, "pięciokąta"), (6, "sześciokąta"), (8, "ośmiokąta"), (10, "dziesięciokąta")])
    a = random.randint(3, 15)
    return (f"Obwód {nazwa} foremnego wynosi {n * a} cm.",
            "Ile centymetrów ma jeden bok tego wielokąta?",
            f"{a}" + jedn("cm"))


# ===================== Liczby na co dzień =====================
def _zaokr_kibice():
    n = random.randint(10000, 99999)
    if random.random() < 0.5:
        rz, slowo = D(1000), "tysięcy"
    else:
        rz, slowo = D(100), "setek"
    return (f"Na stadionie było {liczba(n)} kibiców.",
            f"Zaokrąglij tę liczbę do pełnych {slowo}.",
            liczba(int(_zaokr(n, rz)), True))


def _zaokr_cena():
    x = _dz(random.randint(1000, 9999), 100)
    if random.random() < 0.5:
        rz, slowo = D(1), "do pełnych złotych"
    else:
        rz, slowo = D("0.1"), "do dziesiątych części złotego"
    wynik = _zaokr(x, rz)
    return (f"Wynik zakupów to {zl(x)} zł.",
            f"Zaokrąglij tę kwotę {slowo}.",
            liczba(wynik, True) + jedn("zł"))


def _jedn_km():
    x = _dz(random.randint(11, 99))
    return (f"Trasa biegu ma {liczba(x)} km.",
            "Ile to metrów?",
            liczba(x * 1000, True) + jedn("m"))


def _jedn_tony():
    x = _dz(random.randint(11, 99))
    return (f"Ciężarówka przewiozła {liczba(x)} t piasku.",
            "Ile to kilogramów?",
            liczba(x * 1000, True) + jedn("kg"))


def _jedn_dag():
    dag = random.randrange(10, 100, 5)
    kg = _dz(random.randint(2, 9))
    return (f"Pani kupiła {dag} dag sera i {liczba(kg)} kg szynki.",
            "Ile gramów wędlin kupiła razem?",
            liczba(dag * 10 + kg * 1000, True) + jedn("g"))


def _skala_plan():
    s = random.choice([50, 100, 200, 500])
    p = _dz(random.randint(11, 99))
    wynik = p * s / 100
    return (f"Plan pokoju jest narysowany w skali 1:{s}. Długość pokoju na planie wynosi {liczba(p)} cm.",
            "Ile metrów ma pokój w rzeczywistości?",
            liczba(wynik, True) + jedn("m"))


def _skala_mapa():
    s = random.choice([10000, 25000, 50000, 100000])
    p = random.randint(2, 20)
    km = D(p * s) / 100000
    return (f"Mapa jest narysowana w skali 1:{liczba(s)}. Odległość między dwiema miejscowościami na mapie wynosi {p} cm.",
            "Ile kilometrów dzieli te miejscowości w rzeczywistości?",
            liczba(km, True) + jedn("km"))


def _skala_na_mapie():
    s = random.choice([10000, 25000, 50000, 100000])
    p = random.randint(2, 20)
    km = D(p * s) / 100000
    return (f"Dwa miasta dzieli w rzeczywistości {liczba(km)} km. Mapa jest narysowana w skali 1:{liczba(s)}.",
            "Ile centymetrów wynosi odległość między tymi miastami na mapie?",
            f"{p}" + jedn("cm"))


def _czas_godz_min():
    m = random.choice([x for x in range(65, 240) if x % 60 != 0 and x % 5 == 0])
    return (f"Film trwa {m} minut.",
            "Ile to godzin i minut?",
            _gm_tex(m))


def _czas_na_minuty():
    g, m = random.randint(1, 4), random.randrange(5, 60, 5)
    return (f"Podróż pociągiem trwała {g} h {m} min.",
            "Ile minut trwała podróż?",
            f"{g * 60 + m}" + jedn("min"))


def _czas_sekundy():
    m, s = random.randint(1, 9), random.randint(5, 55)
    return (f"Pływak przepłynął dystans w czasie {m} min {s} s.",
            "Ile sekund trwało pływanie?",
            f"{m * 60 + s}" + jedn("s"))


def _oblicz_czas_koniec():
    start = random.randint(6, 16) * 60 + random.randrange(0, 60, 5)
    d = random.randint(1, 4) * 60 + random.randrange(5, 60, 5)
    return (f"Pociąg odjeżdża o {_zegar(start)}, a podróż trwa {d // 60} h {d % 60} min.",
            "O której godzinie pociąg przyjedzie na stację docelową?",
            f"\\text{{godzina {_zegar(start + d)}}}")


def _oblicz_czas_trwanie():
    start = random.randint(8, 18) * 60 + random.randrange(0, 60, 5)
    d = random.randint(1, 3) * 60 + random.randrange(5, 60, 5)
    return (f"Mecz rozpoczął się o {_zegar(start)} i zakończył o {_zegar(start + d)}.",
            "Ile godzin i minut trwał mecz?",
            _gm_tex(d))


def _oblicz_czas_poczatek():
    koniec = random.randint(18, 22) * 60 + random.randrange(0, 60, 5)
    d = random.randint(1, 2) * 60 + random.randrange(5, 60, 5)
    return (f"Koncert trwał {d // 60} h {d % 60} min i zakończył się o {_zegar(koniec)}.",
            "O której godzinie koncert się rozpoczął?",
            f"\\text{{godzina {_zegar(koniec - d)}}}")


# ===================== Prędkość, droga, czas =====================
def _kmh():
    return "\\text{ km/h}"


def _pr_oblicz():
    v = random.randrange(40, 121, 10)
    t = random.choice([2, 3, 4, 5])
    return (f"Samochód przejechał {v * t} km w ciągu {o(t, 'godziny', 'godzin', 'godzin')}.",
            "Z jaką średnią prędkością jechał samochód?",
            f"{v}" + _kmh())


def _pr_oblicz_minuty():
    v = random.randrange(8, 41, 4)
    t = random.choice([15, 30, 45, 90])
    s = Fraction(v * t, 60)
    return (f"Rowerzysta pokonał {s.numerator} km w czasie {t} minut.",
            "Z jaką średnią prędkością jechał rowerzysta (w kilometrach na godzinę)?",
            f"{v}" + _kmh())


def _droga_godz():
    v = random.randrange(40, 121, 10)
    t = random.choice([D("1.5"), D("2.5"), D(2), D(3), D(4), D("3.5")])
    return (f"Pociąg jedzie ze średnią prędkością {v} km/h przez {_ile(t, 'godzinę', 'godziny', 'godzin', 'godziny')}.",
            "Ile kilometrów przejedzie pociąg?",
            liczba(v * t, True) + jedn("km"))


def _droga_sekundy():
    v = random.randint(3, 9)
    t = random.randrange(20, 120, 10)
    return (f"Biegacz biegnie ze stałą prędkością {v} m/s przez {o(t, 'sekundę', 'sekundy', 'sekund')}.",
            "Ile metrów przebiegnie?",
            f"{v * t}" + jedn("m"))


def _czas_godz():
    v = random.randrange(40, 111, 10)
    t = random.choice([D("1.5"), D("2.5"), D(2), D(3), D(4), D("3.5")])
    return (f"Autobus jedzie ze stałą prędkością {v} km/h. Trasa ma {liczba(v * t)} km.",
            "Ile godzin zajmie przejazd?",
            liczba(t, True) + jedn("h"))


def _czas_plyn_sekundy():
    v = random.randint(2, 9)
    t = random.randrange(10, 100, 5)
    return (f"Pływak płynie z prędkością {v} m/s. Do pokonania ma {v * t} m.",
            "Ile sekund będzie płynął?",
            f"{t}" + jedn("s"))


def _zamiana_kmh_ms():
    kmh = random.choice([18, 36, 54, 72, 90, 108, 126])
    return (f"Samochód jedzie z prędkością {kmh} km/h.",
            "Ile to metrów na sekundę?",
            f"{kmh * 10 // 36}" + jedn("m/s"))


def _zamiana_ms_kmh():
    ms = random.choice([5, 10, 15, 20, 25, 30])
    return (f"Sprinter biegnie z prędkością {ms} m/s.",
            "Ile to kilometrów na godzinę?",
            f"{ms * 36 // 10}" + _kmh())


def _ruch_spotkanie():
    v1, v2 = random.randrange(40, 81, 10), random.randrange(40, 81, 10)
    t = random.randint(2, 5)
    return (f"Dwa samochody wyjechały jednocześnie naprzeciw siebie z miast odległych o {(v1 + v2) * t} km. "
            f"Jeden jedzie z prędkością {v1} km/h, a drugi {v2} km/h.",
            "Po ilu godzinach się spotkają?",
            f"{t}" + jedn("h"))


def _ruch_oddalanie():
    v1, v2 = random.randrange(4, 21, 2), random.randrange(4, 21, 2)
    t = random.randint(2, 6)
    return (f"Z tego samego miejsca w przeciwne strony wyruszyli dwaj rowerzyści: jeden z prędkością {v1} km/h, "
            f"a drugi {v2} km/h.",
            f"Jaka odległość będzie ich dzielić po {o(t, 'godzinie', 'godzinach', 'godzinach')}?",
            f"{(v1 + v2) * t}" + jedn("km"))


def _ruch_dwa_odcinki():
    v1, v2 = random.randrange(3, 9), random.randrange(3, 9)
    t1, t2 = random.randint(1, 4), random.randint(1, 4)
    return (f"Turysta szedł przez {o(t1, 'godzinę', 'godziny', 'godzin')} z prędkością {v1} km/h, a potem przez "
            f"{o(t2, 'godzinę', 'godziny', 'godzin')} z prędkością {v2} km/h.",
            "Ile kilometrów przeszedł w sumie?",
            f"{v1 * t1 + v2 * t2}" + jedn("km"))


def _ruch_srednia():
    while True:
        v1, v2 = random.randrange(20, 81, 10), random.randrange(20, 81, 10)
        t1, t2 = random.randint(1, 4), random.randint(1, 4)
        if (v1 * t1 + v2 * t2) % (t1 + t2) == 0 and v1 != v2:
            break
    return (f"Rowerzysta jechał przez {o(t1, 'godzinę', 'godziny', 'godzin')} z prędkością {v1} km/h, a potem przez "
            f"{o(t2, 'godzinę', 'godziny', 'godzin')} z prędkością {v2} km/h.",
            "Jaka była jego średnia prędkość na całej trasie?",
            f"{(v1 * t1 + v2 * t2) // (t1 + t2)}" + _kmh())


# ===================== Pola wielokątów =====================
def _pole_row_dzialka():
    a, h = random.randint(8, 40), random.randint(5, 30)
    return (f"Działka ma kształt równoległoboku o podstawie {a} m i wysokości {h} m.",
            "Jakie jest pole działki?",
            f"{a * h}" + jedn("m", 2))


def _pole_romb():
    while True:
        e, f = random.randint(4, 30), random.randint(4, 30)
        if e * f % 2 == 0:
            break
    return (f"Latawiec ma kształt rombu o przekątnych {e} cm i {f} cm.",
            "Ile centymetrów kwadratowych papieru zużyto na latawiec?",
            f"{e * f // 2}" + jedn("cm", 2))


def _pole_trojkat_zagon():
    while True:
        a, h = random.randint(6, 30), random.randint(5, 24)
        if a * h % 2 == 0:
            break
    return (f"Żagiel ma kształt trójkąta o podstawie {a} dm i wysokości {h} dm.",
            "Jakie jest pole żagla?",
            f"{a * h // 2}" + jedn("dm", 2))


def _pole_trojkat_prostokatny():
    while True:
        p, q = random.randint(3, 20), random.randint(3, 20)
        if p * q % 2 == 0:
            break
    return (f"Trójkątna chorągiewka ma przyprostokątne długości {p} cm i {q} cm.",
            "Jakie jest pole chorągiewki?",
            f"{p * q // 2}" + jedn("cm", 2))


def _pole_trapez():
    while True:
        a, b, h = random.randint(4, 20), random.randint(4, 20), random.randint(3, 14)
        if a != b and (a + b) * h % 2 == 0:
            break
    return (f"Działka ma kształt trapezu o podstawach {a} m i {b} m oraz wysokości {h} m.",
            "Jakie jest pole działki?",
            f"{(a + b) * h // 2}" + jedn("m", 2))


def _pole_trapez_dach():
    while True:
        a, b, h = random.randint(3, 12), random.randint(3, 12), random.randint(2, 9)
        if a != b and (a + b) * h % 2 == 0:
            break
    return (f"Ściana szczytowa domu ma kształt trapezu. Dolna podstawa ma {a + 4} m, górna {b} m, a wysokość {h} m.",
            "Jakie jest pole tej ściany?",
            f"{(a + 4 + b) * h // 2}" + jedn("m", 2))


def _brakujacy_prostokat():
    a, b = random.randint(4, 24), random.randint(4, 24)
    return (f"Pole prostokątnego boiska wynosi {a * b} m², a jedna z jego stron ma {a} m.",
            "Ile metrów ma druga strona boiska?",
            f"{b}" + jedn("m"))


def _brakujacy_trojkat():
    while True:
        a, h = random.randint(4, 20), random.randint(4, 20)
        if a * h % 2 == 0:
            break
    return (f"Pole trójkąta wynosi {a * h // 2} cm², a jego podstawa ma {a} cm.",
            "Ile centymetrów ma wysokość opuszczona na tę podstawę?",
            f"{h}" + jedn("cm"))


def _brakujacy_row():
    a, h = random.randint(4, 25), random.randint(3, 18)
    return (f"Pole równoległoboku wynosi {a * h} cm², a wysokość ma {h} cm.",
            "Ile centymetrów ma podstawa, na którą opuszczono tę wysokość?",
            f"{a}" + jedn("cm"))


def _zlozona_wyciecie():
    A, B = random.randint(8, 20), random.randint(8, 20)
    c, d = random.randint(2, A - 3), random.randint(2, B - 3)
    return (f"Podłoga ma kształt litery L: powstała z prostokąta {A} m na {B} m, z którego wycięto narożny prostokąt {c} m na {d} m.",
            "Jakie jest pole tej podłogi?",
            f"{A * B - c * d}" + jedn("m", 2))


def _zlozona_dom():
    while True:
        a, b, h = random.randint(4, 12), random.randint(3, 9), random.randint(2, 6)
        if a * h % 2 == 0:
            break
    return (f"Przód domku ma kształt prostokąta o bokach {a} m i {b} m z trójkątnym dachem o podstawie {a} m i wysokości {h} m.",
            "Jakie jest pole całego przodu domku (prostokąt razem z dachem)?",
            f"{a * b + a * h // 2}" + jedn("m", 2))


def _pole_jedn_ha():
    x = _dz(random.randint(11, 99))
    return (f"Pole uprawne ma powierzchnię {liczba(x)} ha.",
            "Ile to metrów kwadratowych?",
            liczba(x * 10000, True) + jedn("m", 2))


def _pole_jedn_ar():
    x = random.randint(3, 60)
    return (f"Działka ma powierzchnię {x} a.",
            "Ile to metrów kwadratowych?",
            f"{x * 100}" + jedn("m", 2))


def _pole_jedn_m_na_ar():
    x = random.randint(3, 60)
    return (f"Ogród ma powierzchnię {liczba(x * 100)} m².",
            "Ile to arów?",
            f"{x}" + jedn("a"))


# ===================== Procenty =====================
_PROC = [5, 10, 20, 25, 30, 40, 50, 60, 75, 80]


def _proc_ulamek_nieskracalny():
    p = random.choice([10, 20, 25, 30, 40, 50, 60, 75, 80])
    f = Fraction(p, 100)
    return (f"W klasie szóstej {p}% uczniów chodzi na zajęcia teatralne.",
            "Jaką część klasy stanowią uczniowie chodzący na zajęcia teatralne? Zapisz ułamek nieskracalny.",
            f"\\frac{{{f.numerator}}}{{{f.denominator}}}")


def _proc_ulamek_na_proc():
    m = random.choice([2, 4, 5, 10, 20, 25])
    l = random.randint(1, m - 1)
    return (f"Wypito {u(l, m)} zawartości butelki.",
            "Ile procent zawartości butelki wypito?",
            _pr(l * 100 // m))


def _jaki_proc_klasa():
    while True:
        n = random.choice([20, 25, 40, 50])
        p = random.choice(range(5, 96, 5))
        if p * n % 100 == 0:
            break
    m = p * n // 100
    return (f"W klasie jest {o(n, 'uczeń', 'uczniów', 'uczniów')}, a {m} z nich ma zwierzątko domowe.",
            "Jaki procent uczniów ma zwierzątko domowe?",
            _pr(p))


def _jaki_proc_wydatki():
    while True:
        n = random.choice([20, 40, 50, 80, 100, 200])
        p = random.choice(range(5, 96, 5))
        if p * n % 100 == 0:
            break
    m = p * n // 100
    return (f"Ola miała {n} zł. Wydała {m} zł.",
            "Jaki procent swoich pieniędzy wydała?",
            _pr(p))


def _proc_z_liczby_chlopcy():
    while True:
        n = random.choice([20, 25, 30, 40, 50, 60])
        p = random.choice(range(5, 96, 5))
        if p * n % 100 == 0:
            break
    return (f"Na obozie jest {o(n, 'dziecko', 'dzieci', 'dzieci')}. Chłopcy stanowią {p}% wszystkich uczestników.",
            "Ilu chłopców jest na obozie?",
            odp(p * n // 100, "chłopiec", "chłopców", "chłopców"))


def _proc_z_liczby_zaliczka():
    n = random.randint(4, 30) * 20
    p = random.choice([10, 15, 20, 25, 30, 40, 50])
    return (f"Wycieczka kosztuje {n} zł. Zaliczka wynosi {p}% ceny.",
            "Ile złotych wynosi zaliczka?",
            liczba(D(n * p) / 100, True) + jedn("zł"))


def _proc_z_liczby_gaz():
    while True:
        n = random.choice([200, 300, 400, 500, 600, 800])
        p = random.choice([12, 15, 18, 22, 35, 45, 60, 85])
        if n * p % 100 == 0:
            break
    return (f"W magazynie było {o(n, 'paczka', 'paczki', 'paczek')}. Wysłano {p}% wszystkich paczek.",
            "Ile paczek wysłano?",
            odp(n * p // 100, "paczka", "paczki", "paczek"))


def _proc_calosc_uczniowie():
    while True:
        n = random.choice([20, 25, 30, 40, 50, 60])
        p = random.choice([10, 20, 25, 40, 50, 60, 75, 80])
        if p * n % 100 == 0:
            break
    m = p * n // 100
    return (f"{o(m, 'uczeń', 'uczniów', 'uczniów')} to {p}% wszystkich uczniów klasy.",
            "Ilu uczniów jest w klasie?",
            odp(n, "uczeń", "uczniów", "uczniów"))


def _proc_calosc_cena():
    n = random.randint(4, 30) * 20
    p = random.choice([10, 20, 25, 40, 50, 60, 75, 80])
    m = D(n * p) / 100
    return (f"{p}% ceny roweru to {zl(m)} zł.",
            "Ile kosztuje rower?",
            f"{n}" + jedn("zł"))


def _obnizka():
    n = random.randint(5, 40) * 20
    p = random.choice([10, 20, 25, 30, 40, 50])
    return (f"Kurtka kosztowała {n} zł. Cenę obniżono o {p}%.",
            "Ile złotych kosztuje kurtka po obniżce?",
            liczba(D(n) - D(n * p) / 100, True) + jedn("zł"))


def _podwyzka():
    n = random.randint(5, 40) * 20
    p = random.choice([10, 20, 25, 30, 50])
    return (f"Bilet miesięczny kosztował {n} zł. Cenę podwyższono o {p}%.",
            "Ile złotych kosztuje bilet po podwyżce?",
            liczba(D(n) + D(n * p) / 100, True) + jedn("zł"))


def _obnizka_przed():
    n = random.randint(5, 40) * 20
    p = random.choice([10, 20, 25, 40, 50])
    po = D(n) - D(n * p) / 100
    return (f"Po obniżce ceny o {p}% plecak kosztuje {zl(po)} zł.",
            "Ile złotych kosztował plecak przed obniżką?",
            f"{n}" + jedn("zł"))


def _proc_zad_dojazd():
    while True:
        n = random.choice([200, 300, 400, 500, 600])
        p1, p2 = random.choice(range(10, 61, 5)), random.choice(range(10, 41, 5))
        if p1 + p2 < 95:
            break
    reszta = n - n * p1 // 100 - n * p2 // 100
    return (f"W szkole uczy się {o(n, 'uczeń', 'uczniów', 'uczniów')}. Autobusem dojeżdża {p1}% uczniów, a rowerem {p2}%. Pozostali przychodzą pieszo.",
            "Ilu uczniów przychodzi do szkoły pieszo?",
            odp(reszta, "uczeń", "uczniów", "uczniów"))


def _proc_zad_dziewczynki():
    while True:
        n = random.choice([20, 40, 60, 80, 100, 120])
        p = random.choice(range(5, 96, 5))
        if p * n % 100 == 0:
            break
    return (f"Na koloniach było {o(n, 'dziecko', 'dzieci', 'dzieci')}. Chłopcy stanowili {p}% wszystkich dzieci.",
            "Ile było dziewczynek?",
            odp(n - p * n // 100, "dziewczynka", "dziewczynki", "dziewczynek"))


# ===================== Liczby dodatnie i liczby ujemne =====================
def _uj_porownaj_temp():
    a, b = random.sample(range(-15, 6), 2)
    return (f"W Gdańsku było {_temp(a)}, a w Zakopanem {_temp(b)}.",
            "Gdzie było chłodniej?",
            "\\text{" + ("w Gdańsku" if a < b else "w Zakopanem") + "}")


def _uj_porownaj_nurek():
    a, b = random.sample(range(-30, -2), 2)
    return (f"Pierwszy nurek znajduje się na poziomie {a} m, a drugi na poziomie {b} m (poziom morza to 0 m).",
            "Który nurek jest głębiej?",
            "\\text{" + ("pierwszy" if a < b else "drugi") + "}")


def _uj_porzadek():
    a, b, c = random.sample(range(-12, 8), 3)
    s = sorted([a, b, c])
    return (f"Temperatury w trzech dniach wynosiły: {_temp(a)}, {_temp(b)} i {_temp(c)}.",
            "Ułóż te temperatury od najniższej do najwyższej.",
            f"{_tl(s[0])} < {_tl(s[1])} < {_tl(s[2])}")


def _uj_odleglosc_windy():
    a = random.randint(2, 6)
    return (f"Parking podziemny ma poziomy oznaczone liczbami ujemnymi. Samochód stoi na poziomie -{a}, a parter to poziom 0.",
            "O ile pięter samochód jest pod parterem?",
            f"{a}")


def _uj_dlug():
    a = random.randint(10, 90)
    return (f"Na koncie Oli jest -{a} zł, czyli konto jest zadłużone.",
            "Ile złotych Ola jest winna bankowi?",
            f"{a}" + jedn("zł"))


def _uj_dodaj_wzrost():
    a, d = random.randint(-9, -1), random.randint(2, 12)
    return (f"Rano temperatura wynosiła {_temp(a)}, a do południa wzrosła o {d}°C.",
            "Ile wynosiła temperatura w południe?",
            _tl(a + d))


def _uj_odejmij_spadek():
    a, d = random.randint(0, 8), random.randint(3, 14)
    return (f"W południe temperatura wynosiła {_temp(a)}, a w nocy spadła o {d}°C.",
            "Ile wynosiła temperatura w nocy?",
            _tl(a - d))


def _uj_konto():
    a, w = random.randint(10, 60), random.randint(20, 120)
    return (f"Na koncie było -{a} zł. Wpłacono {w} zł.",
            "Ile złotych jest teraz na koncie?",
            f"{w - a}" + jedn("zł"))


def _uj_roznica_temp():
    a, b = random.randint(-12, -1), random.randint(2, 12)
    return (f"Rano było {_temp(a)}, a po południu {_temp(b)}.",
            "O ile stopni wzrosła temperatura?",
            f"{b - a}" + jedn("°C"))


def _uj_mnoz_spadek():
    d, t = random.randint(2, 5), random.randint(3, 8)
    return (f"Temperatura spadała co godzinę o {d}°C przez {o(t, 'godzinę', 'godziny', 'godzin')}.",
            "O ile stopni zmieniła się temperatura? Zapisz wynik jako liczbę ujemną.",
            _tl(-d * t))


def _uj_dziel_spadek():
    d, t = random.randint(2, 5), random.randint(3, 8)
    return (f"W ciągu {o(t, 'godziny', 'godzin', 'godzin')} temperatura spadła o {d * t}°C.",
            "O ile stopni średnio zmieniała się temperatura w ciągu jednej godziny? Zapisz wynik jako liczbę ujemną.",
            _tl(-d))


def _uj_nurek():
    d, t = random.randint(2, 6), random.randint(3, 9)
    return (f"Nurek schodzi pod wodę z prędkością {d} m na minutę. Rozpoczął nurkowanie na poziomie 0 m i nurkuje {o(t, 'minutę', 'minuty', 'minut')}.",
            "Na jakim poziomie się znajdzie? Zapisz wynik jako liczbę ujemną.",
            f"{-d * t}" + jedn("m"))


def _uj_kolejnosc_konto():
    a, b, c, d, e = random.randint(10, 40), random.randint(2, 5), random.randint(10, 30), random.randint(2, 4), random.randint(8, 20)
    return (f"Na koncie było -{a} zł. Wpłacono {b} razy po {c} zł i wydano {d} razy po {e} zł.",
            "Ile złotych jest teraz na koncie?",
            f"{-a + b * c - d * e}" + jedn("zł"))


def _uj_kolejnosc_temp():
    a, b, c, d = random.randint(-9, -2), random.randint(2, 4), random.randint(2, 4), random.randint(2, 8)
    return (f"Rano było {_temp(a)}. Przez {b} godziny temperatura rosła co godzinę o {c}°C, a potem spadła o {d}°C.",
            "Jaka jest temperatura po tych zmianach?",
            _tl(a + b * c - d))


def _uj_amplituda():
    a, b = random.randint(-14, -2), random.randint(2, 12)
    return (f"Najniższa temperatura w ciągu doby wynosiła {_temp(a)}, a najwyższa {_temp(b)}.",
            "Jaka była różnica między najwyższą a najniższą temperaturą?",
            f"{b - a}" + jedn("°C"))


def _uj_srednia_dwie():
    while True:
        a, b = random.randint(-14, 8), random.randint(-14, 8)
        if (a + b) % 2 == 0 and a != b:
            break
    return (f"W nocy temperatura wynosiła {_temp(a)}, a w południe {_temp(b)}.",
            "Jaka jest średnia z tych dwóch temperatur?",
            _tl((a + b) // 2))


def _uj_srednia_trzy():
    while True:
        a, b, c = random.randint(-12, 6), random.randint(-12, 6), random.randint(-12, 6)
        if (a + b + c) % 3 == 0 and len({a, b, c}) == 3:
            break
    return (f"W trzech kolejnych dniach temperatura wynosiła {_temp(a)}, {_temp(b)} i {_temp(c)}.",
            "Jaka była średnia temperatura z tych trzech dni?",
            _tl((a + b + c) // 3))


# ===================== Wyrażenia algebraiczne i równania =====================
def _wyr_wiecej():
    d = random.randint(2, 20)
    return (f"Ania ma x złotych, a Kasia ma o {d} zł więcej.",
            "Zapisz za pomocą wyrażenia algebraicznego, ile złotych ma Kasia.",
            f"x+{d}")


def _wyr_zeszyty():
    k, c = random.randint(2, 8), random.randint(2, 9)
    return (f"Jeden zeszyt kosztuje x zł. Kupiono {o(k, 'zeszyt', 'zeszyty', 'zeszytów')} i jeden długopis za {c} zł.",
            "Zapisz za pomocą wyrażenia algebraicznego, ile złotych zapłacono za zakupy.",
            f"{k}x+{c}")


def _wyr_wiek():
    k, l = random.randint(2, 5), random.randint(2, 10)
    return (f"Tomek ma n lat, a jego tata jest {k} razy starszy.",
            f"Zapisz za pomocą wyrażenia algebraicznego, ile lat będzie miał tata za {l} lat.",
            f"{k}n+{l}")


def _wart_wycieczka():
    k, c, n = random.randint(10, 30), random.randint(20, 80), random.randint(5, 30)
    return (f"Koszt wycieczki klasowej wyraża się wzorem {k}n + {c} zł, gdzie n to liczba uczestników.",
            f"Oblicz koszt wycieczki dla n = {n}.",
            f"{k * n + c}" + jedn("zł"))


def _wart_pole():
    a, b = random.randint(3, 20), random.randint(3, 20)
    return (f"Pole prostokąta o bokach a i b obliczamy ze wzoru a · b. W ogrodzie a = {a} m, b = {b} m.",
            "Oblicz pole ogrodu.",
            f"{a * b}" + jedn("m", 2))


def _wart_droga():
    v, t = random.randint(3, 15), random.randint(2, 9)
    return (f"Drogę obliczamy ze wzoru: droga = prędkość · czas. Rowerzysta jedzie z prędkością {v} km/h przez {t} h.",
            "Oblicz drogę.",
            f"{v * t}" + jedn("km"))


def _upr_trojkat():
    a, c = random.randint(1, 8), random.randint(2, 9)
    return (f"Boki trójkąta mają długości: x, x + {a} i 2x + {c} (w centymetrach).",
            "Zapisz obwód tego trójkąta w najprostszej postaci.",
            f"{4}x+{a + c}")


def _upr_prostokat():
    k, c = random.randint(2, 5), random.randint(1, 6)
    return (f"Prostokąt ma boki długości {k}x i {k - 1}x + {c} (w centymetrach).",
            "Zapisz obwód tego prostokąta w najprostszej postaci.",
            f"{2 * (2 * k - 1)}x+{2 * c}")


def _spelnia_czy_tak():
    x0, a = random.randint(3, 20), random.randint(2, 15)
    c = random.choice([x0, x0 + random.randint(1, 4), x0 - random.randint(1, 2)])
    nie = c != x0
    return (f"Do pewnej liczby dodano {a} i otrzymano {x0 + a}.",
            f"Czy liczba {c} jest tą liczbą? Odpowiedz „tak” lub „nie”.",
            "\\text{" + ("nie" if nie else "tak") + "}")


def _spelnia_ktora():
    x0, a, b = random.randint(3, 12), random.randint(2, 5), random.randint(1, 9)
    kand = {x0}
    while len(kand) < 3:
        kand.add(random.randint(2, 15))
    kand = sorted(kand)
    return (f"Równanie {a}x + {b} = {a * x0 + b}.",
            "Która z liczb " + ", ".join(str(k) for k in kand[:-1]) + " i " + str(kand[-1]) + " spełnia to równanie?",
            f"{x0}")


def _row_pomyslalem():
    x, a, b = random.randint(2, 15), random.randint(2, 6), random.randint(1, 20)
    return (f"Pomyślałem liczbę, pomnożyłem ją przez {a} i dodałem {b}. Otrzymałem {a * x + b}.",
            "Jaką liczbę pomyślałem?",
            f"{x}")


def _row_pomyslalem_odejmij():
    x, a, b = random.randint(2, 15), random.randint(2, 6), random.randint(1, 20)
    while a * x - b <= 0:
        b = random.randint(1, 20)
    return (f"Pomyślałem liczbę, pomnożyłem ją przez {a} i odjąłem {b}. Otrzymałem {a * x - b}.",
            "Jaką liczbę pomyślałem?",
            f"{x}")


def _row_kasia():
    x, d = random.randint(10, 60), random.randint(3, 20)
    ona, on = losuj_imie_zenskie(), losuj_imie_meskie()
    return (f"{on} ma o {d} zł więcej niż {ona}. Razem mają {2 * x + d} zł.",
            f"Ile złotych ma {ona}?",
            f"{x}" + jedn("zł"))


def _row_obwod_prostokat():
    x, d = random.randint(4, 30), random.randint(2, 9)
    return (f"Obwód prostokąta wynosi {2 * (2 * x + d)} cm, a jeden jego bok jest o {d} cm dłuższy od drugiego.",
            "Ile centymetrów ma krótszy bok?",
            f"{x}" + jedn("cm"))


def _row_zeszyty():
    x, k, c = random.randint(3, 12), random.randint(2, 6), random.randint(2, 9)
    return (f"Za {k} jednakowe zeszyty i długopis za {c} zł zapłacono {k * x + c} zł.",
            "Ile kosztuje jeden zeszyt?",
            f"{x}" + jedn("zł"))


# ===================== Figury przestrzenne =====================
_N_KAT = {3: "trójkąt", 4: "czworokąt", 5: "pięciokąt", 6: "sześciokąt", 8: "ośmiokąt"}


def _elem_graniastoslup():
    n = random.choice(list(_N_KAT))
    co = random.choice(["wierzchołków", "krawędzi", "ścian"])
    w = {"wierzchołków": 2 * n, "krawędzi": 3 * n, "ścian": n + 2}[co]
    return (f"Graniastosłup ma w podstawie {_N_KAT[n]}.",
            f"Ile ma {co}?",
            f"{w}")


def _elem_ostroslup():
    n = random.choice(list(_N_KAT))
    co = random.choice(["wierzchołków", "krawędzi", "ścian"])
    w = {"wierzchołków": n + 1, "krawędzi": 2 * n, "ścian": n + 1}[co]
    return (f"Ostrosłup ma w podstawie {_N_KAT[n]}.",
            f"Ile ma {co}?",
            f"{w}")


def _krawedzie_prostopadloscian():
    a, b, c = random.randint(2, 15), random.randint(2, 15), random.randint(2, 15)
    return (f"Z drutu robimy model prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm (same krawędzie).",
            "Ile centymetrów drutu potrzeba?",
            f"{4 * (a + b + c)}" + jedn("cm"))


def _krawedzie_trojkatny():
    a, h = random.randint(2, 12), random.randint(3, 20)
    return (f"Model graniastosłupa prawidłowego trójkątnego ma w podstawie trójkąt równoboczny o boku {a} cm. Wysokość graniastosłupa wynosi {h} cm. Model zrobiono z samych krawędzi.",
            "Ile centymetrów drutu potrzeba?",
            f"{6 * a + 3 * h}" + jedn("cm"))


def _krawedzie_ostroslup():
    a, b = random.randint(2, 12), random.randint(4, 20)
    return (f"Model ostrosłupa prawidłowego czworokątnego ma krawędź podstawy {a} cm i krawędź boczną {b} cm. Model zrobiono z samych krawędzi.",
            "Ile centymetrów drutu potrzeba?",
            f"{4 * a + 4 * b}" + jedn("cm"))


def _pp_pudelko():
    a, b, c = random.randint(3, 20), random.randint(3, 20), random.randint(3, 20)
    return (f"Pudełko ma kształt prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm. Oklejamy je papierem ze wszystkich stron.",
            "Ile centymetrów kwadratowych papieru potrzeba?",
            f"{2 * (a * b + b * c + a * c)}" + jedn("cm", 2))


def _pp_szescian():
    a = random.randint(2, 15)
    return (f"Kostka do gry ma kształt sześcianu o krawędzi {a} dm. Malujemy całą jej powierzchnię.",
            "Jakie jest pole malowanej powierzchni?",
            f"{6 * a * a}" + jedn("dm", 2))


def _pp_basen():
    a, b, c = random.randint(5, 20), random.randint(4, 12), random.randint(1, 3)
    return (f"Basen ma kształt prostopadłościanu bez górnej ściany: długość {a} m, szerokość {b} m, głębokość {c} m. Dno i ściany wykładamy płytkami.",
            "Ile metrów kwadratowych płytek potrzeba?",
            f"{a * b + 2 * a * c + 2 * b * c}" + jedn("m", 2))


def _obj_akwarium():
    a, b, c = random.randint(20, 80), random.randint(20, 50), random.randint(20, 50)
    return (f"Akwarium ma kształt prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm.",
            "Jaka jest objętość akwarium w centymetrach sześciennych?",
            f"{liczba(a * b * c, True)}" + jedn("cm", 3))


def _obj_lod():
    a = random.randint(2, 15)
    return (f"Kostka lodu ma kształt sześcianu o krawędzi {a} cm.",
            "Jaka jest objętość kostki lodu?",
            f"{a ** 3}" + jedn("cm", 3))


def _obj_basen():
    a, b, c = random.randint(8, 25), random.randint(4, 12), random.randint(2, 4)
    return (f"Basen ma długość {a} m, szerokość {b} m i głębokość {c} m.",
            "Ile metrów sześciennych wody zmieści się w basenie?",
            f"{a * b * c}" + jedn("m", 3))


def _jobj_m3_l():
    x = _dz(random.randint(11, 99))
    return (f"Zbiornik na deszczówkę ma pojemność {liczba(x)} m³.",
            "Ile to litrów?",
            liczba(x * 1000, True) + jedn("l"))


def _jobj_cm3_l():
    x = random.randint(2, 30) * 250
    return (f"Butelka ma pojemność {liczba(x)} cm³.",
            "Ile to litrów?",
            liczba(D(x) / 1000, True) + jedn("l"))


def _jobj_dm3_cm3():
    x = _dz(random.randint(11, 99))
    return (f"Pudełko ma objętość {liczba(x)} dm³.",
            "Ile to centymetrów sześciennych?",
            liczba(x * 1000, True) + jedn("cm", 3))


def _obj_gr_pole():
    p, h = random.randint(5, 60), random.randint(3, 20)
    return (f"Pole podstawy graniastosłupa wynosi {p} cm², a jego wysokość {h} cm.",
            "Jaka jest objętość tego graniastosłupa?",
            f"{p * h}" + jedn("cm", 3))


def _obj_gr_namiot():
    while True:
        a, h, H = random.randint(2, 6), random.randint(2, 5), random.randint(2, 8)
        if a * h % 2 == 0:
            break
    return (f"Namiot ma kształt graniastosłupa, którego podstawą jest trójkąt o podstawie {a} m i wysokości {h} m. Długość namiotu wynosi {H} m.",
            "Jaką objętość ma namiot?",
            f"{a * h // 2 * H}" + jedn("m", 3))


def _pc_gr_trojkatny():
    k, H = random.randint(1, 4), random.randint(3, 12)
    return (f"Podstawą graniastosłupa jest trójkąt prostokątny o bokach {3 * k} cm, {4 * k} cm i {5 * k} cm. Wysokość graniastosłupa wynosi {H} cm.",
            "Jakie jest pole powierzchni całkowitej tego graniastosłupa?",
            f"{2 * (6 * k * k) + 12 * k * H}" + jedn("cm", 2))


def _pc_gr_czworokatny():
    a, H = random.randint(2, 12), random.randint(3, 15)
    return (f"Graniastosłup prawidłowy czworokątny ma krawędź podstawy {a} cm i wysokość {H} cm.",
            "Jakie jest pole powierzchni całkowitej tego graniastosłupa?",
            f"{2 * a * a + 4 * a * H}" + jedn("cm", 2))


def _zad_obj_litry():
    a, b, c = random.randrange(20, 61, 10), random.randrange(20, 51, 10), random.randrange(20, 41, 5)
    return (f"Akwarium ma kształt prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm. Napełniono je wodą do pełna.",
            "Ile litrów wody zmieściło się w akwarium? (1 l = 1000 cm³)",
            liczba(D(a * b * c) / 1000, True) + jedn("l"))


def _zad_obj_poziom():
    a, b, h = random.randrange(20, 61, 10), random.randrange(20, 51, 10), random.randrange(10, 41, 10)
    V = D(a * b * h) / 1000
    return (f"Dno akwarium ma wymiary {a} cm na {b} cm. Wlano do niego {liczba(V)} l wody (1 l = 1000 cm³).",
            "Na jaką wysokość sięga woda?",
            f"{h}" + jedn("cm"))


def _zad_obj_basen():
    a, b = random.randint(8, 25), random.randint(4, 12)
    c = random.choice([D("1.5"), D("2.5"), D(2), D(3)])
    return (f"Basen ma {a} m długości i {b} m szerokości. Napełniono go wodą do głębokości {liczba(c)} m.",
            "Ile metrów sześciennych wody jest w basenie?",
            liczba(a * b * c, True) + jedn("m", 3))


# ===================== Rejestr =====================
def _f(temat, *warianty):
    return fabryka(temat, list(warianty))


TEKSTOWE = {
    # Liczby naturalne i ułamki dziesiętne
    "Rachunki pamięciowe na liczbach naturalnych": _f("Rachunki pamięciowe na liczbach naturalnych", _nat_sklep, _nat_licznik),
    "Dodawanie i odejmowanie ułamków dziesiętnych": _f("Dodawanie i odejmowanie ułamków dziesiętnych", _dz_dodaj_zakupy, _dz_dodaj_dlugosc, _dz_dodaj_masa),
    "Mnożenie ułamków dziesiętnych": _f("Mnożenie ułamków dziesiętnych", _dz_mnoz_cena, _dz_mnoz_rura),
    "Dzielenie ułamków dziesiętnych": _f("Dzielenie ułamków dziesiętnych", _dz_dziel_wstazka, _dz_dziel_cena, _dz_dziel_butelki),
    "Mnożenie i dzielenie przez 10, 100, 1000": _f("Mnożenie i dzielenie przez 10, 100, 1000", _dz10_mnoz, _dz10_dziel),
    "Zamiana ułamków zwykłych i dziesiętnych": _f("Zamiana ułamków zwykłych i dziesiętnych", _zamiana_na_dz, _zamiana_na_zwykly),
    "Porównywanie ułamków zwykłych i dziesiętnych": _f("Porównywanie ułamków zwykłych i dziesiętnych", _porownaj_dz_dlugosc, _porownaj_dz_sok),
    "Ułamek z liczby": _f("Ułamek z liczby", _ulamek_z_liczby_uczniowie, _ulamek_z_liczby_zaliczka),
    # Figury na płaszczyźnie
    "Kąty przyległe i wierzchołkowe": _f("Kąty przyległe i wierzchołkowe", _kat_wierzcholkowy, _kat_przylegly),
    "Suma kątów w trójkącie": _f("Suma kątów w trójkącie", _trojkat_dwa_katy, _trojkat_o_ile_wiekszy),
    "Rodzaje trójkątów": _f("Rodzaje trójkątów", _rodzaj_trojkata_boki, _rodzaj_trojkata_katy),
    "Trójkąt równoramienny": _f("Trójkąt równoramienny", _row_obwod, _row_przy_podstawie, _row_przy_wierzcholku),
    "Suma kątów w czworokącie": _f("Suma kątów w czworokącie", _czworokat_trzy_katy, _czworokat_dwa_proste),
    "Kąty w równoległoboku": _f("Kąty w równoległoboku", _row_kat_sasiedni, _row_pozostale),
    "Promień i średnica okręgu": _f("Promień i średnica okręgu", _okrag_promien, _okrag_srednica, _okrag_monety),
    "Obwody wielokątów": _f("Obwody wielokątów", _obwod_dzialka, _obwod_foremny, _obwod_bok_foremny),
    # Liczby na co dzień
    "Zaokrąglanie liczb": _f("Zaokrąglanie liczb", _zaokr_kibice, _zaokr_cena),
    "Jednostki długości i masy": _f("Jednostki długości i masy", _jedn_km, _jedn_tony, _jedn_dag),
    "Skala na planach i mapach": _f("Skala na planach i mapach", _skala_plan, _skala_mapa, _skala_na_mapie),
    "Jednostki czasu": _f("Jednostki czasu", _czas_godz_min, _czas_na_minuty, _czas_sekundy),
    "Obliczenia czasowe": _f("Obliczenia czasowe", _oblicz_czas_koniec, _oblicz_czas_trwanie, _oblicz_czas_poczatek),
    # Prędkość, droga, czas
    "Obliczanie prędkości": _f("Obliczanie prędkości", _pr_oblicz, _pr_oblicz_minuty),
    "Obliczanie drogi": _f("Obliczanie drogi", _droga_godz, _droga_sekundy),
    "Obliczanie czasu": _f("Obliczanie czasu", _czas_godz, _czas_plyn_sekundy),
    "Zamiana jednostek prędkości": _f("Zamiana jednostek prędkości", _zamiana_kmh_ms, _zamiana_ms_kmh),
    "Zadania o ruchu": _f("Zadania o ruchu", _ruch_spotkanie, _ruch_oddalanie, _ruch_dwa_odcinki, _ruch_srednia),
    # Pola wielokątów
    "Pole równoległoboku i rombu": _f("Pole równoległoboku i rombu", _pole_row_dzialka, _pole_romb),
    "Pole trójkąta": _f("Pole trójkąta", _pole_trojkat_zagon, _pole_trojkat_prostokatny),
    "Pole trapezu": _f("Pole trapezu", _pole_trapez, _pole_trapez_dach),
    "Brakujący wymiar figury": _f("Brakujący wymiar figury", _brakujacy_prostokat, _brakujacy_trojkat, _brakujacy_row),
    "Pole figury złożonej": _f("Pole figury złożonej", _zlozona_wyciecie, _zlozona_dom),
    "Jednostki pola": _f("Jednostki pola", _pole_jedn_ha, _pole_jedn_ar, _pole_jedn_m_na_ar),
    # Procenty
    "Procenty i ułamki": _f("Procenty i ułamki", _proc_ulamek_nieskracalny, _proc_ulamek_na_proc),
    "Jaki to procent?": _f("Jaki to procent?", _jaki_proc_klasa, _jaki_proc_wydatki),
    "Obliczanie procentu liczby": _f("Obliczanie procentu liczby", _proc_z_liczby_chlopcy, _proc_z_liczby_zaliczka, _proc_z_liczby_gaz),
    "Obliczanie liczby, gdy dany jest jej procent": _f("Obliczanie liczby, gdy dany jest jej procent", _proc_calosc_uczniowie, _proc_calosc_cena),
    "Obniżki i podwyżki": _f("Obniżki i podwyżki", _obnizka, _podwyzka, _obnizka_przed),
    "Zadania z procentami": _f("Zadania z procentami", _proc_zad_dojazd, _proc_zad_dziewczynki),
    # Liczby dodatnie i liczby ujemne
    "Porównywanie liczb dodatnich i ujemnych": _f("Porównywanie liczb dodatnich i ujemnych", _uj_porownaj_temp, _uj_porownaj_nurek, _uj_porzadek),
    "Liczby przeciwne i wartość bezwzględna": _f("Liczby przeciwne i wartość bezwzględna", _uj_odleglosc_windy, _uj_dlug),
    "Dodawanie i odejmowanie liczb dodatnich i ujemnych": _f("Dodawanie i odejmowanie liczb dodatnich i ujemnych", _uj_dodaj_wzrost, _uj_odejmij_spadek, _uj_konto, _uj_roznica_temp),
    "Mnożenie i dzielenie liczb dodatnich i ujemnych": _f("Mnożenie i dzielenie liczb dodatnich i ujemnych", _uj_mnoz_spadek, _uj_dziel_spadek, _uj_nurek),
    "Kolejność działań na liczbach dodatnich i ujemnych": _f("Kolejność działań na liczbach dodatnich i ujemnych", _uj_kolejnosc_konto, _uj_kolejnosc_temp),
    "Zadania o temperaturze": _f("Zadania o temperaturze", _uj_amplituda, _uj_srednia_dwie, _uj_srednia_trzy),
    # Wyrażenia algebraiczne i równania
    "Zapisywanie wyrażeń algebraicznych": _f("Zapisywanie wyrażeń algebraicznych", _wyr_wiecej, _wyr_zeszyty, _wyr_wiek),
    "Obliczanie wartości wyrażeń algebraicznych": _f("Obliczanie wartości wyrażeń algebraicznych", _wart_wycieczka, _wart_pole, _wart_droga),
    "Upraszczanie wyrażeń algebraicznych": _f("Upraszczanie wyrażeń algebraicznych", _upr_trojkat, _upr_prostokat),
    "Liczba spełniająca równanie": _f("Liczba spełniająca równanie", _spelnia_czy_tak, _spelnia_ktora),
    "Rozwiązywanie równań": _f("Rozwiązywanie równań", _row_pomyslalem, _row_pomyslalem_odejmij),
    "Równania z treści zadania": _f("Równania z treści zadania", _row_kasia, _row_obwod_prostokat, _row_zeszyty),
    # Figury przestrzenne
    "Elementy graniastosłupów i ostrosłupów": _f("Elementy graniastosłupów i ostrosłupów", _elem_graniastoslup, _elem_ostroslup),
    "Suma długości krawędzi": _f("Suma długości krawędzi", _krawedzie_prostopadloscian, _krawedzie_trojkatny, _krawedzie_ostroslup),
    "Pole powierzchni prostopadłościanu i sześcianu": _f("Pole powierzchni prostopadłościanu i sześcianu", _pp_pudelko, _pp_szescian, _pp_basen),
    "Objętość prostopadłościanu i sześcianu": _f("Objętość prostopadłościanu i sześcianu", _obj_akwarium, _obj_lod, _obj_basen),
    "Jednostki objętości": _f("Jednostki objętości", _jobj_m3_l, _jobj_cm3_l, _jobj_dm3_cm3),
    "Objętość graniastosłupa": _f("Objętość graniastosłupa", _obj_gr_pole, _obj_gr_namiot),
    "Pole powierzchni graniastosłupa": _f("Pole powierzchni graniastosłupa", _pc_gr_trojkatny, _pc_gr_czworokatny),
    "Zadania o objętości": _f("Zadania o objętości", _zad_obj_litry, _zad_obj_poziom, _zad_obj_basen),
}

# Dział „Ułamki zwykłe (powtórzenie z klasy 5)” — te same zadania co w klasie 5
TEKSTOWE_ULAMKI_ZWYKLE = dict(_kl5.TEKSTOWE)
# Tematy o tych samych nazwach w dwóch działach klasy 6 („Ułamek jako dzielenie” itp. są tylko w ułamkach zwykłych)
TEKSTOWE.update({t: f for t, f in _kl5.TEKSTOWE.items() if t not in TEKSTOWE})
