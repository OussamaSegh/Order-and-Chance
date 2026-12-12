"""Flatten a volume's LaTeX for pandoc's EPUB conversion.

Inlines \\input files (swapping the PDF preamble for common/epub-preamble.tex)
and turns the optional arguments of the exercise and
reminder boxes (which pandoc drops) into markers that tools/epub.lua reads.
"""
import json
import re
import sys
from pathlib import Path


def inline(path: Path, root: Path | None = None) -> str:
    # XeTeX resolves \\input from the book directory. A chapter that inputs a
    # sibling via that book-relative path is resolved from the book root when
    # the path is not next to the file that contains the command.
    root = path.parent if root is None else root
    text = path.read_text(encoding="utf-8")

    def repl(m):
        target = path.parent / m.group(1)
        if target.suffix != ".tex":
            target = target.with_suffix(".tex")
        if not target.exists():
            alt = root / m.group(1)
            if alt.suffix != ".tex":
                alt = alt.with_suffix(".tex")
            if alt.exists():
                target = alt
        if target.name == "preamble.tex":
            target = target.with_name("epub-preamble.tex")
        if target.name == "figure-packages.tex":
            return ""
        # A file whose first line is "% pdf-only" (PDF layout tweaks) is left out of the EPUB.
        if target.read_text(encoding="utf-8").startswith("% pdf-only"):
            return ""
        return inline(target, root)

    return re.sub(r"\\input\{([^}]*)\}", repl, text)


COMMON = Path(__file__).resolve().parent.parent / "common"


def book_settings(main_tex: Path) -> dict:
    """The \\book... settings of common/frontmatter.tex, with a volume's \\renewcommand overrides."""
    pattern = r"\\(?:re)?newcommand\{\\(book\w+|seriesname)\}\{((?:[^{}]|\{[^{}]*\})*)\}"
    settings = dict(re.findall(pattern, (COMMON / "frontmatter.tex").read_text(encoding="utf-8")))
    settings.update(re.findall(pattern, main_tex.read_text(encoding="utf-8")))
    return {k: " ".join(v.replace("\\textcopyright\\ ", "\u00a9 ").replace("\\&", "&").split())
            for k, v in settings.items()}


def cover_credit(main_tex: Path) -> str:
    title = re.search(r"^% epub-title: (.*)$", main_tex.read_text(encoding="utf-8"), re.M)
    number = re.search(r"Volume ([0-9A-Z]+):", title.group(1)).group(1) if title else ""
    notes = json.loads((COMMON / "cover-notes.json").read_text(encoding="utf-8"))
    return notes.get(number, {}).get("credit", "")


def copyright_section(main_tex: Path) -> str:
    b = book_settings(main_tex)
    title = re.search(r"^% epub-title: (.*)$", main_tex.read_text(encoding="utf-8"), re.M)
    isbn = "ISBN (eBook): " + b["bookisbnebook"] + "\n\n" if b.get("bookisbnebook") else ""
    credit = cover_credit(main_tex)
    return ("\\chapter*{Copyright}\n" + (r"\emph{" + title.group(1) + "}\n\n" if title else "")
            + b["bookcopyright"] + "\n\n" + b["booklicence"] + "\n\n"
            + b["bookedition"] + ". " + b["bookpublisher"] + ".\n\n" + isbn
            + (credit + "\n\n" if credit else ""))


def parts(text: str) -> str:
    """Turn \\part{...} into an ocpart block that tools/epub.lua makes a part page.

    Pandoc would otherwise make each part the top level of the book: every chapter of a
    volume with parts would land on its part's page, numbered as a section of it.
    """
    out, i = [], 0
    for m in re.finditer(r"\\part(\*?)\s*(?:\[[^\]]*\])?\s*\{", text):
        if m.start() < i:
            continue
        depth, k = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(text[k], 0)
            k += 1
        env = "ocpartstar" if m.group(1) else "ocpart"
        out.append(text[i:m.start()] + "\\begin{" + env + "}" + text[m.end():k - 1] + "\\end{" + env + "}")
        i = k
    return "".join(out) + text[i:]


def opener_markers(text: str, main_tex: Path, figdir: Path) -> str:
    """Give tools/epub.lua the chapter openers' volume line and motif (design 5e)."""
    title = re.search(r"^% epub-title: .*?Volume ([0-9A-Z]+): (.*)$", main_tex.read_text(encoding="utf-8"), re.M)
    markers = ""
    if title:
        markers += "\\begin{ocvolume}Volume " + title.group(1) + " · " + title.group(2) + "\\end{ocvolume}\n"
    motif = figdir.resolve() / "opener-motif.png"
    if motif.is_file():
        markers += "\\begin{ocmotif}\\includegraphics{" + str(motif) + "}\\end{ocmotif}\n"
    if markers:
        text = text.replace("\\begin{document}", "\\begin{document}\n" + markers, 1)
    return parts(text)


def preserve_graphics_alt(text: str) -> str:
    """Carry an includegraphics alt through Pandoc 3.1.3.

    That reader drops the alt key and writes the placeholder caption
    ``image``. The EPUB filter already copies an ocimagealt description
    onto the picture, which is how photographs keep their text.
    """
    parts = re.split(r'(\\begin\{ocimagealt\}.*?\\end\{ocimagealt\})', text, flags=re.S)

    def wrap(match):
        alt = match.group(1)
        return ('\\begin{ocimagealt}' + alt + '\n\n' + match.group(0)
                + '\n\\end{ocimagealt}\n')

    out = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            out.append(part)
        else:
            out.append(re.sub(
                r'\\includegraphics\[[^\]]*alt=\{([^}]*)\}[^\]]*\]\{[^}]*\}',
                wrap, part))
    return ''.join(out)


def replace_described_figures(text: str, figdir: Path) -> str:
    """Turn ``\\figalt{name}{sentence}`` into an EPUB description plus the plate.

    A plate that is not inside a ``figure`` caption otherwise reaches Pandoc
    with the placeholder alt text ``image``.
    """
    def described(match: re.Match) -> str:
        svg = str(Path(figdir).resolve() / (match.group(1) + ".svg"))
        return ("\\begin{ocimagealt}" + match.group(2) + "\n\n"
                + "\\includegraphics{" + svg + "}\n\\end{ocimagealt}")

    return re.sub(
        r"\\figalt\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}",
        described,
        text,
    )


def main(src: str, dst: str, figdir: str) -> None:
    text = inline(Path(src))
    # PDF-only problem styling (\renewtcolorbox) is not for pandoc. The exname
    # marker outside this block still switches the EPUB label from that point.
    text = re.sub(r"(?s)\n?% begin pdf problem style\n.*?% end pdf problem style\n", "\n", text)
    # Pandoc drops \appendix; preserve the transition for the numbering filter.
    text = text.replace(r"\appendix", r"\begin{ocappendices}Appendices\end{ocappendices}")
    # Pandoc ignores the book's chapter-counter reset (Volume 0 starts at zero).
    # Preserve it for the same numbering pass that handles appendices.
    text = re.sub(r"\\setcounter\{chapter\}\{(-?\d+)\}",
                  r"\\begin{occhaptercounter}\1\\end{occhaptercounter}", text)
    text = text.replace("\\maketitle\n", copyright_section(Path(src)), 1)
    text = opener_markers(text, Path(src), Path(figdir))
    # A book may rename its exercises ("% exercise-name: Problem" in main.tex); tools/epub.lua reads the marker.
    name = re.search(r"^% exercise-name: (\w+)", text, re.M)
    if name:
        text = text.replace("\\begin{document}", "\\begin{document}\n\\begin{exname}" + name.group(1) + "\\end{exname}", 1)
    # Figures: pandoc embeds this SVG. tools/epub_fix.py then replaces it with a
    # full-width PNG, because Kindle sizes an SVG from its viewBox. The online
    # reader still uses the SVG. \figalt carries a sentence for the plate's
    # alt text; Pandoc would otherwise write the placeholder "image".
    text = replace_described_figures(text, Path(figdir))
    text = re.sub(r"\\fig\{([^}]*)\}",
                  lambda m: r"\includegraphics{" + str(Path(figdir).resolve() / (m.group(1) + ".svg")) + "}", text)
    # Portraits (\\portrait{file}{credit}, \\portraits{f1}{c1}{f2}{c2} of volume0's main.tex): the EPUB
    # shows the JPEG with its credit below, as a plain paragraph so that the figures keep their numbers.
    photodir = Path(src).resolve().parent / "photos"

    def portraits(text):
        out, i = [], 0
        while True:
            m = re.search(r"\\(?:portraits?|photograph)\{", text[i:])
            if not m:
                return "".join(out) + text[i:]
            out.append(text[i:i + m.start()])
            j = i + m.end() - 1
            args = []
            while text[j] == "{":
                depth, k = 0, j
                while True:
                    depth += {"{": 1, "}": -1}.get(text[k], 0)
                    k += 1
                    if depth == 0:
                        break
                args.append(text[j + 1:k - 1])
                j = k
            if m.group().startswith("\\photograph"):
                entries = [(args[0], args[1], args[2])]
            else:
                entries = []
                for name, credit in zip(args[::2], args[1::2]):
                    subject = credit.split(".", 1)[0].strip().replace("--", "–")
                    entries.append((name, "Portrait of " + subject + ".", credit))
            for name, alternative, credit in entries:
                # Older Pandoc releases ignore includegraphics' alt option.
                # Carry the description separately for the shared Lua filter;
                # newer readers also retain the ordinary alt option.
                out.append("\n\\begin{ocimagealt}" + alternative + "\n\n"
                           + "\\includegraphics[width=0.45\\textwidth,alt={" + alternative + "}]{" + str(photodir / (name + ".jpg"))
                           + "}\\\\ {\\small " + credit + "}\n\\end{ocimagealt}\n\n")
            i = j

    text = portraits(text)
    # Small-screen line breaks of the PDF (common/preamble.tex) mean nothing in an EPUB.
    # PDF index pages are \pageref values. Pandoc has no aux file, so the EPUB
    # keeps the theorem numbers and drops the page command.
    text = re.sub(
        r"\\newcommand\{\\ocindexpage\}\[1\]\{, p\.~\\(?:pageref|csname pageref\\endcsname)\{#1\}\}\n?",
        "", text)
    text = re.sub(r"\\ocindexpage\{[^{}]*\}", "", text)
    # In-text page references ("the example on page~\pageref{x}") have no page
    # in an EPUB: link the noun before them instead.
    text = re.sub(r"(\w+) on page~\\pageref\{([^{}]+)\}", r"\\hyperref[\2]{\1}", text)
    # A running-head mark between \chapter and its \label detaches the label
    # from the heading in Pandoc. The EPUB has no running heads.
    text = re.sub(r"\\chaptermark\{[^{}]*\}", "", text)
    # Any other page reference becomes a short link.
    text = re.sub(r" on page~\\pageref\{([^{}]+)\}", r" (\\hyperref[\1]{see it})", text)
    # Pandoc keeps one of two adjacent labels (the first on a heading, the last
    # in a figure), and a reference to the other prints as [label]. Keep the
    # first label and point every reference to the second at it.
    pairs = re.findall(r"\\label\{([^{}]+)\}\s*\\label\{([^{}]+)\}", text)
    text = re.sub(r"(\\label\{[^{}]+\})\s*\\label\{[^{}]+\}", r"\1", text)
    for first, second in pairs:
        text = re.sub(r"(\\(?:ref|eqref|pageref|hyperref)(?:\{|\[))" + re.escape(second) + r"(?=[}\]])",
                      lambda m, first=first: m.group(1) + first, text)
    # Dotless i with a diaeresis becomes the precomposed letter, which every
    # e-reader font has: Vorono\"{\i} -> Voronoï.
    text = re.sub(r'\\"\s*(?:\{\\i\}|\\i(?![A-Za-z])\s*)', "ï", text)
    text = re.sub(r"\\qq(?![a-z])", r"\\qquad ", text)
    text = re.sub(r"\\eqbr(?![a-z])", "", text)
    # The EPUB cover is set by pandoc's --epub-cover-image instead.
    text = text.replace("\\makecover\n", "")
    text = re.sub(r"\\begin\{(exercise|reminder)\}\[([^\]]*)\]",
                  r"\\begin{\1}\\textbf{OPTARG:\2}", text)
    # texmath (pandoc's math converter) does not know \bigl/\Bigl sizes.
    text = re.sub(r"\\[Bb]ig(g?)l(?![a-z])", r"\\left", text)
    text = re.sub(r"\\[Bb]ig(g?)r(?![a-z])", r"\\right", text)
    text = re.sub(r"\\[dt]binom(?![a-z])", r"\\binom", text)
    text = re.sub(r"\\cfrac(?![a-z])", r"\\dfrac", text)
    # Plain text inside mathematics: texmath supports \text, but not TeX's
    # lower-level \hbox (otherwise entire formulas silently fall back to source).
    text = re.sub(r"\\hbox(?=\{)", r"\\text", text)
    text = re.sub(r"\\(begin|end)\{psmallmatrix\}", r"\\\1{pmatrix}", text)
    # enumitem labels -> enumerate-package style, which pandoc understands
    text = text.replace(r"[label=(\alph*)]", "[(a)]").replace(r"[label=(\roman*)]", "[(i)]")
    text = preserve_graphics_alt(text)
    Path(dst).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--rights":
        b = book_settings(Path(sys.argv[2]))
        print(b["bookcopyright"] + ". " + b["booklicence"])
    else:
        main(sys.argv[1], sys.argv[2], sys.argv[3])
