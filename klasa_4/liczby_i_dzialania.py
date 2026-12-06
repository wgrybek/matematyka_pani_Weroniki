import random


def rachunki_pamieciowe():
    tryb = random.choice(["dodawanie", "odejmowanie", "mnozenie", "dzielenie"])
    if tryb == "dodawanie":
        a = random.randint(25, 450)
        b = random.randint(25, 450)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} + {b} =",
            "odpowiedz_latex": f"{a + b}",
        }
    if tryb == "odejmowanie":
        a = random.randint(80, 650)
        b = random.randint(20, a - 10)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} - {b} =",
            "odpowiedz_latex": f"{a - b}",
        }
    if tryb == "mnozenie":
        a = random.randint(12, 85)
        b = random.randint(2, 9)
        return {
            "temat": "Rachunki pamięciowe",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} \\cdot {b} =",
            "odpowiedz_latex": f"{a * b}",
        }
    wynik = random.randint(12, 95)
    dzielnik = random.randint(2, 9)
    return {
        "temat": "Rachunki pamięciowe",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{wynik * dzielnik} : {dzielnik} =",
        "odpowiedz_latex": f"{wynik}",
    }


def mnozenie_i_dzielenie_przez_10_100_1000():
    potega = random.choice([10, 100, 1000])
    if random.choice([True, False]):
        a = random.randint(12, 650)
        return {
            "temat": "Mnożenie i dzielenie przez 10, 100, 1000",
            "polecenie": "Oblicz w pamięci:",
            "tresc_latex": f"{a} \\cdot {potega} =",
            "odpowiedz_latex": f"{a * potega}",
        }
    wynik = random.randint(5, 240)
    dzielna = wynik * potega
    return {
        "temat": "Mnożenie i dzielenie przez 10, 100, 1000",
        "polecenie": "Oblicz w pamięci:",
        "tresc_latex": f"{dzielna} : {potega} =",
        "odpowiedz_latex": f"{wynik}",
    }


def o_ile_i_ile_razy_wiecej_mniej():
    tryb = random.choice(["o_ile_wiecej", "o_ile_mniej", "ile_razy_wiecej", "ile_razy_mniej"])
    if tryb == "o_ile_wiecej":
        a = random.randint(120, 900)
        roznica = random.randint(25, 350)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę o podaną wartość większą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ więcej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a + roznica}",
        }
    if tryb == "o_ile_mniej":
        a = random.randint(250, 1200)
        roznica = random.randint(30, 220)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę o podaną wartość mniejszą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\text{{ o }} {roznica} \\text{{ mniej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a - roznica}",
        }
    if tryb == "ile_razy_wiecej":
        a = random.randint(8, 80)
        krot = random.randint(2, 9)
        return {
            "temat": "O ile i ile razy więcej lub mniej",
            "polecenie": "Oblicz liczbę kilka razy większą:",
            "tresc_latex": f"\\text{{liczba }} {a}, \\quad {krot} \\text{{ razy więcej}} \\rightarrow \\dots",
            "odpowiedz_latex": f"{a * krot}",
        }
    krot = random.randint(2, 9)
    wynik = random.randint(8, 90)
    a = wynik * krot
    return {
        "temat": "O ile i ile razy więcej lub mniej",
        "polecenie": "Oblicz liczbę kilka razy mniejszą:",
        "tresc_latex": f"\\text{{liczba }} {a}, \\quad {krot} \\text{{ razy mniej}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{wynik}",
    }


def kwadraty_i_szesciany():
    if random.choice([True, False]):
        a = random.randint(1, 15)
        return {
            "temat": "Kwadraty i sześciany liczb",
            "polecenie": "Oblicz:",
            "tresc_latex": f"{a}^2 =",
            "odpowiedz_latex": f"{a ** 2}",
        }
    a = random.randint(1, 10)
    return {
        "temat": "Kwadraty i sześciany liczb",
        "polecenie": "Oblicz:",
        "tresc_latex": f"{a}^3 =",
        "odpowiedz_latex": f"{a ** 3}",
    }


def dzielenie_z_reszta():
    dzielnik = random.randint(3, 11)
    iloraz = random.randint(4, 24)
    reszta = random.randint(1, dzielnik - 1)
    dzielna = iloraz * dzielnik + reszta
    return {
        "temat": "Dzielenie z resztą",
        "polecenie": "Wykonaj dzielenie z resztą:",
        "tresc_latex": f"{dzielna} : {dzielnik} =",
        "odpowiedz_latex": f"{iloraz} \\text{{ r. }} {reszta}",
    }


def kolejnosc_dzialan():
    wariant = random.choice(["nawias", "mnozenie", "dzielenie_potega"])
    if wariant == "nawias":
        a = random.randint(3, 15)
        b = random.randint(2, 12)
        c = random.randint(2, 8)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz zgodnie z kolejnością działań:",
            "tresc_latex": f"({a} + {b}) \\cdot {c} =",
            "odpowiedz_latex": f"{(a + b) * c}",
        }
    if wariant == "mnozenie":
        a = random.randint(15, 70)
        b = random.randint(2, 9)
        c = random.randint(3, 9)
        return {
            "temat": "Kolejność wykonywania działań",
            "polecenie": "Oblicz zgodnie z kolejnością działań:",
            "tresc_latex": f"{a} + {b} \\cdot {c} =",
            "odpowiedz_latex": f"{a + b * c}",
        }
    k = random.randint(2, 8)
    m = random.randint(3, 12)
    dzielnik = random.randint(2, 6)
    iloraz = random.randint(4, 15)
    dzielna = dzielnik * iloraz
    return {
        "temat": "Kolejność wykonywania działań",
        "polecenie": "Oblicz zgodnie z kolejnością działań:",
        "tresc_latex": f"{dzielna} : {dzielnik} + {k}^2 =",
        "odpowiedz_latex": f"{iloraz + k ** 2}",
    }


def os_liczbowa():
    skok = random.choice([5, 10, 20, 50, 100])
    start = random.choice([0, 100, 200, 500])
    krok = random.randint(1, 6)
    punkt = start + krok * skok
    return {
        "temat": "Oś liczbowa",
        "polecenie": "Ustal wartość punktu na osi liczbowej:",
        "tresc_latex": f"\\text{{start: }} {start}, \\quad \\text{{1 działka} = {skok}}, \\quad \\text{{punkt po {krok} działkach}} = \\dots",
        "odpowiedz_latex": f"{punkt}",
    }


def zadania_tekstowe():
    scenariusz = random.choice(["paczki", "bilety", "karton"])
    if scenariusz == "paczki":
        ile_paczek = random.randint(4, 9)
        w_paczce = random.randint(12, 30)
        zuzyto = random.randint(5, ile_paczek * w_paczce // 2)
        wynik = ile_paczek * w_paczce - zuzyto
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Rozwiąż zadanie:",
            "tresc_latex": f"\\text{{{ile_paczek} pudełek po {w_paczce} szt., zużyto {zuzyto} szt. — zostało: }} \\dots",
            "odpowiedz_latex": f"{wynik}",
        }
    if scenariusz == "bilety":
        dorosli = random.randint(2, 5)
        cena_d = random.randint(18, 35)
        dzieci = random.randint(2, 6)
        cena_dz = random.randint(10, 20)
        wynik = dorosli * cena_d + dzieci * cena_dz
        return {
            "temat": "Zadania tekstowe",
            "polecenie": "Oblicz łączny koszt biletów:",
            "tresc_latex": f"\\text{{{dorosli} dorosłych po {cena_d} zł oraz {dzieci} dzieci po {cena_dz} zł}} = \\dots\\text{{ zł}}",
            "odpowiedz_latex": f"{wynik}\\text{{ zł}}",
        }
    sztuki = random.randint(24, 60)
    w_rzadzie = random.randint(4, 8)
    pelne = sztuki // w_rzadzie
    reszta = sztuki % w_rzadzie
    return {
        "temat": "Zadania tekstowe",
        "polecenie": "Ile pełnych rzędów można ułożyć i ile sztuk zostanie?",
        "tresc_latex": f"\\text{{{sztuki} krzeseł, po {w_rzadzie} w rzędzie}} \\rightarrow \\dots",
        "odpowiedz_latex": f"{pelne} \\text{{ rzędy, reszty }} {reszta}",
    }


GENERATORY = {
    "Rachunki pamięciowe": rachunki_pamieciowe,
    "Mnożenie i dzielenie przez 10, 100, 1000": mnozenie_i_dzielenie_przez_10_100_1000,
    "O ile i ile razy więcej lub mniej": o_ile_i_ile_razy_wiecej_mniej,
    "Kwadraty i sześciany liczb": kwadraty_i_szesciany,
    "Dzielenie z resztą": dzielenie_z_reszta,
    "Kolejność wykonywania działań": kolejnosc_dzialan,
    "Oś liczbowa": os_liczbowa,
    "Zadania tekstowe": zadania_tekstowe,
}
