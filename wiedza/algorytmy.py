"""Silnik tematów „algorytm” w zakładce Wiedza: krok po kroku, z zapisem pod spodem.

Temat = {"id", "klasa", "tytul", "wstep", "typ": "algorytm",
         "kroki": [{"opis": tekst, "zapis": tekst wieloliniowy (czcionka stała; ułamki jako {3/4})}],
         "wynik_koncowy", "sprawdzenie_wstep", "sprawdzenie_suma"}
Ułamek w tekście zapisujemy {licznik/mianownik} — na ekranie jest rysowany jako ułamek.
"""
import html
import re

_UL = re.compile(r"\{(\d+)/(\d+)\}")

# Znaczniki w tekście (nie zajmują miejsca w kolumnach): przekreślenie, zielony (nowa cyfra wyniku), czerwony (liczby, którymi działamy)
_S1, _S2 = "\x01", "\x02"
_G1, _G2 = "\x03", "\x04"
_R1, _R2 = "\x05", "\x06"
_M1, _M2 = "\x07", "\x08"  # drobny druk: liczba dwucyfrowa mieści się w jednej kolumnie (np. 13 nad cyfrą)
_ZNACZNIKI = {_S1: "<s class='sk'>", _S2: "</s>", _G1: "<span class='kolor-zielony'>", _G2: "</span>",
              _R1: "<span class='kolor-czerwony'>", _R2: "</span>", _M1: "<span class='mal'>", _M2: "</span>"}


def zl(x) -> str:
    """Tekst na zielono (np. nowa cyfra wyniku)."""
    return f"{_G1}{x}{_G2}"


def cz(x) -> str:
    """Tekst na czerwono (np. liczby, którymi działamy w tym kroku)."""
    return f"{_R1}{x}{_R2}"


def md(tekst: str) -> str:
    """Tekst → HTML: znaki specjalne zabezpieczone, {a/b} jako ułamek, znaczniki kolorów i przekreślenia."""
    t = html.escape(str(tekst))
    for z, h in _ZNACZNIKI.items():
        t = t.replace(z, h)
    return _UL.sub(r"<span class='ul'><span class='g'>\1</span><span class='d'>\2</span></span>", t)


# ---------------------------------------------------------------- pomocnicze do zapisu w słupku
SZER = 2  # szerokość jednej kolumny cyfr (znaków; na ekranie 2 znaki = 1,1 em)


def kom(x, szer: int = SZER) -> str:
    """Komórka kolumny. Przedrostki przy cyfrze: "~" przekreślona, "^" zielona, "!" czerwona (np. "~!7")."""
    x = str(x)
    otw, zam = "", ""
    if x.startswith("_"):  # liczba dwucyfrowa w jednej kolumnie, drobnym drukiem
        return _M1 + x[1:].rjust(szer) + _M2
    while x[:1] in ("~", "^", "!"):
        if x[0] == "~":
            otw, zam = otw + _S1, _S2 + zam
        elif x[0] == "^":
            otw, zam = otw + _G1, _G2 + zam
        else:
            otw, zam = otw + _R1, _R2 + zam
        x = x[1:]
    return " " * max(0, szer - len(x)) + otw + x + zam


def znacz(cyfry, mapa: dict) -> list:
    """Lista cyfr, w której cyfry o podanych indeksach (od lewej) dostają przedrostek, np. {0: "^", 2: "~"}."""
    return [(mapa.get(i, "") + str(c)) if str(c) else str(c) for i, c in enumerate(cyfry)]


def przekresl(cyfry, indeksy) -> list:
    """Lista cyfr, w której cyfry o podanych indeksach (od lewej) są przekreślone."""
    return znacz(cyfry, {i: "~" for i in indeksy})


def wiersz(cyfry, n: int, znak: str = "", szer: int = SZER) -> str:
    """Wiersz słupka: cyfry wyrównane do prawej w n kolumnach; znak działania z lewej."""
    c = list(cyfry) if not isinstance(cyfry, str) else list(cyfry)
    c = [""] * (n - len(c)) + [str(x) for x in c]
    return (znak.rjust(2) if znak else "  ") + "".join(kom(x, szer) for x in c)


def kreska(n: int, szer: int = SZER) -> str:
    return "  " + "─" * (n * szer)


def temat(id_, tytul, wstep, kroki, wynik, spr_wstep="", spr="", klasa=4, wynik_tekst="Wynik:", siatka=False):
    """kroki: lista (opis, zapis) albo (opis, zapis, [chipy]) — chipy to krótkie rachunki pod opisem kroku."""
    kr = []
    for k in kroki:
        o, z = k[0], k[1]
        kr.append({"opis": o, "zapis": z, "chipy": list(k[2]) if len(k) > 2 and k[2] else []})
    return {
        "id": id_, "klasa": klasa, "tytul": tytul, "wstep": wstep, "typ": "algorytm",
        "kroki": kr,
        "siatka": siatka or any("─" in k["zapis"] for k in kr),
        "wynik_koncowy": wynik, "wynik_tekst": wynik_tekst,
        "sprawdzenie_wstep": spr_wstep, "sprawdzenie_suma": spr,
    }


# ---------------------------------------------------------------- wygląd (jak w „Dzieleniu pisemnym”)
_CSS = """
*{box-sizing:border-box;font-family:'EB Garamond',Georgia,serif}
body{margin:0;padding:4px;background:#fff;color:#111827}
.arkusz{border:1.5px solid #9ca3af;border-radius:6px;padding:14px 20px 12px 20px;margin-top:4px}
.tytul{font-size:23px;font-weight:700;margin:0 0 5px 0;padding-bottom:5px;border-bottom:1.5px solid #111827}
.wstep{font-size:17px;line-height:1.3;margin:0 0 10px 0}
.uklad{display:flex;flex-direction:row;align-items:flex-start;justify-content:space-between;gap:18px;margin-bottom:6px}
.opisy{flex:1.2 1 0}
.opis-karta{border-radius:14px;padding:4px 6px;background:#f6fbf3;box-shadow:inset 0 0 0 1px #c6dfc0}
.naglowek{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#4b5563;margin-bottom:3px;padding-left:6px}
.chmurka{background:#eef6e9;border:1px solid #c6dfc0;border-radius:16px;padding:8px 12px;font-size:14.5px;line-height:1.3}
.chipy{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:5px 0 3px 4px}
.chip{display:inline-block;background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:4px 10px;font-size:15px;font-weight:600;font-variant-numeric:tabular-nums}
.kolor-zielony{color:#15803d;font-weight:700}
.kolor-czerwony{color:#dc2626;font-weight:700}
.dzialanie{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;padding:10px 12px;border:1px solid #e5e7eb;border-radius:12px;background:#fcfcfd}
.nb{white-space:nowrap}
.dz-tytul{max-width:100%;overflow-wrap:break-word;text-wrap:balance;font-size:13.5px;font-weight:700;color:#374151;margin-bottom:8px;text-align:center}
.tekst-zapis{display:inline-block;max-width:100%;overflow-wrap:anywhere;text-align:left;white-space:pre-wrap;font-size:19.5px;line-height:1.45}
.siatka{display:inline-block;text-align:left;font-size:19.5px;line-height:1.18;font-variant-numeric:tabular-nums}
.sl{white-space:pre;height:1.35em}
.kl{display:inline-flex;align-items:flex-start;max-width:100%;font-size:22px;line-height:1.3;white-space:pre}
.kl-l{display:flex;flex-direction:column;align-items:stretch}
.kl-w,.kl-r{white-space:pre}
.kl-n{height:17px;margin:3px 2px 0 2px;border:1.5px solid #2b8fc4;border-top:0;display:flex;justify-content:center;align-items:flex-start;color:#2b8fc4;font-size:17px;line-height:14px;font-weight:700}
.kl-p{color:#2b8fc4;text-align:center;font-size:20px;line-height:1.25;white-space:pre}
.c{display:inline-block;width:.55em;text-align:center}
.c2{display:inline-block;width:1.1em;text-align:center;font-size:.78em;letter-spacing:.02em}
.mal{font-size:.78em}
.ln{border-top:1.5px solid #111827;height:0;margin:1px 0 2px 0}
s.sk{text-decoration-thickness:2px;text-decoration-color:#c0392b}
.lista .karta{display:flex;gap:16px;align-items:flex-start;padding:8px 10px;border:1px solid #e5e7eb;border-radius:12px;background:#fcfcfd;margin-bottom:10px}
.lista .karta .opisy{flex:1.25 1 0}
.lista .karta .dzialanie{flex:.9 1 0;border:0;background:transparent;padding:0}
.podsum{padding:10px 14px;border:1px solid #e5e7eb;border-radius:12px;background:#fcfcfd}
.podsum .t{font-size:16.5px;margin:0 0 4px 0}
.podsum .w{font-size:19px;font-weight:600;text-align:center;margin:4px 0 12px 0}
.podsum .sw{font-size:17.5px;font-weight:700;text-align:center;margin:6px 0}
.podsum .s{font-size:18px;text-align:center;margin-top:4px}
.ul{display:inline-block;vertical-align:middle;text-align:center;margin:0 .15em;line-height:1.05}
.ul .g{display:block;border-bottom:1.5px solid currentColor;padding:0 .2em}
.ul .d{display:block;padding:0 .2em}
"""


def _siatka_html(zapis: str) -> str:
    """Zapis w słupku: każdy znak w osobnej komórce o stałej szerokości, kreski ułamkowe jako linie."""
    wiersze = []
    for linia in zapis.split("\n"):
        gola = re.sub(r"[\x01-\x06]", "", linia)
        if gola.strip() and set(gola.strip()) == {"─"}:
            lewo = len(gola) - len(gola.lstrip())
            wiersze.append(f"<div class='ln' style='margin-left:{lewo * .55:.2f}em;width:{len(gola.strip()) * .55:.2f}em'></div>")
            continue
        kom_html = []
        w_malym = False
        for ch in linia:
            if ch == _M1:
                w_malym = True
                kom_html.append("<span class='c2'>")
            elif ch == _M2:
                w_malym = False
                kom_html.append("</span>")
            elif w_malym:
                kom_html.append("&nbsp;" if ch == " " else html.escape(ch))
            elif ch in _ZNACZNIKI:
                kom_html.append(_ZNACZNIKI[ch])
            else:
                kom_html.append(f"<span class='c'>{html.escape(ch) if ch != ' ' else '&nbsp;'}</span>")
        wiersze.append(f"<div class='sl'>{''.join(kom_html)}</div>")
    return f"<div class='siatka'>{''.join(wiersze)}</div>"


def _zapis_html(dane: dict, krok: dict) -> str:
    if not krok.get("zapis"):
        return ""
    if krok["zapis"].startswith("¤"):  # „¤lewa strona¦reszta¦podpis”: działanie z niebieskim nawiasem i strzałką ↑ pod lewą stroną (jak w podręczniku)
        lewa, reszta, podpis = (krok["zapis"][1:].split("¦") + ["", "", ""])[:3]
        return (
            f"<div class='kl'><div class='kl-l'><div class='kl-w'>{md(lewa)}</div>"
            f"<div class='kl-n'><span>↑</span></div><div class='kl-p'>{md(podpis)}</div></div>"
            f"<div class='kl-r'>{md(reszta)}</div></div>"
        )
    if krok["zapis"].startswith("§"):  # zwykły zapis w tekście (np. „325 · 400 → 325 · 4”), także w temacie rysowanym w siatce
        return f"<div class='tekst-zapis'>{md(krok['zapis'][1:])}</div>"
    if dane.get("siatka"):
        return _siatka_html(krok["zapis"])
    return f"<div class='tekst-zapis'>{md(krok['zapis'])}</div>"


def _krok_html(dane: dict, i: int, tytul_karty: bool = True) -> str:
    krok = dane["kroki"][i]
    chipy = ""
    if krok.get("chipy"):
        chipy = "<div class='chipy'>" + "".join(f"<span class='chip'>{md(c)}</span>" for c in krok["chipy"]) + "</div>"
    tytul = (f"<div class='dz-tytul'>{md(dane['tytul'])} <span class='nb'>(krok {i + 1}\u00a0z\u00a0{len(dane['kroki'])})</span></div>"
             if tytul_karty else "")
    return (
        f"<div class='uklad karta'><div class='opisy'><div class='opis-karta'><div class='naglowek'>Krok {i + 1}</div>"
        f"<div class='chmurka'>{md(krok['opis'])}</div>{chipy}</div></div>"
        f"<div class='dzialanie'>{tytul}{_zapis_html(dane, krok)}</div></div>"
    )


def _podsumowanie_html(dane: dict) -> str:
    spr = ""
    if dane.get("sprawdzenie_wstep") or dane.get("sprawdzenie_suma"):
        spr = (
            f"<div class='sw'>{md(dane.get('sprawdzenie_wstep', ''))}</div>"
            f"<div class='s'>{md(dane.get('sprawdzenie_suma', ''))}</div>"
        )
    return (
        f"<div class='podsum'><div class='t'>{md(dane.get('wynik_tekst', 'Wynik:'))}</div>"
        f"<div class='w'>{md(dane['wynik_koncowy'])}</div>{spr}</div>"
    )


def zbuduj_html(dane: dict, aktywny_krok_idx: int = 0, pokaz_podsumowanie: bool = False,
                pokaz_wszystkie_kroki: bool = False) -> str:
    kroki = dane.get("kroki", [])
    if pokaz_wszystkie_kroki:
        srodek = "<div class='lista'>" + "".join(_krok_html(dane, i, tytul_karty=False) for i in range(len(kroki))) + "</div>"
        srodek += _podsumowanie_html(dane)
    elif pokaz_podsumowanie:
        srodek = _krok_html(dane, len(kroki) - 1) + _podsumowanie_html(dane)
    else:
        srodek = _krok_html(dane, max(0, min(aktywny_krok_idx, len(kroki) - 1)))
    return (
        "<!DOCTYPE html><html lang='pl'><head><meta charset='UTF-8'>"
        "<link href='https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;600;700&display=swap' rel='stylesheet'>"
        f"<style>{_CSS}</style></head><body><div class='arkusz'>"
        f"<div class='tytul'>{md(dane['tytul'])}</div><div class='wstep'>{md(dane.get('wstep', ''))}</div>"
        f"{srodek}</div></body></html>"
    )
