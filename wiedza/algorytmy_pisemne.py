"""Wiedza, klasa 4 — dział „Działania pisemne”: dodawanie, odejmowanie, mnożenie (zapis w słupku, krok po kroku).
Liczby w przykładach są liczone programem, więc wynik zawsze się zgadza."""
from .algorytmy import temat, wiersz, kreska, przekresl, znacz, zl, cz

RZEDY = ["jedności", "dziesiątki", "setki", "tysiące", "dziesiątki tysięcy", "setki tysięcy"]
RZEDY_DOP = ["jedności", "dziesiątek", "setek", "tysięcy", "dziesiątek tysięcy", "setek tysięcy"]


def _sp(n: int) -> str:
    """Liczba ze spacją co trzy cyfry (od 10 000)."""
    s = f"{n:,}".replace(",", " ")
    return s if n >= 10000 else str(n)


def dodawanie(a: int, b: int):
    sa, sb = str(a), str(b)
    n = max(len(sa), len(sb)) + 1
    da, db = [int(c) for c in sa[::-1]], [int(c) for c in sb[::-1]]
    kroki = []
    kroki.append((
        f"Zapisujemy liczby jedna pod drugą: jedności pod jednościami, dziesiątki pod dziesiątkami itd. "
        f"Dodajemy od prawej strony, czyli od jedności.",
        "\n".join([wiersz(sa, n), wiersz(sb, n, "+"), kreska(n)]),
    ))
    przen, wynik, przen_wiersz = 0, [], [""] * n
    for i in range(max(len(da), len(db))):
        x = da[i] if i < len(da) else 0
        y = db[i] if i < len(db) else 0
        s = x + y + przen
        przen_przed = przen
        zapis_dod = f"{x} + {y}" + (f" + {przen}" if przen else "")
        wynik.insert(0, str(s % 10))
        if s >= 10:
            opis = (f"{RZEDY[i].capitalize()}: {zapis_dod} = {s}. Piszemy {s % 10}, a 1 dopisujemy nad następną kolumną "
                    f"(przeniesienie).")
            przen_wiersz[n - 2 - i] = "¹"
            przen = 1
        else:
            opis = f"{RZEDY[i].capitalize()}: {zapis_dod} = {s}. Piszemy {s}."
            przen = 0
        ia, ib = len(sa) - 1 - i, len(sb) - 1 - i
        gora_k = znacz(sa, {ia: "!"} if ia >= 0 else {})
        dol_k = znacz(sb, {ib: "!"} if ib >= 0 else {})
        chip = (f"{cz(x)} + {cz(y)}" + (f" + {przen_przed}" if przen_przed else "") + f" = {zl(s)}")
        kroki.append((opis, "\n".join([wiersz(przen_wiersz, n), wiersz(gora_k, n), wiersz(dol_k, n, "+"), kreska(n),
                                       wiersz(znacz(wynik, {0: "^"}), n)]), [chip]))
    if przen:
        wynik.insert(0, "1")
        kroki.append(("Na końcu zostało przeniesienie 1 — przepisujemy je na początek wyniku.",
                      "\n".join([wiersz(sa, n), wiersz(sb, n, "+"), kreska(n), wiersz(znacz(wynik, {0: "^"}), n)])))
    assert int("".join(wynik)) == a + b
    return temat(
        "dodawanie-pisemne", "Dodawanie pisemne",
        "Dodajemy liczby wielocyfrowe jedna pod drugą, zaczynając od jedności. Gdy suma w kolumnie ma 10 lub więcej — przenosimy 1 do następnej kolumny.",
        kroki, f"{_sp(a)} + {_sp(b)} = {_sp(a + b)}",
    )


def odejmowanie(a: int, b: int):
    assert a > b
    sa, sb = str(a), str(b)
    n = len(sa)
    da, db = [int(c) for c in sa[::-1]], [int(c) for c in sb[::-1]]
    kroki = [(
        "Zapisujemy odjemną nad odjemnikiem: jedności pod jednościami itd. Odejmujemy od jedności. "
        "Gdy z górnej cyfry nie da się odjąć dolnej — pożyczamy 1 z sąsiedniej cyfry po lewej (to 10 w tej kolumnie).",
        "\n".join([wiersz(sa, n), wiersz(sb, n, "−"), kreska(n)]),
    )]
    gora = da[:]
    skr = set()  # kolumny (od lewej), w których cyfra została przekreślona
    wynik, popr = [], [""] * n
    for i in range(len(da)):
        x = gora[i]
        y = db[i] if i < len(db) else 0
        if x < y:
            # pożycz od najbliższej niezerowej cyfry po lewej
            j = i + 1
            while gora[j] == 0:
                j += 1
            gora[j] -= 1
            for k in range(j - 1, i, -1):
                gora[k] = 9
            popr[n - 1 - j] = str(gora[j])
            for k in range(j - 1, i, -1):
                popr[n - 1 - k] = "9"
            gora[i] += 10
            skr |= {n - 1 - j, n - 1 - i} | {n - 1 - k for k in range(j - 1, i, -1)}
            popr[n - 1 - i] = str(gora[i])
            if j == i + 1:
                opis_poz = (f"Mamy {x}, a odjąć trzeba {y} — nie da się. Pożyczamy 1 z cyfry w rzędzie {RZEDY_DOP[j]}: przekreślamy ją i piszemy nad nią {gora[j]}. "
                              f"Przekreślamy też {x} i piszemy nad nim {gora[i]}. ")
            else:
                opis_poz = (f"Mamy {x}, a odjąć trzeba {y} — nie da się, a obok są zera. Pożyczamy z cyfry w rzędzie {RZEDY_DOP[j]}: "
                            f"przekreślamy ją i piszemy nad nią {gora[j]}, zera po drodze przekreślamy i zamieniamy na 9, "
                            f"a przy {x} piszemy {gora[i]}. ")
            opis = f"{RZEDY[i].capitalize()}: {opis_poz}{gora[i]} − {y} = {gora[i] - y}."
            r = gora[i] - y
        else:
            opis = f"{RZEDY[i].capitalize()}: {x} − {y} = {x - y}."
            r = x - y
        wynik.insert(0, str(r))
        ib = len(sb) - 1 - i
        dol_k = znacz(sb, {ib: "!"} if ib >= 0 else {})
        chip = (f"{cz(gora[i])} − {cz(y)} = {zl(r)}")
        kroki.append((opis, "\n".join([wiersz([("_" + c) if len(c) > 1 else c for c in popr], n), wiersz(przekresl(sa, skr), n), wiersz(dol_k, n, "−"), kreska(n),
                                       wiersz(znacz(wynik, {0: "^"}), n)]), [chip]))
    s = int("".join(wynik))
    assert s == a - b, (a, b, s)
    return temat(
        "odejmowanie-pisemne", "Odejmowanie pisemne",
        "Odejmujemy od jedności. Gdy z górnej cyfry nie da się odjąć dolnej, pożyczamy 1 z cyfry po lewej (przekreślamy ją i piszemy nad nią poprawioną wartość).",
        kroki, f"{_sp(a)} − {_sp(b)} = {_sp(a - b)}",
        "Sprawdzenie: do różnicy dodajemy odjemnik.", f"{_sp(a - b)} + {_sp(b)} = {_sp(a)}",
    )


def mnozenie_jednocyfrowe(a: int, c: int):
    sa = str(a)
    n = len(sa) + 1
    da = [int(x) for x in sa[::-1]]
    kroki = [(
        f"Zapisujemy liczbę {a} nad cyfrą {c}. Mnożymy {c} kolejno przez cyfry liczby {a}, od jedności. "
        "Gdy wynik ma 10 lub więcej — piszemy jedności, a dziesiątki przenosimy.",
        "\n".join([wiersz(sa, n), wiersz(str(c), n, "·"), kreska(n)]),
    )]
    przen, wynik, pw = 0, [], [""] * n
    for i, x in enumerate(da):
        przen_przed = przen
        p = x * c + przen
        zap = f"{c} · {x}" + (f" + {przen}" if przen else "")
        wynik.insert(0, str(p % 10))
        if p >= 10 and (i < len(da) - 1):
            opis = f"{RZEDY[i].capitalize()}: {zap} = {p}. Piszemy {p % 10}, a {p // 10} przenosimy."
            pw[n - 2 - i] = f"{p // 10}"
            przen = p // 10
        elif p >= 10:
            opis = f"{RZEDY[i].capitalize()}: {zap} = {p}. To ostatnia cyfra — piszemy całe {p}."
            wynik[0] = str(p)
            przen = 0
        else:
            opis = f"{RZEDY[i].capitalize()}: {zap} = {p}. Piszemy {p}."
            przen = 0
        ia = len(sa) - 1 - i
        gora_k = znacz(sa, {ia: "!"})
        kroki.append((opis, "\n".join([wiersz(pw, n), wiersz(gora_k, n), wiersz(str(c), n, "·"), kreska(n),
                                       wiersz(znacz(list("".join(wynik)), {k: "^" for k in range(len(wynik[0]))}), n)]),
                      [f"{cz(c)} · {cz(x)}" + (f" + {przen_przed}" if przen_przed else "") + f" = {zl(p)}"]))
    assert int("".join(wynik)) == a * c
    return temat(
        "mnozenie-pisemne-jednocyfrowe", "Mnożenie pisemne przez liczbę jednocyfrową",
        "Mnożymy każdą cyfrę przez tę samą liczbę, od jedności. Dziesiątki z wyniku częściowego dodajemy do następnej kolumny.",
        kroki, f"{_sp(a)} · {c} = {_sp(a * c)}",
    )


def mnozenie_wielocyfrowe(a: int, b: int):
    sa, sb = str(a), str(b)
    n = len(str(a * b)) + 0
    kroki = [(
        f"Zapisujemy {a} nad {b}. Liczbę {a} mnożymy przez każdą cyfrę liczby {b} po kolei, zaczynając od jedności. "
        "Każdy następny iloczyn częściowy przesuwamy o jedno miejsce w lewo (dopisujemy 0 na końcu albo zostawiamy puste miejsce).",
        "\n".join([wiersz(sa, n), wiersz(sb, n, "·"), kreska(n)]),
    )]
    czesc = []
    for i, ch in enumerate(sb[::-1]):
        d = int(ch)
        iloczyn = a * d
        czesc.append(str(iloczyn) + "0" * i)
        wier = [wiersz(sa, n), wiersz(sb, n, "·"), kreska(n)] + [wiersz(c, n) for c in czesc]
        kroki.append((
            f"{a} · {d} = {iloczyn}" + (f"; to jest {RZEDY[i]}, więc dopisujemy {i} " + ("zero" if i == 1 else "zera") if i else "") +
            (f" → {czesc[-1]}" if i else "") + ".",
            "\n".join(wier),
        ))
    suma = sum(int(c) for c in czesc)
    assert suma == a * b
    wier = [wiersz(sa, n), wiersz(sb, n, "·"), kreska(n)] + [wiersz(c, n) for c in czesc[:-1]]
    wier += [wiersz(czesc[-1], n, "+"), kreska(n), wiersz(str(suma), n)]
    kroki.append(("Dodajemy iloczyny częściowe (dodawanie pisemne).", "\n".join(wier)))
    return temat(
        "mnozenie-pisemne-wielocyfrowe", "Mnożenie pisemne przez liczby wielocyfrowe",
        "Mnożymy przez każdą cyfrę drugiej liczby osobno, iloczyny częściowe przesuwamy w lewo i na końcu dodajemy.",
        kroki, f"{_sp(a)} · {_sp(b)} = {_sp(suma)}",
    )


def _sp_zera(n: int, zer: int) -> str:
    """Liczba ze spacjami co trzy cyfry, ostatnie `zer` cyfr na czerwono (dopisane zera)."""
    out, k = [], zer
    for ch in reversed(_sp(n)):
        if ch.isdigit() and k > 0:
            out.append(cz(ch))
            k -= 1
        else:
            out.append(ch)
    return "".join(reversed(out))


def mnozenie_zera(a: int, b: int, zer: int):
    """a · (b z zerami na końcu) — zapis jak w podręczniku: zera na czerwono, pod działaniem nawias ze strzałką ↑ i rozpisanie."""
    c = b * 10 ** zer
    iloczyn = a * b
    n = len(str(iloczyn)) + 1
    lewa = f"{_sp(a)} · {b}{cz('0' * zer)}"
    pot = 10 ** zer
    kroki = [
        (f"Mnożymy {a} · {c}. Czynnik {c} kończy się {zer} {'zerem' if zer == 1 else 'zerami'}. "
         "Zera na końcu na razie pomijamy: pod spodem widać, że to mnożenie przez 10 lub 100, 1000…",
         f"¤{lewa}¦¦{a} · {b} · {_sp(pot)}"),
        (f"Mnożymy bez zer: {a} · {b} = {iloczyn}.",
         "\n".join([wiersz(str(a), n), wiersz(str(b), n, "·"), kreska(n), wiersz(str(iloczyn), n)])),
        (f"Do wyniku dopisujemy pominięte {'zero' if zer == 1 else 'zera'}: {iloczyn} → {iloczyn}{'0' * zer}.",
         f"¤{lewa}¦ = {_sp_zera(a * c, zer)}¦{_sp(iloczyn)} · {_sp(pot)}"),
    ]
    return temat(
        "mnozenie-zera-na-koncu", "Mnożenie przez liczby z zerami na końcu",
        "Gdy czynnik kończy się zerami, mnożymy bez zer, a potem dopisujemy te zera do wyniku.",
        kroki, f"{_sp(a)} · {_sp(c)} = {_sp_zera(a * c, zer)}",
    )


TEMATY = [
    dodawanie(3478, 2569),
    odejmowanie(7453, 2689),
    mnozenie_jednocyfrowe(2347, 6),
    mnozenie_wielocyfrowe(436, 247),
    mnozenie_zera(325, 4, 2),
]
