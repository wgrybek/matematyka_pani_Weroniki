"""Klasa 5: zadania tekstowe do nowych tematów (własności liczb naturalnych, ułamki zwykłe według spisu treści)."""
import math
import random
from fractions import Fraction

from tekstowe import fabryka, forma, jedn, jednostka_po, mieszana, o, odp, u, ulamek_tex

from .wlasnosci_liczb import dzielniki


def _lista(liczby) -> str:
    return ",\\ ".join(str(x) for x in liczby)


# ---------- Wielokrotności
def _paczki():
    k = random.choice([4, 6, 8, 9, 12, 15, 20, 24])
    return (f"Cukierki pakuje się w torebki po {o(k, 'sztuka', 'sztuki', 'sztuk')}. Sprzedawca otwiera zawsze tylko całe torebki.",
            "Podaj cztery najmniejsze liczby cukierków, które może wydać klientowi.",
            _lista([k * i for i in range(1, 5)]))


def _czy_mozna():
    k = random.choice([6, 8, 9, 12, 15])
    n = k * random.randint(5, 14) + random.choice([0, 0, random.randint(1, k - 1)])
    tak = n % k == 0
    return (f"Pan Marek ma {o(n, 'jajko', 'jajka', 'jajek')}. W jednym opakowaniu mieści się {o(k, 'jajko', 'jajka', 'jajek')}.",
            "Czy może zapełnić wszystkie opakowania do pełna, nie zostawiając żadnego jajka? Odpowiedź uzasadnij.",
            f"\\text{{{'tak' if tak else 'nie'}}}\\quad ({n} : {k} = {n // k}" + (")" if tak else f"\\text{{ reszta }}{n % k})"))


# ---------- Dzielniki
def _grupy():
    n = random.choice([12, 18, 20, 24, 30, 36, 40, 48])
    d = [x for x in dzielniki(n) if 1 < x < n]
    return (f"W klasie jest {o(n, 'uczeń', 'uczniów', 'uczniów')}. Nauczyciel chce podzielić ich na jednakowe grupy, "
            "w których będzie co najmniej 2 osoby, a grup będzie co najmniej 2.",
            "Jakie mogą być liczby osób w grupie? Wypisz wszystkie możliwości.", _lista(d))


def _cukierki_dzieci():
    n = random.choice([24, 30, 36, 40, 42, 48, 60])
    d = [x for x in dzielniki(n) if 2 <= x <= 12]
    return (f"Ania ma {o(n, 'cukierek', 'cukierki', 'cukierków')}. Chce je rozdać po równo, tak aby nic nie zostało.",
            "Wypisz, między ile osób (od 2 do 12) może rozdzielić cukierki.", _lista(d))


# ---------- Cechy podzielności
def _rozdzial():
    baza = random.choice([2, 3, 4, 5, 6, 9, 10, 12, 18, 30, 36])
    n = baza * random.randint(5, 9999 // baza)
    ok = [x for x in (2, 3, 4, 5, 9, 10) if n % x == 0]
    return (f"W pudełku jest {o(n, 'guzik', 'guziki', 'guzików')}. Chcemy je rozdzielić po równo między 2, 3, 4, 5, 9 lub 10 osób.",
            "Między ile osób można je rozdzielić po równo (z cech podzielności, bez dzielenia pisemnego)?",
            _lista(ok) if ok else "\\text{żadna z tych liczb}")


def _banknoty():
    n = random.randint(4, 99) * 10
    nominaly = [x for x in (10, 20, 50, 100) if n % x == 0]
    return (f"W bankomacie są tylko banknoty o nominałach 10 zł, 20 zł, 50 zł i 100 zł. Pani Ewa chce wypłacić {n} zł "
            "wyłącznie banknotami tego samego rodzaju.",
            "Jakimi banknotami może to zrobić? Wypisz wszystkie możliwe nominały.", _lista(nominaly) + "\\text{ zł}")


# ---------- Obliczanie NWD i NWW
def _bukiety():
    d = random.choice([2, 3, 4, 5, 6])
    x, y = random.sample(range(2, 9), 2)
    a, b = d * x, d * y
    return (f"Ola ma {o(a, 'różę czerwoną', 'róże czerwone', 'róż czerwonych')} i {o(b, 'różę białą', 'róże białe', 'róż białych')}. "
            "Chce zrobić jak najwięcej jednakowych bukietów, wykorzystując wszystkie kwiaty.",
            "Ile bukietów zrobi i ile róż każdego koloru będzie w jednym bukiecie?",
            f"{d}\\text{{ {forma(d, 'bukiet', 'bukiety', 'bukietów')}: }}{a // d}\\text{{ czerwonych i }}{b // d}\\text{{ białych}}")


def _plytki():
    d = random.choice([5, 6, 8, 10, 12, 15])
    x, y = random.sample(range(3, 10), 2)
    a, b = d * x, d * y
    return (f"Podłoga ma kształt prostokąta o wymiarach {a} dm na {b} dm. Chcemy ją wyłożyć jak największymi kwadratowymi "
            "płytkami, bez przycinania.",
            "Jaką długość ma bok płytki i ile płytek potrzeba?",
            f"{d}\\text{{ dm; }}{(a // d) * (b // d)}\\text{{ płytek}}")


def _sznurki():
    d = random.choice([4, 5, 6, 8, 10, 12])
    x, y = random.sample(range(2, 10), 2)
    a, b = d * x, d * y
    return (f"Mamy dwa sznurki: jeden ma {a} cm, a drugi {b} cm. Tniemy je na jednakowe kawałki, jak najdłuższe, bez resztek.",
            "Jaką długość ma jeden kawałek?", f"{d}\\text{{ cm}}")


def _autobusy():
    a, b = random.choice([(6, 8), (10, 15), (12, 18), (8, 12), (9, 12), (15, 20), (12, 16), (20, 30), (14, 21), (10, 12)])
    return (f"O godzinie 7:00 z pętli wyjechały jednocześnie dwa autobusy. Pierwszy wraca na pętlę co {a} minut, drugi co {b} minut.",
            "Po ilu minutach od 7:00 oba autobusy znów będą jednocześnie na pętli?",
            odp(math.lcm(a, b), "minuta", "minuty", "minut"))


def _swiatla():
    a, b = random.choice([(4, 6), (6, 9), (8, 12), (10, 4), (12, 15), (9, 15), (6, 10), (14, 8)])
    return (f"Dwie lampki błyskają: pierwsza co {a} sekund, druga co {b} sekund. Teraz błysnęły jednocześnie.",
            "Po ilu sekundach błysną jednocześnie po raz następny?", odp(math.lcm(a, b), "sekunda", "sekundy", "sekund"))


def _cwiczenia():
    a, b = random.choice([(3, 4), (4, 6), (3, 5), (6, 8), (4, 5), (5, 6), (2, 7), (6, 9)])
    return (f"Ala chodzi na basen co {a} dni, a Ola co {b} dni. Dziś spotkały się na basenie.",
            "Za ile dni znów spotkają się tam obie?", odp(math.lcm(a, b), "dzień", "dni", "dni"))


# ---------- Ułamki: dodawanie i odejmowanie o jednakowych mianownikach
def _l_m():
    m = random.randint(4, 12)
    return m, random.randint(1, m - 1), random.randint(1, m - 1)


def _jedn_sok():
    m, a, b = _l_m()
    return (f"Ola wypiła rano {u(a, m)} litra soku, a po południu {u(b, m)} litra.",
            "Ile litra soku wypiła w ciągu dnia? Wynik zapisz w najprostszej postaci.", ulamek_tex(Fraction(a + b, m)) + jedn("l"))


def _jedn_zostalo():
    m = random.randint(5, 12)
    a = random.randint(3, m - 1)
    b = random.randint(1, a - 1)
    return (f"W pojemniku było {u(a, m)} kg mąki. Do ciasta zużyto {u(b, m)} kg.",
            "Ile kilogramów mąki zostało? Wynik zapisz w najprostszej postaci.", ulamek_tex(Fraction(a - b, m)) + jedn("kg"))


def _jedn_droga():
    m, a, b = _l_m()
    return (f"Kuba przeszedł przed obiadem {u(a, m)} km, a po obiedzie {u(b, m)} km.",
            "Ile kilometrów przeszedł łącznie? Wynik zapisz w najprostszej postaci.",
            ulamek_tex(Fraction(a + b, m)) + jedn("km"))


# ---------- Ułamki: mnożenie przez liczby naturalne
def _mn_porcje():
    m = random.choice([2, 3, 4, 5, 6, 8])
    l = random.randint(1, m - 1)
    n = random.randint(3, 9)
    x = Fraction(l, m) * n
    return (f"Na jedną porcję ciasta potrzeba {u(l, m)} szklanki mąki. Ania piecze {o(n, 'porcję', 'porcje', 'porcji')}.",
            "Ile szklanek mąki będzie potrzebne?",
            ulamek_tex(x) + jednostka_po(x, "szklanka", "szklanki", "szklanek", "szklanki"))


def _mn_okrazenia():
    m = random.choice([3, 4, 5, 8])
    l = random.randint(1, m - 1)
    n = random.randint(4, 12)
    return (f"Jedno okrążenie boiska ma długość {u(l, m)} km. Kasia przebiegła {o(n, 'okrążenie', 'okrążenia', 'okrążeń')}.",
            "Ile kilometrów przebiegła?", ulamek_tex(Fraction(l, m) * n) + jedn("km"))


def _mn_tydzien():
    m = random.choice([3, 4, 6, 12])
    l = random.randint(1, m - 1)
    x = Fraction(l, m) * 7
    return (f"Marek codziennie ćwiczy na gitarze {u(l, m)} godziny.",
            "Ile godzin ćwiczy w ciągu tygodnia (7 dni)?",
            ulamek_tex(x) + jednostka_po(x, "godzina", "godziny", "godzin", "godziny"))


# ---------- Ułamki: ułamek liczby naturalnej
def _ul_klasa():
    m = random.choice([2, 3, 4, 5, 6, 8])
    l = random.randint(1, m - 1)
    n = m * random.randint(3, 6)
    return (f"W klasie jest {o(n, 'uczeń', 'uczniów', 'uczniów')}. {u(l, m)} wszystkich uczniów jedzie na wycieczkę.",
            "Ilu uczniów jedzie na wycieczkę, a ilu zostaje w szkole?",
            f"{n // m * l}\\text{{ i }}{n - n // m * l}")


def _ul_ksiazka():
    m = random.choice([3, 4, 5, 8, 10])
    l = random.randint(1, m - 1)
    n = m * random.randint(20, 50)
    return (f"Książka ma {o(n, 'stronę', 'strony', 'stron')}. Ola przeczytała {u(l, m)} książki.",
            "Ile stron przeczytała, a ile jej zostało do przeczytania?",
            f"{n // m * l}\\text{{ i }}{n - n // m * l}")


def _ul_cena():
    m = random.choice([4, 5, 10])
    l = random.randint(1, m - 1)
    cena = m * random.randint(10, 60)
    znizka = cena // m * l
    return (f"Kurtka kosztowała {cena} zł. Na wyprzedaży jej cenę obniżono o {u(l, m)}.",
            "Ile złotych kosztuje teraz kurtka?", odp(cena - znizka, "złoty", "złote", "złotych"))


# ---------- Ułamki: dzielenie przez liczby naturalne
def _dz_kg():
    m = random.choice([3, 4, 5, 8])
    l = random.randint(1, m - 1)
    k = random.randint(2, 6)
    x = Fraction(l, m) / k
    return (f"{u(l, m)} kg orzechów podzielono po równo na {o(k, 'torebkę', 'torebki', 'torebek')}.",
            "Ile kilogramów orzechów jest w jednej torebce?", ulamek_tex(x) + jedn("kg"))


def _dz_sok():
    m = random.choice([3, 4, 5, 6])
    l = random.randint(1, m - 1) + m * random.randint(0, 1)
    k = random.randint(2, 5)
    x = Fraction(l, m) / k
    return (f"Z {mieszana(Fraction(l, m))} litra soku nalano po równo do {o(k, 'szklanki', 'szklanek', 'szklanek')}.",
            "Ile litra soku jest w jednej szklance?", ulamek_tex(x) + jedn("l"))


def _dz_odcinki():
    m = random.choice([3, 4, 5, 6, 8])
    l = random.randint(1, m - 1)
    k = random.randint(2, 6)
    x = Fraction(l, m) / k
    return (f"Ścieżka ma długość {u(l, m)} km. Podzielono ją na {o(k, 'jednakowy odcinek', 'jednakowe odcinki', 'jednakowych odcinków')}.",
            "Jaką długość ma jeden odcinek?", ulamek_tex(x) + jedn("km"))


TEKSTOWE = {
    "Wielokrotności": fabryka("Wielokrotności", [_paczki, _czy_mozna]),
    "Dzielniki": fabryka("Dzielniki", [_grupy, _cukierki_dzieci]),
    "Cechy podzielności liczb": fabryka("Cechy podzielności liczb", [_rozdzial, _banknoty]),
    "Obliczanie NWD i NWW": fabryka("Obliczanie NWD i NWW", [_bukiety, _plytki, _sznurki, _autobusy, _swiatla, _cwiczenia]),
    "Dodawanie i odejmowanie ułamków o jednakowych mianownikach": fabryka(
        "Dodawanie i odejmowanie ułamków o jednakowych mianownikach", [_jedn_sok, _jedn_zostalo, _jedn_droga]),
    "Mnożenie ułamków przez liczby naturalne": fabryka(
        "Mnożenie ułamków przez liczby naturalne", [_mn_porcje, _mn_okrazenia, _mn_tydzien]),
    "Ułamek liczby naturalnej": fabryka("Ułamek liczby naturalnej", [_ul_klasa, _ul_ksiazka, _ul_cena]),
    "Dzielenie ułamków przez liczby naturalne": fabryka(
        "Dzielenie ułamków przez liczby naturalne", [_dz_kg, _dz_sok, _dz_odcinki]),
}
