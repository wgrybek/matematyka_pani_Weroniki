from io import BytesIO
from pathlib import Path
import html
import re
import streamlit as st

from . import liczby_i_dzialania, algorytmy, algorytmy_pisemne, algorytmy_liczby, algorytmy_ulamki_figury

try:
    from weasyprint import HTML
    _WEASYPRINT_AVAILABLE = True
except Exception:
    _WEASYPRINT_AVAILABLE = False

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    _REPORTLAB_AVAILABLE = True
except Exception:
    _REPORTLAB_AVAILABLE = False


# Działy w zakładce Wiedza (ponad klasami): w każdym tematy „algorytm krok po kroku”.
# Temat „Dzielenie pisemne” ma własny, kolumnowy układ (liczby_i_dzialania.py), pozostałe — silnik z algorytmy.py.
KOLEJNOSC_DZIALOW = [
    "Liczby i działania",
    "Systemy zapisywania liczb",
    "Działania pisemne",
    "Ułamki zwykłe",
    "Ułamki dziesiętne",
    "Figury geometryczne",
    "Pola figur",
    "Prostopadłościany i sześciany",
]


def _zbuduj_dzialy() -> list[dict]:
    dzielenie = [{**t, "klasa": 4} for t in liczby_i_dzialania.DZIAL["tematy"]]
    zrodla = {
        "Działania pisemne": algorytmy_pisemne.TEMATY[:4] + algorytmy_pisemne.TEMATY[4:] + dzielenie,
    }
    for modul in (algorytmy_liczby, algorytmy_ulamki_figury):
        for nazwa, lista in modul.TEMATY.items():
            zrodla.setdefault(nazwa, []).extend(lista)
    return [
        {"nr": str(i + 1), "nazwa": nazwa, "tematy": zrodla.get(nazwa, [])}
        for i, nazwa in enumerate(KOLEJNOSC_DZIALOW)
    ]


MODULY_DZIALOW = _zbuduj_dzialy()

# 5 kolumn: [0]=setki, [1]=dziesiątki, [2]=jedności, [3]=" : ", [4]=dzielnik
COL_WIDTHS = ["1.1em", "1.1em", "1.1em", "1.45em", "1.1em"]


def _pobierz_wszystkie_tematy() -> list[dict]:
    tematy = []
    for dzial in MODULY_DZIALOW:
        for t in dzial.get("tematy", []):
            tematy.append({
                **t,
                "dzial_nr": dzial["nr"],
                "dzial_nazwa": dzial["nazwa"],
            })
    return tematy


def _formatuj_opis_kroku(opis: str, zapis: dict | None, kolorowo: bool = True) -> str:
    esc_opis = html.escape(opis)
    if not zapis or not kolorowo:
        return esc_opis

    wynik = str(zapis.get("wynik", "")).strip()
    dzielnik = str(zapis.get("dzielnik", "")).strip()
    if not wynik or not dzielnik:
        return esc_opis

    wzorzec = re.compile(rf"\b{re.escape(wynik)}\s*·\s*{re.escape(dzielnik)}\b")
    zastapienie = (
        f"<span class='kolor-zielony'>{html.escape(wynik)}</span> "
        f"· {html.escape(dzielnik)}"
    )
    return wzorzec.sub(zastapienie, esc_opis)


def _render_wiersz_siatki(
    komorki: list[str],
    minus: str = "",
    podkreslony: bool = False,
    kreska_pelna: bool = False,
    etykieta_lewa: str = "",
    aktywne_komorki_kolor: dict[int, str] | None = None,
) -> str:
    aktywne_komorki_kolor = aktywne_komorki_kolor or {}
    etykieta_html = (
        f"<div class='etykieta-slot'>{html.escape(etykieta_lewa)} ➜</div>"
        if etykieta_lewa
        else "<div class='etykieta-slot'></div>"
    )

    minus_html = (
        f"<span class='siatka-minus'>{html.escape(minus)}</span>"
        if minus
        else "<span class='siatka-minus pusty'></span>"
    )

    pierwsza_niepusta = -1
    ostatnia_niepusta = -1
    if podkreslony:
        for i, val in enumerate(komorki):
            if val.strip():
                if pierwsza_niepusta == -1:
                    pierwsza_niepusta = i
                ostatnia_niepusta = i

    cells = []
    for idx in range(len(COL_WIDTHS)):
        val = komorki[idx] if idx < len(komorki) else ""
        w = COL_WIDTHS[idx]
        pod_cls = " kreska-dol" if (podkreslony and pierwsza_niepusta <= idx <= ostatnia_niepusta) else ""
        kolor_cls = ""
        if val.strip() and idx in aktywne_komorki_kolor:
            kolor_cls = f" {aktywne_komorki_kolor[idx]}"
        cells.append(
            f"<span class='siatka-kom{pod_cls}{kolor_cls}' style='width:{w};'>{html.escape(val)}</span>"
        )

    pelna_cls = " kreska-pelna" if kreska_pelna else ""
    siatka_html = f"<div class='siatka-wiersz{pelna_cls}'>{minus_html}{''.join(cells)}</div>"

    return f"<div class='wiersz-caly'>{etykieta_html}{siatka_html}</div>"


def _render_pojedynczy_slupek(krok: dict, podswietl_aktywne: bool = True) -> str:
    wynik_aktywny_idx = krok.get("wynik_aktywny_idx") if podswietl_aktywne else None
    wynik_kolory = {wynik_aktywny_idx: "kolor-zielony"} if wynik_aktywny_idx is not None else {}

    wynik_html = _render_wiersz_siatki(
        krok.get("wynik_komorki", []),
        minus="",
        podkreslony=False,
        kreska_pelna=True,
        etykieta_lewa=krok.get("etykieta_wyniku", ""),
        aktywne_komorki_kolor=wynik_kolory,
    )

    odjemna_wiersz_idx = krok.get("odjemna_wiersz_idx") if podswietl_aktywne else None
    wiersze_html = []
    for w_idx, w_obj in enumerate(krok.get("wiersze", [])):
        komorki = w_obj.get("komorki", [])
        odjemna_kolory: dict[int, str] = {}
        if odjemna_wiersz_idx is not None and w_idx == odjemna_wiersz_idx:
            for c_idx, c_val in enumerate(komorki):
                if c_val.strip():
                    odjemna_kolory[c_idx] = "kolor-czerwony"

        wiersze_html.append(
            _render_wiersz_siatki(
                komorki,
                minus=w_obj.get("minus", ""),
                podkreslony=bool(w_obj.get("podkreslony")),
                kreska_pelna=False,
                etykieta_lewa=w_obj.get("etykieta_reszty", ""),
                aktywne_komorki_kolor=odjemna_kolory,
            )
        )

    return f"""
    <div class="slupek-blok">
        {wynik_html}
        {"".join(wiersze_html)}
    </div>
    """


def _render_chmurke_zapisu(zapis: dict | None, kolorowo: bool = True) -> str:
    if not zapis:
        return ""
    dzielna = html.escape(str(zapis.get("dzielna", "")))
    dzielnik = html.escape(str(zapis.get("dzielnik", "")))
    wynik = html.escape(str(zapis.get("wynik", "")))
    reszta = html.escape(str(zapis.get("reszta", "")))
    iloczyn = str(zapis.get("iloczyn_tekst", "")).strip()

    if kolorowo:
        wynik_html = f"<span class='kolor-zielony'>{wynik}</span>"
    else:
        wynik_html = wynik

    iloczyn_html = ""
    if iloczyn:
        parts = [p.strip() for p in iloczyn.split("=")]
        if len(parts) == 2:
            lewa_html = _formatuj_opis_kroku(parts[0], zapis, kolorowo=kolorowo)
            prawa_html = (
                f"<span class='kolor-czerwony'>{html.escape(parts[1])}</span>"
                if kolorowo
                else html.escape(parts[1])
            )
            iloczyn_html = (
                f"<span class='chmurka-iloczyn'>"
                f"{lewa_html} = {prawa_html}"
                f"</span>"
            )
        else:
            iloczyn_html = (
                f"<span class='chmurka-iloczyn'>"
                f"{_formatuj_opis_kroku(iloczyn, zapis, kolorowo=kolorowo)}"
                f"</span>"
            )

    return (
        f"<div class='chmurka-zapis-rzad'>"
        f"<span class='chmurka-zapis'>"
        f"{dzielna} : {dzielnik} = {wynik_html} reszta {reszta}"
        f"</span>"
        f"{iloczyn_html}"
        f"</div>"
    )


def _render_krok_kolumna_pdf(krok: dict, nr_kroku: int) -> str:
    zapis_html = _render_chmurke_zapisu(krok.get("zapis_czastkowy"), kolorowo=False)
    opis_html = _formatuj_opis_kroku(krok["opis"], krok.get("zapis_czastkowy"), kolorowo=False)
    return f"""
    <div class="krok-kolumna">
        <div class="chmurka"><strong>Krok {nr_kroku}.</strong> {opis_html}</div>
        {zapis_html}
        {_render_pojedynczy_slupek(krok, podswietl_aktywne=False)}
    </div>
    """


def _render_sprawdzenie_mnozenie(wiersze: list) -> str:
    widths = ["1.15em", "1.15em", "1.15em"]
    html_rows = []
    for nr_w, w_obj in enumerate(wiersze):
        if isinstance(w_obj, str):
            # prosty zapis: lista tekstów, np. ["25", "·   4", "100"] — każdy tekst w osobnym wierszu,
            # kreska pod przedostatnim (jak w mnożeniu pisemnym)
            pod = " spr-podkreslony" if nr_w == len(wiersze) - 2 else ""
            html_rows.append(
                f"<div class='spr-wiersz{pod}'><span class='spr-znak pusty'></span>"
                f"<span class='spr-cyfra' style='width:auto;padding:0 .25em'>{html.escape(w_obj)}</span></div>"
            )
            continue
        komorki = w_obj.get("komorki", [])
        minus = w_obj.get("minus", "")
        minus_html = (
            f"<span class='spr-znak'>{html.escape(minus)}</span>"
            if minus
            else "<span class='spr-znak pusty'></span>"
        )
        widoczne = komorki[1:] if len(komorki) > 3 else komorki
        pod_cls = " spr-podkreslony" if w_obj.get("podkreslony") else ""
        cells = []
        for idx in range(3):
            val = widoczne[idx] if idx < len(widoczne) else ""
            w = widths[idx]
            cells.append(
                f"<span class='spr-cyfra' style='width:{w};'>{html.escape(val)}</span>"
            )
        html_rows.append(
            f"<div class='spr-wiersz{pod_cls}'>{minus_html}{''.join(cells)}</div>"
        )
    return f"<div class='spr-slupek'>{''.join(html_rows)}</div>"


def _render_blok_podsumowania(dane: dict, wynik_tekst: str, mnozenie_html: str) -> str:
    sprawdzenie_napis = dane.get("sprawdzenie_wstep", "Sprawdzenie wyniku")
    return f"""
    <div class="podsumowanie-karta">
        <div class="wynik-tekst">{html.escape(wynik_tekst)}</div>
        <div class="wynik-rownanie">{html.escape(dane["wynik_koncowy"])}</div>

        <div class="sprawdzenie-wstep">{html.escape(sprawdzenie_napis)}</div>
        <div class="sprawdzenie-blok">
            <div>{mnozenie_html}</div>
        </div>
        <div class="sprawdzenie-suma">{html.escape(dane["sprawdzenie_suma"])}</div>
    </div>
    """


def _zbuduj_html_arkusza(
    dane: dict,
    dla_pdf: bool = False,
    aktywny_krok_idx: int = 0,
    pokaz_podsumowanie: bool = True,
    pokaz_wszystkie_kroki: bool = False,
) -> str:
    if dane.get("typ") == "algorytm":
        return algorytmy.zbuduj_html(dane, aktywny_krok_idx, pokaz_podsumowanie, pokaz_wszystkie_kroki)
    wszystkie_kroki = dane.get("kroki", [])
    mnozenie_html = _render_sprawdzenie_mnozenie(dane.get("sprawdzenie_mnozenie", []))
    margines_strony = "14mm 14mm 14mm 14mm" if dla_pdf else "0"
    wynik_tekst = dane.get("wynik_tekst", "Po wykonaniu dzielenia możemy zapisać wynik:")

    if dla_pdf:
        kroki_pdf_html = []
        for idx, krok in enumerate(wszystkie_kroki):
            kroki_pdf_html.append(_render_krok_kolumna_pdf(krok, nr_kroku=idx + 1))
            if idx < len(wszystkie_kroki) - 1:
                kroki_pdf_html.append("<div class='strzalka-krok'>➜</div>")
        sekcja_glowna_html = f"<div class='kroki-rzad'>{''.join(kroki_pdf_html)}</div>"
        podsumowanie_html = _render_blok_podsumowania(dane, wynik_tekst, mnozenie_html)
    elif pokaz_wszystkie_kroki:
        wszystkie_karty = []
        for idx, krok in enumerate(wszystkie_kroki):
            zapis_html = _render_chmurke_zapisu(krok.get("zapis_czastkowy"), kolorowo=False)
            opis_html = _formatuj_opis_kroku(krok["opis"], krok.get("zapis_czastkowy"), kolorowo=False)
            slupek_krok_html = _render_pojedynczy_slupek(krok, podswietl_aktywne=False)
            wszystkie_karty.append(
                f"<div class='calosc-krok-rzad'>"
                f"<div class='calosc-krok-opis'>"
                f"<div class='krok-naglowek'>Krok {idx + 1}</div>"
                f"<div class='chmurka'>{opis_html}</div>"
                f"{zapis_html}"
                f"</div>"
                f"<div class='calosc-krok-slupek'>{slupek_krok_html}</div>"
                f"</div>"
            )
        sekcja_glowna_html = f"<div class='calosc-lista'>{''.join(wszystkie_karty)}</div>"
        podsumowanie_html = _render_blok_podsumowania(dane, wynik_tekst, mnozenie_html)
    else:
        idx_safe = max(0, min(aktywny_krok_idx, max(0, len(wszystkie_kroki) - 1)))
        krok_biezacy = wszystkie_kroki[idx_safe] if wszystkie_kroki else None

        if pokaz_podsumowanie:
            lewa_kolumna_html = _render_blok_podsumowania(dane, wynik_tekst, mnozenie_html)
            slupek_html = (
                _render_pojedynczy_slupek(krok_biezacy, podswietl_aktywne=False)
                if krok_biezacy
                else ""
            )
            tytul_prawej = f"Dzielenie pisemne (krok {len(wszystkie_kroki)} z {len(wszystkie_kroki)})"
        else:
            if krok_biezacy:
                zapis_html = _render_chmurke_zapisu(krok_biezacy.get("zapis_czastkowy"), kolorowo=True)
                opis_html = _formatuj_opis_kroku(krok_biezacy["opis"], krok_biezacy.get("zapis_czastkowy"), kolorowo=True)
                lewa_kolumna_html = (
                    f"<div class='krok-opis-karta aktywny-opis'>"
                    f"<div class='krok-naglowek'>Krok {idx_safe + 1}</div>"
                    f"<div class='chmurka'>{opis_html}</div>"
                    f"{zapis_html}"
                    f"</div>"
                )
                slupek_html = _render_pojedynczy_slupek(krok_biezacy, podswietl_aktywne=True)
            else:
                lewa_kolumna_html = ""
                slupek_html = ""
            tytul_prawej = f"Dzielenie pisemne (krok {idx_safe + 1} z {len(wszystkie_kroki)})"

        sekcja_glowna_html = f"""
        <div class="interaktywny-uklad">
            <div class="opisy-kolumna">
                {lewa_kolumna_html}
            </div>
            <div class="dzialanie-kolumna">
                <div class="dzialanie-tytul">{tytul_prawej}</div>
                {slupek_html}
            </div>
        </div>
        """
        podsumowanie_html = ""

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>
    @page {{
        size: A4;
        margin: {margines_strony};
    }}
    * {{
        box-sizing: border-box;
        font-family: 'EB Garamond', Georgia, serif;
    }}
    body {{
        margin: 0;
        padding: {"0" if dla_pdf else "4px"};
        background: #ffffff;
        font-family: 'EB Garamond', Georgia, serif;
        color: #111827;
    }}
    .arkusz {{
        border: {"none" if dla_pdf else "1.5px solid #9ca3af"};
        border-radius: {"0" if dla_pdf else "6px"};
        padding: {"0" if dla_pdf else "14px 20px 12px 20px"};
        margin-top: {"0" if dla_pdf else "4px"};
        background: #ffffff;
    }}
    .tytul-strony {{
        font-size: 23px;
        font-weight: 700;
        margin: 0 0 5px 0;
        padding-bottom: 5px;
        border-bottom: 1.5px solid #111827;
    }}
    .wstep {{
        font-size: 17px;
        line-height: 1.3;
        margin: 0 0 10px 0;
    }}
    .interaktywny-uklad {{
        display: flex;
        flex-direction: row;
        align-items: flex-start;
        justify-content: space-between;
        gap: 18px;
        margin-bottom: 6px;
    }}
    .opisy-kolumna {{
        flex: 1.2 1 0;
        display: flex;
        flex-direction: column;
        gap: 6px;
    }}
    .krok-opis-karta {{
        border-radius: 14px;
        padding: 4px 6px;
    }}
    .krok-opis-karta.aktywny-opis {{
        background: #f6fbf3;
        box-shadow: inset 0 0 0 1px #c6dfc0;
    }}
    .krok-naglowek {{
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #4b5563;
        margin-bottom: 3px;
        padding-left: 6px;
    }}
    .chmurka {{
        background: #eef6e9;
        border: 1px solid #c6dfc0;
        border-radius: 16px;
        padding: 8px 12px;
        font-size: 14.5px;
        line-height: 1.3;
    }}
    .chmurka-zapis-rzad {{
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 6px;
        margin-top: 5px;
        margin-left: 4px;
    }}
    .chmurka-zapis,
    .chmurka-iloczyn {{
        display: inline-block;
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 12px;
        padding: 4px 10px;
        font-size: 15px;
        font-weight: 600;
        font-variant-numeric: tabular-nums;
    }}
    .kolor-zielony {{
        color: #15803d;
        font-weight: 700;
    }}
    .kolor-czerwony {{
        color: #dc2626;
        font-weight: 700;
    }}
    .dzialanie-kolumna {{
        flex: 1 1 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 10px 12px;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        background: #fcfcfd;
    }}
    .dzialanie-tytul {{
        font-size: 13.5px;
        font-weight: 700;
        color: #374151;
        margin-bottom: 8px;
    }}
    .calosc-lista {{
        display: flex;
        flex-direction: column;
        gap: 10px;
        margin-bottom: 12px;
    }}
    .calosc-krok-rzad {{
        display: flex;
        flex-direction: row;
        align-items: flex-start;
        justify-content: space-between;
        gap: 16px;
        padding: 8px 10px;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        background: #fcfcfd;
    }}
    .calosc-krok-opis {{
        flex: 1.25 1 0;
    }}
    .calosc-krok-slupek {{
        flex: 0.9 1 0;
        display: flex;
        justify-content: center;
    }}
    .kroki-rzad {{
        display: flex;
        flex-direction: row;
        flex-wrap: nowrap;
        align-items: flex-start;
        justify-content: space-between;
        gap: 6px;
        margin-bottom: 22px;
        width: 100%;
    }}
    .krok-kolumna {{
        flex: 1 1 0;
        min-width: 0;
    }}
    .strzalka-krok {{
        align-self: flex-start;
        margin-top: 90px;
        font-size: 16px;
        color: #9ca3af;
        flex: 0 0 auto;
        padding: 0 2px;
    }}
    .slupek-blok {{
        display: flex;
        flex-direction: column;
        align-items: center;
        font-size: 19.5px;
        line-height: 1.18;
        font-variant-numeric: tabular-nums;
        width: 100%;
    }}
    .wiersz-caly {{
        display: flex;
        align-items: center;
        justify-content: center;
        width: 100%;
    }}
    .etykieta-slot {{
        width: 82px;
        flex: 0 0 82px;
        padding-right: 6px;
        font-size: 11.5px;
        line-height: 1.05;
        color: #111827;
        font-weight: 600;
        text-align: right;
        white-space: nowrap;
    }}
    .siatka-wiersz {{
        display: inline-flex;
        align-items: center;
        justify-content: flex-start;
    }}
    .siatka-wiersz.kreska-pelna {{
        border-bottom: 1.5px solid #111827;
    }}
    .siatka-minus {{
        display: inline-block;
        width: 0.72em;
        margin-left: -0.72em;
        text-align: right;
        padding-right: 2px;
    }}
    .siatka-minus.pusty {{
        width: 0;
        margin-left: 0;
        padding-right: 0;
    }}
    .siatka-kom {{
        display: inline-block;
        text-align: center;
    }}
    .siatka-kom.kreska-dol {{
        border-bottom: 1.5px solid #111827;
    }}
    .podsumowanie-karta {{
        padding: 10px 14px;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        background: #fcfcfd;
    }}
    .wynik-tekst {{
        font-size: 16.5px;
        margin: 0 0 4px 0;
    }}
    .wynik-rownanie {{
        text-align: center;
        font-size: 19px;
        font-weight: 600;
        margin: 4px 0 12px 0;
    }}
    .sprawdzenie-wstep {{
        font-size: 17.5px;
        font-weight: 700;
        text-align: center;
        margin: 6px 0 6px 0;
    }}
    .sprawdzenie-blok {{
        display: flex;
        justify-content: center;
        align-items: flex-start;
        font-size: 18px;
        line-height: 1.22;
        margin: 4px 0 6px 0;
        font-variant-numeric: tabular-nums;
    }}
    .spr-slupek {{
        display: flex;
        flex-direction: column;
        align-items: flex-start;
    }}
    .spr-wiersz {{
        display: flex;
        align-items: center;
        justify-content: flex-start;
    }}
    .spr-wiersz.spr-podkreslony {{
        border-bottom: 1.5px solid #111827;
        padding-bottom: 1px;
        margin-bottom: 2px;
    }}
    .spr-znak {{
        display: inline-block;
        width: 0.8em;
        text-align: center;
        margin-right: 2px;
    }}
    .spr-znak.pusty {{
        visibility: hidden;
    }}
    .spr-cyfra {{
        display: inline-block;
        text-align: center;
    }}
    .sprawdzenie-suma {{
        text-align: center;
        font-size: 18px;
        margin-top: 4px;
    }}
</style>
</head>
<body>
<div class="arkusz">
    <h1 class="tytul-strony">{html.escape(dane["tytul"])}</h1>
    <p class="wstep">{html.escape(dane["wstep"])}</p>

    {sekcja_glowna_html}
    {podsumowanie_html}
</div>
</body>
</html>"""


def _znajdz_czcionke_ttf() -> str | None:
    kandydaci = [
        "/usr/share/fonts/truetype/ebgaramond/EBGaramond-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ]
    for sciezka in kandydaci:
        if Path(sciezka).exists():
            return sciezka
    return None


def _wygeneruj_pdf_bytes(dane: dict) -> bytes | None:
    if _WEASYPRINT_AVAILABLE:
        try:
            return HTML(string=_zbuduj_html_arkusza(dane, dla_pdf=True)).write_pdf()
        except Exception:
            pass

    if _REPORTLAB_AVAILABLE:
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=45, rightMargin=45, topMargin=45, bottomMargin=45)
        styles = getSampleStyleSheet()

        font_path = _znajdz_czcionke_ttf()
        font_name = "Times-Roman"
        if font_path:
            try:
                pdfmetrics.registerFont(TTFont("CustomSerif", font_path))
                font_name = "CustomSerif"
            except Exception:
                font_name = "Times-Roman"

        tytul_style = ParagraphStyle("Tytul", parent=styles["Heading1"], fontName=font_name, fontSize=18, leading=22, spaceAfter=8)
        tekst_style = ParagraphStyle("Tekst", parent=styles["Normal"], fontName=font_name, fontSize=12, leading=16, spaceAfter=6)

        story = [
            Paragraph(html.escape(dane["tytul"]), tytul_style),
            Paragraph(html.escape(dane["wstep"]), tekst_style),
            Spacer(1, 6),
        ]
        for idx, krok in enumerate(dane.get("kroki", []), start=1):
            story.append(Paragraph(f"<b>Krok {idx}:</b> {html.escape(krok['opis'])}", tekst_style))
            story.append(Spacer(1, 4))

        story.append(Paragraph(f"<b>Wynik:</b> {html.escape(dane['wynik_koncowy'])}", tekst_style))
        story.append(Paragraph(html.escape(dane.get("sprawdzenie_wstep", "Sprawdzenie wyniku")), tekst_style))
        story.append(Paragraph(html.escape(dane["sprawdzenie_suma"]), tekst_style))

        doc.build(story)
        return buffer.getvalue()

    return None


def pokaz_wiedze(wybrany_dzial: str | None = None) -> None:
    wszystkie_tematy = _pobierz_wszystkie_tematy()
    mapa_tematow = {t["id"]: t for t in wszystkie_tematy}

    if "wiedza_aktywny_temat" not in st.session_state:
        st.session_state.wiedza_aktywny_temat = "dzielenie-pisemne"
    if "wiedza_ostatni_dzial_z_menu" not in st.session_state:
        st.session_state.wiedza_ostatni_dzial_z_menu = None
    if "wiedza_krok_postep" not in st.session_state:
        st.session_state.wiedza_krok_postep = 1
    if "wiedza_pokaz_calosc" not in st.session_state:
        st.session_state.wiedza_pokaz_calosc = False

    if wybrany_dzial and wybrany_dzial != st.session_state.wiedza_ostatni_dzial_z_menu:
        st.session_state.wiedza_ostatni_dzial_z_menu = wybrany_dzial
        dopasowane = [t for t in wszystkie_tematy if t["dzial_nazwa"] == wybrany_dzial]
        if dopasowane:
            st.session_state.wiedza_aktywny_temat = dopasowane[0]["id"]
            st.session_state.wiedza_krok_postep = 1
            st.session_state.wiedza_pokaz_calosc = False

    tematy_w_dziale = (
        [t for t in wszystkie_tematy if t["dzial_nazwa"] == wybrany_dzial]
        if wybrany_dzial
        else wszystkie_tematy
    )
    if not tematy_w_dziale:
        tematy_w_dziale = wszystkie_tematy

    aktywne_id = st.session_state.wiedza_aktywny_temat
    if aktywne_id not in {t["id"] for t in tematy_w_dziale}:
        aktywne_id = tematy_w_dziale[0]["id"]
        st.session_state.wiedza_aktywny_temat = aktywne_id
        st.session_state.wiedza_krok_postep = 1
        st.session_state.wiedza_pokaz_calosc = False

    st.markdown(
        """
        <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
        <style>
        div[data-testid="stHorizontalBlock"] .stButton > button,
        div[data-testid="stHorizontalBlock"] .stButton > button *,
        div[data-testid="stHorizontalBlock"] .stSelectbox,
        div[data-testid="stHorizontalBlock"] .stSelectbox * {
            font-family: 'EB Garamond', Georgia, serif !important;
        }
        div[data-testid="stHorizontalBlock"] .stButton > button {
            padding-top: 0.35rem;
            padding-bottom: 0.35rem;
            line-height: 1.25;
            font-size: 1.05rem;
        }
        .wiedza-status-tekst {
            font-family: 'EB Garamond', Georgia, serif;
            font-size: 1.1rem;
            padding-top: 6px;
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    col_wybor, _ = st.columns([3, 1.1])
    with col_wybor:
        if len(tematy_w_dziale) > 1:
            wybrane_id = st.selectbox(
                "Temat",
                options=[t["id"] for t in tematy_w_dziale],
                index=[t["id"] for t in tematy_w_dziale].index(aktywne_id),
                format_func=lambda tid: mapa_tematow[tid]["tytul"] + (f" (kl. {mapa_tematow[tid]['klasa']})" if mapa_tematow[tid].get("klasa") else ""),
            )
            if wybrane_id != aktywne_id:
                st.session_state.wiedza_aktywny_temat = wybrane_id
                st.session_state.wiedza_krok_postep = 1
                st.session_state.wiedza_pokaz_calosc = False
                aktywne_id = wybrane_id

    dane = mapa_tematow[aktywne_id]
    liczba_krokow = len(dane.get("kroki", []))
    maks_etap = liczba_krokow + 1
    etap = max(1, min(st.session_state.wiedza_krok_postep, maks_etap))
    st.session_state.wiedza_krok_postep = etap
    pokaz_wszystkie_kroki = bool(st.session_state.wiedza_pokaz_calosc)


    c_prev, c_next, c_all, c_reset, c_status = st.columns([1.1, 1.3, 1.1, 1, 1.4])
    with c_prev:
        if st.button("← Poprzedni", disabled=(pokaz_wszystkie_kroki or etap <= 1), use_container_width=True):
            st.session_state.wiedza_krok_postep = max(1, etap - 1)
            st.rerun()
    with c_next:
        etap_po_klik = min(maks_etap, etap + 1)
        ma_sprawdzenie = bool(dane.get("sprawdzenie_suma") or dane.get("sprawdzenie_wstep") or dane.get("sprawdzenie_mnozenie"))
        etykieta_next = ("Wynik i sprawdzenie →" if ma_sprawdzenie else "Wynik →") if etap == liczba_krokow else "Następny krok →"
        if st.button(
            etykieta_next,
            type="primary",
            disabled=(pokaz_wszystkie_kroki or etap >= maks_etap),
            use_container_width=True,
        ):
            st.session_state.wiedza_krok_postep = etap_po_klik
            st.rerun()
    with c_all:
        if st.button("Pokaż całość", disabled=pokaz_wszystkie_kroki, use_container_width=True):
            st.session_state.wiedza_pokaz_calosc = True
            st.rerun()
    with c_reset:
        if st.button("Od nowa", disabled=False, use_container_width=True):
            st.session_state.wiedza_pokaz_calosc = False
            st.session_state.wiedza_krok_postep = 1
            st.rerun()
    with c_status:
        if pokaz_wszystkie_kroki:
            opis_etapu = "Całość (wszystkie kroki)"
        elif etap <= liczba_krokow:
            opis_etapu = f"Krok {etap} z {liczba_krokow}"
        else:
            opis_etapu = "Pełny wynik i sprawdzenie" if (dane.get("sprawdzenie_suma") or dane.get("sprawdzenie_wstep") or dane.get("sprawdzenie_mnozenie")) else "Pełny wynik"
        st.markdown(f"<div class='wiedza-status-tekst'>{opis_etapu}</div>", unsafe_allow_html=True)

    aktywny_krok_idx = min(etap - 1, max(0, liczba_krokow - 1))
    pokaz_podsumowanie = etap > liczba_krokow

    html_arkusza = _zbuduj_html_arkusza(
        dane,
        dla_pdf=False,
        aktywny_krok_idx=aktywny_krok_idx,
        pokaz_podsumowanie=pokaz_podsumowanie,
        pokaz_wszystkie_kroki=pokaz_wszystkie_kroki,
    )
    iframe_height = 980 if pokaz_wszystkie_kroki else 560
    st.components.v1.html(html_arkusza, height=iframe_height, scrolling=True)
