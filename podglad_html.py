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
