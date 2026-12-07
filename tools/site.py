"""Build the download page published on GitHub Pages.

Usage: python3 tools/site.py <dist dir> <output dir>
Copies each standard 7 x 10 reading PDF and EPUB with readable filenames into the
output directory, the online reader dist/html/<volume>/ into read/<volume>/, and writes index.html.
Each volume's card also links its Amazon KDP files from dist/kdp/: the Kindle cover, the paperback
cover, print interior and listing. The download PDF includes its front cover.
kdp.html lists every KDP form field of every volume (title, subtitle, series, author, description,
the seven keywords), each with its own copy button, read from <volume>/kdp.md by tools/listing.py.
"""
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from series_metadata import part_of, subtitle
from print_layout import LAYOUT
from book_outputs import clean
from legacy_urls import OLD_PREFIX, OLD_STEMS, redirect_html
from public_names import filename
from urllib.parse import quote
import listing

PRINT_TRIM = f"{LAYOUT['trim_width_in']} × {LAYOUT['trim_height_in']} in"

ROOT = Path(__file__).resolve().parent.parent

PAGE = (Path(__file__).with_name("site-template.html").read_text(encoding="utf-8")
        .replace("{", "{{").replace("}", "}}"))
for field in ("volumes", "count", "repo", "date", "commit", "trim"):
    PAGE = PAGE.replace("{{" + field + "}}", "{" + field + "}")

CARD = """<article class="volume" data-collection="{collection}" data-part="{part}" data-search="{search}">{cover}
<div class="info"><p class="eyebrow">{collection_label}</p><h3>{title}</h3><p class="volume-subtitle">{subtitle}</p><p class="meta">{size} · {trim} PDF with cover</p></div>
{note}<div class="links"><a class="primary" href="{pdf}" download>PDF with cover</a>{print_pdf}{read}{epub}</div>{kdp}</article>"""

# Amazon KDP files made by build.sh in dist/kdp/: (suffix, label, tooltip).
KDP = [("ebook", "Kindle cover", "Front cover, 1792 x 2560 JPEG, for a Kindle eBook"),
       ("wrap", "Paperback cover", f"Back, spine and front with bleed, for a {PRINT_TRIM} paperback"),
       ("listing", "Description and keywords", "Title fields, description and keywords for the KDP form")]


KDP_PAGE = Path(__file__).with_name("kdp-fields-template.html").read_text(encoding="utf-8")


def kdp_field(uid: str, label: str, value: str, display: str = "", note: str = "", buttons=None) -> str:
    """One row of kdp.html: a label, the value as shown, and copy buttons reading hidden sources."""
    sources = f'<textarea class="source" id="{uid}" readonly aria-hidden="true" tabindex="-1">{html.escape(value)}</textarea>'
    buttons = buttons or [f'<button type="button" data-source="{uid}">Copy</button>']
    note = f'<span class="count">{note}</span>' if note else ""
    return (f'<div class="field"><div class="label">{html.escape(label)}{note}</div>'
            f'<div class="value">{display or html.escape(value)}</div><div class="copies">{"".join(buttons)}{sources}</div></div>')


def kdp_section(volume: str) -> tuple:
    """The fields of one volume for kdp.html, and its table-of-contents link."""
    f = listing.fields(ROOT / volume)
    n = f["number"]
    uid = f"v{n}"
    rows = [kdp_field(f"{uid}-title", "Book title", f["book_title"]),
            kdp_field(f"{uid}-subtitle", "Subtitle", f["subtitle"]),
            kdp_field(f"{uid}-series", "Series", f["series"]),
            kdp_field(f"{uid}-number", "Series number", n),
            kdp_field(f"{uid}-author", "Author", f["author"])]
    desc = f["description"]
    plain_id, html_id = f"{uid}-description-text", f"{uid}-description"
    rows.append(
        f'<div class="field"><div class="label">Description<span class="count">{len(desc)} of 4000 characters, tags included</span></div>'
        f'<div class="value description">{desc}</div><div class="copies">'
        f'<button type="button" data-source="{html_id}" data-plain="{plain_id}" data-mode="rich" title="Paste into KDP\'s normal editor">Copy formatted</button>'
        f'<button type="button" data-source="{html_id}" title="Paste into KDP\'s Source (HTML) view">Copy HTML</button>'
        f'<button type="button" data-source="{plain_id}" title="Paragraphs and bullets without formatting">Copy plain text</button>'
        f'<textarea class="source" id="{html_id}" readonly aria-hidden="true" tabindex="-1">{html.escape(desc)}</textarea>'
        f'<textarea class="source" id="{plain_id}" readonly aria-hidden="true" tabindex="-1">{html.escape(f["description_text"])}</textarea>'
        '</div></div>')
    for i, keyword in enumerate(f["keywords"], 1):
        rows.append(kdp_field(f"{uid}-keyword{i}", f"Keyword {i}", keyword, note=f"{len(keyword)} of 50 characters"))
    if f["isbn"]:
        rows.append(kdp_field(f"{uid}-isbn", "Paperback ISBN", f["isbn"]))
    heading = f'Volume {html.escape(n)}: {html.escape(f["title"])}'
    section = f'<section class="book" id="volume-{html.escape(n)}" aria-labelledby="{uid}-heading"><h2 id="{uid}-heading">{heading}</h2>{"".join(rows)}</section>'
    return section, f'<a href="#volume-{html.escape(n)}">{html.escape(n)}. {html.escape(f["title"])}</a>'


def write_kdp_page(out_dir: Path, volumes: list, date: str, commit: str) -> None:
    sections, toc = zip(*(kdp_section(v) for v in volumes)) if volumes else ((), ())
    page = (KDP_PAGE.replace("{toc}", "".join(toc)).replace("{sections}", "\n".join(sections))
            .replace("{date}", date).replace("{commit}", commit))
    (out_dir / "kdp.html").write_text(page, encoding="utf-8")


def write_reader_redirects(read_root: Path, new_stem: str) -> None:
    """Mirror each new reader page at the published URL that used the old stem."""
    old_stem = next((old for old, new in OLD_STEMS.items() if new == new_stem), None)
    new_root = read_root / new_stem
    if old_stem is None or not (new_root / "index.html").is_file():
        return
    old_root = read_root / old_stem
    for page in new_root.rglob("*.html"):
        rel = page.relative_to(new_root)
        dest = old_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        target = "../" * len(rel.parts) + f"{new_stem}/{rel.as_posix()}"
        dest.write_text(redirect_html(target), encoding="utf-8")


def write_part_redirects(reader_dir: Path) -> None:
    """Keep the former one-page-per-part reader URLs ("1-divisibility.html") working.

    The reader used to put a whole part on one page, numbered in auto-numbered volumes;
    it now has one page per chapter and a short page per part ("part-divisibility.html").
    """
    index = reader_dir / "index.html"
    if not index.is_file():
        return
    parts = []
    for name in re.findall(r'href="([^"#/]+\.html)', index.read_text(encoding="utf-8")):
        page = reader_dir / name
        if name not in parts and page.is_file() and 'class="oc-part' in page.read_text(encoding="utf-8"):
            parts.append(name)
    for number, name in enumerate(parts, 1):
        bare = name.removeprefix("part-")
        for old in (reader_dir / f"{number}-{bare}", reader_dir / bare):
            if not old.exists():
                old.write_text(redirect_html(name), encoding="utf-8")


def volume_order(pdf: Path):
    """Main sequence by number, followed by the problem book."""
    m = re.match(r"volume([A-Z]?)(\d+)", pdf.stem)
    return (1 if m and m.group(1) == "P" else 0, int(m.group(2)) if m else 0)


def main(dist: str, out: str) -> None:
    dist_dir, out_dir = Path(dist), Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    assets = Path(__file__).resolve().parent / "assets"
    shutil.copytree(assets / "fonts", out_dir / "fonts", dirs_exist_ok=True)
    # The interior faces of design 5e (docs/design/interior.md), self-hosted as WOFF2.
    for name in ("EBGaramond-Regular", "EBGaramond-Italic", "FiraSans-Book", "FiraSans-Medium",
                 "FiraSans-SemiBold", "FiraSans-SemiBoldItalic",
                 "CormorantGaramond-SemiBold", "CormorantGaramond-SemiBoldItalic"):
        shutil.copy2(assets.parent.parent / "common/fonts" / f"{name}.woff2", out_dir / "fonts" / f"{name}.woff2")
    shutil.copy2(assets / "approved-charcoal-paper.png", out_dir / "paper.png")
    clean(out_dir)
    for pattern in ["Volume *", "Problem Book *", "volume*", OLD_PREFIX + "*"]:
        for path in out_dir.glob(pattern):
            if path.is_file():
                path.unlink()
    current = {p.parent.name for p in ROOT.glob("volume*/main.tex")}
    read_root = out_dir / "read"
    for path in list(read_root.glob("volume*")) + list(read_root.glob(OLD_PREFIX + "*")):
        if path.is_dir() and path.name not in current:
            shutil.rmtree(path)
    cards = []
    kdp_volumes = []
    current_part = None
    for source in sorted(ROOT.glob("volume*/main.tex"), key=lambda p: volume_order(p.parent)):
        volume = source.parent.name
        pdf = dist_dir / filename(volume, "pdf", ROOT)
        if not pdf.exists():
            continue
        if not (ROOT / volume / "main.tex").is_file():
            continue
        epub = pdf.with_suffix(".epub")
        main_tex = ROOT / volume / "main.tex"
        title = volume
        if main_tex.exists():
            m = re.search(r"^% epub-title: (.*)$", main_tex.read_text(encoding="utf-8"), re.M)
            if m:
                title = m.group(1)
        series, _, rest = title.partition(". ")
        number_match = re.search(r"Volume ([0-9]+):", title)
        number = number_match.group(1) if number_match else ""
        try:
            part = part_of(number) if number else {"roman": "", "name": ""}
        except KeyError:
            part = {"roman": "", "name": ""}
        if part["roman"] and part["roman"] != current_part:
            current_part = part["roman"]
            cards.append(
                f'<h3 class="series-part" data-part="{html.escape(part["roman"])}">'
                f'Part {html.escape(part["roman"])} · {html.escape(part["name"])}</h3>')
        shutil.copy(pdf, out_dir / pdf.name)
        if epub.exists():
            shutil.copy(epub, out_dir / epub.name)
        read = ""
        reader = dist_dir / "html" / volume
        if (reader / "index.html").exists():
            shutil.copytree(reader, out_dir / "read" / volume, dirs_exist_ok=True)
            write_part_redirects(out_dir / "read" / volume)
            write_reader_redirects(out_dir / "read", volume)
            read = f'<a class="read" href="read/{volume}/" title="Read in the browser, one page per chapter">Read online</a>'
        print_pdf = ""
        print_file = dist_dir / "kdp" / filename(volume, "print", ROOT)
        if print_file.exists():
            shutil.copy(print_file, out_dir / print_file.name)
            print_pdf = f'<a href="{quote(print_file.name)}" download title="Paperback interior with bleed; choose Bleed (PDF only) in KDP">Print PDF</a>'
        kdp = []
        for suffix, label, tip in KDP:
            src = dist_dir / "kdp" / filename(volume, suffix, ROOT)
            if src.exists():
                # The listing is served as plain text, so that browsers show it instead of downloading it.
                name = src.name.replace(".md", ".txt")
                shutil.copy(src, out_dir / name)
                kdp.append(f'<a href="{quote(name)}" title="{tip}">{label}</a>')
        if number and (ROOT / volume / "kdp.md").is_file():
            kdp_volumes.append(volume)
            kdp.append(f'<a href="kdp.html#volume-{number}" title="Each KDP field with its own copy button">Copy KDP fields</a>')
        kdp = f'<details class="kdp"><summary>Paperback &amp; publishing files</summary>{"".join(kdp)}</details>' if kdp else ""
        size = f"{pdf.stat().st_size / 1e6:.1f} MB"
        # Cover thumbnail, rendered from the cover page that build.sh made.
        cover = '<div class="cover placeholder" aria-hidden="true">∑</div>'
        cover_pdf = ROOT / "build" / volume / "cover.pdf"
        if cover_pdf.exists():
            subprocess.run(["pdftoppm", "-png", "-singlefile", "-scale-to", "480",
                            str(cover_pdf), str(out_dir / filename(volume, "thumbnail", ROOT)[:-4])], check=True)
            cover = f'<img class="cover" width="336" height="480" loading="lazy" src="{quote(filename(volume, "thumbnail", ROOT))}" alt="Cover of {html.escape(rest or series)}">'
        collection, label = ("main", f"Part {part['roman']}" if part["roman"] else "Main series")
        epub_link = f'<a href="{quote(epub.name)}" download>EPUB</a>' if epub.exists() else ""
        number = re.search(r"Volume ([0-9A-Z]+):", title)
        tagline = subtitle(number.group(1)) if number else ""
        notes_path = ROOT / "common/cover-notes.json"
        notes = json.loads(notes_path.read_text(encoding="utf-8")) if notes_path.is_file() else {}
        about = notes.get(number.group(1), {}).get("about", "") if number else ""
        note = f'<p class="cover-note">{html.escape(about)}</p>' if about else ""
        cards.append(CARD.format(subtitle=html.escape(tagline), title=html.escape(rest or series), size=size, trim=PRINT_TRIM, cover=cover, read=read,
                                 pdf=quote(pdf.name), print_pdf=print_pdf, epub=epub_link, kdp=kdp, note=note,
                                 collection=collection, collection_label=label, part=html.escape(part["roman"]),
                                 search=html.escape((volume + " " + title + " " + tagline + " " + label + " " + part["name"] + " " + about).lower(), quote=True)))
    sha = os.environ.get("GITHUB_SHA", "")
    commit = f" (commit {sha[:7]})" if sha else ""
    today = datetime.date.today().isoformat()
    write_kdp_page(out_dir, kdp_volumes, today, commit)
    repo = os.environ.get("GITHUB_REPOSITORY", "OussamaSegh/Order-and-Chance")
    (out_dir / "index.html").write_text(
        PAGE.format(volumes="\n".join(cards), count=len(cards), trim=PRINT_TRIM, repo=html.escape(repo, quote=True), date=today, commit=commit),
        encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
