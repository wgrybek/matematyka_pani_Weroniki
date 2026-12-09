"""Zadania tekstowe dla przełącznika „Zadania tekstowe” — klasa 4 (wszystkie działy, gdzie to ma sens).

TEKSTOWE = {temat: funkcja(uzyte=None)} — ten sam temat, co w generatorach działu.
Siedem tematów z działu „Liczby i działania” ma własne, wcześniej napisane zadania tekstowe —
są tu tylko podpięte.
"""
import random
from decimal import Decimal
from fractions import Fraction

from tekstowe import fabryka, forma, o, u, mieszana, ulamek_tex, jedn, liczba, zl, odp, losuj_imie_zenskie, losuj_imie_meskie

from . import liczby_i_dzialania as _lid
from . import systemy_zapisywania_liczb as _sys


def _imie_para():
    return losuj_imie_zenskie(), losuj_imie_meskie()


# ---------- Liczby i działania: Rachunki pamięciowe
def _pamiec_zakupy():
    a = random.randint(50, 99)
    b, c = random.randint(8, 30), random.randint(8, 30)
    ona = losuj_imie_zenskie()
    return (f"{ona} miała {a} zł. Kupiła ołówek za {b} zł i gumkę za {c} zł.",
            "Ile złotych jej zostało?",
            f"{a - b - c}" + jedn("zł"))


def _pamiec_autobus():
    a = random.randint(30, 60)
    b, c = random.randint(5, 20), random.randint(5, 20)
    return (f"W autobusie było {o(a, 'osoba', 'osoby', 'osób')}. Na przystanku wysiadło {o(b, 'osoba', 'osoby', 'osób')}, "
            f"a wsiadło {o(c, 'osoba', 'osoby', 'osób')}.",
            "Ile osób jest teraz w autobusie?",
            odp(a - b + c, "osoba", "osoby", "osób"))


def _pamiec_naklejki():
    a, b = random.randint(20, 80), random.randint(5, 30)
    on = losuj_imie_meskie()
    return (f"{on} ma {o(a, 'naklejkę', 'naklejki', 'naklejek')}, a jego siostra o {b} więcej.",
            "Ile naklejek mają razem?",
            odp(a + a + b, "naklejka", "naklejki", "naklejek"))


# ---------- Liczby i działania: Mnożenie i dzielenie przez 10, 100, 1000
def _mnoz_paczki():
    k = random.choice([10, 100, 1000])
    n = random.randint(2, 99)
    return (f"W jednej paczce jest {o(k, 'kartka', 'kartki', 'kartek')}.",
            f"Ile kartek jest w {n} takich paczkach?",
            odp(n * k, "kartka", "kartki", "kartek"))


def _dziel_paczki():
    k = random.choice([10, 100, 1000])
    n = random.randint(2, 99)
    return (f"W magazynie jest {o(n * k, 'kartka', 'kartki', 'kartek')}. Pakujemy je po {k} w jednej paczce.",
            "Ile takich paczek otrzymamy?",
            odp(n, "paczka", "paczki", "paczek"))


# ---------- Systemy zapisywania liczb: Porównywanie liczb naturalnych
def _porownaj_miasta():
    a = random.randint(12000, 98000)
    b = random.randint(12000, 98000)
    while a == b:
        b = random.randint(12000, 98000)
    return (f"W miejscowości Lipki mieszka {o(a, 'osoba', 'osoby', 'osób')}, a w miejscowości Brzozy {o(b, 'osoba', 'osoby', 'osób')}.",
            "W której miejscowości mieszka więcej osób?",
            "\\text{w miejscowości " + ("Lipki" if a > b else "Brzozy") + "}")


def _porownaj_ceny():
    a = random.randint(1200, 4800)
    b = random.randint(1200, 4800)
    while a == b:
        b = random.randint(1200, 4800)
    return (f"Pierwszy rower kosztuje {zl(a)} zł, a drugi {zl(b)} zł.",
            "Który rower jest tańszy?",
            "\\text{" + ("pierwszy" if a < b else "drugi") + "}")


# ---------- Systemy zapisywania liczb: Jednostki monetarne, długości i masy (zadania podpięte pod osobne tematy)
def _jedn_masa():
    kg = random.randint(1, 5)
    g = random.choice([100, 150, 200, 250, 300, 400, 500, 750])
    return (f"Torba ziemniaków waży {kg} kg, a torba jabłek {g} g.",
            "Ile gramów ważą obie torby razem?",
            f"{liczba(kg * 1000 + g, True)}" + jedn("g"))


def _jedn_dlugosc():
    m = random.randint(2, 6)
    cm = random.randint(10, m * 100 - 10)
    return (f"Sznurek ma {m} m długości. Odcięto z niego {cm} cm.",
            "Ile centymetrów sznurka zostało?",
            f"{m * 100 - cm}" + jedn("cm"))


def _jedn_grosze():
    z1, g1 = random.randint(1, 4), random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    z2, g2 = random.randint(1, 4), random.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    return (f"Zeszyt kosztuje {z1} zł {g1} gr, a długopis {z2} zł {g2} gr.",
            "Ile groszy trzeba zapłacić za oba przedmioty?",
            f"{(z1 + z2) * 100 + g1 + g2}" + jedn("gr"))


# ---------- Systemy zapisywania liczb: Z kalendarzem za pan brat i Godziny na zegarach
def _zegar_koniec():
    h, m = random.randint(7, 15), random.choice(range(0, 60, 5))
    d = random.choice([30, 35, 40, 45, 50, 60, 75, 90])
    k = h * 60 + m + d
    return (f"Lekcja zaczyna się o godzinie {h}:{m:02d} i trwa {d} minut.",
            "O której godzinie się kończy?",
            f"\\text{{godzina {k // 60}:{k % 60:02d}}}")


def _zegar_trwanie():
    h, m = random.randint(8, 17), random.choice(range(0, 60, 5))
    d = random.choice(range(25, 181, 5))
    k = h * 60 + m + d
    return (f"Film zaczął się o {h}:{m:02d} i skończył o {k // 60}:{k % 60:02d}.",
            "Ile minut trwał film?",
            f"{d}" + jedn("min"))


def _kalendarz_tygodnie():
    n = random.randint(20, 70)
    while n % 7 == 0:
        n = random.randint(20, 70)
    t, r = divmod(n, 7)
    return (f"Wycieczka rowerowa trwała {n} dni.",
            "Ile to pełnych tygodni i ile dni ponadto?",
            f"{t}\\text{{ {forma(t, 'tydzień', 'tygodnie', 'tygodni')} i }}{r}\\text{{ {forma(r, 'dzień', 'dni', 'dni')}}}")


# ---------- Systemy zapisywania liczb: Rachunki pamięciowe na dużych liczbach
def _duze_zakupy():
    a, b = random.randint(12, 48) * 100, random.randint(5, 30) * 100
    return (f"Rower kosztuje {zl(a)} zł, a kask {zl(b)} zł.",
            "Ile złotych trzeba zapłacić za rower i kask?",
            f"{liczba(a + b, True)}" + jedn("zł"))


def _duze_roznica():
    a = random.randint(40, 99) * 100
    b = random.randint(10, 39) * 100
    return (f"W magazynie było {liczba(a)} kg jabłek. Sprzedano {liczba(b)} kg.",
            "Ile kilogramów jabłek zostało w magazynie?",
            f"{liczba(a - b, True)}" + jedn("kg"))


def _duze_bilety():
    cena, n = random.randint(2, 9) * 10, random.randint(2, 9) * 10
    return (f"Jeden bilet na koncert kosztuje {cena} zł.",
            f"Ile złotych zapłacimy za {o(n, 'bilet', 'bilety', 'biletów')}?",
            f"{liczba(cena * n, True)}" + jedn("zł"))


# ---------- Systemy zapisywania liczb: Jednostki monetarne — złote i grosze
def _reszta_zl():
    banknot = random.choice([20, 50])
    zl_, gr_ = random.randint(2, 15), random.choice([5, 10, 20, 30, 40, 50, 60, 70, 80, 90])
    reszta = banknot * 100 - (zl_ * 100 + gr_)
    return (f"{losuj_imie_zenskie()} zapłaciła banknotem {banknot} zł za bułki, które kosztowały {zl_} zł {gr_} gr.",
            "Ile reszty dostała?",
            _sys._zapis_miary(reszta, _sys._ZL_GR))


# ---------- Systemy zapisywania liczb: Jednostki masy
def _masa_paczki():
    kg1, g1 = random.randint(1, 4), random.choice([150, 250, 350, 450, 600, 750, 850])
    kg2, g2 = random.randint(1, 4), random.choice([200, 300, 400, 500, 700, 800, 900])
    return (f"Pierwsza paczka waży {kg1} kg {g1} g, a druga {kg2} kg {g2} g.",
            "Ile gramów ważą obie paczki razem?",
            f"{liczba((kg1 + kg2) * 1000 + g1 + g2, True)}" + jedn("g"))


def _masa_torebki():
    kg = random.randint(2, 8)
    porcja = random.choice([200, 250, 500])
    return (f"Mamy {kg} kg mąki. Pakujemy ją do torebek po {porcja} g.",
            "Ile torebek można napełnić?",
            odp(kg * 1000 // porcja, "torebka", "torebki", "torebek"))


# ---------- Systemy zapisywania liczb: Z kalendarzem za pan brat
def _kalendarz_lata():
    rok, n = random.randint(2005, 2018), random.randint(8, 40)
    return (f"{losuj_imie_zenskie()} urodziła się w {rok} roku.",
            f"Ile lat skończy w {rok + n} roku?",
            odp(n, "rok", "lata", "lat"))


# ---------- Systemy zapisywania liczb: Godziny na zegarach
def _zegar_godz_min():
    n = random.randint(75, 240)
    while n % 60 == 0:
        n = random.randint(75, 240)
    return (f"Spacer trwał {o(n, 'minutę', 'minuty', 'minut')}.",
            "Ile to godzin i minut?",
            _sys._zapis_miary(n, _sys._H_MIN))


# ---------- Działania pisemne
def _pisemne_dodaj_muzeum():
    a, b = random.randint(1200, 6800), random.randint(1200, 6800)
    return (f"W sobotę do muzeum weszło {o(a, 'osoba', 'osoby', 'osób')}, a w niedzielę {o(b, 'osoba', 'osoby', 'osób')}.",
            "Ile osób odwiedziło muzeum w ciągu obu dni?",
            odp(a + b, "osoba", "osoby", "osób"))


def _pisemne_dodaj_zbiorka():
    a, b, c = (random.randint(150, 980) for _ in range(3))
    return (f"Trzy klasy zebrały {o(a, 'butelkę', 'butelki', 'butelek')}, {o(b, 'butelkę', 'butelki', 'butelek')} i {o(c, 'butelkę', 'butelki', 'butelek')}.",
            "Ile butelek zebrano razem?",
            odp(a + b + c, "butelka", "butelki", "butelek"))


def _pisemne_odejmij_biblioteka():
    a = random.randint(3000, 9000)
    b = random.randint(500, a - 500)
    return (f"W bibliotece było {o(a, 'książka', 'książki', 'książek')}. Wypożyczono {o(b, 'książkę', 'książki', 'książek')}.",
            "Ile książek zostało w bibliotece?",
            odp(a - b, "książka", "książki", "książek"))


def _pisemne_odejmij_droga():
    a = random.randint(450, 980)
    b = random.randint(120, a - 100)
    return (f"Trasa wycieczki ma {a} km. Turyści przejechali już {b} km.",
            "Ile kilometrów zostało im do przejechania?",
            f"{a - b}" + jedn("km"))


def _pisemne_mnoz_bilety():
    a, b = random.randint(12, 48), random.randint(120, 480)
    return (f"Jeden bilet do kina kosztuje {a} zł. Szkoła kupiła {o(b, 'bilet', 'bilety', 'biletów')}.",
            "Ile złotych zapłaciła za wszystkie bilety?",
            f"{liczba(a * b, True)}" + jedn("zł"))


def _pisemne_mnoz_paczki():
    a, b = random.randint(25, 95), random.randint(12, 48)
    return (f"Jedna paczka waży {a} kg. W magazynie jest {o(b, 'paczka', 'paczki', 'paczek')}.",
            "Ile kilogramów ważą wszystkie paczki?",
            f"{liczba(a * b, True)}" + jedn("kg"))


def _pisemne_dziel_dzieci():
    k = random.randint(3, 9)
    q = random.randint(120, 980)
    return (f"{o(k * q, 'cukierek', 'cukierki', 'cukierków')} rozdzielono po równo między {o(k, 'dziecko', 'dzieci', 'dzieci')}.",
            "Ile cukierków dostało jedno dziecko?",
            odp(q, "cukierek", "cukierki", "cukierków"))


def _pisemne_dziel_pudelka():
    k = random.randint(12, 36)
    q = random.randint(15, 95)
    return (f"W sklepie jest {o(k * q, 'jajko', 'jajka', 'jajek')}. Pakujemy je do pudełek po {k} jajek.",
            "Ile pudełek potrzeba?",
            odp(q, "pudełko", "pudełka", "pudełek"))


# ---------- Ułamki zwykłe
def _ulamek_liczby_uczniowie():
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 30 // m + 2)
    return (f"W klasie jest {o(n, 'uczeń', 'uczniów', 'uczniów')}. {u(l, m)} wszystkich uczniów jedzie na wycieczkę.",
            "Ilu uczniów jedzie na wycieczkę?",
            odp(n // m * l, "uczeń", "uczniów", "uczniów"))


def _ulamek_liczby_sznurek():
    m = random.choice([2, 3, 4, 5, 6, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(2, 12)
    return (f"Sznurek ma {n} cm długości. Zużyto {u(l, m)} sznurka.",
            "Ile centymetrów sznurka zużyto?",
            f"{n // m * l}" + jedn("cm"))


def _ulamek_liczby_ksiazka():
    m = random.choice([2, 4, 5, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(5, 25)
    ona = losuj_imie_zenskie()
    return (f"Książka ma {o(n, 'stronę', 'strony', 'stron')}. {ona} przeczytała {u(l, m)} książki.",
            "Ile stron przeczytała?",
            odp(n // m * l, "strona", "strony", "stron"))


def _ulamki_dodaj_pizza():
    m = random.randint(5, 12)
    a = random.randint(1, m - 3)
    b = random.randint(1, m - a - 1)
    ona, on = _imie_para()
    return (f"{ona} zjadła {u(a, m)} pizzy, a {on} {u(b, m)} takiej samej pizzy.",
            "Jaką część pizzy zjedli razem?",
            f"\\frac{{{a + b}}}{{{m}}}" + jedn("pizzy"))


def _ulamki_odejmij_sok():
    m = random.randint(5, 12)
    a = random.randint(3, m - 1)
    b = random.randint(1, a - 1)
    return (f"W dzbanku było {u(a, m)} litra soku. Wypito {u(b, m)} litra.",
            "Ile litra soku zostało w dzbanku?",
            f"\\frac{{{a - b}}}{{{m}}}" + jedn("l"))


def _ulamki_odejmij_cala():
    m = random.randint(4, 12)
    a = random.randint(1, m - 1)
    on = losuj_imie_meskie()
    return (f"{on} miał całą tabliczkę czekolady. Zjadł {u(a, m)} tabliczki.",
            "Jaka część tabliczki została?",
            f"\\frac{{{m - a}}}{{{m}}}" + jedn("tabliczki"))


def _niewlasciwe_kawalki():
    m = random.choice([4, 6, 8, 10, 12])
    n = random.randint(m + 1, 3 * m - 1)
    while n % m == 0:
        n = random.randint(m + 1, 3 * m - 1)
    return (f"Z jednej pizzy robimy {o(m, 'jednakowy kawałek', 'jednakowe kawałki', 'jednakowych kawałków')}. Na przyjęciu zjedzono {o(n, 'kawałek', 'kawałki', 'kawałków')}.",
            "Ile pizz zjedzono? Zapisz wynik jako liczbę mieszaną.",
            ulamek_tex(Fraction(n, m)) + jedn("pizzy"))


def _niewlasciwe_odwrotnie():
    m = random.randint(3, 9)
    c = random.randint(1, 4)
    r = random.randint(1, m - 1)
    return (f"Na ciasto zużyto {mieszana(Fraction(c * m + r, m))} kg mąki.",
            "Zapisz tę liczbę w postaci ułamka niewłaściwego.",
            f"\\frac{{{c * m + r}}}{{{m}}}" + jedn("kg"))


# ---------- Ułamki dziesiętne
def _zapis_dz_km():
    l = random.randint(1, 9)
    return (f"Droga do szkoły ma {u(l, 10)} km.",
            "Zapisz tę długość w postaci ułamka dziesiętnego.",
            f"{liczba(Decimal(l) / 10, True)}" + jedn("km"))


def _zapis_dz_grosze():
    g = random.randint(1, 99)
    while g % 10 == 0:
        g = random.randint(1, 99)
    return (f"Cukierek kosztuje {g} groszy.",
            "Zapisz tę cenę w złotych jako ułamek dziesiętny.",
            f"{liczba(Decimal(g) / 100, True)}" + jedn("zł"))


def _zapis_dz_cm():
    cm = random.randint(11, 99)
    while cm % 10 == 0:
        cm = random.randint(11, 99)
    return (f"Ołówek ma {cm} cm długości.",
            "Ile to metrów? Zapisz wynik jako ułamek dziesiętny.",
            f"{liczba(Decimal(cm) / 100, True)}" + jedn("m"))


def _dz_zakupy_dodaj():
    a = Decimal(random.randint(120, 890)) / 100
    b = Decimal(random.randint(40, 450)) / 100
    return (f"Chleb kosztuje {zl(a)} zł, a bułka {zl(b)} zł.",
            "Ile złotych zapłacimy za chleb i bułkę?",
            zl(a + b, True) + jedn("zł"))


def _dz_dlugosc_dodaj():
    a = Decimal(random.randint(11, 79)) / 10
    b = Decimal(random.randint(11, 79)) / 10
    return (f"Pierwszy kawałek wstążki ma {liczba(a)} m, a drugi {liczba(b)} m.",
            "Ile metrów wstążki jest razem?",
            liczba(a + b, True) + jedn("m"))


def _dz_reszta():
    a = random.choice([10, 20, 50])
    b = Decimal(random.randint(110, a * 100 - 150)) / 100
    return (f"Za zakupy zapłacono banknotem {a}-złotowym. Zakupy kosztowały {zl(b)} zł.",
            "Ile reszty należy wydać?",
            zl(a - b, True) + jedn("zł"))


def _dz_mnoz_cena():
    c = Decimal(random.randint(120, 980)) / 100
    k = random.choice([10, 100, 1000])
    return (f"Jeden metr taśmy kosztuje {zl(c)} zł.",
            f"Ile kosztuje {liczba(k)} m takiej taśmy?",
            zl(c * k, True) + jedn("zł"))


def _dz_mnoz_jednostki():
    k, jedn_do, kto, slowo = random.choice([
        (1000, "g", "Paczka waży {} kg.", "gramów"),
        (100, "cm", "Stół ma długość {} m.", "centymetrów"),
        (1000, "m", "Droga ma długość {} km.", "metrów"),
    ])
    x = Decimal(random.randint(11, 99)) / 100
    return (kto.format(liczba(x)),
            f"Ile to {slowo}?",
            liczba(x * k, True) + jedn(jedn_do))


# ---------- Figury i ich pola
def _obwod_prostokat():
    a, b = random.randint(3, 20), random.randint(3, 20)
    while a == b:
        b = random.randint(3, 20)
    return (f"Działka ma kształt prostokąta o bokach {a} m i {b} m. Chcemy ją ogrodzić siatką.",
            "Ile metrów siatki potrzeba?",
            f"{2 * (a + b)}" + jedn("m"))


def _obwod_kwadrat():
    a = random.randint(3, 30)
    return (f"Obraz w ramce ma kształt kwadratu o boku {a} cm. Wokół obrazu przyklejamy listewkę.",
            "Ile centymetrów listewki potrzeba?",
            f"{4 * a}" + jedn("cm"))


def _obwod_bok():
    a = random.randint(4, 25)
    return (f"Obwód kwadratowego boiska wynosi {4 * a} m.",
            "Ile metrów ma jeden bok boiska?",
            f"{a}" + jedn("m"))


def _dlugosc_km_m():
    km, m = random.randint(1, 9), random.choice(range(50, 1000, 50))
    return (f"Droga do lasu ma {km} km {m} m.",
            "Ile metrów ma ta droga?",
            f"{liczba(km * 1000 + m, True)}" + jedn("m"))


def _dlugosc_m_cm():
    m, dm = random.randint(1, 9), random.randint(1, 9)
    return (f"Wstążka ma {m} m {dm} dm.",
            "Ile centymetrów ma ta wstążka?",
            f"{m * 100 + dm * 10}" + jedn("cm"))


def _dlugosc_w_km():
    m = random.randint(1001, 9999)
    while m % 1000 == 0:
        m = random.randint(1001, 9999)
    return (f"Marek przeszedł {liczba(m)} m.",
            "Ile to kilometrów i metrów?",
            f"{m // 1000}\\text{{ km }}{m % 1000}\\text{{ m}}")


def _katy_dwa():
    a, b = random.randint(20, 90), random.randint(20, 90)
    return (f"W trójkącie dwa kąty mają miary {a}° i {b}°.",
            "Ile stopni ma trzeci kąt tego trójkąta?",
            f"{180 - a - b}^\\circ")


def _katy_prostokatny():
    a = random.randint(15, 75)
    return (f"W trójkącie prostokątnym jeden z kątów ostrych ma {a}°.",
            "Ile stopni ma drugi kąt ostry?",
            f"{90 - a}^\\circ")


def _pole_dywan():
    a, b = random.randint(2, 9), random.randint(2, 9)
    while a == b:
        b = random.randint(2, 9)
    return (f"Dywan ma kształt prostokąta o wymiarach {a} m na {b} m.",
            "Jaką powierzchnię zajmuje dywan?",
            f"{a * b}" + jedn("m", 2))


def _pole_boisko():
    a = random.randint(5, 40)
    return (f"Boisko ma kształt kwadratu o boku {a} m.",
            "Jakie jest pole boiska?",
            f"{a * a}" + jedn("m", 2))


def _pole_bok():
    a, b = random.randint(3, 12), random.randint(4, 15)
    return (f"Pole prostokąta wynosi {a * b} cm². Jeden z jego boków ma {a} cm.",
            "Ile centymetrów ma drugi bok?",
            f"{b}" + jedn("cm"))


def _jedn_pola_m_dm():
    m = random.randint(2, 20)
    return (f"Powierzchnia dywanu wynosi {m} m².",
            "Ile to decymetrów kwadratowych?",
            f"{m * 100}" + jedn("dm", 2))


def _jedn_pola_cm_dm():
    d = random.randint(2, 30)
    return (f"Plakat ma pole {d * 100} cm².",
            "Ile to decymetrów kwadratowych?",
            f"{d}" + jedn("dm", 2))


def _jedn_pola_dm_cm():
    d = random.randint(2, 30)
    return (f"Obrus ma pole {d} dm².",
            "Ile to centymetrów kwadratowych?",
            f"{d * 100}" + jedn("cm", 2))


# ---------- Prostopadłościany i sześciany
def _krawedzie_szescian():
    a = random.randint(2, 15)
    return (f"Z drutu robimy szkielet sześcianu o krawędzi {a} cm.",
            "Ile centymetrów drutu potrzeba?",
            f"{12 * a}" + jedn("cm"))


def _krawedzie_prostopadloscian():
    a, b, c = random.randint(2, 12), random.randint(2, 12), random.randint(2, 12)
    while len({a, b, c}) < 2:
        c = random.randint(2, 12)
    return (f"Z drutu robimy szkielet prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm.",
            "Ile centymetrów drutu potrzeba?",
            f"{4 * (a + b + c)}" + jedn("cm"))


def _powierzchnia_szescian():
    a = random.randint(2, 15)
    return (f"Pudełko ma kształt sześcianu o krawędzi {a} cm. Oklejamy je papierem ze wszystkich stron.",
            "Ile centymetrów kwadratowych papieru potrzeba?",
            f"{6 * a * a}" + jedn("cm", 2))


def _powierzchnia_prostopadloscian():
    a, b, c = random.randint(2, 15), random.randint(2, 15), random.randint(2, 15)
    while len({a, b, c}) < 2:
        c = random.randint(2, 15)
    return (f"Pudełko ma kształt prostopadłościanu o wymiarach {a} cm, {b} cm i {c} cm. Oklejamy je papierem ze wszystkich stron.",
            "Ile centymetrów kwadratowych papieru potrzeba?",
            f"{2 * (a * b + b * c + a * c)}" + jedn("cm", 2))


def _stare(temat):
    def f(uzyte=None):
        return _lid.zadanie_tekstowe_dla_tematu(temat, uzyte=uzyte)
    f.__name__ = "tekstowe_stare"
    return f


TEKSTOWE = {
    # Liczby i działania (siedem tematów z gotowymi zadaniami tekstowymi + dwa nowe)
    **{t: _stare(t) for t in sorted(_lid.TEMATY_Z_ZADANIAMI_TEKSTOWYMI)},
    "Rachunki pamięciowe": fabryka("Rachunki pamięciowe", [_pamiec_zakupy, _pamiec_autobus, _pamiec_naklejki]),
    "Mnożenie i dzielenie przez 10, 100, 1000": fabryka("Mnożenie i dzielenie przez 10, 100, 1000", [_mnoz_paczki, _dziel_paczki]),
    # Systemy zapisywania liczb
    "Porównywanie liczb naturalnych": fabryka("Porównywanie liczb naturalnych", [_porownaj_miasta, _porownaj_ceny]),
    "Rachunki pamięciowe na dużych liczbach": fabryka("Rachunki pamięciowe na dużych liczbach", [_duze_zakupy, _duze_roznica, _duze_bilety]),
    "Jednostki monetarne — złote i grosze": fabryka("Jednostki monetarne — złote i grosze", [_jedn_grosze, _reszta_zl]),
    "Jednostki masy": fabryka("Jednostki masy", [_jedn_masa, _masa_paczki, _masa_torebki]),
    "Z kalendarzem za pan brat": fabryka("Z kalendarzem za pan brat", [_kalendarz_tygodnie, _kalendarz_lata]),
    "Godziny na zegarach": fabryka("Godziny na zegarach", [_zegar_koniec, _zegar_trwanie, _zegar_godz_min]),
    # Działania pisemne
    "Dodawanie pisemne": fabryka("Dodawanie pisemne", [_pisemne_dodaj_muzeum, _pisemne_dodaj_zbiorka]),
    "Odejmowanie pisemne": fabryka("Odejmowanie pisemne", [_pisemne_odejmij_biblioteka, _pisemne_odejmij_droga]),
    "Mnożenie pisemne": fabryka("Mnożenie pisemne", [_pisemne_mnoz_bilety, _pisemne_mnoz_paczki]),
    "Dzielenie pisemne i sprawdzenie": fabryka("Dzielenie pisemne i sprawdzenie", [_pisemne_dziel_dzieci, _pisemne_dziel_pudelka]),
    # Ułamki zwykłe
    "Ułamek danej liczby": fabryka("Ułamek danej liczby", [_ulamek_liczby_uczniowie, _ulamek_liczby_sznurek, _ulamek_liczby_ksiazka]),
    "Dodawanie i odejmowanie ułamków": fabryka("Dodawanie i odejmowanie ułamków", [_ulamki_dodaj_pizza, _ulamki_odejmij_sok, _ulamki_odejmij_cala]),
    "Ułamki niewłaściwe i liczby mieszane": fabryka("Ułamki niewłaściwe i liczby mieszane", [_niewlasciwe_kawalki, _niewlasciwe_odwrotnie]),
    # Ułamki dziesiętne
    "Zapis ułamka dziesiętnego": fabryka("Zapis ułamka dziesiętnego", [_zapis_dz_km, _zapis_dz_grosze, _zapis_dz_cm]),
    "Dodawanie i odejmowanie ułamków dziesiętnych": fabryka("Dodawanie i odejmowanie ułamków dziesiętnych", [_dz_zakupy_dodaj, _dz_dlugosc_dodaj, _dz_reszta]),
    "Mnożenie przez 10, 100, 1000": fabryka("Mnożenie przez 10, 100, 1000", [_dz_mnoz_cena, _dz_mnoz_jednostki]),
    # Figury i ich pola
    "Obwody prostokąta i kwadratu": fabryka("Obwody prostokąta i kwadratu", [_obwod_prostokat, _obwod_kwadrat, _obwod_bok]),
    "Jednostki długości": fabryka("Jednostki długości", [_dlugosc_km_m, _dlugosc_m_cm, _dlugosc_w_km, _jedn_dlugosc]),
    "Kąty w trójkącie": fabryka("Kąty w trójkącie", [_katy_dwa, _katy_prostokatny]),
    "Pole prostokąta i kwadratu": fabryka("Pole prostokąta i kwadratu", [_pole_dywan, _pole_boisko, _pole_bok]),
    "Jednostki pola": fabryka("Jednostki pola", [_jedn_pola_m_dm, _jedn_pola_cm_dm, _jedn_pola_dm_cm]),
    # Prostopadłościany i sześciany
    "Krawędzie i ściany brył": fabryka("Krawędzie i ściany brył", [_krawedzie_szescian, _krawedzie_prostopadloscian]),
    "Pole powierzchni brył": fabryka("Pole powierzchni brył", [_powierzchnia_szescian, _powierzchnia_prostopadloscian]),
}
