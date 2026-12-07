"""Klasa 6, dział: Liczby na co dzień (zaokrąglanie, jednostki, skala, czas, odczytywanie informacji)."""
import random
from decimal import Decimal

from .wspolne import licz, j, zaokraglij, czas_tekst, godzina


# ---------------------------------------------------------------- zaokrąglanie
_RZEDY = {
    -1: "dziesiątek",
    -2: "setek",
    -3: "tysięcy",
    0: "jedności",
    1: "części dziesiątych",
    2: "części setnych",
}


def zaokraglanie_liczb():
    rzad = random.choice([-1, -2, -3, 0, 1, 2])
    if rzad < 0:
        n = Decimal(random.randint(10 ** (-rzad + 1), 10 ** (-rzad + 3)))
    else:
        n = Decimal(random.randint(10 ** (rzad + 2), 10 ** (rzad + 4))) / Decimal(10 ** (rzad + 2))
        n += random.randint(0, 40)
    wynik = zaokraglij(n, rzad)
    return {
        "temat": "Zaokrąglanie liczb",
        "polecenie": "Zaokrąglij liczbę do wskazanego rzędu:",
        "tresc_latex": f"{licz(n)}\\text{{ (do {_RZEDY[rzad]})}} \\rightarrow \\dots",
        "odpowiedz_latex": licz(wynik),
    }


# ---------------------------------------------------------------- jednostki
_DLUGOSCI = [("km", "m", 1000), ("m", "cm", 100), ("m", "dm", 10), ("cm", "mm", 10), ("dm", "cm", 10), ("m", "mm", 1000)]
_MASY = [("t", "kg", 1000), ("kg", "g", 1000), ("kg", "dag", 100), ("dag", "g", 10)]


def jednostki_dlugosci_i_masy():
    duza, mala, f = random.choice(_DLUGOSCI + _MASY)
    wariant = random.choice(["w_dol", "w_gore", "zlozona"])
    if wariant == "w_dol":
        x = random.choice([Decimal(random.randint(2, 99)), Decimal(random.randint(11, 999)) / 10,
                           Decimal(random.randint(101, 999)) / 100])
        return {
            "temat": "Jednostki długości i masy",
            "polecenie": "Zamień jednostki:",
            "tresc_latex": f"{licz(x)}{j(duza)} = \\dots{j(mala)}",
            "odpowiedz_latex": f"{licz(x * f)}{j(mala)}",
        }
    if wariant == "w_gore":
        x = Decimal(random.randint(11, 9999))
        return {
            "temat": "Jednostki długości i masy",
            "polecenie": "Zamień jednostki:",
            "tresc_latex": f"{licz(x)}{j(mala)} = \\dots{j(duza)}",
            "odpowiedz_latex": f"{licz(x / f)}{j(duza)}",
        }
    a = random.randint(1, 12)
    b = random.randint(1, f - 1)
    return {
        "temat": "Jednostki długości i masy",
        "polecenie": "Zamień jednostki:",
        "tresc_latex": f"{a}{j(duza)}\\ {b}{j(mala)} = \\dots{j(mala)}".replace("\\ ", "\\quad "),
        "odpowiedz_latex": f"{a * f + b}{j(mala)}",
    }


# ---------------------------------------------------------------- skala
def _odleglosc_rzeczywista(cm: Decimal) -> tuple[Decimal, str]:
    """Odległość w centymetrach -> (liczba, jednostka) - m dla małych, km dla dużych."""
    if cm >= 100000:
        return cm / 100000, "km"
    return cm / 100, "m"


def skala_odleglosc_rzeczywista():
    n = random.choice([100, 200, 500, 1000, 10000, 25000, 50000, 100000, 200000, 500000])
    x = Decimal(random.randint(5, 120)) / 10
    wynik, jed = _odleglosc_rzeczywista(x * n)
    return {
        "temat": "Skala na planach i mapach",
        "polecenie": "Oblicz rzeczywistą odległość (w podanej skali):",
        "tresc_latex": f"\\text{{skala }}1 : {licz(n)}, \\quad \\text{{na mapie: }}{licz(x)}{j('cm')}",
        "odpowiedz_latex": f"{licz(wynik)}{j(jed)}",
    }


def skala_odleglosc_na_mapie():
    n = random.choice([100, 200, 500, 1000, 10000, 25000, 50000, 100000, 200000, 500000])
    x = Decimal(random.randint(5, 120)) / 10
    rzecz, jed = _odleglosc_rzeczywista(x * n)
    return {
        "temat": "Skala na planach i mapach",
        "polecenie": "Oblicz, ile centymetrów będzie miał odcinek na mapie (w podanej skali):",
        "tresc_latex": f"\\text{{skala }}1 : {licz(n)}, \\quad \\text{{w rzeczywistości: }}{licz(rzecz)}{j(jed)}",
        "odpowiedz_latex": f"{licz(x)}{j('cm')}",
    }


def skala_zapis():
    if random.choice([True, False]):
        r = random.choice([1, 2, 5, 10, 20, 25, 50])
        return {
            "temat": "Skala na planach i mapach",
            "polecenie": "Zapisz skalę w postaci 1 : n:",
            "tresc_latex": f"\\text{{1 cm na mapie odpowiada }}{r}{j('km')}\\text{{ w rzeczywistości}}",
            "odpowiedz_latex": f"1 : {licz(r * 100000)}",
        }
    r = random.choice([1, 2, 4, 5, 10, 20, 25, 50])
    return {
        "temat": "Skala na planach i mapach",
        "polecenie": "Zapisz skalę w postaci 1 : n:",
        "tresc_latex": f"\\text{{1 cm na planie odpowiada }}{r}{j('m')}\\text{{ w rzeczywistości}}",
        "odpowiedz_latex": f"1 : {licz(r * 100)}",
    }


def skala():
    return random.choice([skala_odleglosc_rzeczywista, skala_odleglosc_na_mapie, skala_zapis])()


# ---------------------------------------------------------------- czas
def zamiana_jednostek_czasu():
    wariant = random.choice(["h_na_min", "min_na_h", "godz_min", "min_na_s", "doba"])
    if wariant == "h_na_min":
        h = random.choice([Decimal("0.25"), Decimal("0.5"), Decimal("0.75"), Decimal("1.5"), Decimal("2.5"),
                           Decimal("1.25"), Decimal("3.75"), Decimal("4.2"), Decimal("0.1"), Decimal("2.4")])
        return {"temat": "Jednostki czasu", "polecenie": "Zamień jednostki czasu:",
                "tresc_latex": f"{licz(h)}{j('h')} = \\dots{j('min')}",
                "odpowiedz_latex": f"{licz(h * 60)}{j('min')}"}
    if wariant == "min_na_h":
        m = random.choice(range(65, 400, 5))
        h, r = divmod(m, 60)
        wynik = f"{h}{j('h')}" + (f"\\ {r}{j('min')}".replace("\\ ", "\\quad ") if r else "")
        return {"temat": "Jednostki czasu", "polecenie": "Zamień minuty na godziny i minuty:",
                "tresc_latex": f"{m}{j('min')} = \\dots{j('h')}\\ \\dots{j('min')}".replace("\\ ", "\\quad "),
                "odpowiedz_latex": wynik}
    if wariant == "godz_min":
        h = random.randint(1, 9)
        m = random.randint(1, 59)
        return {"temat": "Jednostki czasu", "polecenie": "Zamień jednostki czasu:",
                "tresc_latex": f"{h}{j('h')}\\quad {m}{j('min')} = \\dots{j('min')}",
                "odpowiedz_latex": f"{h * 60 + m}{j('min')}"}
    if wariant == "min_na_s":
        m = random.choice([Decimal(random.randint(2, 30)), Decimal("0.5"), Decimal("1.5"), Decimal("2.5"), Decimal("0.25")])
        return {"temat": "Jednostki czasu", "polecenie": "Zamień jednostki czasu:",
                "tresc_latex": f"{licz(m)}{j('min')} = \\dots{j('s')}",
                "odpowiedz_latex": f"{licz(m * 60)}{j('s')}"}
    d = random.randint(2, 6)
    return {"temat": "Jednostki czasu", "polecenie": "Zamień jednostki czasu:",
            "tresc_latex": f"{d}\\text{{ doby}} = \\dots{j('h')}",
            "odpowiedz_latex": f"{d * 24}{j('h')}"}


def obliczenia_czasowe():
    if random.choice([True, False]):
        start = random.randint(5 * 60, 15 * 60)
        koniec = start + random.randint(35, 7 * 60)
        r = koniec - start
        return {
            "temat": "Obliczenia czasowe",
            "polecenie": "Oblicz, ile czasu upłynęło między podanymi godzinami:",
            "tresc_latex": f"\\text{{od }}{godzina(start)}\\text{{ do }}{godzina(koniec)}",
            "odpowiedz_latex": f"\\text{{{czas_tekst(r)}}}",
        }
    start = random.randint(6 * 60, 20 * 60)
    trwanie = random.randint(40, 5 * 60 + 30)
    return {
        "temat": "Obliczenia czasowe",
        "polecenie": "Oblicz, o której godzinie skończy się wydarzenie (podano początek i czas trwania):",
        "tresc_latex": f"\\text{{początek: }}{godzina(start)}\\text{{, czas trwania: {czas_tekst(trwanie)}}}",
        "odpowiedz_latex": godzina(start + trwanie),
    }


# ---------------------------------------------------------------- odczytywanie informacji
_SCENARIUSZE = [
    ("Liczba uczniów w klasach szóstych", ["6a", "6b", "6c", "6d"], (18, 31), "klasa", "", "W której klasie jest najwięcej uczniów?"),
    ("Opady w poszczególnych miesiącach", ["w czerwcu", "w lipcu", "w sierpniu", "we wrześniu"], (25, 120), "", " mm", "Kiedy spadło najwięcej deszczu?"),
    ("Liczba kilometrów przejechanych rowerem", ["w poniedziałek", "we wtorek", "w środę", "w czwartek"], (8, 45), "", " km", "Którego dnia przejechano najwięcej kilometrów?"),
]


def odczytywanie_danych():
    tytul, etykiety, (lo, hi), przed, jed, pyt_max = random.choice(_SCENARIUSZE)
    liczba = random.randint(3, 4)
    et = etykiety[:liczba]
    wart = random.sample(range(lo, hi + 1), liczba)
    wiersz = ", ".join(f"{przed + ' ' if przed else ''}{e}: {w}{jed}" for e, w in zip(et, wart))
    mx, mn = max(wart), min(wart)
    pytanie = random.choice(["roznica", "suma", "najwiecej"])
    if pytanie == "roznica":
        q = "Oblicz różnicę między największą a najmniejszą wartością."
        odp = f"{mx - mn}{jed}"
    elif pytanie == "suma":
        q = "Oblicz sumę wszystkich podanych wartości."
        odp = f"{sum(wart)}{jed}"
    else:
        q = pyt_max
        odp = f"{przed + ' ' if przed else ''}{et[wart.index(mx)]}"
    return {
        "temat": "Odczytywanie informacji",
        "polecenie": "Przeczytaj dane i wykonaj polecenie:",
        "tresc_linie": [f"\\text{{{tytul}: {wiersz}.}}", f"\\text{{{q}}}"],
        "odpowiedz_latex": f"\\text{{{odp}}}",
    }


GENERATORY = {
    "Zaokrąglanie liczb": zaokraglanie_liczb,
    "Jednostki długości i masy": jednostki_dlugosci_i_masy,
    "Skala na planach i mapach": skala,
    "Jednostki czasu": zamiana_jednostek_czasu,
    "Obliczenia czasowe": obliczenia_czasowe,
    "Odczytywanie informacji": odczytywanie_danych,
}
