"""Małe rysunki (SVG) do kolumny „Przykład” w słowniku. Każdy rysunek: 120 × 72 punkty."""
import math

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


def _prosty(x, y, dx=1, dy=-1, r=8):
    """Znacznik kąta prostego w wierzchołku (x, y); dx, dy = kierunki ramion (±1)."""
    return (
        f'<path d="M{x + dx * r},{y} L{x + dx * r},{y + dy * r} L{x},{y + dy * r}" '
        f'fill="none" stroke="{_AKC}" stroke-width="1.4"/>'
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
        tr.append(_l(wx, wy, wx + dl, wy) + _l(wx, wy, round(x2, 1), round(y2, 1)))
        if stopnie == 90:
            tr.append(_prosty(wx, wy, 1, -1, 10))
        else:
            r = 20
            ax, ay = wx + r * math.cos(rad), wy - r * math.sin(rad)
            tr.append(
                f'<path d="M{wx + r},{wy} A{r},{r} 0 0 0 {ax:.1f},{ay:.1f}" fill="none" '
                f'stroke="{_AKC}" stroke-width="1.4"/>'
            )
    else:
        tr.append(_l(10, wy, 110, wy))
        tr.append(f'<path d="M{wx + 20},{wy} A20,20 0 0 0 {wx - 20},{wy}" fill="none" stroke="{_AKC}" stroke-width="1.4"/>')
    tr.append(_k(wx if stopnie < 180 else wx, wy, 2.2))
    if podpis:
        tr.append(_t(wx + 26, wy - 6 if stopnie < 180 else wy - 24, podpis, _AKC))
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
    return _svg(_l(10, 36, 112, 36, _ZIEL, 1.6) + _l(22, 62, 100, 10, _ZIEL, 3)
                + _luk(60, 36, 18, 0, -33.7, 0) + _luk(60, 36, 18, 180, 146.3, 0))


def _dwie_rownolegle():
    return _l(8, 22, 112, 22, _SZ, 1.4) + _l(8, 54, 112, 54, _SZ, 1.4) + _l(20, 68, 100, 6, _SZ, 1.6)


def kat_odpowiadajace():
    return _svg(_dwie_rownolegle() + _luk(79.35, 22, 14, 0, -37.8, 0) + _luk(38.06, 54, 14, 0, -37.8, 0))


def kat_naprzemianlegle():
    return _svg(_dwie_rownolegle() + _luk(79.35, 22, 14, 180, 142.2, 0) + _luk(38.06, 54, 14, 0, -37.8, 0))


ROZMIAR = (120, 72)
