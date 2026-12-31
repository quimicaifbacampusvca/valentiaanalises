"""Valida formato, paridade, texto e geometria e cria prova comparativa."""
from pathlib import Path
import fitz

OUT = Path("output")
MM = 72 / 25.4
FONTS = {"liberation": "Liberation Serif", "noto": "Noto Serif", "pagella": "TeX Gyre Pagella"}

def body_lines(page):
    return [
        line for block in page.get_text("dict")["blocks"] if "lines" in block
        for line in block["lines"]
        if len("".join(span["text"] for span in line["spans"]).strip()) > 25
    ]

def left(page):
    return min(line["bbox"][0] for line in body_lines(page))

report = []
comparison = fitz.open()
for key, font in FONTS.items():
    fixed = fitz.open(OUT / f"{key}-fixas.pdf")
    mirror = fitz.open(OUT / f"{key}-espelhadas.pdf")
    assert len(fixed) == len(mirror) >= 3, (font, len(fixed), len(mirror))
    for n, (p, q) in enumerate(zip(fixed, mirror), 1):
        for page in (p, q):
            assert abs(page.rect.width - 140*MM) < 0.2
            assert abs(page.rect.height - 210*MM) < 0.2
            assert str(n) in page.get_text().splitlines(), (font, n, "paginação")
        assert p.get_text() == q.get_text(), (font, n, "texto diferente")
        expected = 0 if n % 2 else -5*MM
        shift = left(q) - left(p)
        assert abs(shift - expected) < 0.5, (font, n, "deslocamento", shift)
        report.append(f"{font}: página {n}, deslocamento {shift/MM:+.2f} mm")
    for name, source in (("Margens fixas", fixed), ("Margens espelhadas", mirror)):
        w, h = source[0].rect.width, source[0].rect.height
        edge, gap, top = 32, 6, 56
        page = comparison.new_page(width=2*w + 2*edge + gap, height=h + top + 32)
        page.insert_text((edge, 22), f"{font} - {name}", fontsize=15)
        page.insert_text((edge, 42), "Páginas 2 e 3 | amostra fictícia | 14 × 21 cm", fontsize=11)
        for idx in range(2):
            x = edge + idx*(w + gap)
            rect = fitz.Rect(x,top,x+w,top+h)
            page.show_pdf_page(rect, source, idx+1)
            page.draw_rect(rect, width=.5, color=(.6,.6,.6))
    fixed.close()
    mirror.close()
comparison.save(OUT/"comparativo-tipografico.pdf", garbage=4, deflate=True)
comparison.close()
(OUT/"validacao.txt").write_text("\n".join(report)+"\n", encoding="utf-8")
print("\n".join(report))
