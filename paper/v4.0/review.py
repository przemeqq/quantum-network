"""Assemble the two reading selections from Paper I and its typeset supplements."""
from pathlib import Path

import pymupdf as pdf


def assemble(folder, five):
    def tr(en, pl):
        return pl if folder.name == "pl" else en

    pdf_root = f"https://github.com/przemeqq/quantum-network/blob/v4.0/paper/v4.0/{folder.name}/"
    title = (tr("Pentagons", "Pięciokąty") if five else
             tr("Odd cycles of length at least seven", "Cykle nieparzyste długości co najmniej 7"))
    chapters = [
        ("I", "cycles", tr("Theorem 1 and the proof of Lemma 3", "Twierdzenie 1 i dowód lematu 3")),
        ("A", "decompositions", tr("One obstruction", "Jedna przeszkoda")),
    ]
    if five:
        chapters.extend([
            ("C", "pentagons", tr("Configurations and exclusions", "Konfiguracje i wykluczenia")),
            ("D", "packing", tr("Fractional packings", "Pakowania ułamkowe") + "   §§ 1–3, 6–9"),
            ("F", "pairs", tr("Pairs, triples and equality", "Pary, trójki i przypadki równości")),
            ("G", "polygons", tr("The two-row inequality", "Nierówność dwóch wierszy") + "   §§ 1–2"),
        ])
    else:
        chapters.extend([
            ("B", "long-cycles", tr("Odd rims and paths", "Nieparzyste obręcze i ścieżki")),
            ("D", "packing", tr("Fractional packings", "Pakowania ułamkowe") + "   §§ 1–5, 8–9"),
        ])
    out = pdf.open()
    out.new_page(width=595, height=842)
    outline, offsets, links, index = [], {}, [], []
    for code, stem, heading in chapters:
        name = stem + ".pdf"
        with pdf.open(folder / name) as src:
            toc = src.get_toc()
            starts = [p - 1 for level, _, p in toc if level == 1]
            spans = [(0, len(src))]
            if stem == "packing":
                assert len(starts) == 9
                spans = [(0, starts[3]), (starts[5], len(src))] if five else [
                    (0, starts[5]), (starts[7], len(src))]
            if stem == "polygons":
                spans = [(0, starts[2])]
            index.append((code, heading, len(out)))
            outline.append([1, f"{code}   {heading}", len(out) + 1])
            for start, end in spans:
                for p in range(start, end):
                    offsets[name, p] = len(out) + p - start
                    links.extend((name, p, link) for link in src[p].get_links())
                out.insert_pdf(src, from_page=start, to_page=end - 1, links=False)
            outline.extend([level + 1, text, offsets[name, p - 1] + 1]
                           for level, text, p in toc if (name, p - 1) in offsets)

    # Convert cross-references to local jumps where the target is present.
    for name, p, link in links:
        target = link.get("file", name), link.get("page", -1)
        uri = link.get("uri", "")
        if uri.startswith(pdf_root):
            target = uri.removeprefix(pdf_root), 0
        if target in offsets:
            link = {"kind": pdf.LINK_GOTO, "page": offsets[target],
                    "from": link["from"], "to": link.get("to", pdf.Point(0, 0))}
        elif link["kind"] in (pdf.LINK_GOTO, pdf.LINK_NAMED):
            page_number = f"#page={target[1] + 1}" if target[1] >= 0 else ""
            link = {"kind": pdf.LINK_URI, "uri": f"{pdf_root}{name}{page_number}",
                    "from": link["from"]}
        out[offsets[name, p]].insert_link(link)

    page = out[0]
    navy, teal = (0.08, 0.20, 0.30), (0, 0.42, 0.44)
    for font in ["helv", "hebo", "tibo", "tiro"]:
        page.insert_font(fontname="f" + font, fontbuffer=pdf.Font(font).buffer)

    def line(x, y, text, size=13, font="tiro", color=navy):
        assert x + pdf.Font(font).text_length(text, fontsize=size) < 550
        page.insert_text((x, y), text, fontsize=size, fontname="f" + font, color=color)

    heading = tr("PAPER I     /     SELECTED PAGES", "PRACA I     /     WYBRANE STRONY")
    line(60, 78, heading, 10, "hebo", teal)
    line(60, 137, title, 26, "tibo")
    line(60, 169, "Przemysław Lepiarz", 14)
    line(60, 230, tr("Read the matching case of Theorem 1, then follow Lemma 3 to the supplements.",
                     "Zacznij od właściwego przypadku twierdzenia 1. Lemat 3 prowadzi do dodatków."))
    line(60, 251, tr("For dense packings, check the separate pair and triple estimates in F.",
                     "Dla gęstych pakowań sprawdź osobne oszacowania par i trójek w dodatku F.")
         if five else tr("Check lengths from nine in D §4 and heptagons in D §5.",
                         "Długości od dziewięciu sprawdź w D §4, a siedmiokąty w D §5."))
    for i, (code, text, dest) in enumerate(index):
        y = 321 + i * 49
        page.draw_line((60, y - 28), (535, y - 28), color=(0.80, 0.85, 0.86), width=0.6)
        line(60, y, code, 12, "hebo", teal)
        line(98, y, text, 14)
        line(504, y, str(dest + 1), 12, "helv", teal)
        page.insert_link({"kind": pdf.LINK_GOTO, "page": dest, "from": pdf.Rect(60, y-27, 535, y+16)})
    line(60, 702, tr("The numbers above are PDF pages. Printed pages retain their original numbering.",
                     "Spis podaje strony pliku PDF. Na stronach zachowano numerację z oryginałów."), 12)
    line(60, 721, tr("Links to omitted pages open the original files in the repository.",
                     "Odsyłacze do pominiętych stron otwierają pełne pliki w repozytorium."), 12)
    line(60, 778, tr("PREPRINT V1     /     REPOSITORY RELEASE V4.0     /     DECEMBER 2026",
                     "PREPRINT V1     /     WYDANIE REPOZYTORIUM V4.0     /     GRUDZIEŃ 2026"), 9, "hebo", teal)
    out.set_metadata({"author": "Przemysław Lepiarz", "title": heading + " · " + title})
    out.set_toc(outline)
    target = folder / ("review-five.pdf" if five else "review-long.pdf")
    out.save(target, garbage=3, deflate=True)
    print(target.name, len(out), "pages")
    out.close()


if __name__ == "__main__":
    for language in ("en", "pl"):
        for pentagons in (False, True):
            assemble(Path(__file__).parent / language, pentagons)
