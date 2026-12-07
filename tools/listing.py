"""Write a volume's Amazon KDP listing: the text to paste into KDP's book details page.

Usage: python3 tools/listing.py <volume dir> <output .md>

The description and keywords come from <volume>/kdp.md, written by hand:

    # Description
    The description as KDP's HTML: <p>, <b>, <i>, <ul>/<li> and a few more tags (KDP_TAGS).
    KDP allows at most 4000 characters, tags included.

    # Keywords
    seven lines, one keyword phrase each (at most 50 characters each),
    avoiding words already in the title and series name, which KDP indexes anyway

Without kdp.md, the description falls back to the back-cover text (<volume>/blurb.tex) and the
keywords are left to be written. The title, series and author fields come from main.tex.
Exits with an error if kdp.md breaks KDP's limits.
"""
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from series_metadata import subtitle
from print_layout import LAYOUT
from ean13 import check_digit


def latex_to_text(tex: str) -> str:
    """Plain text from the simple LaTeX of a blurb (emphasis, inline maths, dashes, quotes)."""
    tex = re.sub(r"(?m)%.*$", "", tex)
    tex = re.sub(r"\\(par|medskip|bigskip|smallskip)\b", "\n\n", tex)
    tex = re.sub(r"\\(emph|textit|textbf|textsc|mathrm|text)\{([^{}]*)\}", r"\2", tex)
    tex = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", tex)
    tex = tex.replace("---", "\u2014").replace("--", "\u2013").replace("``", "\u201c").replace("''", "\u201d")
    tex = tex.replace("~", " ").replace("\\,", " ").replace("\\&", "&").replace("\\ ", " ")
    symbols = {r"\log": "log", r"\pi": "\u03c0", r"\infty": "\u221e", r"\sim": "~", r"\le": "\u2264",
               r"\ge": "\u2265", r"\cdot": "\u00b7", r"\times": "\u00d7", r"\zeta": "\u03b6", r"\sqrt": "\u221a"}
    for k, v in symbols.items():
        tex = re.sub(re.escape(k) + r"(?![a-zA-Z])", v, tex)
    accents = {"H": {"o": "\u0151", "u": "\u0171"}, "'": {"e": "\u00e9", "a": "\u00e1", "o": "\u00f3", "i": "\u00ed"},
               "`": {"e": "\u00e8", "a": "\u00e0"}, '"': {"o": "\u00f6", "u": "\u00fc", "a": "\u00e4"},
               "^": {"e": "\u00ea", "o": "\u00f4"}, "c": {"c": "\u00e7"}}
    tex = re.sub(r"\\([H'`\"^c])\{?\\?([a-zA-Z])\}?",
                 lambda m: accents.get(m.group(1), {}).get(m.group(2), m.group(2)), tex)
    sup = str.maketrans("0123456789n+-", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079\u207f\u207a\u207b")
    tex = re.sub(r"\^\{([0-9n+-]+)\}|\^([0-9n])", lambda m: (m.group(1) or m.group(2)).translate(sup), tex)
    tex = re.sub(r"\\[a-zA-Z]+\*?", "", tex)
    tex = tex.replace("$", "").replace("{", "").replace("}", "").replace("^", "")
    paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", tex)]
    return "\n\n".join(p for p in paragraphs if p)


AUTHOR = "Elias Sorel"


def author_bio() -> str:
    """Plain text of common/about-the-author.tex, for the Amazon Author Central biography."""
    tex = (Path(__file__).resolve().parent.parent / "common" / "about-the-author.tex").read_text(encoding="utf-8")
    body = tex.split("\\noindent", 1)[-1].replace("\\(", "").replace("\\)", "")
    return latex_to_text(body)


# Tags KDP accepts in a book description (KDP help, "Book description"); the 4000-character limit counts them.
KDP_TAGS = {"p", "br", "b", "strong", "i", "em", "u", "ul", "ol", "li", "h4", "h5", "h6", "sup", "sub"}
VOID_TAGS = {"br"}
# Words KDP's metadata guidelines reject in a description or keyword: sales claims and promotions.
PROHIBITED = re.compile(r"\b(best[- ]?sell\w*|free (?:download|gift|bonus|copy|book|e-?book|trial)|kindle unlimited|on sale|discount\w*|#1)\b", re.IGNORECASE)


class _Tags(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.problems, self.stack, self.text = [], [], []

    def handle_starttag(self, tag, attrs):
        if tag not in KDP_TAGS:
            self.problems.append(f"tag <{tag}> is not allowed by KDP")
        if attrs:
            self.problems.append(f"tag <{tag}> has attributes; KDP ignores them")
        if tag not in VOID_TAGS:
            self.stack.append(tag)
        if tag in {"p", "ul", "ol", "h4", "h5", "h6"} and self.text and not self.text[-1].endswith("\n"):
            self.text.append("\n\n")
        if tag == "li":
            self.text.append("\n\u2022 ")
        if tag == "br":
            self.text.append("\n")

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if not self.stack or self.stack[-1] != tag:
            self.problems.append(f"</{tag}> does not close the open tag")
        else:
            self.stack.pop()
        if tag in {"p", "ul", "ol", "h4", "h5", "h6"}:
            self.text.append("\n\n")

    def handle_data(self, data):
        self.text.append(re.sub(r"\s+", " ", data))


def check_description(description: str) -> list:
    """KDP problems in an HTML description: length, tags, leftover Markdown or LaTeX, sales words."""
    parser = _Tags()
    parser.feed(description)
    parser.close()
    problems = list(parser.problems)
    if parser.stack:
        problems.append("unclosed tags: " + ", ".join(parser.stack))
    if len(description) > 4000:
        problems.append(f"description has {len(description)} characters (KDP allows 4000)")
    if re.search(r"\*\*|(?<![\w*])\*\w|\\[A-Za-z(\[]", description):
        problems.append("description has Markdown or LaTeX markup, which KDP shows literally")
    if PROHIBITED.search(description):
        problems.append(f"description uses a prohibited word: {PROHIBITED.search(description).group(0)!r}")
    return problems


def description_text(description: str) -> str:
    """Plain text of an HTML description: paragraphs and bullet points, for a plain-text box."""
    parser = _Tags()
    parser.feed(description)
    parser.close()
    text = unescape("".join(parser.text))
    lines = [" ".join(line.split()) for line in text.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def check_keywords(keywords: list) -> list:
    problems = []
    if len(keywords) > 7:
        problems.append(f"{len(keywords)} keywords (KDP allows 7)")
    problems += [f"keyword over 50 characters: {k!r}" for k in keywords if len(k) > 50]
    problems += [f"keyword uses a prohibited word: {k!r}" for k in keywords if PROHIBITED.search(k)]
    problems += [f"keyword has quotation marks: {k!r}" for k in keywords if re.search("[\"\u201c\u201d]", k)]
    return problems


def sections(md: str) -> dict:
    parts = re.split(r"(?m)^#\s+(.+?)\s*$", md)
    return {parts[i].strip().lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}


def fields(volume_dir) -> dict:
    """Every KDP form field of a volume, checked against KDP's limits (SystemExit if one is broken)."""
    volume = Path(volume_dir)
    main_source = (volume / "main.tex").read_text(encoding="utf-8")
    title_line = re.search(r"^% epub-title: (.*)$", main_source, re.M).group(1)
    assigned = re.search(r"^\\renewcommand\{\\bookisbnprint\}\{([^{}]*)\}",
                         main_source, re.M)
    isbn = assigned.group(1).replace('-', '').replace(' ', '') if assigned else ''
    if isbn and (len(isbn) != 13 or not isbn.isdigit()
                 or not isbn.startswith(('978', '979'))
                 or check_digit(isbn[:12]) != int(isbn[-1])):
        sys.exit(f"{volume / 'main.tex'}: invalid paperback ISBN-13: {isbn}")
    series, _, book = title_line.partition(". ")
    number, _, title = book.partition(": ")
    number = number.replace("Volume ", "")
    kdp = volume / "kdp.md"
    if kdp.exists():
        s = sections(kdp.read_text(encoding="utf-8"))
        description = s.get("description", "")
        keywords = [k.strip(" -*\t") for k in s.get("keywords", "").splitlines() if k.strip(" -*\t")]
        keywords = [re.sub(r"^\d+[.)]\s*", "", k) for k in keywords]
        problems = check_description(description) + check_keywords(keywords)
        if problems:
            sys.exit(f"{kdp}: " + "; ".join(problems))
        source = "kdp.md"
    else:
        blurb = volume / "blurb.tex"
        text = latex_to_text(blurb.read_text(encoding="utf-8")) if blurb.exists() else ""
        description = "".join(f"<p>{p}</p>" for p in text.split("\n\n") if p)
        keywords = []
        source = "blurb.tex (no kdp.md yet)"
    return {"series": series, "number": number, "title": title, "book_title": f"Volume {number}: {title}",
            "subtitle": subtitle(number), "author": AUTHOR, "isbn": isbn, "description": description,
            "description_text": description_text(description), "keywords": keywords, "source": source}


def main(volume_dir: str, out: str) -> None:
    f = fields(volume_dir)
    series, number, title, isbn, source = f["series"], f["number"], f["title"], f["isbn"], f["source"]
    description, keywords = f["description"], f["keywords"]
    lines = [f"# KDP listing: {series}, Volume {number}: {title}", "",
             "Paste these fields into KDP (Kindle eBook and Paperback details). "
             f"Description and keywords from {source}.", "",
             "| Field | Value |", "|---|---|",
             f"| Language | English |",
             f"| Book title | Volume {number}: {title} |",
             f"| Subtitle | {subtitle(number)} |",
             f"| Series | {series} (volume: {number}) |",
             "| Edition number | 1 |",
             *([f"| Paperback ISBN | {isbn} |"] if isbn else []),
             f"| Paperback trim | {LAYOUT['trim_width_in']} x {LAYOUT['trim_height_in']} in |",
             "| Paperback interior | Premium color ink, white paper, Bleed (PDF only) |",
             f"| Author | {AUTHOR} |",
             "| Publishing rights | I own the copyright and I hold the necessary publishing rights |",
             "| Primary audience | Adults; no sexually explicit content |",
             "| AI-generated content | Yes: text and images (covers), AI-generated, then reviewed |",
             "",
             f"## Description ({len(description)} of 4000 characters, HTML tags included)", "",
             "Paste this HTML into KDP's description box after switching the editor to Source (HTML) view.", "",
             description or "(to be written)", "",
             "Plain text of the same description, for a box that takes no formatting:", "",
             f["description_text"], "",
             "## Keywords (one per KDP box, at most 50 characters each)", ""]
    lines += [f"{i}. {k}" for i, k in enumerate(keywords, 1)] or ["(to be written in <volume>/kdp.md)"]
    lines += ["", "## About the author (Amazon Author Central biography)", "", author_bio()]
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
