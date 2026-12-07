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
                s = s[:idx] + f"{licznik}/{mianownik}" + s[po_mianowniku:]
                continue
        break

    while "\\text{" in s:
        idx = s.find("\\text{")
        zawartosc, koniec = _rozwin_klamry(s, idx + len("\\text"))
        s = s[:idx] + zawartosc + s[koniec:]

    s = re.sub(r"\\square", " [KWADRAT] ", s)

    podmiany = [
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
            cur_x += w_frag + (1.0 if nast_frac != -1 else 0.2)
        if nast_frac == -1:
            break
        i = nast_frac

    return cur_x - x


def _dodaj_czcionke_bezpiecznie(pdf: FPDF, ttf_path: str | None) -> tuple[str, object]:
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
                odpowiedzi.append(
                    (zad_prawy["nr"], latex_do_czystego_tekstu(zad_prawy["odpowiedz_latex"]))
                )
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
```[cite: 9]

---

### 2. `podglad_html.py`

```python
import html
import json
import re
from pdf_exporter import _rozwin_klamry


def _zamien_frac_na_html(tekst: str) -> str:
    wynik: list[str] = []
    i = 0
    while i < len(tekst):
        if tekst.startswith("\\frac", i):
            j = i + len("\\frac")
            while j < len(tekst) and tekst[j].isspace():
                j += 1
            if j < len(tekst) and tekst[j] == "{":
                licznik, po_liczniku = _rozwin_klamry(tekst, j)
                k = po_liczniku
                while k < len(tekst) and tekst[k].isspace():
                    k += 1
                if k < len(tekst) and tekst[k] == "{":
                    mianownik, po_mianowniku = _rozwin_klamry(tekst, k)
                    licznik_html = _zamien_frac_na_html(licznik)
                    mianownik_html = _zamien_frac_na_html(mianownik)
                    wynik.append(
                        f'<span class="pdf-frac">'
                        f'<span class="pdf-num">{licznik_html}</span>'
                        f'<span class="pdf-den">{mianownik_html}</span>'
                        f"</span>"
                    )
                    i = po_mianowniku
                    continue
        wynik.append(tekst[i])
        i += 1
    return "".join(wynik)


def _latex_do_pdf_html(expr: str) -> str:
    s = expr.strip()
    s = _zamien_frac_na_html(s)

    while "\\text{" in s:
        idx = s.find("\\text{")
        zawartosc, koniec = _rozwin_klamry(s, idx + len("\\text"))
        s = s[:idx] + html.escape(zawartosc) + s[koniec:]

    podmiany = [
        (r"\\rightarrow", " → "),
        (r"\\to", " → "),
        (r"\\dots", "…"),
        (r"\\ldots", "…"),
        (r"\\quad", " "),
        (r"\\qquad", "  "),
        (r"\\cdot", "·"),
        (r"\\times", "×"),
        (r"\\div", "÷"),
        (r"\\le", "≤"),
        (r"\\ge", "≥"),
        (r"\\ne", "≠"),
        (r"\\,", " "),
        (r"\\;", " "),
        (r"\\!", ""),
    ]
    for wzorzec, zamiennik in podmiany:
        s = re.sub(wzorzec, zamiennik, s)

    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"[ \t]{2,}", " ", s).strip()
    return s


def _zbuduj_tresc_zadania(zad: dict, dla_pdf: bool) -> str:
    if zad.get("tresc_linie"):
        if dla_pdf:
            linie_html = "".join(
                f'<div class="example-line">{_latex_do_pdf_html(linia)}</div>'
                for linia in zad["tresc_linie"]
            )
        else:
            linie_html = "".join(
                f'<div class="example-line">\\({linia}\\)</div>'
                for linia in zad["tresc_linie"]
            )
        return f'<div class="example-math example-multiline">{linie_html}</div>'

    if "[KROK]" in zad["tresc_latex"]:
        lewa, prawa = zad["tresc_latex"].split("[KROK]", 1)
        if dla_pdf:
            return (
                '<span class="example-math">'
                f"{_latex_do_pdf_html(lewa)}"
                '<span class="cmp-box"></span>'
                f"{_latex_do_pdf_html(prawa)}"
                "</span>"
            )
        return (
            '<span class="example-math">'
            f"\\({lewa.strip()}\\)"
            '<span class="cmp-box"></span>'
            f"\\({prawa.strip()}\\)"
            "</span>"
        )

    if dla_pdf:
        return f'<span class="example-math">{_latex_do_pdf_html(zad["tresc_latex"])}</span>'
    return f'<span class="example-math">\\({zad["tresc_latex"]}\\)</span>'


def zbuduj_html_karty_pracy(
    klasa: str,
    dzial: str,
    grupy: list[dict],
    pokaz_odpowiedzi: bool,
    tematy_z_trescia: set[str],
    dla_pdf: bool = False,
) -> str:
    groups_parts = []
    key_parts = []

    for grupa in grupy:
        items_html = []
        for zad in grupa["pozycje"]:
            svg_html = (
                f'<div class="number-line-box">{zad["rysunek_svg"]}</div>'
                if zad.get("rysunek_svg")
                else ""
            )
            math_html = _zbuduj_tresc_zadania(zad, dla_pdf=dla_pdf)

            pelna_klasa = (
                " example-full"
                if (
                    zad.get("pelna_szerokosc")
                    or zad.get("tresc_linie")
                    or zad.get("temat") in tematy_z_trescia
                )
                else ""
            )
            items_html.append(
                f'<div class="example-item{pelna_klasa}">'
                f'<div class="example-row">'
                f'<span class="example-num">{zad["nr"]}.</span>'
                f'<div class="example-body">'
                f"{svg_html}"
                f"{math_html}"
                f"</div>"
                f"</div>"
                f"</div>"
            )

            if dla_pdf:
                odp_html = _latex_do_pdf_html(zad["odpowiedz_latex"])
            else:
                odp_html = f'\\({zad["odpowiedz_latex"]}\\)'
            key_parts.append(
                f'<div class="key-item"><span class="key-num">{zad["nr"]}.</span> {odp_html}</div>'
            )

        groups_parts.append(
            f'<div class="group-block">'
            f'<div class="group-header">'
            f'<span class="group-command">{html.escape(grupa["polecenie"])}</span>'
            f"</div>"
            f'<div class="examples-grid">{"".join(items_html)}</div>'
            f"</div>"
        )

    key_block = ""
    if pokaz_odpowiedzi:
        key_block = (
            '<div class="key-section">'
            '<div class="key-title">Klucz odpowiedzi</div>'
            f'<div class="key-grid">{"".join(key_parts)}</div>'
            "</div>"
        )

    mathjax_script = (
        ""
        if dla_pdf
        else """
<script>
  window.MathJax = {
    tex: {
      inlineMath: [['\\\\(', '\\\\)'], ['$', '$']],
      displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']]
    }
  };
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
"""
    )

    page_css = (
        """
  @page {
    size: A4 portrait;
    margin: 14mm 14mm;
  }
  .sheet-page {
    max-width: none;
    border: none;
    padding: 0;
  }
"""
        if dla_pdf
        else """
  .sheet-page {
    max-width: 794px;
    margin: 0 auto;
    padding: 36px 42px;
    border: 1.5px solid #9ca3af;
    border-radius: 6px;
  }
"""
    )

    tytul_bezpieczny = json.dumps(dzial, ensure_ascii=False)[1:-1]
    klasa_bezpieczna = json.dumps(klasa, ensure_ascii=False)[1:-1]

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
{mathjax_script}
<style>
  @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;0,700;1,400&display=swap');

  * {{
    box-sizing: border-box;
  }}

  body {{
    margin: 0;
    padding: {0 if dla_pdf else 12}px;
    background: transparent;
    font-family: 'EB Garamond', 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
    color: #111827;
  }}

  .sheet-page {{
    background-color: #ffffff;
    color: #111827;
  }}
  {page_css}

  .sheet-top {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 2px solid #111827;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }}

  .sheet-title {{
    font-size: 26px;
    font-weight: 700;
    line-height: 1.15;
  }}

  .sheet-sub {{
    font-size: 16px;
    font-style: italic;
    color: #374151;
  }}

  .sheet-meta {{
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    font-size: 16px;
    padding-bottom: 12px;
    margin-bottom: 20px;
    border-bottom: 1px solid #d1d5db;
  }}

  .group-block {{
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1px solid #e5e7eb;
    break-inside: avoid;
  }}

  .group-block:last-of-type {{
    border-bottom: none;
    margin-bottom: 6px;
  }}

  .group-header {{
    font-size: 17px;
    line-height: 1.35;
    margin-bottom: 10px;
  }}

  .group-command {{
    font-weight: 600;
  }}

  .examples-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px 32px;
    padding-left: 4px;
  }}

  .example-item {{
    padding: 2px 0;
    min-width: 0;
    break-inside: avoid;
  }}

  .example-item.example-full {{
    grid-column: 1 / -1;
    padding: 4px 0;
  }}

  .example-row {{
    display: flex;
    align-items: flex-start;
    gap: 10px;
  }}

  .example-num {{
    font-size: 14px;
    font-weight: 600;
    color: #4b5563;
    min-width: 22px;
    flex-shrink: 0;
    padding-top: 2px;
  }}

  .example-body {{
    display: flex;
    flex-direction: column;
    gap: 4px;
    width: 100%;
    min-width: 0;
  }}

  .number-line-box {{
    max-width: 310px;
    width: 100%;
  }}

  .example-math {{
    font-size: 18px;
    line-height: 1.35;
  }}

  .cmp-box {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 24px;
    height: 24px;
    border: 1.5px solid #111827;
    border-radius: 3px;
    margin: 0 10px;
    vertical-align: middle;
    background: #ffffff;
  }}

  .example-multiline {{
    display: flex;
    flex-direction: column;
    gap: 3px;
  }}

  .example-line {{
    font-size: 16.5px;
    line-height: 1.4;
  }}

  .pdf-frac {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    line-height: 1.05;
    margin: 0 2px;
    font-size: 0.85em;
  }}

  .pdf-num {{
    border-bottom: 1px solid #111827;
    padding: 0 3px 1px 3px;
  }}

  .pdf-den {{
    padding: 1px 3px 0 3px;
  }}

  .key-section {{
    margin-top: 22px;
    padding-top: 14px;
    border-top: 2px solid #111827;
    break-before: page;
  }}

  .key-title {{
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 10px;
  }}

  .key-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 6px 16px;
    font-size: 15px;
  }}

  .key-item {{
    padding: 4px 0;
    border-bottom: 1px dotted #e5e7eb;
  }}

  .key-num {{
    font-size: 13px;
    font-weight: 600;
    color: #4b5563;
    margin-right: 4px;
  }}

  @media (max-width: 680px) {{
    body {{
      padding: 4px;
    }}
    .sheet-page {{
      padding: 20px 16px;
    }}
    .examples-grid {{
      grid-template-columns: 1fr;
      gap: 8px;
    }}
    .key-grid {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
  }}
</style>
</head>
<body>
  <div class="sheet-page">
    <div class="sheet-top">
      <div class="sheet-title">Karta pracy — {tytul_bezpieczny}</div>
      <div class="sheet-sub">{klasa_bezpieczna}</div>
    </div>
    <div class="sheet-meta">
      <div><strong>Imię i nazwisko:</strong> ..........................................</div>
      <div><strong>Data:</strong> ............................</div>
    </div>
    {"".join(groups_parts)}
    {key_block}
  </div>
</body>
</html>"""
```[cite: 8]

---

### 3. `app.py`

```python
from itertools import groupby
import inspect
import streamlit as st
import klasa_4
from klasa_5 import ulamki_zwykle
from pdf_exporter import zbuduj_pdf_karty_pracy
from podglad_html import zbuduj_html_karty_pracy

st.set_page_config(
    page_title="Karta pracy — Matematyka",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 960px;
            padding-top: 1.4rem;
            padding-bottom: 2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Generator kart pracy")
st.write(
    "Wybierz klasę, dział oraz interesujące Cię tematy, aby szybko wygenerować "
    "czytelną kartę pracy z losowymi przykładami i opcjonalnym kluczem odpowiedzi."
)

DZIALY_PO_KLASACH = {
    "Klasa 4": klasa_4.DZIALY,
    "Klasa 5": {
        "Ułamki zwykłe": ulamki_zwykle.GENERATORY,
    },
}

TEMATY_Z_TRESCIA = {
    "Rzędy i reszta",
    "Koszt biletów",
    "Pudełka i zużycie",
    "Zadania tekstowe",
    "Analiza informacji",
    "Zapis liczb cyframi i słowami",
}


def _pobierz_tematy(klasa_nazwa: str, dzial_nazwa: str) -> list[str]:
    return list(DZIALY_PO_KLASACH.get(klasa_nazwa, {}).get(dzial_nazwa, {}).keys())


def _generuj_dla_klasy(
    klasa_nazwa: str,
    dzial_nazwa: str,
    tematy: list[str],
    ile: int,
    dodaj_tekstowe: bool = False,
) -> list[dict]:
    if klasa_nazwa != "Klasa 4":
        return ulamki_zwykle.generuj_zestaw(tematy, ile)

    generatory_dzialu = DZIALY_PO_KLASACH["Klasa 4"].get(dzial_nazwa, {})
    zadania = []

    for temat in tematy:
        gen = generatory_dzialu.get(temat)
        if gen is not None:
            przyjmuje_uzyte = "uzyte" in inspect.signature(gen).parameters
            uzyte_warianty: set[str] = set()

            for _ in range(ile):
                zad = gen(uzyte_warianty) if przyjmuje_uzyte else gen()
                zadania.append(zad)

        if dodaj_tekstowe and hasattr(klasa_4, "liczby_i_dzialania"):
            uzyte_tekstowe: set[str] = set()
            for _ in range(ile):
                zad_txt = klasa_4.liczby_i_dzialania.zadanie_tekstowe_dla_tematu(
                    temat, uzyte=uzyte_tekstowe
                )
                if zad_txt is not None:
                    zadania.append(zad_txt)

    return zadania


col1, col2, col3 = st.columns([1, 1.3, 1])
with col1:
    klasa = st.selectbox("Klasa", list(DZIALY_PO_KLASACH.keys()), index=0)

dostepne_dzialy = list(DZIALY_PO_KLASACH[klasa].keys())
with col2:
    dzial = st.selectbox("Dział", dostepne_dzialy, index=0)

with col3:
    liczba_zadan = st.slider(
        "Liczba zadań z każdego tematu",
        min_value=2,
        max_value=20,
        value=10,
        step=1,
        help="Tyle przykładów zostanie wygenerowanych dla każdego zaznaczonego tematu.",
    )

dostepne_tematy = _pobierz_tematy(klasa, dzial)
wybrane_tematy = st.multiselect(
    "Tematy",
    options=dostepne_tematy,
    default=dostepne_tematy,
    key=f"tematy_{klasa}_{dzial}",
)

col_a, col_b, col_c = st.columns([1.2, 1, 1])
with col_a:
    klik_generuj = st.button("Generuj nową kartę", type="primary", use_container_width=True)
with col_b:
    dodaj_tekstowe = st.toggle(
        "Zadania tekstowe",
        value=False,
        help="Dołącza zadania tekstowe dla wybranych tematów.",
    )
with col_c:
    pokaz_odpowiedzi = st.toggle(
        "Pokaż klucz odpowiedzi",
        value=False,
        help="Dołącza odpowiedzi do zadań na dole karty pracy.",
    )

kontekst_klucz = f"{klasa}::{dzial}::{tuple(wybrane_tematy)}::{liczba_zadan}::txt={dodaj_tekstowe}"

if (
    klik_generuj
    or "zestaw" not in st.session_state
    or st.session_state.get("kontekst_zestawu") != kontekst_klucz
):
    st.session_state["zestaw"] = _generuj_dla_klasy(
        klasa, dzial, wybrane_tematy, liczba_zadan, dodaj_tekstowe=dodaj_tekstowe
    )
    st.session_state["kontekst_zestawu"] = kontekst_klucz
    st.session_state.pop("pdf_bytes", None)
    st.session_state.pop("pdf_kontekst", None)

zestaw = st.session_state.get("zestaw", [])

if not zestaw:
    st.warning("Wybierz przynajmniej jeden temat.")
else:
    posortowane = sorted(zestaw, key=lambda z: (z["temat"], z["polecenie"]))
    grupy = []
    licznik_nr = 1
    for (temat, polecenie), items_iter in groupby(
        posortowane, key=lambda z: (z["temat"], z["polecenie"])
    ):
        pozycje = []
        for item in items_iter:
            nowy = dict(item)
            nowy["nr"] = licznik_nr
            pozycje.append(nowy)
            licznik_nr += 1
        grupy.append({"temat": temat, "polecenie": polecenie, "pozycje": pozycje})

    html_podglad = zbuduj_html_karty_pracy(
        klasa=klasa,
        dzial=dzial,
        grupy=grupy,
        pokaz_odpowiedzi=pokaz_odpowiedzi,
        tematy_z_trescia=TEMATY_Z_TRESCIA,
        dla_pdf=False,
    )

    ma_os = sum(1 for z in posortowane if z.get("rysunek_svg"))
    ma_wielolinijkowe = sum(1 for z in posortowane if z.get("tresc_linie"))
    height_px = (
        340
        + len(grupy) * 75
        + ((len(posortowane) + 1) // 2) * 68
        + ((ma_os + 1) // 2) * 72
        + ma_wielolinijkowe * 44
        + (240 if pokaz_odpowiedzi else 0)
    )

    st.iframe(html_podglad, height=height_px)

    pdf_kontekst = f"{kontekst_klucz}::odp={pokaz_odpowiedzi}"
    if st.button("Przygotuj PDF karty pracy", use_container_width=True):
        st.session_state["pdf_bytes"] = zbuduj_pdf_karty_pracy(
            klasa=klasa,
            dzial=dzial,
            grupy=grupy,
            pokaz_odpowiedzi=pokaz_odpowiedzi,
            tematy_z_trescia=TEMATY_Z_TRESCIA,
        )
        st.session_state["pdf_kontekst"] = pdf_kontekst

    if st.session_state.get("pdf_bytes") and st.session_state.get("pdf_kontekst") == pdf_kontekst:
        nazwa_pliku = (
            f"karta_pracy_{klasa.lower().replace(' ', '_')}_{dzial.lower().replace(' ', '_')}.pdf"
        )
        st.download_button(
            label="Pobierz PDF karty pracy",
            data=st.session_state["pdf_bytes"],
            file_name=nazwa_pliku,
            mime="application/pdf",
            use_container_width=True,
        )
```[cite: 7]
