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


JS_ROZWIAZAN = r'''
<script>
(function () {
  var okno = document.getElementById('roz-okno');
  if (!okno) return;
  var tresc = document.getElementById('roz-tresc');
  var strona = document.querySelector('.sheet-page');
  var aktywny = null;

  function zamknij() {
    okno.classList.remove('widoczne');
    if (aktywny) aktywny.classList.remove('roz-aktywny');
    aktywny = null;
  }

  function otworz(el) {
    if (aktywny === el) { zamknij(); return; }
    if (aktywny) aktywny.classList.remove('roz-aktywny');
    aktywny = el;
    el.classList.add('roz-aktywny');
    var zrodlo = document.getElementById('roz-' + el.getAttribute('data-roz'));
    tresc.innerHTML = zrodlo.innerHTML;
    if (window.MathJax && MathJax.typesetPromise) {
      MathJax.typesetPromise([tresc]).then(function () { ustaw(el); });
    }
    ustaw(el);
  }

  function ustaw(el) {
    var s = strona.getBoundingClientRect();
    var r = el.getBoundingClientRect();
    okno.classList.add('widoczne');
    var w = okno.offsetWidth, h = okno.offsetHeight;
    var left = r.left - s.left;
    left = Math.max(6, Math.min(left, s.width - w - 6));
    var top = r.bottom - s.top + 6;
    if (top + h > strona.offsetHeight && r.top - s.top - h - 6 > 0) top = r.top - s.top - h - 6;
    okno.style.left = left + 'px';
    okno.style.top = top + 'px';
  }

  document.addEventListener('click', function (e) {
    if (e.target.id === 'roz-zamknij') { zamknij(); return; }
    if (okno.contains(e.target)) return;
    var el = e.target.closest ? e.target.closest('.example-item.ma-roz') : null;
    if (el) { otworz(el); } else { zamknij(); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') zamknij();
    if ((e.key === 'Enter' || e.key === ' ') && document.activeElement &&
        document.activeElement.classList && document.activeElement.classList.contains('ma-roz')) {
      e.preventDefault();
      otworz(document.activeElement);
    }
  });
})();
</script>
'''


def _linia_na_ekran(linia: str) -> str:
    """Linia treści na ekran. Czysty tekst (całość w \\text{...}, bez znaków specjalnych) idzie jako zwykły tekst HTML,
    bo MathJax nie zawija \\text i długa linia wychodziła poza kartę; linie z działaniami zostają we wzorze."""
    l = linia.strip()
    if l.startswith("\\text{"):
        zawartosc, koniec = _rozwin_klamry(l, len("\\text"))
        zawartosc = zawartosc.replace("\\%", "%").replace("\\,", "\u00a0").replace("~", "\u00a0")
        if not l[koniec:].strip() and not any(z in zawartosc for z in ("\\", "$", "{", "}", "^", "_")):
            return html.escape(zawartosc)
    return f"\\({linia}\\)"


def _zbuduj_tresc_zadania(zad: dict, dla_pdf: bool) -> str:
    if zad.get("tresc_linie"):
        if dla_pdf:
            linie_html = "".join(
                f'<div class="example-line">{_latex_do_pdf_html(linia)}</div>'
                for linia in zad["tresc_linie"]
            )
        else:
            linie_html = "".join(
                f'<div class="example-line">{_linia_na_ekran(linia)}</div>'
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


def _zbuduj_okno_rozwiazania(zad: dict) -> str:
    """Zawartość okienka z rozwiązaniem (tylko podgląd na ekranie): sposób, obliczenia, wynik."""
    roz = zad["rozwiazanie"]
    czesci = []
    if roz.get("sposob"):
        czesci.append(
            '<div class="roz-sekcja"><div class="roz-tytul">Sposób</div>'
            f'<div class="roz-tekst">{html.escape(roz["sposob"])}</div></div>'
        )
    if roz.get("obliczenia") or roz.get("slupek"):
        bloki = ""
        for podpis, tekst in roz.get("slupek", []):
            if podpis:
                bloki += f'<div class="roz-podpis">{html.escape(podpis)}</div>'
            bloki += f'<pre class="roz-slupek">{html.escape(tekst)}</pre>'
        linie = "".join(f'<div class="roz-linia">\\({l}\\)</div>' for l in roz.get("obliczenia", []))
        czesci.append(f'<div class="roz-sekcja"><div class="roz-tytul">Obliczenia</div>{bloki}{linie}</div>')
    czesci.append(
        '<div class="roz-sekcja roz-wynik"><span class="roz-tytul">Wynik:</span> '
        f'<span class="roz-linia">\\({zad["odpowiedz_latex"]}\\)</span></div>'
    )
    return "".join(czesci)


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
    okna_html: list[str] = []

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
            ma_roz = bool(zad.get("rozwiazanie")) and not dla_pdf
            roz_klasa = " ma-roz" if ma_roz else ""
            roz_atrybut = f' data-roz="{zad["nr"]}" tabindex="0" role="button" title="Kliknij, aby zobaczyć rozwiązanie"' if ma_roz else ""
            roz_ikona = '<span class="roz-ikona" aria-hidden="true">💡</span>' if ma_roz else ""
            if ma_roz:
                okna_html.append(
                    f'<div class="roz-zrodlo" id="roz-{zad["nr"]}">{_zbuduj_okno_rozwiazania(zad)}</div>'
                )
            items_html.append(
                f'<div class="example-item{pelna_klasa}{roz_klasa}"{roz_atrybut}>'
                f'<div class="example-row">'
                f'<span class="example-num">{zad["nr"]}.</span>'
                f'<div class="example-body">'
                f"{svg_html}"
                f"{math_html}"
                f"</div>"
                f"{roz_ikona}"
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
    position: relative;
  }
"""
    )

    if okna_html and not dla_pdf:
        okno_roz = (
            "".join(okna_html)
            + '<div id="roz-okno" role="dialog" aria-label="Rozwiązanie">'
            + '<button id="roz-zamknij" type="button" aria-label="Zamknij">×</button>'
            + '<div id="roz-tresc"></div></div>'
        )
        js_roz = JS_ROZWIAZAN
    else:
        okno_roz = ""
        js_roz = ""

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


  .example-item.ma-roz {{
    cursor: pointer;
    border-radius: 6px;
    transition: background-color .12s;
  }}
  .example-item.ma-roz:hover, .example-item.ma-roz:focus-visible {{
    background-color: #fff7d6;
    outline: none;
  }}
  .example-item.ma-roz.roz-aktywny {{
    background-color: #ffefb0;
  }}
  .roz-ikona {{
    margin-left: auto;
    flex-shrink: 0;
    font-size: 14px;
    opacity: .55;
    padding: 0 4px;
  }}
  .example-item.ma-roz:hover .roz-ikona {{ opacity: 1; }}

  .roz-zrodlo {{ display: none; }}

  #roz-okno {{
    position: absolute;
    display: none;
    z-index: 50;
    width: min(520px, calc(100% - 12px));
    background: #ffffff;
    color: #111827;
    border: 2px solid #b45309;
    border-radius: 10px;
    box-shadow: 0 8px 28px rgba(17, 24, 39, .28);
    padding: 12px 16px 14px 16px;
    font-size: 16px;
    line-height: 1.4;
  }}
  #roz-okno.widoczne {{ display: block; }}
  #roz-zamknij {{
    position: absolute;
    top: 4px;
    right: 8px;
    border: none;
    background: transparent;
    font-size: 22px;
    line-height: 1;
    cursor: pointer;
    color: #6b7280;
  }}
  #roz-zamknij:hover {{ color: #111827; }}
  .roz-sekcja {{ margin-top: 8px; }}
  .roz-sekcja:first-child {{ margin-top: 0; }}
  .roz-tytul {{
    font-size: 13px;
    font-weight: 700;
    letter-spacing: .04em;
    text-transform: uppercase;
    color: #b45309;
  }}
  .roz-tekst {{ font-size: 16px; }}
  .roz-slupek {{
    font-family: 'DejaVu Sans Mono', 'Liberation Mono', Consolas, monospace;
    font-size: 17px;
    line-height: 1.3;
    margin: 6px 0 4px 0;
    white-space: pre;
    overflow-x: auto;
  }}
  .roz-podpis {{ font-size: 15px; font-style: italic; color: #374151; margin-top: 6px; }}
  .roz-linia {{ font-size: 17px; margin-top: 3px; overflow-x: auto; }}
  .roz-wynik {{
    margin-top: 10px;
    padding: 6px 10px;
    background: #ecfdf5;
    border: 1px solid #6ee7b7;
    border-radius: 6px;
  }}
  .roz-wynik .roz-tytul {{ color: #047857; }}
  @media print {{ #roz-okno {{ display: none !important; }} }}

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
    {okno_roz}
  </div>
  {js_roz}
</body>
</html>"""
