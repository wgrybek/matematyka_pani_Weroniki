"""Słownik polsko-angielski dla każdego działu (klasy 4–6) — jeden plik: dane, rysunki i strona."""
import math
import re
import sys
from functools import partial
from html import escape

# ====================== RYSUNKI ======================

_KOL = "#333"
_AKC = "#e0533d"


def _svg(tresc: str, w: int = 120, h: int = 72) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'style="vertical-align:middle" font-family="sans-serif" font-size="11" fill="{_KOL}">{tresc}</svg>'
    )


def _l(x1, y1, x2, y2, kol=_KOL, grub=1.4, kreska=False):
    d = ' stroke-dasharray="4 3"' if kreska else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{kol}" stroke-width="{grub}"{d}/>'


def _t(x, y, tekst, kol=_KOL, kursywa=False):
    st = ' font-style="italic"' if kursywa else ""
    return f'<text x="{x}" y="{y}" fill="{kol}"{st}>{tekst}</text>'


def _k(x, y, r=2.6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{_KOL}"/>'


def _wielokat(punkty, kol=_KOL, wyp="#fff6d6"):
    p = " ".join(f"{x},{y}" for x, y in punkty)
    return f'<polygon points="{p}" fill="{wyp}" stroke="{kol}" stroke-width="1.5" stroke-linejoin="round"/>'


def _prosty(x, y, dx=1, dy=-1, r=8, kol=None):
    """Znacznik kąta prostego w wierzchołku (x, y); dx, dy = kierunki ramion (±1)."""
    return (
        f'<path d="M{x + dx * r},{y} L{x + dx * r},{y + dy * r} L{x},{y + dy * r}" '
        f'fill="none" stroke="{kol or _AKC}" stroke-width="1.4"/>'
    )


# ---------- rysunki z pierwszych zrzutów ----------

def punkt():
    return _svg(_l(15, 20, 105, 54) + _k(60, 37) + _t(66, 32, "A") + _t(10, 14, "k", kursywa=True))


def prosta():
    return _svg(_l(92, 8, 58, 64) + _t(98, 16, "k", kursywa=True))


def odcinek():
    return _svg(_l(28, 60, 96, 20) + _k(28, 60) + _k(96, 20) + _t(34, 70, "A") + _t(100, 16, "B"))


def rownolegle():
    return _svg(
        _l(8, 48, 80, 12) + _l(32, 64, 108, 28)
        + _t(86, 14, "a", kursywa=True) + _t(112, 30, "b", kursywa=True)
    )


def prostopadle():
    return _svg(
        _l(8, 54, 104, 54) + _l(60, 6, 60, 66)
        + _prosty(60, 54, 1, -1) + _t(108, 58, "k", kursywa=True) + _t(66, 12, "m", kursywa=True)
    )


# ---------- kąty ----------

def kat(stopnie: int, podpis: str | None = None):
    wx, wy, dl = (22, 56, 84) if stopnie <= 90 else (66, 56, 50)
    rad = math.radians(stopnie)
    tr = []
    if stopnie < 180:
        x2, y2 = wx + dl * math.cos(rad), wy - dl * math.sin(rad)
        tr.append(_l(wx, wy, wx + dl, wy, _SZ, 1.6) + _l(wx, wy, round(x2, 1), round(y2, 1), _SZ, 1.6))
        r = 20
        ax, ay = wx + r * math.cos(rad), wy - r * math.sin(rad)
        tr.append(
            f'<path d="M{wx + r},{wy} A{r},{r} 0 0 0 {ax:.1f},{ay:.1f}" fill="none" '
            f'stroke="{_ZIEL}" stroke-width="1.8"/>'
        )
        if stopnie == 90:  # kąt prosty: łuk z kropką w środku
            tr.append(f'<circle cx="{wx + 9:.1f}" cy="{wy - 9:.1f}" r="2.4" fill="{_ZIEL}"/>')
    else:
        tr.append(_l(10, wy, 110, wy, _SZ, 1.6))
        tr.append(f'<path d="M{wx + 20},{wy} A20,20 0 0 0 {wx - 20},{wy}" fill="none" stroke="{_ZIEL}" stroke-width="1.8"/>')
    tr.append(_k(wx, wy, 2.2))
    if podpis:
        tr.append(_t(wx + 26, wy - 6 if stopnie < 180 else wy - 24, podpis, _ZIEL))
    return _svg("".join(tr))


def polprosta():
    return _svg(_l(22, 44, 104, 44) + _k(22, 44) + _t(18, 62, "A") + _t(88, 36, "k", kursywa=True)
                + f'<path d="M104,44 l-7,-4 m7,4 l-7,4" stroke="{_KOL}" fill="none" stroke-width="1.4"/>')


# ---------- trójkąty i czworokąty ----------

def trojkat(rodzaj: str = "dowolny"):
    if rodzaj == "rownoboczny":
        return _svg(_wielokat([(60, 8), (100, 64), (20, 64)]) + _t(57, 58, "a"))
    if rodzaj == "rownoramienny":
        return _svg(_wielokat([(60, 8), (92, 64), (28, 64)]) + _t(30, 36, "b") + _t(88, 36, "b") + _t(56, 70, "a"))
    if rodzaj == "prostokatny":
        return _svg(_wielokat([(22, 10), (22, 62), (100, 62)]) + _prosty(22, 62, 1, -1, 9))
    if rodzaj == "ostrokatny":
        return _svg(_wielokat([(60, 8), (104, 60), (16, 56)]))
    if rodzaj == "rozwartokatny":
        return _svg(_wielokat([(40, 12), (108, 62), (12, 62)]))
    return _svg(_wielokat([(60, 8), (104, 62), (16, 56)]))


def trojkat_wysokosc():
    return _svg(_wielokat([(14, 62), (106, 62), (44, 10)]) + _l(44, 10, 44, 62, _AKC, 1.4, True)
                + _prosty(44, 62, 1, -1, 7) + _t(48, 40, "h", _AKC, True) + _t(56, 71, "a"))


def kwadrat():
    return _svg(_wielokat([(40, 10), (80, 10), (80, 50), (40, 50)]) + _t(58, 64, "a") + _t(84, 34, "a"))


def prostokat():
    return _svg(_wielokat([(14, 14), (106, 14), (106, 54), (14, 54)]) + _t(56, 67, "a") + _t(110, 38, "b"))


def prostokat_przekatna():
    return _svg(_wielokat([(14, 14), (106, 14), (106, 54), (14, 54)]) + _l(14, 54, 106, 14, _AKC, 1.4, True))


def rownoleglobok():
    return _svg(_wielokat([(8, 58), (84, 58), (112, 14), (36, 14)]) + _l(36, 14, 36, 58, _AKC, 1.4, True)
                + _t(40, 40, "h", _AKC, True) + _t(44, 70, "a"))


def romb():
    return _svg(_wielokat([(60, 6), (108, 36), (60, 66), (12, 36)]) + _l(60, 6, 60, 66, _AKC, 1.2, True)
                + _l(12, 36, 108, 36, _AKC, 1.2, True))


def trapez():
    return _svg(_wielokat([(8, 60), (112, 60), (84, 14), (34, 14)]) + _l(34, 14, 34, 60, _AKC, 1.4, True)
                + _t(38, 42, "h", _AKC, True) + _t(56, 10, "b") + _t(56, 71, "a"))


# ---------- okrąg ----------

def okrag(co: str = "okrag"):
    s = f'<circle cx="60" cy="36" r="30" fill="#fff6d6" stroke="{_KOL}" stroke-width="1.5"/>' + _k(60, 36)
    if co == "promien":
        s += _l(60, 36, 90, 36, _AKC, 1.6) + _t(70, 31, "r", _AKC, True) + _t(55, 54, "O")
    elif co == "srednica":
        s += _l(30, 36, 90, 36, _AKC, 1.6) + _t(56, 31, "d", _AKC, True) + _t(55, 54, "O")
    return _svg(s)


# ---------- bryły (rzut ukośny) ----------

def prostopadloscian(szesc: bool = False):
    w, h = (36, 36) if szesc else (56, 30)
    x0, y0, dx, dy = 14, 64, 22, -16
    przod = [(x0, y0), (x0 + w, y0), (x0 + w, y0 - h), (x0, y0 - h)]
    tyl = [(x + dx, y + dy) for x, y in przod]
    s = ""
    # niewidoczne krawędzie (kreskowane)
    s += _l(*tyl[0], *tyl[1], _KOL, 1, True) + _l(*tyl[0], *tyl[3], _KOL, 1, True) + _l(*przod[0], *tyl[0], _KOL, 1, True)
    s += _wielokat(przod, wyp="#fff6d6")
    s += _wielokat([przod[3], przod[2], tyl[2], tyl[3]], wyp="#ffe9a8")
    s += _wielokat([przod[1], tyl[1], tyl[2], przod[2]], wyp="#f7dc86")
    return _svg(s)


def ostroslup():
    return _svg(
        _l(20, 62, 96, 62) + _l(96, 62, 110, 46, _KOL, 1, True) + _l(20, 62, 34, 46, _KOL, 1, True)
        + _l(34, 46, 110, 46, _KOL, 1, True)
        + _l(60, 8, 20, 62) + _l(60, 8, 96, 62) + _l(60, 8, 110, 46) + _l(60, 8, 34, 46, _KOL, 1, True)
    )


def graniastoslup():
    return _svg(
        _wielokat([(14, 60), (74, 60), (94, 46), (34, 46)], wyp="#fff6d6")
        + _l(14, 60, 14, 22) + _l(74, 60, 74, 22) + _l(94, 46, 94, 8, _KOL, 1, True)
        + _l(34, 46, 34, 8, _KOL, 1, True)
        + _wielokat([(14, 22), (74, 22), (94, 8), (34, 8)], wyp="#ffe9a8")
    )


# ---------- oś liczbowa ----------

def os_liczbowa(od: int = -3, do: int = 3, zaznacz: tuple = ()):
    n = do - od
    x0, x1, y = 10, 110, 40
    s = _l(x0, y, x1, y, _KOL, 1.4) + f'<path d="M{x1},{y} l-6,-3 m6,3 l-6,3" stroke="{_KOL}" fill="none" stroke-width="1.4"/>'
    for i in range(n + 1):
        x = x0 + (x1 - 12 - x0) * i / n
        v = od + i
        s += _l(round(x, 1), y - 4, round(x, 1), y + 4)
        s += f'<text x="{x:.1f}" y="{y + 17}" text-anchor="middle">{str(v).replace("-", "−")}</text>'
        if v in zaznacz:
            s += f'<circle cx="{x:.1f}" cy="{y}" r="4" fill="{_AKC}"/>'
    return _svg(s)


# ---------- inne ----------

def ulamek_kolo(licznik: int = 3, mianownik: int = 4):
    cx, cy, r = 60, 36, 30
    s = ""
    for i in range(mianownik):
        a0 = -math.pi / 2 + 2 * math.pi * i / mianownik
        a1 = -math.pi / 2 + 2 * math.pi * (i + 1) / mianownik
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        kol = "#ffc94d" if i < licznik else "#fff"
        s += (f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} Z" '
              f'fill="{kol}" stroke="{_KOL}" stroke-width="1.3"/>')
    return _svg(s)


def wykres_slupkowy():
    s = _l(16, 10, 16, 60) + _l(16, 60, 108, 60)
    for i, h in enumerate((20, 38, 28, 46)):
        x = 26 + i * 20
        s += f'<rect x="{x}" y="{60 - h}" width="13" height="{h}" fill="#ffc94d" stroke="{_KOL}"/>'
    return _svg(s)


def wykres_liniowy():
    s = _l(16, 10, 16, 60) + _l(16, 60, 108, 60)
    for y in (22, 38):  # szare linie pomocnicze
        s += _l(16, y, 108, y, _SZ, 1, True)
    pkt = [(26, 46), (44, 34), (62, 40), (80, 22), (98, 28)]
    s += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pkt)}" fill="none" stroke="{_ZIEL}" stroke-width="2.2" stroke-linejoin="round"/>'
    for x, y in pkt:
        s += f'<circle cx="{x}" cy="{y}" r="3" fill="{_ZIEL}" stroke="{_KOL}" stroke-width="1"/>'
    return _svg(s)


def mapa_skala():
    return _svg(
        _l(14, 40, 106, 40, _KOL, 1.4)
        + "".join(_l(14 + i * 23, 34, 14 + i * 23, 46) for i in range(5))
        + _t(10, 28, "0") + _t(34, 28, "1 cm") + _t(76, 28, "3 cm")
        + _t(14, 64, "1 : 100 000")
    )



# ---------- rysunki z tabelek nauczycielki (zielone, jak na jej kartach) ----------

_ZIEL = "#5fbf3a"
_ZIEL_J = "#c9ecb6"
_SZ = "#bdbdbd"


def _kolo(wyp="none", kol=_ZIEL, grub=1.8, cx=60, cy=36, r=27):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{wyp}" stroke="{kol}" stroke-width="{grub}"/>'


def dysk():
    return _svg(_kolo(_ZIEL_J))


def okrag_zielony():
    return _svg(_kolo())


def ciecziwa():
    return _svg(_kolo(kol=_SZ, grub=1.4) + _l(38, 18, 78, 57, _ZIEL, 1.8))


def promien_3cm():
    return _svg(_kolo(kol=_SZ, grub=1.4) + _l(60, 36, 84, 18, _ZIEL, 1.8)
                + '<text x="66" y="24" font-size="8" fill="#e0533d" transform="rotate(-37 66 24)">3cm</text>' + _k(60, 36, 1.8))


def srednica_zielona():
    return _svg(_kolo(kol=_SZ, grub=1.4) + _l(60, 9, 60, 63, _ZIEL, 1.8))


def laczacy():
    return _svg(_l(28, 52, 98, 22, _KOL, 1.6) + _k(28, 52, 3) + _k(98, 22, 3) + _t(20, 48, "A") + _t(100, 18, "B"))


def przechodzacy():
    return _svg(_l(8, 56, 112, 18, _KOL, 1.2) + _k(34, 46.5, 2.6) + _k(86, 27.5, 2.6))


def przecinajace():
    return _svg(_l(12, 56, 108, 14, _KOL, 1.2) + _l(12, 20, 108, 58, _KOL, 1.2) + _k(60, 37, 2.6) + _t(58, 28, "P"))


def styczna():
    return _svg(_kolo(kol=_KOL, grub=1.3, cx=56, cy=44, r=22) + _l(20, 14, 108, 28, _KOL, 1.2) + _k(61, 22.3, 2.2))


def _abc(zielony=True):
    a, b, c = (22, 58), (60, 8), (98, 58)
    return a, b, c


def trojkat_kat():
    a, b, c = _abc()
    s = _wielokat([a, b, c], kol=_ZIEL, wyp="none")
    s += f'<path d="M36,58 A14,14 0 0 0 31,49" fill="none" stroke="{_AKC}" stroke-width="1.2"/>'
    return _svg(s + _t(12, 66, "A") + _t(57, 8, "B") + _t(100, 66, "C"))


def trojkat_wierzcholki():
    a, b, c = _abc()
    s = _wielokat([a, b, c], kol=_SZ, wyp="none")
    for p in (a, b, c):
        s += _k(*p, 1.8)
    return _svg(s + _t(12, 66, "A") + _t(57, 8, "B") + _t(100, 66, "C"))


def trojkat_bok():
    s = _wielokat([(14, 12), (14, 62), (106, 62)], kol=_SZ, wyp="none") + _l(14, 12, 106, 62, _ZIEL, 3)
    return _svg(s)


def trojkat_ramie():
    s = _wielokat([(60, 8), (92, 64), (28, 64)], kol=_SZ, wyp="none")
    s += _l(60, 8, 28, 64, _ZIEL, 3) + _l(60, 8, 92, 64, _ZIEL, 3)
    return _svg(s)


def trojkat_podstawa():
    s = _wielokat([(60, 8), (92, 64), (28, 64)], kol=_SZ, wyp="none") + _l(28, 64, 92, 64, _ZIEL, 3)
    return _svg(s)


def trojkat_wysokosc_zielona():
    s = _wielokat([(60, 6), (100, 60), (20, 60)], kol=_SZ, wyp="none") + _l(60, 6, 60, 60, _ZIEL, 1.8)
    s += _prosty(60, 60, 1, -1, 6) + _t(63, 36, "h") + _t(58, 70, "b")
    return _svg(s)



def _luk(cx, cy, r, th0, th1, sweep, kol=_ZIEL):
    """Łuk kąta; th0 → th1 w stopniach ekranowych (oś y w dół)."""
    x0, y0 = cx + r * math.cos(math.radians(th0)), cy + r * math.sin(math.radians(th0))
    x1, y1 = cx + r * math.cos(math.radians(th1)), cy + r * math.sin(math.radians(th1))
    return (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {x1:.1f},{y1:.1f}" '
            f'fill="none" stroke="{kol}" stroke-width="1.8"/>')


def kat_przylegle():
    return _svg(_l(10, 58, 110, 58, _SZ, 1.4) + _l(55, 58, 85, 12, _SZ, 1.4) + _luk(55, 58, 24, 180, 303.1, 1))


def kat_wierzcholkowe():
    return _svg(_l(10, 36, 112, 36, _SZ, 1.4) + _l(22, 62, 100, 10, _SZ, 1.6)
                + _luk(60, 36, 18, 0, -33.7, 0) + _luk(60, 36, 18, 180, 146.3, 0))


def _dwie_rownolegle():
    return _l(8, 22, 112, 22, _SZ, 1.4) + _l(8, 54, 112, 54, _SZ, 1.4) + _l(20, 68, 100, 6, _SZ, 1.6)


def kat_odpowiadajace():
    return _svg(_dwie_rownolegle() + _luk(79.35, 22, 14, 0, -37.8, 0) + _luk(38.06, 54, 14, 0, -37.8, 0))


def kat_naprzemianlegle():
    return _svg(_dwie_rownolegle() + _luk(79.35, 22, 14, 180, 142.2, 0) + _luk(38.06, 54, 14, 0, -37.8, 0))


ROZMIAR = (120, 72)


# ====================== DANE (wiersze: polski | znaczenie | English | przykład | rysunek) ======================
r = sys.modules[__name__]  # rysunki są funkcjami tego samego pliku


K = "Klasa 4"
K5 = "Klasa 5"
K6 = "Klasa 6"

ZN = "Znaczenie / symbol"

# ----------------------------------------------------------------------------------------------
# Wiersze współdzielone między klasami
# ----------------------------------------------------------------------------------------------

NAZWY_DZIALAN = [
    ("suma", "Dodawanie (+)", "Sum", "The sum of 4 and 3 is 7 (4+3=7).", None),
    ("różnica", "Odejmowanie (−)", "Difference", "The difference between 9 and 4 is 5 (9−4=5).", None),
    ("iloczyn", "Mnożenie (× / ·)", "Product", "The product of 6 and 2 is 12 (6×2=12).", None),
    ("iloraz", "Dzielenie (÷ / :)", "Quotient", "The quotient of 15 and 3 is 5 (15÷3=5).", None),
]

PORWNANIA_DZIALANIA = [
    ("o 3 więcej", "Dodawanie (+)", "3 more than / plus 3", "3 more than 5 is 8 (5+3=8).", None),
    ("o 5 mniej", "Odejmowanie (−)", "5 less than / minus 5", "5 less than 12 is 7 (12−5=7).", None),
    ("o ile jest większy", "Odejmowanie (−)", "How much greater / How much more",
     "How much greater is 10 than 4? (10−4=6).", None),
    ("o ile jest mniejszy", "Odejmowanie (−)", "How much smaller / How much less",
     "How much smaller is 4 than 10? (10−4=6).", None),
    ("2 razy większy", "Mnożenie (× / ·)", "2 times as big as / 2 times greater than",
     "2 times as big as 4 is 8 (4×2=8).", None),
    ("4 razy mniejszy", "Dzielenie (÷ / :)", "4 times smaller / divided by 4",
     "4 times smaller than 20 is 5 (20÷4=5).", None),
    ("ile razy większy", "Dzielenie (÷ / :)", "How many times greater / How many times as big",
     "How many times greater is 12 than 3? (12÷3=4).", None),
    ("ile razy mniejszy", "Dzielenie (÷ / :)", "How many times smaller",
     "How many times smaller is 3 than 12? (12÷3=4).", None),
    ("kwadrat / do potęgi 2", "Potęgowanie (5²)", "Squared / To the power of 2",
     "5 squared is 25 (5²=5×5=25).", None),
    ("sześcian / do potęgi 3", "Potęgowanie (5³)", "Cubed / To the power of 3",
     "2 cubed is 8 (2³=2×2×2=8).", None),
]

CZESCI_DZIALAN = [
    ("składnik", "w dodawaniu: liczby, które dodajemy", "addend",
     "In 3 + 4 = 7, the numbers 3 and 4 are addends.", None),
    ("odjemna", "w odejmowaniu: liczba, od której odejmujemy", "minuend",
     "In 9 − 4 = 5, the number 9 is the minuend.", None),
    ("odjemnik", "w odejmowaniu: liczba, którą odejmujemy", "subtrahend",
     "In 9 − 4 = 5, the number 4 is the subtrahend.", None),
    ("czynnik", "w mnożeniu: liczby, które mnożymy", "factor",
     "In 6 × 2 = 12, the numbers 6 and 2 are factors.", None),
    ("dzielna", "w dzieleniu: liczba, którą dzielimy", "dividend",
     "In 15 ÷ 3 = 5, the number 15 is the dividend.", None),
    ("dzielnik", "w dzieleniu: liczba, przez którą dzielimy", "divisor",
     "In 15 ÷ 3 = 5, the number 3 is the divisor.", None),
    ("reszta", "to, co zostaje po dzieleniu", "remainder",
     "17 divided by 5 is 3 with a remainder of 2 (17 = 3×5 + 2).", None),
]

ULAMKI_PODSTAWY = [
    ("ułamek", "część całości, np. 3/4", "fraction", "Three quarters (3/4) is a fraction.", partial(r.ulamek_kolo, 3, 4)),
    ("licznik", "liczba nad kreską ułamkową", "numerator", "In 3/4, the numerator is 3.", None),
    ("mianownik", "liczba pod kreską ułamkową", "denominator", "In 3/4, the denominator is 4.", None),
    ("kreska ułamkowa", "oznacza dzielenie", "fraction bar", "The fraction bar means “divided by”: 3/4 = 3 ÷ 4.", None),
    ("połowa", "1/2", "half", "Half of 10 is 5 (1/2 of 10 = 5).", partial(r.ulamek_kolo, 1, 2)),
    ("jedna trzecia", "1/3", "one third", "One third of 12 is 4 (12 ÷ 3 = 4).", partial(r.ulamek_kolo, 1, 3)),
    ("ćwierć / jedna czwarta", "1/4", "a quarter / one fourth", "A quarter of 20 is 5 (20 ÷ 4 = 5).", partial(r.ulamek_kolo, 1, 4)),
    ("ułamek właściwy", "licznik mniejszy od mianownika", "proper fraction", "2/5 is a proper fraction.", None),
    ("ułamek niewłaściwy", "licznik większy lub równy mianownikowi", "improper fraction", "7/4 is an improper fraction.", None),
    ("liczba mieszana", "całości i ułamek, np. 1 3/4", "mixed number", "1 3/4 is a mixed number (7/4 = 1 3/4).", None),
]

ULAMKI_DZIALANIA = [
    ("skracanie ułamka", "dzielimy licznik i mianownik przez tę samą liczbę", "reducing / simplifying a fraction",
     "We can simplify 6/8 to 3/4 by dividing the top and bottom by 2.", None),
    ("rozszerzanie ułamka", "mnożymy licznik i mianownik przez tę samą liczbę", "expanding a fraction (to an equivalent fraction)",
     "1/2 = 2/4: we multiply the numerator and the denominator by 2.", None),
    ("ułamki równe", "różny zapis, ta sama wartość", "equivalent fractions", "1/2 and 2/4 are equivalent fractions.", None),
    ("wspólny mianownik", "ten sam mianownik w kilku ułamkach", "common denominator",
     "A common denominator of 1/2 and 1/3 is 6.", None),
    ("porównywanie ułamków", "<, >, =", "comparing fractions", "3/4 is greater than 2/3, because 9/12 > 8/12.", None),
    ("dodawanie ułamków", "dodajemy liczniki (ten sam mianownik)", "adding fractions", "2/7 + 3/7 = 5/7.", None),
    ("odejmowanie ułamków", "odejmujemy liczniki (ten sam mianownik)", "subtracting fractions", "5/7 − 3/7 = 2/7.", None),
    ("mnożenie ułamków", "licznik · licznik, mianownik · mianownik", "multiplying fractions", "1/2 × 3/4 = 3/8.", None),
    ("dzielenie ułamków", "mnożymy przez odwrotność", "dividing fractions", "1/2 ÷ 1/4 = 1/2 × 4 = 2.", None),
    ("odwrotność", "ułamek „do góry nogami”", "reciprocal", "The reciprocal of 3/4 is 4/3.", None),
]

JEDNOSTKI_POLA = [
    ("milimetr kwadratowy", "mm²", "square millimetre", "A stamp has an area of about 600 mm².", None),
    ("centymetr kwadratowy", "cm²", "square centimetre", "The area of the card is 24 cm².", None),
    ("metr kwadratowy", "m²", "square metre", "The classroom has an area of 50 m².", None),
    ("kilometr kwadratowy", "km²", "square kilometre", "The city covers 260 km².", None),
    ("ar / hektar", "1 a = 100 m², 1 ha = 10 000 m²", "are / hectare", "A field of 2 ha is 20 000 m².", None),
]

# ----------------------------------------------------------------------------------------------
# Klasa 4
# ----------------------------------------------------------------------------------------------

LICZBY_I_DZIALANIA_4 = {
    "kolor": "#f9c9cf",
    "kolumna2": "Działanie / symbol",
    "sekcje": [
        {"podtytul": None, "wiersze": NAZWY_DZIALAN + PORWNANIA_DZIALANIA},
        {"podtytul": "Części działań", "wiersze": CZESCI_DZIALAN + [
            ("kolejność działań", "najpierw nawiasy, potem · i :, na końcu + i −", "order of operations",
             "2 + 3 × 4 = 14, because we multiply before we add.", None),
            ("nawias", "( )", "brackets / parentheses", "(2 + 3) × 4 = 20.", None),
            ("oś liczbowa", "prosta z zaznaczonymi liczbami", "number line", "On the number line 3 is to the right of 1.",
             partial(r.os_liczbowa, 0, 5, (3,))),
        ]},
    ],
}

SYSTEMY_ZAPISYWANIA_LICZB_4 = {
    "kolor": "#fbe1b8",
    "sekcje": [
        {"podtytul": "Liczby i cyfry", "wiersze": [
            ("cyfra", "znak do zapisu liczb: 0, 1, …, 9", "digit", "The number 305 has three digits: 3, 0 and 5.", None),
            ("liczba naturalna", "0, 1, 2, 3, …", "natural number / whole number", "0, 7 and 120 are natural numbers.", None),
            ("system dziesiątkowy", "dziesięć cyfr, wartość zależy od miejsca", "decimal system (base ten)",
             "In the decimal system we use ten digits.", None),
            ("jedności", "rząd 1", "ones (units)", "In 482 there are 2 ones.", None),
            ("dziesiątki", "rząd 10", "tens", "In 482 there are 8 tens (80).", None),
            ("setki", "rząd 100", "hundreds", "In 482 there are 4 hundreds (400).", None),
            ("tysiące", "rząd 1000", "thousands", "In 3 482 there are 3 thousands (3 000).", None),
            ("milion", "1 000 000", "million", "One million is 1 000 000.", None),
            ("większy / mniejszy / równy", ">  /  <  /  =", "greater than / less than / equal to",
             "25 > 18 (25 is greater than 18).", None),
            ("zapis cyframi / słowami", "„345” / „trzysta czterdzieści pięć”", "in digits / in words",
             "Write 345 in words: three hundred and forty-five.", None),
        ]},
        {"podtytul": "System rzymski", "wiersze": [
            ("cyfry rzymskie", "I, V, X, L, C, D, M", "Roman numerals", "XIV is 14 in Roman numerals (X = 10, IV = 4).", None),
            ("I, V, X", "1, 5, 10", "one, five, ten", "VII = 5 + 2 = 7.", None),
            ("L, C, D, M", "50, 100, 500, 1000", "fifty, a hundred, five hundred, a thousand", "MCM = 1900.", None),
        ]},
        {"podtytul": "Pieniądze, długość, masa, czas", "wiersze": [
            ("złoty / grosz", "zł / gr; 1 zł = 100 gr", "zloty / grosz (Polish currency)",
             "The roll costs 2 zloty and 50 grosz (2.50 zł).", None),
            ("kilometr / metr", "km / m; 1 km = 1000 m", "kilometre / metre", "The road is 3 kilometres long (3 km = 3000 m).", None),
            ("centymetr / milimetr", "cm / mm; 1 cm = 10 mm", "centimetre / millimetre", "The pencil is 15 cm long (150 mm).", None),
            ("tona / kilogram", "t / kg; 1 t = 1000 kg", "tonne / kilogram", "The truck carries 2 tonnes (2000 kg).", None),
            ("dekagram / gram", "dag / g; 1 dag = 10 g", "decagram / gram", "The cheese weighs 20 dag (200 g).", None),
            ("godzina / minuta / sekunda", "h / min / s; 1 h = 60 min = 3600 s", "hour / minute / second",
             "The lesson lasts 45 minutes.", None),
            ("doba / dzień", "24 godziny", "day", "A day has 24 hours.", None),
            ("tydzień / miesiąc / rok", "7 dni / 28–31 dni / 12 miesięcy", "week / month / year",
             "A year has 12 months and 52 weeks.", None),
            ("wskazówka godzinowa / minutowa", "krótsza / dłuższa na zegarze", "hour hand / minute hand",
             "The hour hand points to 3 and the minute hand to 12: it is three o'clock.", None),
        ]},
    ],
}

DZIALANIA_PISEMNE_4 = {
    "kolor": "#d6e8c8",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("dodawanie pisemne", "dodajemy cyfry w kolumnach, od jedności", "column addition (written addition)",
             "Write the numbers one under another and add column by column.", None),
            ("odejmowanie pisemne", "odejmujemy cyfry w kolumnach", "column subtraction (written subtraction)",
             "Write the larger number on top and subtract column by column.", None),
            ("mnożenie pisemne", "mnożymy przez każdą cyfrę, potem dodajemy", "long multiplication",
             "To work out 23 × 14 we multiply 23 by 4 and by 10 and add the results.", None),
            ("dzielenie pisemne", "dzielimy po kolei cyframi dzielnej", "long division",
             "In long division we divide, multiply, subtract and bring down the next digit.", None),
            ("pod sobą", "cyfry w tych samych rzędach w jednej kolumnie", "one under another (in columns)",
             "Write the digits one under another: units under units, tens under tens.", None),
            ("przeniesienie", "gdy w kolumnie wychodzi 10 lub więcej", "carrying", "8 + 7 = 15: write 5 and carry 1.", None),
            ("pożyczanie", "gdy nie da się odjąć, bierzemy 1 z wyższego rzędu", "borrowing", "To work out 42 − 8 we borrow 1 ten.", None),
            ("reszta", "to, co zostaje po dzieleniu", "remainder", "47 ÷ 5 = 9 with a remainder of 2.", None),
            ("sprawdzanie działania", "wykonujemy działanie odwrotne", "checking the answer",
             "Check the division: 9 × 5 + 2 = 47.", None),
            ("działanie odwrotne", "np. + i −, · i :", "inverse operation", "Subtraction is the inverse operation of addition.", None),
        ]},
    ],
}

ULAMKI_ZWYKLE_4 = {
    "kolor": "#cfe3f4",
    "sekcje": [
        {"podtytul": None, "wiersze": ULAMKI_PODSTAWY + [
            ("ułamek danej liczby", "dzielimy przez mianownik i mnożymy przez licznik", "fraction of a number",
             "3/4 of 20 is 15 (20 ÷ 4 = 5, 5 × 3 = 15).", None),
            ("dodawanie i odejmowanie ułamków", "ten sam mianownik: działamy na licznikach", "adding and subtracting fractions",
             "3/8 + 2/8 = 5/8.", None),
        ]},
    ],
}

ULAMKI_DZIESIETNE_4 = {
    "kolor": "#e6d4f0",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("ułamek dziesiętny", "liczba z przecinkiem, np. 0,5", "decimal (decimal fraction)",
             "0.5 is a decimal. (In English we write a decimal point, not a comma.)", None),
            ("przecinek dziesiętny", "oddziela całości od części ułamkowej", "decimal point",
             "In 3.75 the decimal point comes after the 3.", None),
            ("część całkowita", "cyfry przed przecinkiem", "whole part (integer part)", "In 3.75 the whole part is 3.", None),
            ("część ułamkowa", "cyfry po przecinku", "decimal part (fractional part)", "In 3.75 the decimal part is 75.", None),
            ("części dziesiąte", "pierwsza cyfra po przecinku", "tenths", "In 3.75 there are 7 tenths.", None),
            ("części setne", "druga cyfra po przecinku", "hundredths", "In 3.75 there are 5 hundredths.", None),
            ("części tysięczne", "trzecia cyfra po przecinku", "thousandths", "In 0.125 there are 5 thousandths.", None),
            ("zapis ułamka dziesiętnego", "0,1 = 1/10; 0,01 = 1/100", "writing a decimal", "0.1 = 1/10 and 0.01 = 1/100.", None),
            ("dodawanie ułamków dziesiętnych", "przecinek pod przecinkiem", "adding decimals",
             "Line up the decimal points: 2.5 + 1.25 = 3.75.", None),
            ("odejmowanie ułamków dziesiętnych", "przecinek pod przecinkiem", "subtracting decimals",
             "Line up the decimal points: 5.0 − 1.25 = 3.75.", None),
            ("mnożenie przez 10, 100, 1000", "przecinek przesuwamy w prawo", "multiplying by 10, 100, 1000",
             "3.75 × 10 = 37.5 (the decimal point moves one place to the right).", None),
        ]},
    ],
}

FIGURY_I_POLA_4 = {
    "kolor": "#fde3c4",
    "sekcje": [
        {"podtytul": "Figury", "wiersze": [
            ("kwadrat", "4 równe boki, 4 kąty proste", "square", "A square has four equal sides.", r.kwadrat),
            ("prostokąt", "przeciwległe boki równe, 4 kąty proste", "rectangle", "A rectangle has two pairs of equal sides.", r.prostokat),
            ("trójkąt", "3 boki, 3 kąty", "triangle", "A triangle has three sides and three angles.", r.trojkat),
            ("bok", "odcinek tworzący figurę", "side", "A rectangle has four sides.", None),
            ("wierzchołek", "punkt, w którym spotykają się boki", "vertex (plural: vertices)", "A triangle has three vertices.", None),
            ("kąt", "dwa ramiona wychodzące z jednego punktu", "angle", "The angles in a triangle add up to 180°.", partial(r.kat, 60, "α")),
            ("kąt prosty", "90°", "right angle", "A square has four right angles.", partial(r.kat, 90)),
            ("przekątna", "odcinek łączący przeciwległe wierzchołki", "diagonal", "A rectangle has two diagonals.", r.prostokat_przekatna),
        ]},
        {"podtytul": "Obwód i pole", "wiersze": [
            ("obwód", "suma długości wszystkich boków", "perimeter", "The perimeter of a square with side 3 cm is 12 cm (4×3).", None),
            ("pole", "ile miejsca zajmuje figura (cm², m²)", "area", "The area of a rectangle 4 cm by 3 cm is 12 cm² (4×3).", None),
            ("długość / szerokość", "wymiary prostokąta", "length / width", "The length is 5 cm and the width is 2 cm.", None),
            ("wzór", "zapis reguły skrótem", "formula", "The formula for the area of a rectangle: A = a × b.", None),
        ]},
        {"podtytul": "Jednostki długości i pola", "wiersze": [
            ("milimetr / centymetr / metr / kilometr", "mm / cm / m / km", "millimetre / centimetre / metre / kilometre",
             "1 m = 100 cm; 1 cm = 10 mm.", None),
        ] + JEDNOSTKI_POLA},
    ],
}

PROSTOPADLOSCIANY_4 = {
    "kolor": "#cdeae0",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("prostopadłościan", "bryła o 6 ścianach prostokątnych", "cuboid (rectangular prism)", "A box is a cuboid.", r.prostopadloscian),
            ("sześcian", "bryła o 6 równych ścianach kwadratowych", "cube", "A dice is a cube.", partial(r.prostopadloscian, True)),
            ("ściana", "płaska figura ograniczająca bryłę", "face", "A cube has 6 faces.", None),
            ("krawędź", "odcinek, w którym spotykają się dwie ściany", "edge", "A cube has 12 edges.", None),
            ("wierzchołek", "punkt, w którym spotykają się krawędzie", "vertex (plural: vertices)", "A cube has 8 vertices.", None),
            ("podstawa", "ściana, na której stoi bryła", "base", "The base of a cuboid is a rectangle.", None),
            ("wysokość", "odległość między podstawami", "height", "The height of the box is 5 cm.", None),
            ("siatka bryły", "bryła rozłożona na płaszczyźnie", "net", "A net of a cube is made of six squares.", None),
            ("pole powierzchni", "suma pól wszystkich ścian", "surface area",
             "The surface area of a cube with edge 2 cm is 24 cm² (6 × 4).", None),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------------
# Klasa 5
# ----------------------------------------------------------------------------------------------

LICZBY_I_DZIALANIA_5 = {
    "kolor": "#f9c9cf",
    "kolumna2": "Działanie / symbol",
    "sekcje": [
        {"podtytul": "Nazwy działań", "wiersze": NAZWY_DZIALAN + PORWNANIA_DZIALANIA},
        {"podtytul": "Zapisywanie i szacowanie", "wiersze": [
            ("zapisywanie liczb", "cyframi lub słowami", "writing numbers", "Write 1 205 in words: one thousand, two hundred and five.", None),
            ("porównywanie liczb", ">, <, =", "comparing numbers", "4 300 < 4 500 (4 300 is less than 4 500).", None),
            ("zaokrąglanie", "do dziesiątek, setek, tysięcy", "rounding", "Round 347 to the nearest ten: 350.", None),
            ("szacowanie", "obliczanie w przybliżeniu", "estimating", "Estimate 298 + 405: about 300 + 400 = 700.", None),
            ("wynik przybliżony", "≈", "approximate answer", "49 × 11 ≈ 50 × 10 = 500.", None),
            ("w pamięci", "bez zapisywania", "mentally (in your head)", "Work out 25 + 38 in your head.", None),
            ("kolejność działań", "najpierw nawiasy, potem · i :, na końcu + i −", "order of operations",
             "10 − 2 × 3 = 4, because we multiply first.", None),
            ("nawias", "( )", "brackets / parentheses", "(10 − 2) × 3 = 24.", None),
        ]},
        {"podtytul": "Działania pisemne", "wiersze": [
            ("dodawanie pisemne", "dodajemy w kolumnach", "column addition", "Write the numbers one under another and add.", None),
            ("odejmowanie pisemne", "odejmujemy w kolumnach", "column subtraction", "Write the larger number on top.", None),
            ("mnożenie pisemne", "mnożymy cyfra po cyfrze", "long multiplication", "123 × 4: multiply each digit by 4.", None),
            ("dzielenie pisemne", "dzielimy po kolei cyframi", "long division", "945 ÷ 5 = 189.", None),
            ("zadanie tekstowe", "zadanie opisane słowami", "word problem", "Read the word problem and write the answer.", None),
        ]},
    ] ,
}

WLASNOSCI_LICZB_5 = {
    "kolor": "#fbe1b8",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("liczba parzysta", "dzieli się przez 2", "even number", "6, 18 and 40 are even numbers.", None),
            ("liczba nieparzysta", "nie dzieli się przez 2", "odd number", "5, 17 and 41 are odd numbers.", None),
            ("wielokrotność", "wynik mnożenia liczby przez 1, 2, 3, …", "multiple", "The multiples of 4 are 4, 8, 12, 16, …", None),
            ("dzielnik", "liczba, przez którą dzielimy bez reszty", "divisor / factor", "The divisors of 12 are 1, 2, 3, 4, 6 and 12.", None),
            ("podzielna przez …", "dzieli się bez reszty", "divisible by …", "20 is divisible by 5.", None),
            ("cechy podzielności", "reguły sprawdzania podzielności", "divisibility rules",
             "A number is divisible by 3 if the sum of its digits is divisible by 3.", None),
            ("liczba pierwsza", "ma dokładnie dwa dzielniki: 1 i siebie", "prime number", "2, 3, 5, 7 and 11 are prime numbers.", None),
            ("liczba złożona", "ma więcej niż dwa dzielniki", "composite number", "12 is a composite number.", None),
            ("rozkład na czynniki pierwsze", "zapis jako iloczyn liczb pierwszych", "prime factorisation",
             "The prime factorisation of 12 is 2 × 2 × 3.", None),
            ("NWD", "największy wspólny dzielnik", "greatest common divisor (GCD) / highest common factor (HCF)",
             "The GCD of 12 and 18 is 6.", None),
            ("NWW", "najmniejsza wspólna wielokrotność", "least common multiple (LCM)", "The LCM of 4 and 6 is 12.", None),
            ("liczby względnie pierwsze", "NWD = 1", "coprime numbers", "8 and 15 are coprime numbers.", None),
        ]},
    ],
}

ULAMKI_ZWYKLE_5 = {
    "kolor": "#cfe3f4",
    "sekcje": [
        {"podtytul": "Co to jest ułamek", "wiersze": ULAMKI_PODSTAWY},
        {"podtytul": "Działania na ułamkach", "wiersze": ULAMKI_DZIALANIA + [
            ("ułamek jako dzielenie", "a/b = a : b", "a fraction as a division", "3/4 = 3 ÷ 4.", None),
            ("ułamek liczby naturalnej", "dzielimy przez mianownik, mnożymy przez licznik", "fraction of a whole number",
             "2/3 of 18 is 12.", None),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------------
# Klasa 6
# ----------------------------------------------------------------------------------------------

LICZBY_I_ULAMKI_DZIESIETNE_6 = {
    "kolor": "#e6d4f0",
    "sekcje": [
        {"podtytul": "Ułamki dziesiętne", "wiersze": [
            ("ułamek dziesiętny", "liczba z przecinkiem", "decimal", "2.75 is a decimal. (In English: a decimal point, not a comma.)", None),
            ("przecinek dziesiętny", "oddziela całości od części ułamkowej", "decimal point", "3.4 is read “three point four”.", None),
            ("rozwinięcie dziesiętne", "zapis ułamka zwykłego jako dziesiętnego", "decimal expansion", "The decimal expansion of 1/4 is 0.25.", None),
            ("rozwinięcie skończone", "kończy się", "terminating decimal", "1/8 = 0.125 is a terminating decimal.", None),
            ("rozwinięcie nieskończone okresowe", "powtarza się okres", "recurring (repeating) decimal", "1/3 = 0.333… is a recurring decimal.", None),
            ("okres", "powtarzająca się grupa cyfr", "repeating block (period)", "In 0.272727… the period is 27.", None),
        ]},
        {"podtytul": "Działania", "wiersze": [
            ("mnożenie ułamków dziesiętnych", "mnożymy jak liczby naturalne, potem ustawiamy przecinek",
             "multiplying decimals", "0.3 × 0.2 = 0.06.", None),
            ("dzielenie ułamków dziesiętnych", "przesuwamy przecinki w prawo", "dividing decimals", "1.2 ÷ 0.3 = 12 ÷ 3 = 4.", None),
            ("mnożenie i dzielenie przez 10, 100, 1000", "przesuwamy przecinek", "multiplying and dividing by 10, 100, 1000",
             "2.5 × 100 = 250; 2.5 ÷ 10 = 0.25.", None),
            ("zamiana ułamków", "zwykły ↔ dziesiętny", "converting fractions and decimals", "3/4 = 0.75.", None),
            ("porównywanie liczb", "<, >, =", "comparing numbers", "0.5 > 0.45, because 0.50 > 0.45.", None),
            ("ułamek z liczby", "mnożymy ułamek przez liczbę", "fraction of a number", "1/4 of 20 = 1/4 × 20 = 5.", None),
        ]},
    ],
}

ULAMKI_ZWYKLE_6 = {
    "kolor": "#cfe3f4",
    "sekcje": [
        {"podtytul": "Co to jest ułamek", "wiersze": ULAMKI_PODSTAWY},
        {"podtytul": "Działania na ułamkach", "wiersze": ULAMKI_DZIALANIA + [
            ("ułamek jako dzielenie", "a/b = a : b", "a fraction as a division", "3/4 = 3 ÷ 4.", None),
        ]},
    ],
}

FIGURY_NA_PLASZCZYZNIE_6 = {
    "kolor": "#d6e8c8",
    "kolumna2": "Znaczenie / Symbol",
    "sekcje": [
        {"podtytul": "Punkty i proste", "wiersze": [
            ("punkt", "wielka litera (np. A, B, C, ..)", "Point", "Point A is located on line k.", r.punkt),
            ("prosta", "mała litera (np. k, l, m, ..)", "Line / Straight line", "Line k extends infinitely in both directions.", r.prosta),
            ("odcinek", "duże litery (np. AB, CD, ..)", "Line segment / Segment", "The length of line segment AB is 5 cm.", r.odcinek),
            ("równoległa", "|| (np. a || b)", "Parallel", "Line a is parallel to line b (a||b).", r.rownolegle),
            ("prostopadła", "⊥ (np. k⊥m)", "Perpendicular", "Line k is perpendicular to line l (k⊥m).", r.prostopadle),
        ]},
        {"podtytul": "Koło i okrąg", "wiersze": [
            ("koło", "obszar wewnątrz okręgu z okręgiem", "Disk", "Draw a disk with a 3 cm radius.", r.dysk),
            ("okrąg", "punkty położone w odległości promienia od środka", "Circle", "A circle is the set of points equidistant from the center.", r.okrag_zielony),
            ("cięciwa", "odcinek wewnątrz okręgu", "Chord", "A chord connects two points on a circle.", r.ciecziwa),
            ("promień", "r", "Radius", "The radius of the circle is r = 3 cm.", r.promien_3cm),
            ("średnica", "d (d=2×r)", "Diameter", "The diameter is twice as long as the radius (d = 2r).", r.srednica_zielona),
        ]},
        {"podtytul": "Opisy położenia", "wiersze": [
            ("łączący", "odcinek lub linia łączy dwa punkty", "Connecting / Joining", "Draw a line segment connecting point A and point B.", r.laczacy),
            ("przechodzący przez", "przechodzi przez punkt lub punkty", "Passing through", "A straight line passing through two points.", r.przechodzacy),
            ("przecinający", "przecinają się w punkcie", "Intersecting", "Two intersecting lines meet at point P.", r.przecinajace),
            ("styczny", "prosta styczna", "Tangent", "A tangent line touches the circle at exactly one point.", r.styczna),
        ]},
        {"podtytul": "Trójkąt: kąt, wierzchołek, bok, podstawa, wysokość", "wiersze": [
            ("kąt", "∠ (np. ∠A, ∠BAC)", "Angle", "Angle BAC is 60°.", r.trojkat_kat),
            ("wierzchołek", "wielka litera (np. A, B, C)", "Vertex", "Triangle ABC has three vertices: A, B, C.", r.trojkat_wierzcholki),
            ("bok", "a, b, c lub AB", "Side", "A triangle has three sides.", r.trojkat_bok),
            ("ramię", "a, b, c lub AB", "Leg / Arm", "An isosceles triangle has two equal legs.", r.trojkat_ramie),
            ("podstawa", "mała litera (np. a, b, ..)", "Base", "The bottom side of a triangle is often called the base.", r.trojkat_podstawa),
            ("wysokość", "h", "Height / Altitude", "The altitude (or height) is perpendicular to the base (h⊥b).", r.trojkat_wysokosc_zielona),
        ]},
        {"podtytul": "Pary kątów", "wiersze": [
            ("kąty przyległe", "mają wspólne ramię i razem tworzą kąt półpełny", "Supplementary angles",
             "Supplementary angles on a straight line add up to 180 degrees.", r.kat_przylegle),
            ("kąty wierzchołkowe", "kąty utworzone przez przecinające się proste", "Vertical angles / Vertically opposite angles",
             "Vertical angles are always equal in measure.", r.kat_wierzcholkowe),
            ("kąty odpowiadające", "kąty w tym samym położeniu przy prostych równoległych", "Corresponding angles",
             "Corresponding angles are equal when two lines are parallel.", r.kat_odpowiadajace),
            ("kąty naprzemianległe", "kąty po przeciwnych stronach prostej przecinającej proste równoległe",
             "Alternate angles (Alternate interior / exterior angles)",
             "Alternate interior angles are equal when two lines are parallel.", r.kat_naprzemianlegle),
        ]},
        {"podtytul": "Uzupełnienie: półprosta i rodzaje kątów", "wiersze": [
            ("półprosta", "ma początek, nie ma końca", "Ray / Half-line", "Ray k starts at point A.", r.polprosta),
            ("kąt ostry", "mniejszy niż 90°", "Acute angle", "An angle of 40° is an acute angle.", partial(r.kat, 40)),
            ("kąt prosty", "równy 90°", "Right angle", "The corner of a page is a right angle.", partial(r.kat, 90)),
            ("kąt rozwarty", "większy niż 90°, mniejszy niż 180°", "Obtuse angle", "An angle of 130° is an obtuse angle.", partial(r.kat, 130)),
            ("kąt półpełny", "równy 180°", "Straight angle", "A straight angle looks like a straight line.", partial(r.kat, 180)),
            ("miara kąta", "w stopniach (°); kątomierz", "Measure of an angle (protractor)", "Measure the angle with a protractor.", None),
        ]},
        {"podtytul": "Uzupełnienie: rodzaje trójkątów", "wiersze": [
            ("trójkąt", "3 boki, suma kątów 180°", "Triangle", "The angles in a triangle add up to 180°.", r.trojkat),
            ("trójkąt równoboczny", "3 równe boki i kąty po 60°", "Equilateral triangle", "All sides of an equilateral triangle are equal.", partial(r.trojkat, "rownoboczny")),
            ("trójkąt równoramienny", "2 równe boki (ramiona)", "Isosceles triangle", "An isosceles triangle has two equal sides.", partial(r.trojkat, "rownoramienny")),
            ("trójkąt prostokątny", "ma kąt prosty", "Right-angled triangle", "A right-angled triangle has one 90° angle.", partial(r.trojkat, "prostokatny")),
            ("trójkąt ostrokątny", "3 kąty ostre", "Acute triangle", "All angles in an acute triangle are less than 90°.", partial(r.trojkat, "ostrokatny")),
            ("trójkąt rozwartokątny", "ma kąt rozwarty", "Obtuse triangle", "An obtuse triangle has one angle greater than 90°.", partial(r.trojkat, "rozwartokatny")),
        ]},
        {"podtytul": "Uzupełnienie: czworokąty i obwód", "wiersze": [
            ("czworokąt", "4 boki, suma kątów 360°", "Quadrilateral", "The angles in a quadrilateral add up to 360°.", None),
            ("równoległobok", "przeciwległe boki równoległe", "Parallelogram", "Opposite sides of a parallelogram are parallel.", r.rownoleglobok),
            ("romb", "4 równe boki", "Rhombus", "A rhombus has four equal sides.", r.romb),
            ("trapez", "co najmniej jedna para boków równoległych", "Trapezium (UK) / Trapezoid (US)", "A trapezium has one pair of parallel sides.", r.trapez),
            ("obwód", "suma długości boków", "Perimeter", "The perimeter of a square with side 4 cm is 16 cm.", None),
        ]},
    ],
}

LICZBY_NA_CO_DZIEN_6 = {
    "kolor": "#fbe1b8",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("zaokrąglać", "do najbliższej dziesiątki, setki, …", "to round (to the nearest …)", "Round 462 to the nearest hundred: 500.", None),
            ("w przybliżeniu", "≈", "approximately", "9.98 ≈ 10.", None),
            ("skala", "stosunek rysunku do rzeczywistości, np. 1 : 100", "scale", "On a map with the scale 1 : 100 000, 1 cm stands for 1 km.", r.mapa_skala),
            ("plan / mapa", "zmniejszony rysunek terenu", "plan / map", "The distance on the map is 3 cm.", None),
            ("w rzeczywistości", "prawdziwa odległość", "in real life", "In real life it is 3 km.", None),
            ("jednostki długości", "mm, cm, dm, m, km", "units of length", "1 km = 1000 m.", None),
            ("jednostki masy", "g, dag, kg, t", "units of mass", "1 kg = 1000 g.", None),
            ("jednostki czasu", "s, min, h, doba, tydzień", "units of time", "1 hour = 60 minutes.", None),
            ("o której godzinie", "pytanie o czas na zegarze", "at what time", "The train leaves at 7:45 a.m.", None),
            ("wykres słupkowy", "słupki o różnej wysokości", "bar chart", "The bar chart shows the number of pupils in each class.", r.wykres_slupkowy),
            ("wykres liniowy", "linia łącząca punkty", "line graph", "The line graph shows the temperature during the week.", r.wykres_liniowy),
            ("tabela", "dane w wierszach i kolumnach", "table", "Read the data from the table.", None),
        ]},
    ],
}

PREDKOSC_DROGA_CZAS_6 = {
    "kolor": "#d6e8c8",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("prędkość", "ile drogi w jednostce czasu", "speed", "The car's speed is 60 km/h.", None),
            ("droga", "jak daleko ktoś przejechał", "distance", "The distance from Gdańsk to Toruń is about 170 km.", None),
            ("czas", "jak długo trwa ruch", "time", "The journey takes 2 hours.", None),
            ("kilometr na godzinę", "km/h", "kilometres per hour", "The bus travels at 50 km/h.", None),
            ("metr na sekundę", "m/s", "metres per second", "A runner moves at 5 m/s.", None),
            ("metr na minutę", "m/min", "metres per minute", "A snail moves at 1 m/min.", None),
            ("droga = prędkość · czas", "wzór na drogę", "distance = speed × time", "60 km/h × 2 h = 120 km.", None),
            ("prędkość = droga : czas", "wzór na prędkość", "speed = distance ÷ time", "120 km ÷ 2 h = 60 km/h.", None),
            ("czas = droga : prędkość", "wzór na czas", "time = distance ÷ speed", "120 km ÷ 60 km/h = 2 h.", None),
            ("prędkość średnia", "cała droga : cały czas", "average speed", "Average speed = total distance ÷ total time.", None),
            ("zamiana jednostek", "np. km/h na m/s", "converting units", "36 km/h = 10 m/s.", None),
            ("jedzie z prędkością", "porusza się z podaną prędkością", "travels at a speed of", "The train travels at a speed of 90 km/h.", None),
            ("wyjechać o godzinie / przyjechać o godzinie", "początek i koniec jazdy", "to leave at / to arrive at", "The bus leaves at 8:00 and arrives at 10:30.", None),
        ]},
    ],
}

POLA_WIELOKATOW_6 = {
    "kolor": "#fde3c4",
    "sekcje": [
        {"podtytul": "Figury i ich pola", "wiersze": [
            ("pole", "ile miejsca zajmuje figura", "area", "The area of a rectangle is length × width.", None),
            ("równoległobok", "przeciwległe boki równoległe; P = a · h", "parallelogram", "Area of a parallelogram = base × height.", r.rownoleglobok),
            ("romb", "4 równe boki; P = e · f : 2", "rhombus", "Area of a rhombus = (diagonal × diagonal) ÷ 2.", r.romb),
            ("trójkąt", "P = a · h : 2", "triangle", "Area of a triangle = (base × height) ÷ 2.", r.trojkat_wysokosc),
            ("trapez", "P = (a + b) · h : 2", "trapezium (UK) / trapezoid (US)", "Area of a trapezium = (a + b) × h ÷ 2.", r.trapez),
            ("podstawa", "bok, do którego prowadzimy wysokość", "base", "The base of the triangle is 8 cm.", None),
            ("wysokość", "odcinek prostopadły do podstawy", "height", "The height of the triangle is 5 cm.", None),
            ("przekątna", "łączy przeciwległe wierzchołki", "diagonal", "A rhombus has two diagonals.", None),
            ("brakujący wymiar", "obliczamy z pola", "missing dimension", "The area is 24 cm² and the base is 6 cm, so the height is 4 cm.", None),
            ("figura złożona", "z kilku prostszych figur", "composite shape", "Split the composite shape into rectangles.", None),
        ]},
        {"podtytul": "Jednostki pola", "wiersze": JEDNOSTKI_POLA},
    ],
}

PROCENTY_6 = {
    "kolor": "#f9c9cf",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("procent", "1% = 1/100", "percent (per cent)", "1% of 200 is 2.", None),
            ("procent liczby", "mnożymy przez ułamek", "percentage of a number", "25% of 80 is 20 (80 × 25/100).", None),
            ("połowa / ćwierć", "50% / 25%", "half / a quarter", "50% = 1/2 and 25% = 1/4.", None),
            ("procent i ułamek", "np. 20% = 1/5", "percentage and fraction", "20% = 20/100 = 1/5.", None),
            ("jaki to procent?", "część : całość · 100%", "what percentage is …?", "6 out of 24 is 25%.", None),
            ("cały (100%)", "całość", "the whole (100%)", "The whole price is 100%.", None),
            ("cena", "ile kosztuje", "price", "The price of the book is 40 zł.", None),
            ("obniżka", "cena po zmniejszeniu", "discount / reduction", "A 10% discount on 50 zł is 5 zł.", None),
            ("podwyżka", "cena po zwiększeniu", "increase / rise", "A 20% increase on 50 zł is 10 zł.", None),
            ("promocja", "niższa cena na pewien czas", "sale / special offer", "The jacket is on sale: −30%.", None),
            ("cena początkowa / nowa", "przed i po zmianie", "original price / new price", "Original price: 100 zł, new price: 80 zł.", None),
            ("kwota", "suma pieniędzy", "amount", "The amount is 120 zł.", None),
        ]},
    ],
}

LICZBY_UJEMNE_6 = {
    "kolor": "#cfe3f4",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("liczba dodatnia", "większa od 0", "positive number", "5 is a positive number.", partial(r.os_liczbowa, -3, 3, (2,))),
            ("liczba ujemna", "mniejsza od 0, ze znakiem −", "negative number", "−5 is a negative number.", partial(r.os_liczbowa, -3, 3, (-2,))),
            ("zero", "ani dodatnia, ani ujemna", "zero", "Zero is neither positive nor negative.", None),
            ("liczby przeciwne", "ta sama odległość od 0, inne strony", "opposite numbers", "The opposite of 3 is −3.", None),
            ("wartość bezwzględna", "odległość od 0; |a|", "absolute value", "|−5| = 5 and |5| = 5.", None),
            ("liczba całkowita", "…, −2, −1, 0, 1, 2, …", "integer", "−3, 0 and 8 are integers.", None),
            ("oś liczbowa", "prosta z liczbami", "number line", "−4 is to the left of −1 on the number line.", partial(r.os_liczbowa, -4, 4)),
            ("większa / mniejsza", ">, <", "greater / smaller", "−2 > −5, because −2 is to the right of −5.", None),
            ("temperatura", "stopnie Celsjusza (°C)", "temperature", "The temperature is −3 °C.", None),
            ("stopień Celsjusza", "°C", "degree Celsius", "Water boils at 100 °C.", None),
            ("mróz / poniżej zera", "temperatura ujemna", "frost / below zero", "It is five degrees below zero (−5 °C).", None),
            ("dodawanie liczb ujemnych", "−3 + (−2) = −5", "adding negative numbers", "−3 + (−2) = −5.", None),
            ("odejmowanie liczb ujemnych", "odjąć = dodać liczbę przeciwną", "subtracting negative numbers", "4 − (−3) = 4 + 3 = 7.", None),
            ("mnożenie i dzielenie liczb ujemnych", "ten sam znak → +, różne znaki → −", "multiplying and dividing negative numbers",
             "(−2) × (−3) = 6 and (−6) ÷ 2 = −3.", None),
        ]},
    ],
}

WYRAZENIA_I_ROWNANIA_6 = {
    "kolor": "#e6d4f0",
    "sekcje": [
        {"podtytul": "Wyrażenia", "wiersze": [
            ("zmienna / niewiadoma", "litera zastępująca liczbę (x, a, n)", "variable / unknown", "Let x be the number of apples.", None),
            ("wyrażenie algebraiczne", "liczby, litery i działania", "algebraic expression", "2x + 3 is an algebraic expression.", None),
            ("wartość wyrażenia", "wynik po podstawieniu liczby", "value of an expression", "For x = 4 the value of 2x + 3 is 11.", None),
            ("podstawiać", "wstawiać liczbę za literę", "to substitute", "Substitute 5 for x.", None),
            ("współczynnik", "liczba przy literze", "coefficient", "In 3x the coefficient is 3.", None),
            ("wyrazy podobne", "te same litery, różne liczby", "like terms", "3x and 5x are like terms.", None),
            ("upraszczanie wyrażeń", "łączymy wyrazy podobne", "simplifying expressions", "3x + 5x = 8x.", None),
            ("o 3 więcej niż x", "x + 3", "3 more than x", "x + 3 means “3 more than x”.", None),
            ("o 3 mniej niż x", "x − 3", "3 less than x", "x − 3 means “3 less than x”.", None),
            ("dwa razy większy od x", "2x", "twice x / two times x", "2x means “two times x”.", None),
            ("x podzielone przez 3", "x : 3", "x divided by 3", "x ÷ 3.", None),
        ]},
        {"podtytul": "Równania", "wiersze": [
            ("równanie", "równość z niewiadomą", "equation", "x + 3 = 10 is an equation.", None),
            ("strona równania", "lewa i prawa strona znaku =", "side of an equation (left side / right side)",
             "In x + 3 = 10 the left side is x + 3.", None),
            ("rozwiązanie równania", "liczba, która spełnia równanie", "solution", "The solution of x + 3 = 10 is x = 7.", None),
            ("rozwiązać równanie", "znaleźć niewiadomą", "to solve an equation", "Solve the equation 2x = 12.", None),
            ("spełnia równanie", "po podstawieniu po obu stronach to samo", "satisfies the equation", "7 satisfies x + 3 = 10.", None),
            ("sprawdzenie", "podstawiamy rozwiązanie do równania", "check", "Check: 7 + 3 = 10. ✓", None),
            ("działanie odwrotne", "np. + i −", "inverse operation", "To solve x + 3 = 10, subtract 3 from both sides.", None),
            ("obie strony równania", "to samo robimy z obu stron", "both sides of the equation", "Divide both sides by 2.", None),
            ("równanie z treści zadania", "zapisujemy zadanie jako równanie", "equation from a word problem", "“A number plus 5 is 12”: x + 5 = 12.", None),
        ]},
    ],
}

FIGURY_PRZESTRZENNE_6 = {
    "kolor": "#cdeae0",
    "sekcje": [
        {"podtytul": None, "wiersze": [
            ("graniastosłup", "dwie równe podstawy, ściany boczne prostokątne", "prism", "A cuboid is a prism.", r.graniastoslup),
            ("ostrosłup", "jedna podstawa i ściany boczne w kształcie trójkątów", "pyramid", "A pyramid has a base and triangular faces.", r.ostroslup),
            ("prostopadłościan", "6 ścian prostokątnych", "cuboid (rectangular prism)", "A shoe box is a cuboid.", r.prostopadloscian),
            ("sześcian", "6 równych kwadratów", "cube", "A cube has equal edges.", partial(r.prostopadloscian, True)),
            ("ściana", "płaska część bryły", "face", "A cuboid has 6 faces.", None),
            ("ściana boczna", "ściana poza podstawami", "lateral face (side face)", "A triangular prism has 3 lateral faces.", None),
            ("podstawa", "ściana, na której stoi bryła", "base", "The base of a pyramid can be a square.", None),
            ("krawędź", "odcinek, w którym łączą się ściany", "edge", "A cube has 12 edges.", None),
            ("wierzchołek", "punkt, w którym łączą się krawędzie", "vertex (plural: vertices)", "A pyramid with a square base has 5 vertices.", None),
            ("wysokość bryły", "odległość między podstawami (lub od wierzchołka do podstawy)", "height", "The height of the prism is 10 cm.", None),
            ("siatka bryły", "bryła rozłożona na płaszczyźnie", "net", "The net of a cube is made of 6 squares.", None),
            ("suma długości krawędzi", "dodajemy długości wszystkich krawędzi", "total length of the edges", "The edges of a cube with side 2 cm add up to 24 cm (12 × 2).", None),
            ("pole powierzchni", "suma pól wszystkich ścian", "surface area", "The surface area of a cube with edge 3 cm is 54 cm² (6 × 9).", None),
            ("objętość", "ile miejsca zajmuje bryła (cm³)", "volume", "The volume of a cube with edge 3 cm is 27 cm³ (3 × 3 × 3).", None),
            ("centymetr sześcienny", "cm³", "cubic centimetre", "The volume of the box is 120 cm³.", None),
            ("litr", "1 l = 1 dm³ = 1000 cm³", "litre", "The bottle holds 1.5 litres.", None),
        ]},
    ],
}

# ----------------------------------------------------------------------------------------------
# Uzupełnienie klasy 4 o hasła z podręcznika GWO (slownik_gwo_4.py) — dodatkowe sekcje na końcu działu
# ----------------------------------------------------------------------------------------------
try:
    from slownik_gwo_4 import DODATKI as _DODATKI_GWO_4
except ImportError:  # brak pliku z uzupełnieniem — słownik działa jak dotąd
    _DODATKI_GWO_4 = {}

_DZIALY_4 = {
    "Liczby i działania": LICZBY_I_DZIALANIA_4,
    "Systemy zapisywania liczb": SYSTEMY_ZAPISYWANIA_LICZB_4,
    "Działania pisemne": DZIALANIA_PISEMNE_4,
    "Ułamki zwykłe": ULAMKI_ZWYKLE_4,
    "Ułamki dziesiętne": ULAMKI_DZIESIETNE_4,
    "Figury i ich pola": FIGURY_I_POLA_4,
    "Prostopadłościany i sześciany": PROSTOPADLOSCIANY_4,
}


def _klucz(tekst):
    return " ".join(re.sub(r"<[^>]+>", "", str(tekst)).lower().split())


try:
    from slownik_gwo_4 import POMIN as _POMIN_GWO_4, PODSTAWOWE as _PODSTAWOWE_4
except ImportError:
    _POMIN_GWO_4, _PODSTAWOWE_4 = set(), None
try:
    from slownik_tekstowe_4 import WIERSZE as _TEKSTOWE_4
except ImportError:
    _TEKSTOWE_4 = {}

# Klasa 4: w tabelkach tylko naprawdę podstawowe słowa; wszystkie pozostałe (dawne, z podręcznika GWO
# i słowa z zadań tekstowych) są w słowniku, ale tylko w wyszukiwarce: {dział: [wiersze]}.
DODATKOWE_4 = {}

_WIDZIANE_PL = {_klucz(w[0]) for _d in _DZIALY_4.values() for _s in _d["sekcje"] for w in _s["wiersze"]}
_WIDZIANE_EN = {_klucz(w[2]) for _d in _DZIALY_4.values() for _s in _d["sekcje"] for w in _s["wiersze"]}
_POKAZANE_PL = set()
for _nazwa in _DZIALY_4:
    _ukryte = DODATKOWE_4.setdefault(_nazwa, [])
    # 1) dawne hasła: do tabelki tylko podstawowe (i bez powtórzeń między działami)
    _sekcje = []
    for _s in _DZIALY_4[_nazwa]["sekcje"]:
        _wiersze = []
        for _w in _s["wiersze"]:
            _pl = _klucz(_w[0])
            if _PODSTAWOWE_4 is not None and _pl not in _PODSTAWOWE_4:
                _ukryte.append(_w)
            elif _pl in _POKAZANE_PL:
                continue
            else:
                _POKAZANE_PL.add(_pl)
                _wiersze.append(_w)
        _sekcje.append({**_s, "wiersze": _wiersze})
    # 2) hasła z podręcznika i z zadań tekstowych — tylko takie, których jeszcze nie ma w klasie 4
    _nowe = []
    for _w in [w for sek in _DODATKI_GWO_4.get(_nazwa, []) for w in sek["wiersze"]] + list(_TEKSTOWE_4.get(_nazwa, [])):
        _pl, _en = _klucz(_w[0]), _klucz(_w[2])
        if _pl in _WIDZIANE_PL or _en in _WIDZIANE_EN or _pl in _POMIN_GWO_4:
            continue
        _WIDZIANE_PL.add(_pl)
        _WIDZIANE_EN.add(_en)
        if _PODSTAWOWE_4 is not None and _pl in _PODSTAWOWE_4 and _pl not in _POKAZANE_PL:
            _POKAZANE_PL.add(_pl)
            _nowe.append(_w)
        else:
            _ukryte.append(_w)
    if _nowe:  # bez osobnych podtytułów: do głównej (pierwszej) tabelki działu
        _glowna = next((x for x in _sekcje if not x.get("podtytul")), None)
        if _glowna is None:
            _glowna = {"podtytul": None, "wiersze": []}
            _sekcje.insert(0, _glowna)
        _glowna["wiersze"] = list(_glowna["wiersze"]) + _nowe
    _DZIALY_4[_nazwa]["sekcje"] = [x for x in _sekcje if x["wiersze"]]

# ----------------------------------------------------------------------------------------------
# Spis: klasa → dział → dane (kolejność = kolejność w generatorze)
# ----------------------------------------------------------------------------------------------

SLOWNIK = {
    K: {
        "Liczby i działania": LICZBY_I_DZIALANIA_4,
        "Systemy zapisywania liczb": SYSTEMY_ZAPISYWANIA_LICZB_4,
        "Działania pisemne": DZIALANIA_PISEMNE_4,
        "Ułamki zwykłe": ULAMKI_ZWYKLE_4,
        "Ułamki dziesiętne": ULAMKI_DZIESIETNE_4,
        "Figury i ich pola": FIGURY_I_POLA_4,
        "Prostopadłościany i sześciany": PROSTOPADLOSCIANY_4,
    },
    K5: {
        "Liczby i działania": LICZBY_I_DZIALANIA_5,
        "Własności liczb naturalnych": WLASNOSCI_LICZB_5,
        "Ułamki zwykłe": ULAMKI_ZWYKLE_5,
    },
    K6: {
        "Liczby naturalne i ułamki dziesiętne": LICZBY_I_ULAMKI_DZIESIETNE_6,
        "Ułamki zwykłe (powtórzenie z klasy 5)": ULAMKI_ZWYKLE_6,
        "Figury na płaszczyźnie": FIGURY_NA_PLASZCZYZNIE_6,
        "Liczby na co dzień": LICZBY_NA_CO_DZIEN_6,
        "Prędkość, droga, czas": PREDKOSC_DROGA_CZAS_6,
        "Pola wielokątów": POLA_WIELOKATOW_6,
        "Procenty": PROCENTY_6,
        "Liczby dodatnie i liczby ujemne": LICZBY_UJEMNE_6,
        "Wyrażenia algebraiczne i równania": WYRAZENIA_I_ROWNANIA_6,
        "Figury przestrzenne": FIGURY_PRZESTRZENNE_6,
    },
}


# ====================== STRONA ======================


DOMYSLNA_KLASA = "Klasa 4"
DOMYSLNY_DZIAL = "Liczby i działania"

_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Quicksand', 'Trebuchet MS', 'DejaVu Sans', sans-serif; color: #222; }
h2 { text-align: center; letter-spacing: .03em; text-transform: uppercase; font-size: 1.25rem; margin: .6rem 0 .8rem; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: .86rem; margin-bottom: 1rem; }
th, td { border: 1px solid #bdbdbd; padding: 7px 9px; vertical-align: middle; text-align: left; }
th { font-weight: 600; background: var(--kolor); }
tr.podtytul td { background: #f1f1f1; font-weight: 700; text-transform: uppercase; font-size: .78rem; letter-spacing: .04em; }
td.pl { width: 19%; font-weight: 600; }
td.zn { width: 21%; }
td.en { width: 23%; }
td.ex { width: 37%; }
table.ex-t { width: 100%; margin: 0; border: 0; table-layout: auto; }
table.ex-t td { border: 0; padding: 0; vertical-align: middle; }
table.ex-t td.sv { width: 112px; text-align: right; }
table.ex-t svg { width: 104px; height: auto; }
.gdzie { font-weight: 400; font-size: .72rem; color: #777; margin-top: 2px; }
.ul { display: inline-block; vertical-align: middle; text-align: center; margin: 0 .12em; line-height: 1.1; font-size: .92em; }
.ul .li { display: block; border-bottom: 1px solid #222; padding: 0 .2em .05em; }
.ul .mi { display: block; padding: .05em .2em 0; }
.uwaga { color: #666; font-size: .78rem; margin-top: .2rem; }
"""


def klasy() -> list[str]:
    return list(SLOWNIK.keys())


def dzialy(klasa: str) -> list[str]:
    return list(SLOWNIK.get(klasa, {}).keys())


_ULAMEK = re.compile(r"(?<![\d/.,])(?:(\d+) )?(\d+)/(\d+)(?![\d/])|\b([ab])/([ab])\b")
_DZIESIETNY = re.compile(r"(?<![\d.,])(\d+)\.(\d+)(?!\d|\.\d)")


def _po_polsku(tekst: str) -> str:
    """Ułamki dziesiętne z przecinkiem (3.75 → 3,75); daty (19.07.2020) bez zmian."""
    return _DZIESIETNY.sub(r"\1,\2", str(tekst))


def _tekst(tekst: str) -> str:
    """Tekst do HTML: przecinek dziesiętny i ułamki zwykłe jako ułamki piętrowe (jak \\frac w LaTeX-u)."""
    t = escape(_po_polsku(tekst))

    def frac(m):
        if m.group(4):
            cal, l, mian = "", m.group(4), m.group(5)
        else:
            cal, l, mian = (m.group(1) or ""), m.group(2), m.group(3)
        return f'{cal}<span class="ul"><span class="li">{l}</span><span class="mi">{mian}</span></span>'
    return _ULAMEK.sub(frac, t)


def _wiersz(w: tuple) -> str:
    pl, zn, en, przyklad, rys = w
    svg = rys() if rys else ""
    if svg:
        ex = f'<table class="ex-t"><tr><td>{_tekst(przyklad)}</td><td class="sv">{svg}</td></tr></table>'
    else:
        ex = _tekst(przyklad)
    return (
        f'<tr><td class="pl">{_tekst(pl)}</td><td class="zn">{_tekst(zn)}</td>'
        f'<td class="en">{_tekst(en)}</td><td class="ex">{ex}</td></tr>'
    )


def zbuduj_html(klasa: str, dzial: str) -> str:
    dane = SLOWNIK[klasa][dzial]
    kol2 = dane.get("kolumna2", ZN_DOMYSLNE)
    czesci = []
    for sekcja in dane["sekcje"]:
        if sekcja.get("podtytul"):
            czesci.append(f'<tr class="podtytul"><td colspan="4">{escape(sekcja["podtytul"])}</td></tr>')
        czesci.extend(_wiersz(w) for w in sekcja["wiersze"])
    return (
        f'<html><head><meta charset="utf-8"><style>{_CSS}</style></head>'
        f'<body style="--kolor:{dane["kolor"]}"><h2>{escape(dzial)}</h2>'
        f'<table><thead><tr><th>Polskie określenie</th><th>{escape(kol2)}</th>'
        f'<th>English meaning</th><th>Przykład</th></tr></thead><tbody>{"".join(czesci)}</tbody></table>'
        f'<div class="uwaga">Ułamki dziesiętne zapisujemy po polsku, z przecinkiem (po angielsku piszemy w tym miejscu kropkę: 0,5 → 0.5).</div>'
        f'</body></html>'
    )


def _do_szukania(tekst: str) -> str:
    """Małe litery bez polskich znaków i bez znaczników HTML — do wyszukiwania."""
    import unicodedata
    tekst = _po_polsku(re.sub(r"<[^>]+>", "", str(tekst))).lower().replace("ł", "l")
    return "".join(c for c in unicodedata.normalize("NFD", tekst) if not unicodedata.combining(c))


def _wszystkie_wiersze() -> list:
    """(klasa, dział, wiersz) — najpierw hasła z tabelek, potem dodatkowe (tylko do wyszukiwania)."""
    wynik = []
    for klasa, dz in SLOWNIK.items():
        for nazwa, dane in dz.items():
            for sekcja in dane["sekcje"]:
                wynik.extend((klasa, nazwa, w) for w in sekcja["wiersze"])
    for nazwa, wiersze in DODATKOWE_4.items():
        wynik.extend(("Klasa 4", nazwa, w) for w in wiersze)
    return wynik


def szukaj(zapytanie: str, klasa: str | None = None) -> list:
    """Wiersze, w których jest każde ze słów zapytania (po polsku lub angielsku, w haśle, znaczeniu albo przykładzie)."""
    slowa = _do_szukania(zapytanie).split()
    if not slowa:
        return []
    wynik, widziane = [], set()
    for kl, dzial, w in _wszystkie_wiersze():
        if klasa and kl != klasa:
            continue
        tekst = _do_szukania(" ".join(str(x) for x in w[:4]))
        if all(sl in tekst for sl in slowa):
            klucz = (kl, _do_szukania(w[0]), _do_szukania(w[2]))
            if klucz in widziane:
                continue
            widziane.add(klucz)
            wynik.append((kl, dzial, w))
    # trafienia w samym haśle (polskim lub angielskim) na początku
    def waga(r):
        haslo = _do_szukania(r[2][0] + " " + r[2][2])
        return 0 if all(sl in haslo for sl in slowa) else 1
    return sorted(wynik, key=waga)


def zbuduj_html_wyszukiwania(zapytanie: str, wiersze: list) -> str:
    czesci = []
    for kl, dzial, w in wiersze:
        pl, zn, en, przyklad, rys = w
        svg = rys() if rys else ""
        ex = (f'<table class="ex-t"><tr><td>{_tekst(przyklad)}</td><td class="sv">{svg}</td></tr></table>'
              if svg else _tekst(przyklad))
        czesci.append(
            f'<tr><td class="pl">{_tekst(pl)}<div class="gdzie">{escape(kl)} · {escape(dzial)}</div></td>'
            f'<td class="zn">{_tekst(zn)}</td><td class="en">{_tekst(en)}</td><td class="ex">{ex}</td></tr>'
        )
    return (
        f'<html><head><meta charset="utf-8"><style>{_CSS}</style></head>'
        f'<body style="--kolor:#e8e8e8"><h2>Wyniki wyszukiwania: {escape(zapytanie)} ({len(wiersze)})</h2>'
        f'<table><thead><tr><th>Polskie określenie</th><th>Znaczenie / symbol</th>'
        f'<th>English meaning</th><th>Przykład</th></tr></thead><tbody>{"".join(czesci)}</tbody></table></body></html>'
    )


def liczba_wierszy(klasa: str, dzial: str) -> tuple[int, int]:
    """(liczba wierszy z rysunkiem, bez rysunku) — do oszacowania wysokości ramki."""
    z_rys = bez = 0
    for sekcja in SLOWNIK[klasa][dzial]["sekcje"]:
        for w in sekcja["wiersze"]:
            if w[4]:
                z_rys += 1
            else:
                bez += 1
    return z_rys, bez


def wysokosc_ramki(klasa: str, dzial: str) -> int:
    z_rys, bez = liczba_wierszy(klasa, dzial)
    podtytuly = sum(1 for s in SLOWNIK[klasa][dzial]["sekcje"] if s.get("podtytul"))
    return int(110 + z_rys * 92 + bez * 52 + podtytuly * 36)


ZN_DOMYSLNE = "Znaczenie / symbol"


def pokaz_slownik() -> None:
    import streamlit as st

    st.title("📖 Słownik polsko-angielski")
    st.caption("Wybierz klasę i dział — tabelka z określeniami, symbolami, angielskimi odpowiednikami i przykładami.")

    c1, c2 = st.columns([1, 2.4])
    with c1:
        klasa = st.selectbox("Klasa", klasy(), index=klasy().index(DOMYSLNA_KLASA), key="slownik_klasa")
    with c2:
        lista = dzialy(klasa)
        dzial = st.selectbox("Dział", lista, key=f"slownik_dzial_{klasa}")

    szukane = st.text_input(
        "🔍 Szukaj słowa", key="slownik_szukaj", placeholder="np. suma, ułamek, kąt, half…",
        help="Szuka po polsku i po angielsku w hasłach, znaczeniach i przykładach — w całym słowniku, we wszystkich klasach. "
             "Można wpisać kilka słów. Wyszukiwarka zna też hasła, których nie ma w tabelkach.",
    ).strip()
    if szukane:
        wiersze = szukaj(szukane)
        if not wiersze:
            st.info("Nic nie znaleziono. Spróbuj krótszego słowa (np. „ułam” zamiast „ułamki”).")
            return
        html = zbuduj_html_wyszukiwania(szukane, wiersze)
        wys = int(110 + sum(92 if w[4] else 60 for _, _, w in wiersze))
    else:
        html = zbuduj_html(klasa, dzial)
        wys = wysokosc_ramki(klasa, dzial)
    if hasattr(st, "iframe"):
        st.iframe(html, height=wys)
    else:  # starsze wersje Streamlita
        import streamlit.components.v1 as components
        components.html(html, height=wys, scrolling=True)
