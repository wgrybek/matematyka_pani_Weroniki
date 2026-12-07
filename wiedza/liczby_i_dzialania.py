DZIAL = {
    "nr": "1",
    "nazwa": "Liczby i działania",
    "tematy": [
        {
            "id": "dzielenie-pisemne",
            "nr": "1.1",
            "tytul": "Dzielenie pisemne",
            "wstep": (
                "Sposób zapisu, którym posłużyli się chłopcy, to dzielenie pisemne. "
                "Poniżej pokazano, jak sposobem pisemnym obliczamy wynik dzielenia 958 : 4."
            ),
            "nazwa_pliku_pdf": "dzielenie_pisemne_958_przez_4.pdf",
            # Kolumny cyfr: [0]=setki (9), [1]=dziesiątki (5), [2]=jedności (8), [3]=" : ", [4]=dzielnik (4)
            "kroki": [
                {
                    "opis": "Zapisujemy dzielenie pisemne 958 : 4.",
                    "zapis_czastkowy": None,
                    "wynik_komorki": ["", "", "", "", ""],
                    "wynik_aktywny_idx": None,
                    "odjemna_wiersz_idx": None,
                    "wiersze": [
                        {"minus": "", "komorki": ["9", "5", "8", " : ", "4"], "podkreslony": False},
                    ],
                },
                {
                    "opis": (
                        "Pierwsza cyfra to 9. W liczbie 9 liczba 4 mieści się 2 razy, "
                        "więc zapisujemy 2 nad pierwszą cyfrą dzielnej. Od 9 odejmujemy "
                        "wynik mnożenia 2 · 4."
                    ),
                    "zapis_czastkowy": {
                        "dzielna": "9",
                        "dzielnik": "4",
                        "wynik": "2",
                        "reszta": "1",
                        "iloczyn_tekst": "2 · 4 = 8",
                    },
                    "wynik_komorki": ["2", "", "", "", ""],
                    "wynik_aktywny_idx": 0,
                    "odjemna_wiersz_idx": 1,
                    "wiersze": [
                        {"minus": "", "komorki": ["9", "5", "8", " : ", "4"], "podkreslony": False},
                        {"minus": "−", "komorki": ["8", "", "", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["1", "", "", "", ""], "podkreslony": False},
                    ],
                },
                {
                    "opis": (
                        "Do wyniku odejmowania dopisujemy kolejną cyfrę dzielnej. "
                        "W otrzymanej liczbie 15 liczba 4 mieści się 3 razy. "
                        "Zapisujemy 3 jako kolejną cyfrę wyniku. Od 15 odejmujemy "
                        "wynik mnożenia 3 · 4."
                    ),
                    "zapis_czastkowy": {
                        "dzielna": "15",
                        "dzielnik": "4",
                        "wynik": "3",
                        "reszta": "3",
                        "iloczyn_tekst": "3 · 4 = 12",
                    },
                    "wynik_komorki": ["2", "3", "", "", ""],
                    "wynik_aktywny_idx": 1,
                    "odjemna_wiersz_idx": 3,
                    "wiersze": [
                        {"minus": "", "komorki": ["9", "5", "8", " : ", "4"], "podkreslony": False},
                        {"minus": "−", "komorki": ["8", "", "", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["1", "5", "", "", ""], "podkreslony": False},
                        {"minus": "−", "komorki": ["1", "2", "", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["", "3", "", "", ""], "podkreslony": False},
                    ],
                },
                {
                    "opis": (
                        "Do wyniku odejmowania dopisujemy kolejną cyfrę dzielnej. "
                        "W otrzymanej liczbie 38 liczba 4 mieści się 9 razy. "
                        "Zapisujemy 9 jako kolejną cyfrę wyniku. Od 38 odejmujemy "
                        "wynik mnożenia 9 · 4."
                    ),
                    "zapis_czastkowy": {
                        "dzielna": "38",
                        "dzielnik": "4",
                        "wynik": "9",
                        "reszta": "2",
                        "iloczyn_tekst": "9 · 4 = 36",
                    },
                    "wynik_komorki": ["2", "3", "9", "", ""],
                    "wynik_aktywny_idx": 2,
                    "odjemna_wiersz_idx": 5,
                    "etykieta_wyniku": "wynik dzielenia",
                    "wiersze": [
                        {"minus": "", "komorki": ["9", "5", "8", " : ", "4"], "podkreslony": False},
                        {"minus": "−", "komorki": ["8", "", "", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["1", "5", "", "", ""], "podkreslony": False},
                        {"minus": "−", "komorki": ["1", "2", "", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["", "3", "8", "", ""], "podkreslony": False},
                        {"minus": "−", "komorki": ["", "3", "6", "", ""], "podkreslony": True},
                        {"minus": "", "komorki": ["", "", "2", "", ""], "podkreslony": False, "etykieta_reszty": "reszta"},
                    ],
                },
            ],
            "wynik_tekst": "Po wykonaniu dzielenia możemy zapisać wynik:",
            "wynik_koncowy": "958 : 4 = 239 r 2",
            "sprawdzenie_wstep": "Warto na koniec sprawdzić poprawność obliczeń.",
            "sprawdzenie_mnozenie": [
                {"minus": "", "komorki": ["", "2", "3", "9"], "podkreslony": False},
                {"minus": "·", "komorki": ["", "", "", "4"], "podkreslony": True},
                {"minus": "", "komorki": ["", "9", "5", "6"], "podkreslony": False},
            ],
            "sprawdzenie_suma": "956 + 2 = 958",
        }
    ],
}
