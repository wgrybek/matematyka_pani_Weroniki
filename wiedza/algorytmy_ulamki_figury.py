"""Wiedza, klasa 4 — działy: Ułamki zwykłe, Figury geometryczne, Pola figur, Prostopadłościany i sześciany.
Ułamki zapisujemy jako {licznik/mianownik}. Wyniki liczone programem (assert)."""
from math import gcd
from .algorytmy import temat


def u(a, b) -> str:
    return "{%d/%d}" % (a, b)


def mm(c, a, b) -> str:
    return f"{c}{u(a, b)}"


# ============================================================ UŁAMKI ZWYKŁE
def czesc_calosci():
    return temat(
        "ulamek-jako-czesc-calosci", "Ułamek jako część całości",
        "Mianownik mówi, na ile równych części podzielono całość, a licznik — ile takich części bierzemy.",
        [
            ("Pizzę pocięto na 8 równych kawałków. To mianownik: 8.", "całość = 8 części\nmianownik = 8"),
            ("Zjedzono 3 kawałki. To licznik: 3.", "licznik = 3"),
            ("Zapisujemy: licznik nad kreską ułamkową, mianownik pod kreską.", "{3/8}   ← 3 z 8 części"),
            ("Czytamy: trzy ósme. Zostało 5 kawałków, czyli {5/8} pizzy.", "{3/8} + {5/8} = {8/8} = 1 całość"),
        ],
        "zjedzono {3/8} pizzy",
        "Sprawdzenie: wszystkie części razem to całość.", "{3/8} + {5/8} = 1",
    )


def ulamek_liczby(a=3, b=4, n=20):
    assert n % b == 0
    return temat(
        "ulamek-z-liczby", "Ułamek danej liczby",
        "Liczbę dzielimy przez mianownik (to jedna część), a wynik mnożymy przez licznik.",
        [
            (f"Obliczamy {u(a, b)} z {n}. Mianownik to {b}: dzielimy {n} na {b} równych części.", f"{n} : {b} = {n // b}"),
            (f"Jedna część to {n // b}. Licznik to {a}, więc bierzemy {a} takie części.", f"{a} · {n // b} = {a * n // b}"),
        ],
        f"{u(a, b)} z {n} = {a * n // b}",
        "Sprawdzenie: cała liczba to 4 takie części.", f"{b} · {n // b} = {n}",
    )


def mieszana_na_niewlasciwy(c=3, a=2, b=5):
    return temat(
        "mieszana-na-niewlasciwy", "Liczba mieszana na ułamek niewłaściwy",
        "Całości zamieniamy na ułamki o tym samym mianowniku i dodajemy do ułamka.",
        [
            (f"Zamieniamy {mm(c, a, b)} na ułamek niewłaściwy. Mianownik zostaje: {b}.", f"{mm(c, a, b)} = ?/{b}"),
            (f"Mnożymy całości przez mianownik: {c} · {b} = {c * b}. To tyle {b}-tych części jest w {c} całościach.", f"{c} · {b} = {c * b}"),
            (f"Dodajemy licznik: {c * b} + {a} = {c * b + a}.", f"{c * b} + {a} = {c * b + a}"),
        ],
        f"{mm(c, a, b)} = {u(c * b + a, b)}",
        "Sprawdzenie: odwrotnie — 17 : 5 = 3 r. 2.", f"{c * b + a} : {b} = {c} r. {a}",
    )


def niewlasciwy_na_mieszana(l=17, m=5):
    c, r = divmod(l, m)
    return temat(
        "niewlasciwy-na-mieszana", "Ułamek niewłaściwy na liczbę mieszaną (wyłączanie całości)",
        "Licznik dzielimy przez mianownik: wynik to całości, reszta to nowy licznik.",
        [
            (f"Zamieniamy {u(l, m)}. Dzielimy licznik przez mianownik z resztą.", f"{l} : {m} = {c} r. {r}"),
            (f"Wynik dzielenia ({c}) to liczba całości, reszta ({r}) to licznik, a mianownik zostaje {m}.", f"całości: {c},  reszta: {r}"),
            ("Zapisujemy liczbę mieszaną.", f"{u(l, m)} = {mm(c, r, m)}"),
        ],
        f"{u(l, m)} = {mm(c, r, m)}",
        "Sprawdzenie: zamieniamy z powrotem.", f"{c} · {m} + {r} = {l}",
    )


def rozszerzanie(a=3, b=4, k=5):
    return temat(
        "rozszerzanie-ulamkow", "Rozszerzanie ułamków",
        "Licznik i mianownik mnożymy przez tę samą liczbę (większą od 0). Wartość ułamka się nie zmienia.",
        [
            (f"Rozszerzamy {u(a, b)} przez {k}.", u(a, b)),
            (f"Licznik mnożymy przez {k}: {a} · {k} = {a * k}.", f"{a} · {k} = {a * k}"),
            (f"Mianownik też mnożymy przez {k}: {b} · {k} = {b * k}.", f"{b} · {k} = {b * k}"),
        ],
        f"{u(a, b)} = {u(a * k, b * k)}",
        "Sprawdzenie: skrócenie przez {k} wraca do ułamka wyjściowego.".replace("{k}", str(k)), f"{u(a * k, b * k)} = {u(a, b)}",
    )


def skracanie(a=18, b=24):
    g = gcd(a, b)
    assert g == 6
    return temat(
        "skracanie-ulamkow", "Skracanie ułamków",
        "Licznik i mianownik dzielimy przez ich wspólny dzielnik. Skracamy, aż nie będzie wspólnego dzielnika większego od 1.",
        [
            (f"Skracamy {u(a, b)}. Szukamy wspólnego dzielnika licznika i mianownika. Obie liczby są parzyste, więc dzielimy przez 2.", f"{a} : 2 = {a // 2},   {b} : 2 = {b // 2}\n{u(a, b)} = {u(a // 2, b // 2)}"),
            (f"Szukamy dalej: {a // 2} i {b // 2} dzielą się przez 3.", f"{a // 2} : 3 = {a // 6},   {b // 2} : 3 = {b // 6}\n{u(a // 2, b // 2)} = {u(a // 6, b // 6)}"),
            (f"Czy da się jeszcze skracać? {a // 6} i {b // 6} nie mają wspólnego dzielnika większego od 1 — ułamek jest nieskracalny.", f"{u(a // 6, b // 6)}"),
            (f"Skrót: od razu przez największy wspólny dzielnik ({g}): {a} : {g} = {a // g}, {b} : {g} = {b // g}.", f"{u(a, b)} = {u(a // g, b // g)}"),
        ],
        f"{u(a, b)} = {u(a // g, b // g)}",
        "Sprawdzenie: rozszerzamy z powrotem przez 6.", f"{u(a // g, b // g)} = {u(a, b)}",
    )


def porownywanie(a=3, b=4, c=5, d=6):
    w = b * d // gcd(b, d)
    assert w == 12 and a * (w // b) < c * (w // d)
    return temat(
        "porownywanie-ulamkow", "Porównywanie ułamków",
        "Ten sam mianownik — większy licznik; ten sam licznik — mniejszy mianownik; różne mianowniki — sprowadzamy do wspólnego.",
        [
            ("Gdy mianowniki są równe, większy jest ułamek z większym licznikiem: {3/8} < {5/8}.", "{3/8} < {5/8}"),
            ("Gdy liczniki są równe, większy jest ułamek z MNIEJSZYM mianownikiem (części są większe): {1/3} > {1/5}.", "{1/3} > {1/5}"),
            (f"Różne mianowniki, np. {u(a, b)} i {u(c, d)}. Szukamy wspólnego mianownika: najmniejsza liczba, w którą wchodzą {b} i {d}, to {w}.", f"{b} i {d}  →  {w}"),
            (f"Rozszerzamy: {u(a, b)} przez {w // b} oraz {u(c, d)} przez {w // d}.", f"{u(a, b)} = {u(a * w // b, w)}\n{u(c, d)} = {u(c * w // d, w)}"),
            (f"Porównujemy liczniki: {a * w // b} < {c * w // d}.", f"{u(a * w // b, w)} < {u(c * w // d, w)}"),
        ],
        f"{u(a, b)} < {u(c, d)}",
        "Sprawdzenie na rysunku: {5/6} to tylko {1/6} do całości, a {3/4} to {1/4} do całości, więc {5/6} jest bliżej całości.", "{3/4} < {5/6}",
    )


def dodawanie_te_same(a=3, b=7, m=8):
    s = a + b
    c, r = divmod(s, m)
    g = gcd(r, m)
    return temat(
        "dodawanie-ulamkow-ten-sam-mianownik", "Dodawanie ułamków o tych samych mianownikach",
        "Dodajemy liczniki, mianownik przepisujemy. Gdy wynik jest niewłaściwy — wyłączamy całości, a ułamek skracamy.",
        [
            (f"Dodajemy {u(a, m)} + {u(b, m)}. Mianowniki są takie same, więc mianownik przepisujemy.", f"{u(a, m)} + {u(b, m)} = ?/{m}"),
            (f"Dodajemy liczniki: {a} + {b} = {s}.", f"{u(a, m)} + {u(b, m)} = {u(s, m)}"),
            (f"Ułamek {u(s, m)} jest niewłaściwy. Wyłączamy całości: {s} : {m} = {c} r. {r}.", f"{u(s, m)} = {mm(c, r, m)}"),
            (f"Skracamy ułamek przy całości przez {g}: {r} : {g} = {r // g}, {m} : {g} = {m // g}.", f"{mm(c, r, m)} = {mm(c, r // g, m // g)}"),
        ],
        f"{u(a, m)} + {u(b, m)} = {mm(c, r // g, m // g)}",
        "Sprawdzenie: odejmujemy jeden składnik od sumy (jako ułamki niewłaściwe).", f"{u(s, m)} − {u(b, m)} = {u(a, m)}",
    )


def dodawanie_mieszanych():
    return temat(
        "dodawanie-liczb-mieszanych", "Dodawanie liczb mieszanych",
        "Dodajemy osobno całości i osobno ułamki. Jeśli ułamki dadzą więcej niż całość — wyłączamy całość.",
        [
            ("Dodajemy 2{3/5} + 1{4/5}. Zapisujemy całości i ułamki osobno.", "2{3/5} + 1{4/5}\ncałości: 2 + 1 = 3\nułamki: {3/5} + {4/5} = ?"),
            ("Dodajemy ułamki: {3/5} + {4/5} = {7/5}.", "{3/5} + {4/5} = {7/5}"),
            ("{7/5} to więcej niż całość. Wyłączamy: {7/5} = 1{2/5}.", "{7/5} = 1{2/5}"),
            ("Dodajemy całości: 3 + 1 = 4. Zostaje ułamek {2/5}.", "3 + 1{2/5} = 4{2/5}"),
        ],
        "2{3/5} + 1{4/5} = 4{2/5}",
        "Sprawdzenie na ułamkach niewłaściwych: 2{3/5} = {13/5}, 1{4/5} = {9/5}.", "{13/5} + {9/5} = {22/5} = 4{2/5}",
    )


def odejmowanie_od_calosci():
    return temat(
        "odejmowanie-ulamka-od-calosci", "Odejmowanie ułamka od liczby naturalnej",
        "Z liczby naturalnej „pożyczamy” jedną całość i zamieniamy ją na ułamek o odpowiednim mianowniku.",
        [
            ("Obliczamy 4 − {3/7}. Nie da się odjąć ułamka od samej całości, więc pożyczamy 1 z liczby 4.", "4 = 3 + 1"),
            ("Całość zamieniamy na ułamek o mianowniku 7: 1 = {7/7}.", "4 = 3{7/7}"),
            ("Odejmujemy ułamki: {7/7} − {3/7} = {4/7}. Całości zostają: 3.", "3{7/7} − {3/7} = 3{4/7}"),
        ],
        "4 − {3/7} = 3{4/7}",
        "Sprawdzenie: dodajemy odjemnik do różnicy.", "3{4/7} + {3/7} = 3{7/7} = 4",
    )


def ulamek_dzielenie():
    return temat(
        "ulamek-jako-wynik-dzielenia", "Ułamek jako wynik dzielenia",
        "Kreska ułamkowa to znak dzielenia: licznik : mianownik.",
        [
            ("3 czekolady dzielimy po równo między 4 osoby. Każda dostaje 3 : 4.", "3 : 4"),
            ("Dzielenie zapisujemy jako ułamek: dzielna to licznik, dzielnik to mianownik.", "3 : 4 = {3/4}"),
            ("Gdy dzielna jest większa od dzielnika, wynik to ułamek niewłaściwy, który zamieniamy na liczbę mieszaną: 7 : 4 = {7/4} = 1{3/4}.", "7 : 4 = {7/4} = 1{3/4}"),
        ],
        "3 : 4 = {3/4}",
        "Sprawdzenie: 4 części po {3/4} dają 3 całości.", "4 · {3/4} = {12/4} = 3",
    )


# ============================================================ FIGURY GEOMETRYCZNE
def obwod_prostokata(a=8, b=5):
    return temat(
        "obwod-prostokata", "Obwód prostokąta i kwadratu",
        "Obwód to suma długości wszystkich boków.",
        [
            (f"Prostokąt ma boki {a} cm i {b} cm. Przeciwległe boki są równe, więc ma dwa boki {a} cm i dwa boki {b} cm.", f"{a} + {b} + {a} + {b}"),
            (f"Zamiast dodawać cztery liczby: obwód = 2 · (a + b). Najpierw suma sąsiednich boków: {a} + {b} = {a + b}.", f"{a} + {b} = {a + b}"),
            (f"Mnożymy przez 2: 2 · {a + b} = {2 * (a + b)}.", f"2 · {a + b} = {2 * (a + b)}"),
            ("Kwadrat ma 4 równe boki: obwód = 4 · a. Np. a = 7 cm → 4 · 7 = 28 cm.", "4 · 7 = 28"),
        ],
        f"obwód prostokąta = {2 * (a + b)} cm",
        "Sprawdzenie: dodajemy wszystkie boki.", f"{a} + {b} + {a} + {b} = {2 * (a + b)}",
    )


def skala():
    return temat(
        "skala", "Skala na planie",
        "Skala 1 : 1000 oznacza, że 1 cm na planie to 1000 cm w rzeczywistości.",
        [
            ("Skala planu to 1 : 1000. Odcinek na planie ma 6 cm. Ile to w rzeczywistości?", "1 cm na planie = 1000 cm w rzeczywistości"),
            ("Mnożymy długość na planie przez drugą liczbę skali: 6 · 1000 = 6000 cm.", "6 · 1000 = 6000 cm"),
            ("Zamieniamy na metry: 6000 cm : 100 = 60 m.", "6000 cm = 60 m"),
            ("W drugą stronę: 60 m = 6000 cm, a na planie to 6000 : 1000 = 6 cm.", "6000 : 1000 = 6 cm"),
        ],
        "6 cm na planie to 60 m w rzeczywistości",
        "Sprawdzenie: 60 m = 6000 cm, a 6000 cm : 1000 = 6 cm.", "6000 : 1000 = 6",
    )


def rodzaje_katow():
    return temat(
        "rodzaje-katow", "Rodzaje kątów",
        "Rodzaj kąta rozpoznajemy, porównując jego miarę z 90° i 180°.",
        [
            ("Kąt mniejszy niż 90° (większy od 0°) to kąt ostry. Np. 35°.", "0° < 35° < 90°   →   ostry"),
            ("Kąt równy 90° to kąt prosty (róg kartki).", "90°   →   prosty"),
            ("Kąt między 90° a 180° to kąt rozwarty. Np. 120°.", "90° < 120° < 180°   →   rozwarty"),
            ("Kąt równy 180° to kąt półpełny (ramiona tworzą prostą), a 360° to kąt pełny.", "180° → półpełny,   360° → pełny"),
        ],
        "35° — ostry;  90° — prosty;  120° — rozwarty",
        "Kolejność od najmniejszego: ostry, prosty, rozwarty, półpełny, pełny.", "35° < 90° < 120° < 180° < 360°",
    )


def mierzenie_kata():
    return temat(
        "mierzenie-kata", "Mierzenie kąta kątomierzem",
        "Środek kątomierza kładziemy na wierzchołku, a jedno ramię kąta ma przechodzić przez 0° na skali.",
        [
            ("Środek kątomierza (mały otwór lub kreska) kładziemy dokładnie na wierzchołku kąta.", ""),
            ("Dolną linię kątomierza układamy wzdłuż jednego ramienia kąta, tak żeby ramię przechodziło przez 0° na skali.", ""),
            ("Wybieramy skalę, która zaczyna się od 0° na naszym ramieniu (jest wewnętrzna i zewnętrzna).", ""),
            ("Odczytujemy liczbę stopni w miejscu, gdzie drugie ramię przecina skalę. Gdy ramię jest za krótkie, przedłużamy je linijką.", "np. 65°"),
        ],
        "kąt ma 65°",
        "Sprawdzenie: kąt ostry musi mieć mniej niż 90°.", "65° < 90°  →  ostry",
    )


# ============================================================ POLA FIGUR
def pole_prostokata(a=9, b=4):
    return temat(
        "pole-prostokata", "Pole prostokąta i kwadratu",
        "Pole prostokąta to iloczyn długości jego sąsiednich boków. Wynik podajemy w jednostkach kwadratowych (cm², m²…).",
        [
            (f"Prostokąt ma boki {a} cm i {b} cm. Pole wyrażamy w cm².", f"a = {a} cm,  b = {b} cm"),
            (f"Mnożymy długości boków: P = a · b = {a} · {b} = {a * b}.", f"P = {a} · {b} = {a * b}"),
            ("Dopisujemy jednostkę kwadratową — bo mnożymy cm przez cm.", f"P = {a * b} cm²"),
            ("Kwadrat: P = a · a. Np. bok 6 cm → 6 · 6 = 36 cm².", "6 · 6 = 36 cm²"),
        ],
        f"pole = {a * b} cm²",
        "Sprawdzenie: pole to liczba kwadracików 1 cm × 1 cm — jest ich 4 rzędy po 9.", f"4 · 9 = {a * b}",
    )


def jednostki_pola():
    return temat(
        "jednostki-pola", "Zamiana jednostek pola",
        "1 cm² = 100 mm²,  1 m² = 10 000 cm²,  1 a = 100 m²,  1 ha = 100 a = 10 000 m². Na mniejszą jednostkę — mnożymy.",
        [
            ("Zamieniamy 5 m² na cm². Zapisujemy zależność: 1 m² = 10 000 cm².", "1 m² = 10 000 cm²"),
            ("Mnożymy: 5 · 10 000 = 50 000.", "5 · 10 000 = 50 000"),
            ("Zamieniamy 3 ha na ary: 1 ha = 100 a, więc 3 · 100 = 300 a.", "3 ha = 300 a"),
            ("W drugą stronę dzielimy: 20 000 m² : 10 000 = 2 ha.", "20 000 m² = 2 ha"),
        ],
        "5 m² = 50 000 cm²",
        "Zapamiętaj: jednostki pola zmieniają się „setkami” (100 razy), nie dziesiątkami.", "1 m = 100 cm, ale 1 m² = 100 · 100 cm²",
    )


def pole_zlozone():
    return temat(
        "pole-figury-zlozonej", "Pole figury złożonej",
        "Figurę dzielimy na prostokąty (albo dopełniamy do prostokąta), liczymy pola części i dodajemy (odejmujemy).",
        [
            ("Figura ma kształt litery L. Dzielimy ją na dwa prostokąty: poziomy 10 cm × 3 cm i pionowy 4 cm × 3 cm.", "prostokąt 1: 10 cm × 3 cm\nprostokąt 2:  4 cm × 3 cm"),
            ("Liczymy pola osobno.", "P₁ = 10 · 3 = 30 cm²\nP₂ =  4 · 3 = 12 cm²"),
            ("Dodajemy pola części.", "30 + 12 = 42 cm²"),
            ("Inny sposób: dopełniamy L do dużego prostokąta 10 cm × 6 cm (60 cm²) i odejmujemy puste miejsce 6 cm × 3 cm (18 cm²).", "10 · 6 = 60 cm²\n 6 · 3 = 18 cm²\n60 − 18 = 42 cm²"),
        ],
        "pole figury = 42 cm²",
        "Sprawdzenie: wynik nie zależy od sposobu podziału.", "30 + 12 = 42",
    )


# ============================================================ PROSTOPADŁOŚCIANY I SZEŚCIANY
def pole_powierzchni(a=5, b=3, c=4):
    p1, p2, p3 = a * b, a * c, b * c
    assert 2 * (p1 + p2 + p3) == 94
    return temat(
        "pole-powierzchni-prostopadloscianu", "Pole powierzchni prostopadłościanu",
        "Prostopadłościan ma 6 ścian — trzy pary jednakowych prostokątów. Pole powierzchni to suma pól wszystkich ścian.",
        [
            (f"Prostopadłościan ma wymiary {a} cm, {b} cm i {c} cm. Rozpoznajemy trzy pary ścian.", f"podstawy: {a} × {b}\nściany boczne: {a} × {c} oraz {b} × {c}"),
            ("Liczymy pole każdej ściany.", f"{a} · {b} = {p1} cm²\n{a} · {c} = {p2} cm²\n{b} · {c} = {p3} cm²"),
            ("Każda ściana występuje dwa razy: dodajemy pola trzech różnych ścian i mnożymy przez 2.", f"{p1} + {p2} + {p3} = {p1 + p2 + p3}\n2 · {p1 + p2 + p3} = {2 * (p1 + p2 + p3)}"),
        ],
        f"pole powierzchni = {2 * (p1 + p2 + p3)} cm²",
        "Sześcian o krawędzi a ma 6 jednakowych ścian: P = 6 · a · a.", "krawędź 3 cm: 6 · 9 = 54 cm²",
    )


def suma_krawedzi(a=5, b=3, c=4):
    return temat(
        "suma-krawedzi", "Suma długości krawędzi prostopadłościanu",
        "Prostopadłościan ma 12 krawędzi: po 4 o każdej z trzech długości.",
        [
            (f"Wymiary: {a} cm, {b} cm, {c} cm. Są trzy grupy krawędzi po 4 sztuki.", f"4 krawędzie po {a} cm\n4 krawędzie po {b} cm\n4 krawędzie po {c} cm"),
            (f"Dodajemy wymiary: {a} + {b} + {c} = {a + b + c}.", f"{a} + {b} + {c} = {a + b + c}"),
            (f"Mnożymy przez 4: 4 · {a + b + c} = {4 * (a + b + c)}.", f"4 · {a + b + c} = {4 * (a + b + c)}"),
        ],
        f"suma krawędzi = {4 * (a + b + c)} cm",
        "Sześcian o krawędzi a ma 12 jednakowych krawędzi: 12 · a.", "a = 3 cm: 12 · 3 = 36 cm",
    )


TEMATY = {
    "Ułamki zwykłe": [
        czesc_calosci(), ulamek_liczby(), mieszana_na_niewlasciwy(), niewlasciwy_na_mieszana(), rozszerzanie(), skracanie(),
        porownywanie(), dodawanie_te_same(), dodawanie_mieszanych(), odejmowanie_od_calosci(), ulamek_dzielenie(),
    ],
    "Figury geometryczne": [rodzaje_katow(), mierzenie_kata(), obwod_prostokata(), skala()],
    "Pola figur": [pole_prostokata(), jednostki_pola(), pole_zlozone()],
    "Prostopadłościany i sześciany": [pole_powierzchni(), suma_krawedzi()],
}
