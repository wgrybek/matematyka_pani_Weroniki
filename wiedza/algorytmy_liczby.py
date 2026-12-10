"""Wiedza, klasa 4 — działy: Liczby i działania, Systemy zapisywania liczb, Ułamki dziesiętne.
Przykłady są liczone programem (assert przy każdym wyniku)."""
from decimal import Decimal
from .algorytmy import temat, wiersz, kreska, znacz, zl, cz
from .algorytmy import _S1, _S2


def sp(n: int) -> str:
    return f"{n:,}".replace(",", " ") if n >= 10000 else str(n)


def dz(x) -> str:
    """Liczba dziesiętna z przecinkiem."""
    return str(x).replace(".", ",")


# ============================================================ LICZBY I DZIAŁANIA
def pamiec_dod_odj():
    a, b, c, d = 47, 38, 82, 37
    assert a + 30 == 77 and 77 + 8 == a + b == 85 and c - 30 == 52 and 52 - 7 == c - d == 45
    return temat(
        "rachunki-pamieciowe", "Rachunki pamięciowe — dodawanie i odejmowanie",
        "Drugą liczbę rozkładamy na dziesiątki i jedności i dodajemy (odejmujemy) po kawałku.",
        [
            ("Dodajemy 47 + 38. Liczbę 38 rozkładamy na dziesiątki i jedności: 38 = 30 + 8.", "47 + 38  →  47 + 30 + 8"),
            ("Najpierw dodajemy dziesiątki: 47 + 30 = 77.", "47 + 30 = 77"),
            ("Teraz dodajemy jedności: 77 + 8 = 85.", "77 + 8 = 85"),
            ("Odejmujemy tak samo: 82 − 37. Rozkładamy 37 = 30 + 7 i odejmujemy dziesiątki: 82 − 30 = 52.", "82 − 37  →  82 − 30 − 7\n82 − 30 = 52"),
            ("Odejmujemy jedności: 52 − 7 = 45.", "52 − 7 = 45"),
        ],
        "47 + 38 = 85,   82 − 37 = 45",
        "Sprawdzenie: odejmowanie sprawdzamy dodawaniem.", "45 + 37 = 82",
    )


def _tys(n: int) -> str:
    """Liczba ze spacją co trzy cyfry (od 1 000), jak w podręczniku."""
    return f"{n:,}".replace(",", " ")


def _czerwone_koncowki(n: int, ile: int, skresl: bool = False) -> str:
    """Liczba, której ostatnie `ile` cyfr jest na czerwono (przy dzieleniu dodatkowo skreślone)."""
    out, k = [], ile
    for ch in reversed(_tys(n)):
        if ch.isdigit() and k > 0:
            out.append(cz(f"{_S1}{ch}{_S2}" if skresl else ch))
            k -= 1
        else:
            out.append(ch)
    return "".join(reversed(out))


def _zera_txt(z: int) -> str:
    return f"{z} {'zero' if z == 1 else 'zera' if z < 5 else 'zer'}"


def _mnoz10(a: int, z: int):
    """a · 10^z: zera w drugim czynniku i dopisane do wyniku na czerwono; nawias ze strzałką ↑ pod działaniem."""
    assert a * 10 ** z == int(str(a) + "0" * z)
    return (f"¤{_tys(a)} · 1{cz('0' * z)}¦ = {_czerwone_koncowki(a * 10 ** z, z)}¦dopisujemy {_zera_txt(z)}")


def _dziel10(c: int, z: int):
    """c : 10^z (c ma na końcu co najmniej z zer): w dzielnej i dzielniku zera na czerwono, skreślone w dzielnej."""
    assert c % 10 ** z == 0 and str(c).endswith("0" * z)
    return (f"¤{_czerwone_koncowki(c, z, skresl=True)} : 1{cz('0' * z)}¦ = {_tys(c // 10 ** z)}¦skreślamy {_zera_txt(z)}")


def przez_10_100():
    return temat(
        "mnozenie-dzielenie-przez-10", "Mnożenie i dzielenie przez 10, 100, 1000",
        "Przy mnożeniu dopisujemy zera, przy dzieleniu (gdy liczba ma tyle zer) — skreślamy zera.",
        [
            ("Mnożenie przez 10, 100, 1000: dopisujemy do liczby tyle zer, ile ma ta liczba (10 → 1 zero, 100 → 2 zera, 1000 → 3 zera).", _mnoz10(346, 2)),
            ("Dzielenie przez 10, 100, 1000: gdy dzielna ma na końcu tyle zer, ile ma dzielnik — skreślamy te zera.", _dziel10(5400, 2)),
            ("Gdy dzielna ma więcej zer niż dzielnik, skreślamy tyle zer, ile ma dzielnik; pozostałe zostają: 7 000 ma 3 zera, dzielnik 100 ma 2 zera — skreślamy 2.", _dziel10(7000, 2)),
        ],
        "346 · 100 = 34 600;   5 400 : 100 = 54",
        "Sprawdzenie: dzielenie sprawdzamy mnożeniem.", "54 · 100 = 5 400",
    )


def dzielenie_z_reszta(a=47, b=6):
    q, r = divmod(a, b)
    lista = "\n".join(f"{b} · {k} = {b * k}" for k in range(q - 1, q + 2))
    return temat(
        "dzielenie-z-reszta", "Dzielenie z resztą",
        "Szukamy największej wielokrotności dzielnika, która mieści się w dzielnej. Reszta jest zawsze mniejsza od dzielnika.",
        [
            (f"Dzielimy {a} : {b}. Szukamy, ile razy {b} mieści się w {a}, ale tak, żeby nie przekroczyć {a}.", lista),
            (f"Największy iloczyn, który nie przekracza {a}, to {b} · {q} = {b * q}. Więc wynik dzielenia to {q}.", f"{b} · {q} = {b * q}  (≤ {a})"),
            (f"Reszta to różnica: {a} − {b * q} = {r}.", f"{a} − {b * q} = {r}"),
            (f"Sprawdzamy: reszta {r} musi być mniejsza od dzielnika {b}. Tak: {r} < {b}.", f"{r} < {b}  ✓"),
        ],
        f"{a} : {b} = {q} r. {r}",
        "Sprawdzenie: dzielnik · wynik + reszta = dzielna.", f"{b} · {q} + {r} = {a}",
    )


def kolejnosc_dzialan():
    assert 48 - 6 * (2 + 3) + 12 // 4 == 21
    return temat(
        "kolejnosc-dzialan", "Kolejność wykonywania działań",
        "Najpierw nawiasy, potem mnożenie i dzielenie (od lewej), na końcu dodawanie i odejmowanie (od lewej).",
        [
            ("Zapisujemy wyrażenie i szukamy nawiasów.", "48 − 6 · (2 + 3) + 12 : 4"),
            ("Najpierw działanie w nawiasie: 2 + 3 = 5.", "48 − 6 · 5 + 12 : 4"),
            ("Potem mnożenie i dzielenie, od lewej: 6 · 5 = 30 oraz 12 : 4 = 3.", "48 − 30 + 3"),
            ("Na końcu dodawanie i odejmowanie, od lewej: 48 − 30 = 18, potem 18 + 3 = 21.", "18 + 3 = 21"),
        ],
        "48 − 6 · (2 + 3) + 12 : 4 = 21",
        "Zapamiętaj: najpierw nawiasy, potem mnożenie i dzielenie, na końcu dodawanie i odejmowanie.", "( )  →  ·  :  →  +  −",
    )


def os_liczbowa():
    return temat(
        "os-liczbowa-wartosc-kreski", "Oś liczbowa — wartość jednej kreski",
        "Dzielimy odległość między dwiema opisanymi liczbami przez liczbę równych odcinków między nimi.",
        [
            ("Patrzymy na dwie sąsiednie opisane liczby, np. 0 i 100.", "0 ──┼──┼──┼──┼── 100"),
            ("Liczymy równe odcinki między nimi (nie kreski!): tu są 4 odcinki.", "0 ─1─┼─2─┼─3─┼─4─ 100"),
            ("Dzielimy różnicę liczb przez liczbę odcinków: (100 − 0) : 4 = 25. Jedna kreska to 25.", "100 : 4 = 25"),
            ("Kolejne kreski to 0, 25, 50, 75, 100. Punkt na trzeciej kresce odpowiada liczbie 75.", "0   25   50   75   100"),
        ],
        "jedna kreska = 25",
        "Sprawdzenie: 4 odcinki po 25.", "25 · 4 = 100",
    )


def o_ile_ile_razy():
    return temat(
        "o-ile-ile-razy", "O ile więcej, ile razy więcej",
        "„O ile” — odejmujemy. „Ile razy” — dzielimy.",
        [
            ("Pytanie „O ile więcej?”: od większej liczby odejmujemy mniejszą. W klasie jest 56 uczniów, w drugiej 8. O ile więcej?", "56 − 8 = 48"),
            ("Pytanie „Ile razy więcej?”: większą liczbę dzielimy przez mniejszą.", "56 : 8 = 7"),
            ("Odpowiedź: o 48 więcej, a 7 razy więcej.", ""),
        ],
        "o 48 więcej;  7 razy więcej",
        "Sprawdzenie: 8 + 48 = 56 oraz 8 · 7 = 56.", "8 + 48 = 56,  8 · 7 = 56",
    )


# ============================================================ SYSTEMY ZAPISYWANIA LICZB
def porownywanie_naturalnych():
    return temat(
        "porownywanie-liczb-naturalnych", "Porównywanie liczb naturalnych",
        "Najpierw porównujemy liczbę cyfr, a gdy jest równa — cyfry od lewej strony.",
        [
            ("Porównujemy 45 289 i 45 829. Najpierw liczymy cyfry: obie mają po 5 cyfr, więc porównujemy dalej.", "\n".join([wiersz("45289", 5), wiersz("45829", 5)])),
            ("Porównujemy cyfry od lewej, rząd po rzędzie: dziesiątki tysięcy 4 = 4, tysiące 5 = 5.", "\n".join([wiersz("45289", 5), wiersz("45829", 5), wiersz(["=", "=", "", "", ""], 5)])),
            ("Pierwsza różnica jest w setkach: 2 < 8. Więc pierwsza liczba jest mniejsza.", "\n".join([wiersz(znacz("45289", {2: "!"}), 5), wiersz(znacz("45829", {2: "!"}), 5),
                                                                      wiersz(["", "", "↑", "", ""], 5), " " * 5 + zl("2 < 8")])),
        ],
        "45 289 < 45 829",
        "Zasada: więcej cyfr = większa liczba; przy tylu samych cyfr decyduje pierwsza różnica od lewej.", "9 876 < 12 345",
        siatka=True,
    )


def jednostki_masy():
    return temat(
        "jednostki-masy", "Jednostki masy — kilogram, dekagram i gram",
        "1 kg = 100 dag = 1000 g,  1 dag = 10 g.",
        [
            ("Zamieniamy 2 kg 35 dag na gramy. Zapisujemy zależności.", "1 kg = 1000 g\n1 dag = 10 g"),
            ("Kilogramy na gramy: 2 kg = 2 · 1000 g = 2000 g.", "2 · 1000 = 2000"),
            ("Dekagramy na gramy: 35 dag = 35 · 10 g = 350 g.", "35 · 10 = 350"),
            ("Dodajemy: 2000 g + 350 g = 2350 g.", "2000 + 350 = 2350"),
            ("Odwrotnie: 2350 g na kilogramy i dekagramy — 2350 : 1000 = 2 r. 350, a 350 g to 35 dag.", "2350 g = 2 kg 350 g = 2 kg 35 dag"),
        ],
        "2 kg 35 dag = 2350 g",
        "Sprawdzenie: 2350 g to więcej niż 2 kg, mniej niż 3 kg.", "2000 g < 2350 g < 3000 g",
    )


def jednostki_dlugosci():
    return temat(
        "jednostki-dlugosci", "Jednostki długości — zamiana na mniejszą jednostkę",
        "1 km = 1000 m,  1 m = 100 cm,  1 cm = 10 mm. Przy zamianie na mniejszą jednostkę mnożymy.",
        [
            ("Zamieniamy 3 m 25 cm na centymetry. Zapisujemy: 1 m = 100 cm.", "1 m = 100 cm"),
            ("Metry na centymetry: 3 m = 3 · 100 cm = 300 cm.", "3 · 100 = 300"),
            ("Dodajemy centymetry: 300 cm + 25 cm = 325 cm.", "300 + 25 = 325"),
            ("W odwrotną stronę dzielimy z resztą: 325 : 100 = 3 r. 25, czyli 3 m 25 cm.", "325 cm = 3 m 25 cm"),
        ],
        "3 m 25 cm = 325 cm",
        "Podobnie: 2 km 450 m = 2000 m + 450 m = 2450 m.", "2·1000 + 450 = 2450",
    )


def zlote_grosze():
    return temat(
        "zlote-grosze", "Złote i grosze",
        "1 zł = 100 gr. Na grosze zamieniamy, mnożąc złote przez 100.",
        [
            ("Zamieniamy 12 zł 5 gr na grosze. Zapisujemy: 1 zł = 100 gr.", "1 zł = 100 gr"),
            ("Złote na grosze: 12 zł = 12 · 100 gr = 1200 gr.", "12 · 100 = 1200"),
            ("Dodajemy grosze: 1200 gr + 5 gr = 1205 gr.", "1200 + 5 = 1205"),
            ("W drugą stronę: 2340 gr dzielimy przez 100 z resztą: 2340 : 100 = 23 r. 40, więc 23 zł 40 gr.", "2340 gr = 23 zł 40 gr"),
        ],
        "12 zł 5 gr = 1205 gr",
        "Uwaga: 5 gr to nie 50 gr — zapis 12 zł 5 gr to 1205 gr, a 12 zł 50 gr to 1250 gr.", "1205 gr ≠ 1250 gr",
    )


def rzymskie(n=1984):
    tab = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    m, wyn, kr, x = n, "", [], n
    kr.append((f"Rozkładamy liczbę {n} na tysiące, setki, dziesiątki i jedności.", f"{n} = 1000 + 900 + 80 + 4"))
    czesci = [("1000", "M"), ("900", "CM"), ("80", "LXXX"), ("4", "IV")]
    kr.append(("Każdą część zapisujemy rzymskimi cyframi: 1000 = M, 900 = CM (1000 − 100), 80 = LXXX (50 + 10 + 10 + 10), 4 = IV (5 − 1).", "\n".join(f"{a:>5} → {b}" for a, b in czesci)))
    wyn = "".join(b for _, b in czesci)
    kr.append(("Łączymy zapisy od największego do najmniejszego.", " ".join(b for _, b in czesci) + f"  →  {wyn}"))
    # kontrola
    s = ""
    for v, r in tab:
        while m >= v:
            s += r; m -= v
    assert s == wyn, (s, wyn)
    return temat(
        "system-rzymski", "System rzymski",
        "Cyfry: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000. Cyfry mniejsze przed większą się odejmuje (IV = 4, IX = 9, XL = 40, XC = 90).",
        kr, f"{n} = {wyn}",
        "Cyfr I, X, C, M nie piszemy więcej niż trzy razy z rzędu.", "80 = LXXX, a nie LXXXX",
    )


def czas():
    return temat(
        "obliczanie-czasu", "Ile czasu upłynęło — godziny i minuty",
        "Odmierzamy czas do pełnej godziny, potem pełne godziny, na końcu pozostałe minuty.",
        [
            ("Pytanie: ile czasu upłynęło od 8:45 do 11:20?", "§8:45 ──────────▶ 11:20"),
            ("Od 8:45 do pełnej godziny 9:00 jest 15 minut.", "§8:45 → 9:00   =  15 min"),
            ("Od 9:00 do 11:00 są 2 godziny.", "§9:00 → 11:00  =  2 h"),
            ("Od 11:00 do 11:20 jest 20 minut.", "§11:00 → 11:20 =  20 min"),
            ("Dodajemy: 2 h + 15 min + 20 min = 2 h 35 min.", "§2 h + (15 + 20) min = 2 h 35 min"),
        ],
        "od 8:45 do 11:20 mija 2 h 35 min",
        "Sprawdzenie: 8:45 + 2 h 35 min.", "8:45 + 2 h = 10:45;  10:45 + 35 min = 11:20",
    )


# ============================================================ UŁAMKI DZIESIĘTNE
def _kolumna_dz(a: Decimal, b: Decimal, znak: str, wynik: Decimal, miejsc: int):
    fa, fb, fw = (f"{x:.{miejsc}f}".replace(".", ",") for x in (a, b, wynik))
    n = max(len(fa), len(fb), len(fw))
    return fa, fb, fw, n


def _wyr(x: Decimal, miejsc: int, zera: bool) -> list:
    """Cyfry liczby dziesiętnej jako lista komórek; przecinek w osobnej komórce, brakujące miejsca puste albo zerami."""
    t = f"{x:f}"
    cz, _, u = t.partition(".")
    ułamek = list(u) + (["0" if zera else ""] * (miejsc - len(u)))
    return list(cz) + [","] + ułamek if miejsc else list(cz)


def dziesietne_dodawanie(a="12.5", b="3.48"):
    a, b = Decimal(a), Decimal(b)
    miejsc = max(-a.as_tuple().exponent, -b.as_tuple().exponent)
    w = a + b
    fa, fb, fw, n = _kolumna_dz(a, b, "+", w, miejsc)
    sa0 = str(a).replace(".", ",")
    return temat(
        "dodawanie-dziesietnych", "Dodawanie ułamków dziesiętnych",
        "Zapisujemy liczby przecinek pod przecinkiem, uzupełniamy zerami i dodajemy jak liczby naturalne.",
        [
            (f"Dodajemy {sa0} + {str(b).replace('.', ',')}. Zapisujemy liczby tak, żeby przecinek był pod przecinkiem.",
             "\n".join([wiersz(_wyr(a, miejsc, False), n), wiersz(_wyr(b, miejsc, False), n, "+"), kreska(n)])),
            (f"Uzupełniamy brakujące miejsca po przecinku zerami: {sa0} = {fa}.",
             "\n".join([wiersz(fa, n), wiersz(fb, n, "+"), kreska(n)])),
            ("Dodajemy jak liczby naturalne, od prawej: setne, dziesiąte, jedności i dziesiątki — z przeniesieniami.",
             "\n".join([wiersz(fa, n), wiersz(fb, n, "+"), kreska(n), wiersz([c if c != "," else "" for c in fw], n)])),
            ("W wyniku wstawiamy przecinek dokładnie pod przecinkami składników.",
             "\n".join([wiersz(fa, n), wiersz(fb, n, "+"), kreska(n), wiersz(fw, n)])),
        ],
        f"{sa0} + {str(b).replace('.', ',')} = {fw}",
        "Sprawdzenie: odejmujemy jeden składnik od sumy.", f"{fw} − {fb} = {fa} = {sa0}",
    )


def dziesietne_odejmowanie(a="10.2", b="4.75"):
    a, b = Decimal(a), Decimal(b)
    miejsc = max(-a.as_tuple().exponent, -b.as_tuple().exponent)
    w = a - b
    fa, fb, fw, n = _kolumna_dz(a, b, "−", w, miejsc)
    sa0 = str(a).replace(".", ",")
    return temat(
        "odejmowanie-dziesietnych", "Odejmowanie ułamków dziesiętnych",
        "Przecinek pod przecinkiem, uzupełniamy zerami i odejmujemy jak liczby naturalne.",
        [
            (f"Odejmujemy {sa0} − {str(b).replace('.', ',')}. Zapisujemy przecinek pod przecinkiem.",
             "\n".join([wiersz(_wyr(a, miejsc, False), n), wiersz(_wyr(b, miejsc, False), n, "−"), kreska(n)])),
            (f"Uzupełniamy zerem: {sa0} = {fa}.", "\n".join([wiersz(fa, n), wiersz(fb, n, "−"), kreska(n)])),
            ("Odejmujemy jak liczby naturalne, od prawej, z pożyczaniem tam, gdzie górna cyfra jest za mała.",
             "\n".join([wiersz(fa, n), wiersz(fb, n, "−"), kreska(n), wiersz([c if c != "," else "" for c in fw], n)])),
            ("W wyniku wstawiamy przecinek pod przecinkami.", "\n".join([wiersz(fa, n), wiersz(fb, n, "−"), kreska(n), wiersz(fw, n)])),
        ],
        f"{sa0} − {str(b).replace('.', ',')} = {fw}",
        "Sprawdzenie: do różnicy dodajemy odjemnik.", f"{fw} + {fb} = {fa}",
    )


def dziesietny_na_zwykly():
    return temat(
        "dziesietny-na-zwykly", "Ułamek dziesiętny na zwykły",
        "Liczba miejsc po przecinku mówi, ile zer ma mianownik: 1 miejsce → 10, 2 miejsca → 100, 3 miejsca → 1000.",
        [
            ("Zamieniamy 0,35 na ułamek zwykły. Liczymy miejsca po przecinku: są 2.", "0,35  →  2 miejsca"),
            ("Mianownik to 1 z dwoma zerami: 100. Licznik to liczba po przecinku bez zer z przodu: 35.", "0,35 = {35/100}"),
            ("Skracamy, jeśli się da. NWD(35, 100) = 5: 35 : 5 = 7 i 100 : 5 = 20.", "{35/100} = {7/20}"),
            ("Gdy jest część całkowita, zostaje ona przed ułamkiem: 2,4 = 2{4/10} = 2{2/5}.", "2,4 = 2{4/10} = 2{2/5}"),
        ],
        "0,35 = {7/20}",
        "Sprawdzenie: {7/20} = {35/100} = 0,35 (rozszerzamy do mianownika 100).", "{7/20} = {35/100}",
    )


def dziesietne_porownywanie():
    return temat(
        "porownywanie-dziesietnych", "Porównywanie ułamków dziesiętnych",
        "Najpierw porównujemy części całkowite, potem — po wyrównaniu liczby miejsc zerami — części dziesiętne od lewej.",
        [
            ("Porównujemy 3,45 i 3,5. Części całkowite są równe (3 = 3), więc patrzymy na część po przecinku.", "\n".join([wiersz(list("3,45"), 4, "", 1), wiersz(list("3,5") + [""], 4, "", 1)])),
            ("Wyrównujemy liczbę miejsc po przecinku, dopisując zero: 3,5 = 3,50.", "\n".join([wiersz(list("3,45"), 4, "", 1), wiersz(list("3,5") + ["^0"], 4, "", 1)])),
            ("Porównujemy po kolei: dziesiąte 4 < 5. Już tu widać, że 3,45 jest mniejsze.", "\n".join([wiersz(znacz("3,45", {2: "!"}), 4, "", 1), wiersz(znacz("3,50", {2: "!"}), 4, "", 1),
                                                                         wiersz(["", "", "↑", ""], 4, "", 1), "  " + zl("4 < 5")])),
        ],
        "3,45 < 3,5",
        "Uwaga: długość zapisu nie decyduje — 3,5 jest większe od 3,45, mimo że ma mniej cyfr.", "3,5 = 3,50 > 3,45",
        siatka=True,
    )


def dwumianowane():
    return temat(
        "wyrazenia-dwumianowane", "Wyrażenia dwumianowane jako ułamki dziesiętne",
        "Zapis w dwóch jednostkach zamieniamy na jedną jednostkę w postaci ułamka dziesiętnego.",
        [
            ("Zamieniamy 2 m 45 cm na metry. 1 cm to setna część metra, więc 45 cm = 0,45 m.", "1 m = 100 cm\n45 cm = {45/100} m = 0,45 m"),
            ("Metry zostają jako część całkowita: 2 m + 0,45 m = 2,45 m.", "2 m 45 cm = 2,45 m"),
            ("Uwaga na grosze: 3 zł 5 gr = 3,05 zł (5 setnych, a nie 5 dziesiątych).", "3 zł 5 gr = 3,05 zł"),
            ("Gdy drugiej jednostki jest tysiąc razy mniej (g w kg): 4 kg 250 g = 4,250 kg = 4,25 kg.", "4 kg 250 g = 4,25 kg"),
        ],
        "2 m 45 cm = 2,45 m",
        "Sprawdzenie: 2,45 m · 100 = 245 cm.", "2,45 · 100 = 245",
    )


TEMATY = {
    "Liczby i działania": [pamiec_dod_odj(), przez_10_100(), dzielenie_z_reszta(), kolejnosc_dzialan(), os_liczbowa(), o_ile_ile_razy()],
    "Systemy zapisywania liczb": [porownywanie_naturalnych(), jednostki_masy(), jednostki_dlugosci(), zlote_grosze(), rzymskie(), czas()],
    "Ułamki dziesiętne": [dziesietny_na_zwykly(), dziesietne_porownywanie(), dziesietne_dodawanie(), dziesietne_odejmowanie(), dwumianowane()],
}
