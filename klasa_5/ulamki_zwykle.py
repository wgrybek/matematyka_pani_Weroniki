from fractions import Fraction
import math
import random

from rozwiazania import roz


def _u(licznik, mianownik) -> str:
    return f"\\frac{{{licznik}}}{{{mianownik}}}"


def _mx(cale, licznik, mianownik) -> str:
    """Liczba mieszana (albo sam ułamek, gdy całości brak) — kod LaTeX."""
    return f"{cale}\\frac{{{licznik}}}{{{mianownik}}}" if cale else _u(licznik, mianownik)


def kroki_konca(W: int, S: int, N: int, domknij: bool = True) -> list[str]:
    """Od „W całości i S/N” do wyniku w najprostszej postaci: skracanie, wyłączanie całości, dodanie całości.

    Ostatnia linia zwykle kończy się wynikiem; gdy nic nie trzeba robić, zwraca pustą listę
    (wtedy wynik stoi już w linii poprzedniej)."""
    if S == 0 or N == 0:
        return []
    linie, zrobiono = [], False
    s, n = S, N
    g = math.gcd(S, N)
    if g > 1:
        s, n = S // g, N // g
        prawa = f"{s}" if n == 1 else _u(s, n)
        linie.append(f"\\text{{skracam przez }}{g}\\text{{: }}{_u(S, N)} = \\frac{{{S} : {g}}}{{{N} : {g}}} = {prawa}")
        zrobiono = True
    q = 0
    if n == 1:
        q, s = s, 0
    elif s >= n:
        q, r = divmod(s, n)
        linie.append(
            f"\\text{{wyłączam całości: }}{s} : {n} = {q}\\text{{ reszta }}{r}"
            f"\\;\\Rightarrow\\; {_u(s, n)} = {q}{_u(r, n)}"
        )
        s = r
        zrobiono = True
    if not zrobiono and not (domknij and W):
        return []
    if W:
        if s == 0:
            linie.append(f"{W} + {q} = {W + q}")
        elif q:
            linie.append(f"{W} + {q}{_u(s, n)} = {W + q}{_u(s, n)}")
        else:
            linie.append(f"{W} + {_u(s, n)} = {W}{_u(s, n)}")
    return linie


def _calosci(c1: int, znak: str, c2: int, wynik: int) -> str:
    if c1 and c2:
        return f"\\text{{całości: }}{c1} {znak} {c2} = {wynik}"
    return f"\\text{{całości zostają: }}{wynik}"


def kroki_wspolnego_mianownika(c1, r1, m1, c2, r2, m2, znak):
    """Linie sprowadzania dwóch (mieszanych) ułamków do wspólnego mianownika; zwraca (linie, N, a, b)."""
    N = math.lcm(m1, m2)
    if m1 == m2:
        return [], N, r1, r2
    k1, k2 = N // m1, N // m2
    a, b = r1 * k1, r2 * k2
    linie = [f"\\text{{wspólny mianownik: NWW}}({m1}, {m2}) = {N}"]
    for r, m, k, nowy in ((r1, m1, k1, a), (r2, m2, k2, b)):
        if k > 1:
            linie.append(f"\\text{{rozszerzam: }}{_u(r, m)} = \\frac{{{r} \\cdot {k}}}{{{m} \\cdot {k}}} = {_u(nowy, N)}")
    if c1 or c2:
        linie.append(f"{_mx(c1, r1, m1)} {znak} {_mx(c2, r2, m2)} = {_mx(c1, a, N)} {znak} {_mx(c2, b, N)}")
    return linie, N, a, b


def kroki_sumy(c1, a, c2, b, N) -> list[str]:
    """Dodawanie c1 a/N + c2 b/N (ułamki o tym samym mianowniku) do wyniku w najprostszej postaci."""
    W, S = c1 + c2, a + b
    if W:
        linie = [f"{_calosci(c1, '+', c2, W)}\\text{{, ułamki: }}{_u(a, N)} + {_u(b, N)} = {_u(S, N)}"]
    else:
        linie = [f"{_u(a, N)} + {_u(b, N)} = \\frac{{{a} + {b}}}{{{N}}} = {_u(S, N)}"]
    return linie + kroki_konca(W, S, N)


def kroki_roznicy(c1, a, c2, b, N) -> list[str]:
    """Odejmowanie c1 a/N − c2 b/N (ułamki o tym samym mianowniku), z pożyczaniem całości, gdy trzeba."""
    linie = []
    A = a
    if a < b:
        linie.append(
            f"\\text{{ułamek }}{_u(a, N)}\\text{{ jest mniejszy niż }}{_u(b, N)}\\text{{, więc pożyczam 1 całość: }}"
            f"{_mx(c1, a, N)} = {_mx(c1 - 1, N + a, N)}"
        )
        c1, A = c1 - 1, N + a
    W, S = c1 - c2, A - b
    if S == 0:
        linie.append(
            f"\\text{{ułamki się znoszą: }}{_u(A, N)} - {_u(b, N)} = 0\\text{{, zostają całości: }}{c1} - {c2} = {W}"
        )
        return linie
    if W:
        linie.append(f"{_calosci(c1, '-', c2, W)}\\text{{, ułamki: }}{_u(A, N)} - {_u(b, N)} = {_u(S, N)}")
    else:
        linie.append(f"{_u(A, N)} - {_u(b, N)} = \\frac{{{A} - {b}}}{{{N}}} = {_u(S, N)}")
    return linie + kroki_konca(W, S, N)


def _rozbij(u: Fraction):
    """Ułamek → (całości, licznik reszty, mianownik) tak, jak go widać w zadaniu."""
    c, r = divmod(u.numerator, u.denominator)
    return c, r, u.denominator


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
            "rozwiazanie": roz(
                "Dzielimy licznik przez mianownik. Iloraz to liczba całości, reszta to nowy licznik, "
                "a mianownik zostaje taki sam. Jeśli da się skrócić część ułamkową, skracamy.",
                f"{licznik} : {mianownik} = {calosci}\\text{{ reszta }}{reszta}",
                f"{_u(licznik, mianownik)} = {calosci}{_u(reszta, mianownik)}",
                *kroki_konca(calosci, reszta, mianownik, domknij=False),
            ),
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
        "rozwiazanie": roz(
            "Mnożymy całości przez mianownik i dodajemy licznik — to jest nowy licznik. Mianownik zostaje taki sam.",
            f"{calosci} \\cdot {mianownik} + {reszta} = {calosci * mianownik} + {reszta} = {licznik_niewlasciwy}",
            f"{calosci}{_u(reszta, mianownik)} = {_u(licznik_niewlasciwy, mianownik)}",
        ),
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
            "rozwiazanie": roz(
                "Kreska ułamkowa oznacza dzielenie: dzielną zapisujemy w liczniku, a dzielnik w mianowniku.",
                f"{a} : {b} = {_u(a, b)}",
            ),
        }

    a = random.randint(1, 25)
    b = random.randint(2, 16)
    return {
        "temat": "Ułamek jako dzielenie",
        "polecenie": "Zapisz podany ułamek za pomocą ilorazu:",
        "tresc_latex": f"\\frac{{{a}}}{{{b}}} =",
        "odpowiedz_latex": f"{a} : {b}",
        "rozwiazanie": roz(
            "Kreska ułamkowa oznacza dzielenie: licznik dzielimy przez mianownik.",
            f"{_u(a, b)} = {a} : {b}",
        ),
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
        "rozwiazanie": roz(
            "Skracanie to dzielenie licznika i mianownika przez tę samą liczbę. Szukamy największej liczby, "
            "przez którą dzielą się oba (NWD) — wtedy skrócimy ułamek od razu do końca.",
            f"\\text{{NWD}}({licznik}, {mianownik}) = {k}",
            f"{_u(licznik, mianownik)} = \\frac{{{licznik} : {k}}}{{{mianownik} : {k}}} = {_u(podstawa.numerator, podstawa.denominator)}",
        ),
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

    linie = [f"\\text{{wspólny mianownik: NWW}}({m1}, {m2}) = {nww}"]
    for l, m, nl in ((l1, m1, nowy_l1), (l2, m2, nowy_l2)):
        k = nww // m
        if k > 1:
            linie.append(f"{_u(l, m)} = \\frac{{{l} \\cdot {k}}}{{{m} \\cdot {k}}} = {_u(nl, nww)}\\text{{ (mnożę przez {k}, bo {nww} : {m} = {k})}}")
        else:
            linie.append(f"{_u(l, m)}\\text{{ — mianownik jest już równy {nww}, ułamek zostaje}}")
    odpowiedz = f"\\frac{{{nowy_l1}}}{{{nww}}} \\quad \\text{{oraz}} \\quad \\frac{{{nowy_l2}}}{{{nww}}}"
    linie.append(f"\\text{{razem: }}{odpowiedz}")
    return {
        "temat": "Wspólny mianownik",
        "polecenie": "Sprowadź podane ułamki do wspólnego mianownika:",
        "tresc_latex": f"\\frac{{{l1}}}{{{m1}}} \\quad \\text{{oraz}} \\quad \\frac{{{l2}}}{{{m2}}}",
        "odpowiedz_latex": odpowiedz,
        "rozwiazanie": roz(
            "Wspólny mianownik to najmniejsza liczba, na którą dzielą się oba mianowniki (NWW). "
            "Każdy ułamek rozszerzamy tak, żeby miał ten mianownik: mnożymy licznik i mianownik przez tę samą liczbę.",
            *linie,
        ),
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
        sposob = "Rozszerzamy jeden z ułamków i sprawdzamy, czy dostaniemy drugi."
        linie = [
            f"{a_tex} = \\frac{{{u.numerator} \\cdot {k}}}{{{u.denominator} \\cdot {k}}} = {b_tex}",
            f"{a_tex}\\text{{ i }}{b_tex}\\text{{ to ten sam ułamek, więc wstawiamy znak }}=",
        ]
    elif tryb == "wspolny_mianownik":
        m = random.randint(5, 25)
        l1, l2 = random.sample(range(1, m), 2)
        u1, u2 = Fraction(l1, m), Fraction(l2, m)
        a_tex = f"\\frac{{{l1}}}{{{m}}}"
        b_tex = f"\\frac{{{l2}}}{{{m}}}"
        znak = "<" if u1 < u2 else ">"
        sposob = "Mianowniki są takie same, więc większy jest ten ułamek, który ma większy licznik."
        linie = [
            f"\\text{{liczniki: }}{l1}\\text{{ i }}{l2}\\text{{, a }}{l1} {znak} {l2}",
            f"{a_tex} {znak} {b_tex}\\text{{, więc wstawiamy znak }}{znak}",
        ]
    elif tryb == "wspolny_licznik":
        l = random.randint(2, 12)
        m1, m2 = random.sample(range(l + 2, 32), 2)
        u1, u2 = Fraction(l, m1), Fraction(l, m2)
        a_tex = f"\\frac{{{l}}}{{{m1}}}"
        b_tex = f"\\frac{{{l}}}{{{m2}}}"
        znak = "<" if u1 < u2 else ">"
        sposob = ("Liczniki są takie same, więc patrzymy na mianowniki. Im większy mianownik, "
                  "tym mniejsze części, czyli tym mniejszy ułamek.")
        linie = [
            f"\\text{{mianowniki: }}{m1}\\text{{ i }}{m2}\\text{{, a }}{m1} {'<' if m1 < m2 else '>'} {m2}",
            f"{a_tex} {znak} {b_tex}\\text{{, więc wstawiamy znak }}{znak}",
        ]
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
        sposob = "Całości są takie same, więc porównujemy same części ułamkowe — po sprowadzeniu do wspólnego mianownika."
        nww = math.lcm(m1, m2)
        a, b = r1 * (nww // m1), r2 * (nww // m2)
        linie = [
            f"\\text{{całości są równe ({c}), porównuję: }}\\frac{{{r1}}}{{{m1}}}\\text{{ i }}\\frac{{{r2}}}{{{m2}}}",
            f"\\text{{wspólny mianownik: NWW}}({m1}, {m2}) = {nww}",
            f"\\frac{{{r1}}}{{{m1}}} = \\frac{{{a}}}{{{nww}}}\\text{{ i }}\\frac{{{r2}}}{{{m2}}} = \\frac{{{b}}}{{{nww}}}",
            f"\\frac{{{a}}}{{{nww}}} {znak} \\frac{{{b}}}{{{nww}}}\\text{{, więc wstawiamy znak }}{znak}",
        ]

    return {
        "temat": "Porównywanie ułamków",
        "polecenie": "Wstaw odpowiedni znak (<, > lub =):",
        "tresc_latex": f"{a_tex} [KROK] {b_tex}",
        "odpowiedz_latex": znak,
        "rozwiazanie": roz(sposob, *linie),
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

    linie, N, a, b = kroki_wspolnego_mianownika(c1, r1, m1, c2, r2, m2, "+")
    linie += kroki_sumy(c1, a, c2, b, N)
    return {
        "temat": "Dodawanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{t1} + {t2} =",
        "odpowiedz_latex": latex_ulamek(suma, jako_liczba_mieszana=True),
        "rozwiazanie": roz(
            "Ułamki o różnych mianownikach najpierw sprowadzamy do wspólnego mianownika. Potem dodajemy "
            "liczniki (mianownik przepisujemy), a całości dodajemy osobno. Na końcu skracamy i wyłączamy całości.",
            *linie,
        ),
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

    (d1, p1, n1), (d2, p2, n2) = _rozbij(u1), _rozbij(u2)
    linie, N, a, b = kroki_wspolnego_mianownika(d1, p1, n1, d2, p2, n2, "-")
    linie += kroki_roznicy(d1, a, d2, b, N)
    return {
        "temat": "Odejmowanie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{_zapis_zwykly_lub_mieszany(u1)} - {_zapis_zwykly_lub_mieszany(u2)} =",
        "odpowiedz_latex": latex_ulamek(roznica, jako_liczba_mieszana=True),
        "rozwiazanie": roz(
            "Ułamki o różnych mianownikach najpierw sprowadzamy do wspólnego mianownika. Potem odejmujemy "
            "liczniki (mianownik przepisujemy), a całości odejmujemy osobno. Gdy ułamek jest za mały, "
            "pożyczamy jedną całość.",
            *linie,
        ),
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
        x = c_m * m + r_m
        sposob = ("Liczbę mieszaną zamieniamy na ułamek niewłaściwy, mnożymy licznik przez liczbę naturalną, "
                  "mianownik przepisujemy. Na końcu skracamy i wyłączamy całości.")
        linie = [
            f"{c_m}{_u(r_m, m)} = \\frac{{{c_m} \\cdot {m} + {r_m}}}{{{m}}} = {_u(x, m)}",
            f"{c} \\cdot {_u(x, m)} = \\frac{{{c} \\cdot {x}}}{{{m}}} = {_u(c * x, m)}",
        ] + kroki_konca(0, c * x, m)
    else:
        m1, m2 = random.randint(3, 12), random.randint(3, 12)
        l1 = random.randint(1, m1 - 1)
        l2 = random.randint(1, m2 - 1)
        wynik = Fraction(l1, m1) * Fraction(l2, m2)
        tresc_latex = f"\\frac{{{l1}}}{{{m1}}} \\cdot \\frac{{{l2}}}{{{m2}}} ="
        sposob = "Mnożymy licznik przez licznik i mianownik przez mianownik. Na końcu skracamy wynik."
        linie = [
            f"{_u(l1, m1)} \\cdot {_u(l2, m2)} = \\frac{{{l1} \\cdot {l2}}}{{{m1} \\cdot {m2}}} = {_u(l1 * l2, m1 * m2)}",
        ] + kroki_konca(0, l1 * l2, m1 * m2)

    return {
        "temat": "Mnożenie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": tresc_latex,
        "odpowiedz_latex": latex_ulamek(wynik, jako_liczba_mieszana=True),
        "rozwiazanie": roz(sposob, *linie),
    }


def dzielenie_ulamkow():
    """Dzielenie ułamków zwykłych i liczb mieszanych."""
    if random.choice([True, False]):
        m1, m2 = random.randint(3, 12), random.randint(3, 12)
        l1 = random.randint(1, m1 - 1)
        l2 = random.randint(1, m2 - 1)
        wynik = Fraction(l1, m1) / Fraction(l2, m2)
        tresc_latex = f"\\frac{{{l1}}}{{{m1}}} : \\frac{{{l2}}}{{{m2}}} ="
        sposob = ("Dzielenie zamieniamy na mnożenie przez odwrotność: drugi ułamek odwracamy "
                  "(licznik z mianownikiem) i mnożymy. Na końcu skracamy i wyłączamy całości.")
        linie = [
            f"{_u(l1, m1)} : {_u(l2, m2)} = {_u(l1, m1)} \\cdot {_u(m2, l2)} = \\frac{{{l1} \\cdot {m2}}}{{{m1} \\cdot {l2}}} = {_u(l1 * m2, m1 * l2)}",
        ] + kroki_konca(0, l1 * m2, m1 * l2)
    else:
        m = random.randint(3, 10)
        l = random.randint(1, m - 1)
        c_m = random.randint(1, 4)
        r_m = random.randint(1, m - 1)
        u1 = Fraction(l, m)
        u2 = Fraction(c_m * m + r_m, m)
        wynik = u1 / u2
        tresc_latex = f"\\frac{{{l}}}{{{m}}} : {c_m}\\frac{{{r_m}}}{{{m}}} ="
        x = c_m * m + r_m
        sposob = ("Liczbę mieszaną zamieniamy na ułamek niewłaściwy. Potem dzielenie zamieniamy na mnożenie "
                  "przez odwrotność. Na końcu skracamy i wyłączamy całości.")
        linie = [
            f"{c_m}{_u(r_m, m)} = \\frac{{{c_m} \\cdot {m} + {r_m}}}{{{m}}} = {_u(x, m)}",
            f"{_u(l, m)} : {_u(x, m)} = {_u(l, m)} \\cdot {_u(m, x)} = \\frac{{{l} \\cdot {m}}}{{{m} \\cdot {x}}} = {_u(l * m, m * x)}",
        ] + kroki_konca(0, l * m, m * x)

    return {
        "temat": "Dzielenie ułamków",
        "polecenie": "Oblicz:",
        "tresc_latex": tresc_latex,
        "odpowiedz_latex": latex_ulamek(wynik, jako_liczba_mieszana=True),
        "rozwiazanie": roz(sposob, *linie),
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
    """Generuje po `liczba_zadan` zadań z każdego wybranego tematu."""
    tematyczne = [t for t in tematy if t in GENERATORY]
    if not tematyczne or liczba_zadan <= 0:
        return []

    zadania = []
    nr = 1
    for temat in tematyczne:
        for _ in range(liczba_zadan):
            zad = GENERATORY[temat]()
            zad["nr"] = nr
            zadania.append(zad)
            nr += 1

    return zadania
