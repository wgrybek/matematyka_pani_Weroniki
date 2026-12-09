"""Silnik tematów „algorytm” w zakładce Wiedza: krok po kroku, z zapisem pod spodem.

Temat = {"id", "klasa", "tytul", "wstep", "typ": "algorytm",
         "kroki": [{"opis": tekst, "zapis": tekst wieloliniowy (czcionka stała; ułamki jako {3/4})}],
         "wynik_koncowy", "sprawdzenie_wstep", "sprawdzenie_suma"}
Ułamek w tekście zapisujemy {licznik/mianownik} — na ekranie jest rysowany jako ułamek.
"""
import html
import re

_UL = re.compile(r"\{(\d+)/(\d+)\}")


def md(tekst: str) -> str:
    """Tekst → HTML: znaki specjalne zabezpieczone, {a/b} jako ułamek."""
    t = html.escape(str(tekst)).replace(_S1, "<s class='sk'>").replace(_S2, "</s>")
    return _UL.sub(r"<span class='ul'><span class='g'>\1</span><span class='d'>\2</span></span>", t)


# ---------------------------------------------------------------- pomocnicze do zapisu w słupku
SZER = 3  # szerokość jednej kolumny cyfr (znaków)


_S1, _S2 = "\x01", "\x02"  # znaczniki przekreślenia cyfry (nie zajmują miejsca w kolumnie)


def kom(x, szer: int = SZER) -> str:
    """Komórka kolumny; cyfra zapisana jako "~7" jest przekreślona."""
    x = str(x)
    if x.startswith("~"):
        return " " * max(0, szer - len(x) + 1) + _S1 + x[1:] + _S2
    return x.rjust(szer)


def przekresl(cyfry, indeksy) -> list:
    """Lista cyfr, w której cyfry o podanych indeksach (od lewej) są przekreślone."""
    return [("~" + str(c)) if (i in indeksy and str(c)) else str(c) for i, c in enumerate(cyfry)]


def wiersz(cyfry, n: int, znak: str = "", szer: int = SZER) -> str:
    """Wiersz słupka: cyfry wyrównane do prawej w n kolumnach; znak działania z lewej."""
    c = list(cyfry) if not isinstance(cyfry, str) else list(cyfry)
    c = [""] * (n - len(c)) + [str(x) for x in c]
    return (znak.rjust(2) if znak else "  ") + "".join(kom(x, szer) for x in c)


def kreska(n: int, szer: int = SZER) -> str:
    return "  " + "─" * (n * szer)


def temat(id_, tytul, wstep, kroki, wynik, spr_wstep="", spr="", klasa=4, wynik_tekst="Wynik:"):
    return {
        "id": id_, "klasa": klasa, "tytul": tytul, "wstep": wstep, "typ": "algorytm",
        "kroki": [{"opis": o, "zapis": z} for o, z in kroki],
        "wynik_koncowy": wynik, "wynik_tekst": wynik_tekst,
        "sprawdzenie_wstep": spr_wstep, "sprawdzenie_suma": spr,
    }


# ---------------------------------------------------------------- wygląd
_CSS = """
*{box-sizing:border-box;font-family:'EB Garamond',Georgia,serif}
body{margin:0;padding:4px;background:#fff;color:#111827}
.arkusz{border:1.5px solid #9ca3af;border-radius:6px;padding:14px 20px 12px 20px;margin-top:4px}
.tytul{font-size:23px;font-weight:700;margin:0 0 5px 0;padding-bottom:5px;border-bottom:1.5px solid #111827}
.wstep{font-size:17px;line-height:1.3;margin:0 0 10px 0}
.rzad{display:flex;gap:18px;align-items:flex-start;margin-bottom:8px}
.opis{flex:1.1 1 0}.zap{flex:1 1 0}
.naglowek{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#4b5563;margin:0 0 3px 6px}
.chmurka{background:#eef6e9;border:1px solid #c6dfc0;border-radius:16px;padding:9px 14px;font-size:19px;line-height:1.35}
pre.zapis{margin:0;padding:10px 14px;background:#fafafa;border:1px solid #d1d5db;border-radius:10px;
 font-family:'DejaVu Sans Mono','Courier New',monospace;font-size:17px;line-height:1.45;white-space:pre;overflow-x:auto}
s.sk{text-decoration-thickness:2px;text-decoration-color:#c0392b}
pre.zapis *{font-family:'DejaVu Sans Mono','Courier New',monospace}
.lista .rzad{border-bottom:1px dashed #d1d5db;padding-bottom:8px}
.podsum{background:#f6fbf3;border:1px solid #c6dfc0;border-radius:14px;padding:12px 18px;font-size:20px}
.podsum .w{font-size:26px;font-weight:700;margin:6px 0 10px 0}
.podsum .s{font-size:18px;color:#374151;margin-top:4px}
.ul{display:inline-block;vertical-align:middle;text-align:center;margin:0 .15em;line-height:1.05}
.ul .g{display:block;border-bottom:1.5px solid currentColor;padding:0 .2em}
.ul .d{display:block;padding:0 .2em}
"""


def _krok_html(i: int, krok: dict) -> str:
    zapis = f"<pre class='zapis'>{md(krok['zapis'])}</pre>" if krok.get("zapis") else ""
    return (
        f"<div class='rzad'><div class='opis'><div class='naglowek'>Krok {i + 1}</div>"
        f"<div class='chmurka'>{md(krok['opis'])}</div></div><div class='zap'>{zapis}</div></div>"
    )


def _podsumowanie_html(dane: dict) -> str:
    spr = ""
    if dane.get("sprawdzenie_wstep") or dane.get("sprawdzenie_suma"):
        spr = (
            f"<div class='s'>{md(dane.get('sprawdzenie_wstep', ''))}</div>"
            f"<div class='s'><b>{md(dane.get('sprawdzenie_suma', ''))}</b></div>"
        )
    return (
        f"<div class='podsum'><div>{md(dane.get('wynik_tekst', 'Wynik:'))}</div>"
        f"<div class='w'>{md(dane['wynik_koncowy'])}</div>{spr}</div>"
    )


def zbuduj_html(dane: dict, aktywny_krok_idx: int = 0, pokaz_podsumowanie: bool = False,
                pokaz_wszystkie_kroki: bool = False) -> str:
    kroki = dane.get("kroki", [])
    if pokaz_wszystkie_kroki:
        srodek = "<div class='lista'>" + "".join(_krok_html(i, k) for i, k in enumerate(kroki)) + "</div>"
        srodek += _podsumowanie_html(dane)
    elif pokaz_podsumowanie:
        srodek = _krok_html(len(kroki) - 1, kroki[-1]) + _podsumowanie_html(dane)
    else:
        i = max(0, min(aktywny_krok_idx, len(kroki) - 1))
        srodek = _krok_html(i, kroki[i])
    return (
        "<!DOCTYPE html><html lang='pl'><head><meta charset='UTF-8'>"
        "<link href='https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;600;700&display=swap' rel='stylesheet'>"
        f"<style>{_CSS}</style></head><body><div class='arkusz'>"
        f"<div class='tytul'>{md(dane['tytul'])}</div><div class='wstep'>{md(dane.get('wstep', ''))}</div>"
        f"{srodek}</div></body></html>"
    )
