from io import BytesIO
import os
import re
from fpdf import FPDF

_POLSKIE_ZNAKI_MAP = str.maketrans({
    "ą": "a", "ć": "c", "ę": "e", "ł": "l", "ń": "n", "ó": "o", "ś": "s", "ź": "z", "ż": "z",
    "Ą": "A", "Ć": "C", "Ę": "E", "Ł": "L", "Ń": "N", "Ó": "O", "Ś": "S", "Ź": "Z", "Ż": "Z",
    "—": "-", "–": "-", "→": "->", "…": "...", "·": "*", "×": "x", "÷": "/",
    "≤": "<=", "≥": ">=", "≠": "!=", "„": '"', "”": '"', "’": "'",
})


def _rozwin_klamry(tekst: str, start_idx: int) -> tuple[str, int]:
    glebokosc = 0
    i = start_idx
    while i < len(tekst):
        if tekst[i] == "{":
            glebokosc += 1
        elif tekst[i] == "}":
            glebokosc -= 1
            if glebokosc == 0:
                return tekst[start_idx + 1 : i], i + 1
        i += 1
    return tekst[start_idx + 1 :], len(tekst)


def latex_do_czystego_tekstu(expr: str) -> str:
    s = expr.strip()
    while "\\frac" in s:
        idx = s.find("\\frac")
        j = idx + len("\\frac")
        while j < len(s) and s[j].isspace():
            j += 1
        if j < len(s) and s[j] == "{":
            licznik, po_liczniku = _rozwin_klamry(s, j)
            k = po_liczniku
            while k < len(s) and s[k].isspace():
                k += 1
            if k < len(s) and s[k] == "{":
                mianownik, po_mianowniku = _rozwin_klamry(s, k)
                # liczba mieszana (np. 2\frac{1}{3}) -> "2 1/3", a nie "21/3"
                spacja = " " if idx > 0 and s[idx - 1].isdigit() else ""
                s = s[:idx] + spacja + f"{licznik}/{mianownik}" + s[po_mianowniku:]
                continue
        break

    while "\\text{" in s:
        idx = s.find("\\text{")
        zawartosc, koniec = _rozwin_klamry(s, idx + len("\\text"))
        s = s[:idx] + zawartosc + s[koniec:]

    s = re.sub(r"\\square", " [KWADRAT] ", s)

    podmiany = [
        (r"\^\\circ", "°"),
        (r"\\circ", "°"),
        (r"\^2", "²"),
        (r"\^3", "³"),
        (r"\\%", "%"),
        (r"\\lt\b", "<"),
        (r"\\alpha\b", "α"),
        (r"\\beta\b", "β"),
        (r"\\gamma\b", "γ"),
        (r"\\gt\b", ">"),
        (r"\\rightarrow", " -> "),
        (r"\\to", " -> "),
        (r"\\dots", "..."),
        (r"\\ldots", "..."),
        (r"\\quad", " "),
        (r"\\qquad", "  "),
        (r"\\cdot", "*"),
        (r"\\times", "x"),
        (r"\\div", "/"),
        (r"\\le", "<="),
        (r"\\ge", ">="),
        (r"\\ne", "!="),
        (r"\\,", " "),
        (r"\\ ", " "),
        (r"\\;", " "),
        (r"\\!", ""),
    ]
    for wzorzec, zamiennik in podmiany:
        s = re.sub(wzorzec, zamiennik, s)

    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"[ \t]{2,}", " ", s).strip()
    return s


def _znajdz_czcionke_ttf() -> str | None:
    kandydaci = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
        "C:/Windows/Fonts/times.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for sciezka in kandydaci:
        if os.path.exists(sciezka):
            return sciezka
    return None


def _bezpieczny_tekst_pdf(tekst: str, max_ciag: int = 45) -> str:
    czesci: list[str] = []
    for slowo in tekst.split(" "):
        if len(slowo) > max_ciag:
            for i in range(0, len(slowo), max_ciag):
                czesci.append(slowo[i : i + max_ciag])
        else:
            czesci.append(slowo)
    return " ".join(czesci)


def _rysuj_tekst_z_kwadratami(pdf, tekst: str, x: float, y: float, fmt, h: float = 5.5) -> float:
    """Rysuje tekst z ewentualnymi znacznikami [KWADRAT] jako puste okienka do wpisania liczby."""
    cur_x = x
    czesci = tekst.split("[KWADRAT]")
    for idx_c, czesc in enumerate(czesci):
        clean = fmt(czesc)
        if clean:
            pdf.set_xy(cur_x, y)
            w = pdf.get_string_width(clean)
            pdf.cell(w + 0.3, h, clean)
            cur_x += w + 0.5
        if idx_c < len(czesci) - 1:
            cur_x += 1.0
            pdf.set_draw_color(17, 24, 39)
            pdf.set_line_width(0.35)
            pdf.rect(cur_x, y + 0.8, 4.2, 4.2)
            cur_x += 5.6
    return cur_x - x


def _rysuj_wyrazenie_z_ulamkami(pdf, expr: str, x: float, y: float, fmt) -> float:
    """Rysuje wyrażenie z prostymi \\frac{a}{b} jako równe ułamki piętrowe; zwraca szerokość."""
    s = expr.strip()
    cur_x = x
    i = 0
    base_size = 10.5
    frac_size = 8.5

    while i < len(s):
        if s.startswith("\\frac", i):
            j = i + len("\\frac")
            while j < len(s) and s[j].isspace():
                j += 1
            if j < len(s) and s[j] == "{":
                num_txt, po_num = _rozwin_klamry(s, j)
                k = po_num
                while k < len(s) and s[k].isspace():
                    k += 1
                if k < len(s) and s[k] == "{":
                    den_txt, po_den = _rozwin_klamry(s, k)
                    num_clean = fmt(latex_do_czystego_tekstu(num_txt))
                    den_clean = fmt(latex_do_czystego_tekstu(den_txt))

                    pdf.set_font_size(frac_size)
                    w_num = pdf.get_string_width(num_clean)
                    w_den = pdf.get_string_width(den_clean)
                    w_frac = max(w_num, w_den) + 2.4

                    y_bar = y + 2.8
                    pdf.set_xy(cur_x + (w_frac - w_num) / 2.0, y_bar - 3.7)
                    pdf.cell(w_num + 0.5, 3.2, num_clean)

                    pdf.set_draw_color(17, 24, 39)
                    pdf.set_line_width(0.32)
                    pdf.line(cur_x, y_bar, cur_x + w_frac, y_bar)

                    pdf.set_xy(cur_x + (w_frac - w_den) / 2.0, y_bar + 0.4)
                    pdf.cell(w_den + 0.5, 3.2, den_clean)

                    pdf.set_font_size(base_size)
                    cur_x += w_frac + 1.4
                    i = po_den
                    continue

        nast_frac = s.find("\\frac", i)
        frag = s[i:] if nast_frac == -1 else s[i:nast_frac]
        frag_clean = latex_do_czystego_tekstu(frag)
        if frag_clean:
            pdf.set_font_size(base_size)
            w_frag = _rysuj_tekst_z_kwadratami(pdf, frag_clean, cur_x, y + 0.4, fmt)
            # spacja na końcu tekstu przed ułamkiem (\text{... }\frac) jest obcinana — dajemy odstęp
            spacja_przed_ulamkiem = nast_frac != -1 and "\\text{" in frag and bool(re.search(r"\s\}?\s*$", frag))
            cur_x += w_frag + (2.4 if spacja_przed_ulamkiem else 1.0 if nast_frac != -1 else 0.2)
        if nast_frac == -1:
            break
        i = nast_frac

    return cur_x - x


def _dodaj_czcionke_bezpiecznie(pdf: FPDF, ttf_path: str | None):
    if ttf_path:
        try:
            pdf.add_font("PolskaCzcionka", "", ttf_path)
            return "PolskaCzcionka", lambda txt: _bezpieczny_tekst_pdf(txt)
        except Exception:
            pass
    return "Helvetica", lambda txt: _bezpieczny_tekst_pdf(txt.translate(_POLSKIE_ZNAKI_MAP))


def zbuduj_pdf_karty_pracy(
    klasa: str,
    dzial: str,
    grupy: list[dict],
    pokaz_odpowiedzi: bool,
    tematy_z_trescia: set[str],
) -> bytes:
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    font_family, fmt = _dodaj_czcionke_bezpiecznie(pdf, _znajdz_czcionke_ttf())

    usable_w = pdf.w - pdf.l_margin - pdf.r_margin
    col_gap = 8.0
    col_w = (usable_w - col_gap) / 2.0

    pdf.set_font(font_family, size=16)
    pdf.set_xy(pdf.l_margin, pdf.get_y())
    pdf.cell(usable_w * 0.72, 8, fmt(f"Karta pracy - {dzial}"))
    pdf.set_font(font_family, size=11)
    pdf.cell(usable_w * 0.28, 8, fmt(klasa), align="R", new_x="LMARGIN", new_y="NEXT")

    pdf.set_draw_color(17, 24, 39)
    pdf.set_line_width(0.5)
    y_line = pdf.get_y()
    pdf.line(pdf.l_margin, y_line, pdf.l_margin + usable_w, y_line)
    pdf.ln(2.5)

    pdf.set_font(font_family, size=10)
    pdf.set_x(pdf.l_margin)
    pdf.cell(
        usable_w,
        6,
        fmt("Imie i nazwisko: ..........................................     Data: ............................"),
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.set_draw_color(209, 213, 219)
    pdf.set_line_width(0.25)
    y_meta = pdf.get_y() + 1
    pdf.line(pdf.l_margin, y_meta, pdf.l_margin + usable_w, y_meta)
    pdf.ln(4)

    odpowiedzi: list[tuple[int, str]] = []

    for grupa in grupy:
        if pdf.get_y() > pdf.h - 32:
            pdf.add_page()

        pdf.set_font(font_family, size=11)
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(usable_w, 6, fmt(grupa["polecenie"]))
        pdf.ln(2)

        pozycje = grupa["pozycje"]
        idx = 0
        while idx < len(pozycje):
            zad = pozycje[idx]
            odpowiedzi.append((zad["nr"], latex_do_czystego_tekstu(zad["odpowiedz_latex"])))

            pelna = bool(
                zad.get("pelna_szerokosc")
                or zad.get("tresc_linie")
                or zad.get("temat") in tematy_z_trescia
            )
            ma_ulamki = "\\frac" in zad.get("tresc_latex", "")

            if pelna or idx + 1 >= len(pozycje):
                linie_zad = zad["tresc_linie"] if zad.get("tresc_linie") else [zad["tresc_latex"]]
                wys_wiersza = max(10.0 if ma_ulamki else 7.5, len(linie_zad) * 6.0 + 2.0)
                if pdf.get_y() + wys_wiersza > pdf.h - pdf.b_margin:
                    pdf.add_page()

                y_top = pdf.get_y()
                pdf.set_font(font_family, size=9.5)
                pdf.set_xy(pdf.l_margin, y_top + (1.0 if ma_ulamki else 0.0))
                pdf.cell(8, 5.5, fmt(f"{zad['nr']}."))

                pdf.set_font(font_family, size=10.5)
                for l_idx, linia in enumerate(linie_zad):
                    cur_y = y_top + l_idx * 6.0
                    if "[KROK]" in linia:
                        lewa, prawa = linia.split("[KROK]", 1)
                        w_lewa = _rysuj_wyrazenie_z_ulamkami(pdf, lewa, pdf.l_margin + 9, cur_y, fmt)
                        box_x = pdf.l_margin + 9 + w_lewa + 2.5
                        pdf.set_draw_color(17, 24, 39)
                        pdf.set_line_width(0.35)
                        pdf.rect(box_x, cur_y + 1.0, 4.5, 4.5)
                        _rysuj_wyrazenie_z_ulamkami(pdf, prawa, box_x + 7.0, cur_y, fmt)
                    elif "\\frac" in linia:
                        _rysuj_wyrazenie_z_ulamkami(pdf, linia, pdf.l_margin + 9, cur_y + 0.5, fmt)
                    else:
                        _rysuj_tekst_z_kwadratami(
                            pdf, latex_do_czystego_tekstu(linia), pdf.l_margin + 9, cur_y, fmt
                        )

                pdf.set_y(y_top + wys_wiersza)
                idx += 1
            else:
                zad_prawy = pozycje[idx + 1]
                prawy_pelny = bool(
                    zad_prawy.get("pelna_szerokosc")
                    or zad_prawy.get("tresc_linie")
                    or zad_prawy.get("temat") in tematy_z_trescia
                )
                prawy_ulamki = "\\frac" in zad_prawy.get("tresc_latex", "")
                if prawy_pelny:
                    wys_lewy = 10.0 if ma_ulamki else 8.0
                    y_top = pdf.get_y()
                    if y_top + wys_lewy > pdf.h - pdf.b_margin:
                        pdf.add_page()
                        y_top = pdf.get_y()
                    pdf.set_font(font_family, size=9.5)
                    pdf.set_xy(pdf.l_margin, y_top + (1.0 if ma_ulamki else 0.0))
                    pdf.cell(8, 5.5, fmt(f"{zad['nr']}."))
                    pdf.set_font(font_family, size=10.5)
                    _rysuj_wyrazenie_z_ulamkami(pdf, zad["tresc_latex"], pdf.l_margin + 9, y_top, fmt)
                    pdf.set_y(y_top + wys_lewy)
                    idx += 1
                    continue

                # odpowiedź prawego zadania dopiero tu: gdy jest „pełne”, trafi do klucza w następnym obiegu pętli
                odpowiedzi.append(
                    (zad_prawy["nr"], latex_do_czystego_tekstu(zad_prawy["odpowiedz_latex"]))
                )
                wys_para = 10.0 if (ma_ulamki or prawy_ulamki) else 8.5
                if pdf.get_y() + wys_para > pdf.h - pdf.b_margin:
                    pdf.add_page()

                y_top = pdf.get_y()
                for col_i, para_zad in enumerate((zad, zad_prawy)):
                    x_col = pdf.l_margin + col_i * (col_w + col_gap)
                    col_ulamki = "\\frac" in para_zad.get("tresc_latex", "")
                    pdf.set_font(font_family, size=9.5)
                    pdf.set_xy(x_col, y_top + (1.0 if col_ulamki else 0.0))
                    pdf.cell(7.5, 5.5, fmt(f"{para_zad['nr']}."))

                    pdf.set_font(font_family, size=10.5)
                    expr = para_zad["tresc_latex"]
                    if "[KROK]" in expr:
                        lewa, prawa = expr.split("[KROK]", 1)
                        w_lewa = _rysuj_wyrazenie_z_ulamkami(pdf, lewa, x_col + 8.0, y_top, fmt)
                        box_x = x_col + 8.0 + w_lewa + 2.0
                        pdf.set_draw_color(17, 24, 39)
                        pdf.set_line_width(0.35)
                        pdf.rect(box_x, y_top + 1.0, 4.5, 4.5)
                        _rysuj_wyrazenie_z_ulamkami(pdf, prawa, box_x + 6.5, y_top, fmt)
                    elif "\\frac" in expr:
                        _rysuj_wyrazenie_z_ulamkami(pdf, expr, x_col + 8.0, y_top + 0.5, fmt)
                    else:
                        _rysuj_tekst_z_kwadratami(
                            pdf, latex_do_czystego_tekstu(expr), x_col + 8.0, y_top, fmt
                        )

                pdf.set_y(y_top + wys_para)
                idx += 2

        pdf.set_draw_color(229, 231, 235)
        pdf.set_line_width(0.25)
        y_sep = pdf.get_y() + 1
        pdf.line(pdf.l_margin, y_sep, pdf.l_margin + usable_w, y_sep)
        pdf.ln(3.5)

    if pokaz_odpowiedzi and odpowiedzi:
        pdf.add_page()
        pdf.set_font(font_family, size=14)
        pdf.set_xy(pdf.l_margin, pdf.get_y())
        pdf.cell(usable_w, 8, fmt("Klucz odpowiedzi"), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        pdf.set_font(font_family, size=10)
        for nr, odp in odpowiedzi:
            if pdf.get_y() + 6.0 > pdf.h - pdf.b_margin:
                pdf.add_page()
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(usable_w, 5.5, fmt(f"{nr}. {odp}"))

    out = pdf.output()
    if isinstance(out, (bytes, bytearray)):
        return bytes(out)
    buf = BytesIO()
    buf.write(out.encode("latin-1", errors="replace"))
    return buf.getvalue()
