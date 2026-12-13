"""Regression checks for EPUB anchors, MathML, and resource declarations.

Run: python3 -m unittest discover -s tools -p test_epub.py
Requires Pandoc. Set EPUBCHECK_JAR to also validate the generated miniature EPUB.
"""
from collections import Counter
from html.parser import HTMLParser
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile

import epub_fix
import epub_prep


TOOLS = Path(__file__).resolve().parent
SAMPLE = r"""
\documentclass{book}
\begin{document}
\chapter{Counting $p$}
\begin{exercise}\label{ex:sample}
Compare $\dfrac{1}{2}$ and $\tfrac{1}{2}$, and $x\big/y$.
\end{exercise}
\begin{hint}{ex:sample}Use a common denominator.\end{hint}
\begin{solution}{ex:sample}They are equal.\end{solution}
See Exercise~\ref{ex:sample}.
\begin{figure}
\includegraphics{diagram.svg}
\includegraphics[alt={An explicitly described square.}]{diagram.svg}
\caption{A square with four equal sides.}
\end{figure}
\end{document}
"""


def visible_text(html):
    """The text a reader sees: design 5e wraps labels and numbers in spans."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html))


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.attributes = []

    def handle_starttag(self, tag, attrs):
        self.attributes.append((tag, dict(attrs)))


class DescribedFigures(unittest.TestCase):
    def test_preface_plate_keeps_the_sentence_under_the_figure(self):
        sentence = (r"Left: the first four values agree, and so does $n=10$. "
                    r"Right: one way four guests can each receive someone else's hat.")
        out = epub_prep.replace_described_figures(
            "\\figalt{preface-two-questions}{" + sentence + "}",
            Path("/tmp/figures"))
        self.assertIn("\\begin{ocimagealt}" + sentence, out)
        self.assertIn("preface-two-questions.svg", out)
        self.assertNotIn("figalt", out)


@unittest.skipUnless(shutil.which("pandoc"), "Pandoc is required")
class EpubRegression(unittest.TestCase):
    def convert(self, target, *arguments, cwd=None):
        # Pandoc 3.1.3, the Ubuntu 24.04 package used in CI, drops an
        # includegraphics alt and writes the placeholder "image". The same
        # ocimagealt carrier used for photographs keeps the explicit text.
        source = epub_prep.preserve_graphics_alt(SAMPLE)
        return subprocess.run(
            ["pandoc", "-f", "latex", "-t", target, "--mathml",
             "--lua-filter", str(TOOLS / "epub.lua"), *arguments],
            input=source, text=True, capture_output=True, check=True, cwd=cwd)

    def test_online_anchors(self):
        output = self.convert("html5").stdout
        tags = Tags()
        tags.feed(output)
        ids = [attrs["id"] for _, attrs in tags.attributes if "id" in attrs]
        self.assertEqual(ids.count("ex:sample"), 1)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertFalse(any("label" in attrs for _, attrs in tags.attributes))
        links = [attrs.get("href") for tag, attrs in tags.attributes if tag == "a"]
        self.assertEqual(links.count("#ex:sample"), 3)  # hint, solution, reference
        alternatives = [attrs.get("alt") for tag, attrs in tags.attributes if tag == "img"]
        self.assertEqual(alternatives, ["A square with four equal sides.", "An explicitly described square."])

    def test_integrated_appendices_keep_pdf_numbering(self):
        source = r"""\documentclass{book}
\newtheorem{theorem}{Theorem}[chapter]
\begin{document}\chapter{Main}
\begin{theorem}Original.\end{theorem}
\appendix
\chapter{Support}\label{ch:support}
\section{A section}\label{sec:support}
\begin{theorem}\label{thm:support}A proof.\end{theorem}
\begin{exercise}\label{ex:support}A problem.\end{exercise}
\begin{hint}{ex:support}An idea.\end{hint}
See Theorem~\ref{thm:support}, Exercise~\ref{ex:support},
Appendix~\ref{ch:support}, Section~\ref{sec:support}.
\chapter{More support}
\begin{exercise}\label{ex:more}Another problem.\end{exercise}
\end{document}"""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "main.tex").write_text(source)
            epub_prep.main(str(root / "main.tex"), str(root / "epub.tex"), directory)
            result = subprocess.run(
                ["pandoc", str(root / "epub.tex"), "-f", "latex", "-t", "html5",
                 "--number-sections", "--lua-filter", str(TOOLS / "epub.lua")],
                capture_output=True, text=True, check=True)
        text = visible_text(result.stdout)
        for expected in ["Appendix A: Support", "Appendix B: More support",
                         "Theorem A.1", "Exercise A.1", "Exercise B.1", "A.1 A section"]:
            self.assertIn(expected, text)
        self.assertRegex(result.stdout, r'href="#thm:support"[^>]*>A\.1</a>')
        self.assertRegex(result.stdout, r'href="#ch:support"[^>]*>A</a>')
        self.assertNotIn("ocappendices", result.stdout)

    def test_appendix_counter_matches_pdf_letter(self):
        source = r"""\documentclass{book}
\begin{document}
\chapter{Main}
\appendix
\setcounter{chapter}{1}
\chapter{Extremal}
\end{document}"""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "main.tex").write_text(source)
            epub_prep.main(str(root / "main.tex"), str(root / "epub.tex"), directory)
            result = subprocess.run(
                ["pandoc", str(root / "epub.tex"), "-f", "latex", "-t", "html5",
                 "--number-sections", "--lua-filter", str(TOOLS / "epub.lua")],
                capture_output=True, text=True, check=True)
        text = visible_text(result.stdout)
        self.assertIn("Appendix B: Extremal", text)
        self.assertNotIn("Appendix A", text)

    def test_zero_based_chapters_keep_pdf_references_and_exercise_links(self):
        source = r"""\documentclass{book}
\newtheorem{theorem}{Theorem}[chapter]
\begin{document}\setcounter{chapter}{-1}
\chapter{Language}\label{ch:zero}
\section{Statements}\label{sec:zero}
\begin{equation}x=x\label{eq:zero}\end{equation}
\begin{theorem}\label{thm:zero}A claim.\end{theorem}
\begin{exercise}\label{ex:zero}A problem.\end{exercise}
\begin{hint}{ex:zero}An idea.\end{hint}
\begin{solution}{ex:zero}An argument.\end{solution}
\begin{figure}\includegraphics{diagram.svg}\caption{A diagram.}\label{fig:zero}\end{figure}
See Chapter~\ref{ch:zero}, Section~\ref{sec:zero}, Theorem~\ref{thm:zero},
Exercise~\ref{ex:zero}, Figure~\ref{fig:zero}.
See Equation~\eqref{eq:zero}.
\chapter{Sums}\label{ch:one}
\begin{theorem}\label{thm:one}Another claim.\end{theorem}
\begin{exercise}\label{ex:one}Another problem.\end{exercise}
\end{document}"""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "main.tex").write_text(source)
            epub_prep.main(str(root / "main.tex"), str(root / "epub.tex"), directory)
            result = subprocess.run(
                ["pandoc", str(root / "epub.tex"), "-f", "latex", "-t", "html5",
                 "--number-sections", "--lua-filter", str(TOOLS / "epub.lua")],
                capture_output=True, text=True, check=True)
        for expected in ["0 Language", "0.1 Statements", "Theorem 0.1",
                         "Exercise 0.1", "Hint for Exercise", "Solution of Exercise",
                         "Figure 1. A diagram.", "1 Sums", "Theorem 1.1", "Exercise 1.1"]:
            self.assertIn(expected, visible_text(result.stdout))
        for label, number in [("ch:zero", "0"), ("sec:zero", "0.1"),
                              ("thm:zero", "0.1"), ("fig:zero", "1")]:
            self.assertRegex(result.stdout, 'href="#' + label + '"[^>]*>' + number.replace('.', r'\.') + '</a>')
        self.assertNotIn("occhaptercounter", result.stdout)
        self.assertNotIn("Theorem 2.1", result.stdout)
        self.assertRegex(result.stdout, r'href="#eq:zero"[^>]*>\(1\)</a>')

    def test_design_5e_parts_openers_and_boxes(self):
        source = r"""\documentclass{book}
% epub-title: Order and Chance. Volume 7: Spaces
\newtheorem{theorem}{Theorem}[chapter]
\begin{document}
\part{Foundations}
\chapter{Main}\label{ch:main}
\begin{center}\itshape An epigraph.\end{center}
\begin{theorem}[Fermat]\label{thm:main}Every \emph{prime} $p$ divides $a^p-a$.\end{theorem}
\begin{proof}Induction.\end{proof}
\begin{reminder}[groups]A group.\end{reminder}
\part{Further}
\chapter{Next}
Text.
\end{document}"""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "main.tex").write_text(source)
            (root / "opener-motif.png").write_bytes(b"")
            epub_prep.main(str(root / "main.tex"), str(root / "epub.tex"), directory)
            result = subprocess.run(
                ["pandoc", str(root / "epub.tex"), "-f", "latex", "-t", "html5",
                 "--number-sections", "--lua-filter", str(TOOLS / "epub.lua")],
                capture_output=True, text=True, check=True).stdout
        # Parts are their own pages; chapters stay chapters (not sections of a part).
        self.assertRegex(result, r'<h1 class="oc-part unnumbered"[^>]*id="part-foundations"')
        self.assertIn('<span class="header-section-number">II</span> Further', result.replace("\n", " "))
        self.assertRegex(result, r'<h1 class="oc-chapter"[^>]*data-masthead="Volume 7 · Spaces"')
        self.assertNotIn("<h2", result)
        self.assertIn("2 Next", visible_text(result))
        # The epigraph and the motif join the opener panel.
        self.assertRegex(result, r'(?s)<div class="oc-opener">\s*<div class="oc-epigraph">.*An epigraph.*'
                                 r'<div class="oc-motif">\s*<img src="[^"]*opener-motif.png"')
        # Formal boxes: label, coral number, note; the statement upright with its own emphasis.
        self.assertRegex(result, r'<span class="oc-label">Theorem</span> <span\s+class="oc-num">1.1</span>')
        self.assertRegex(result, r'<span\s+class="oc-note">Fermat</span>')
        self.assertRegex(result, r'</span></span>\s+Every <em>prime</em>')
        self.assertIn('<span class="oc-qed"></span>', result)
        self.assertNotIn("\u25fb", result)
        self.assertRegex(result, r'<span class="oc-label">Reminder</span> <span\s+class="oc-note">groups</span>')

    def test_runin_headings_keep_pdf_unnumbered_style(self):
        for prefix in ('', r'\setcounter{chapter}{6}', r'\appendix'):
            with self.subTest(prefix=prefix), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                source = (r'\documentclass{book}\begin{document}' + prefix +
                          r'\chapter{Main}\section{Section}\subsection{Subsection}'
                          r'\subsubsection{A short heading}Text.'
                          r'\paragraph{Why this works.}Explanation.'
                          r'\section{Next}\end{document}')
                (root / 'main.tex').write_text(source)
                epub_prep.main(str(root / 'main.tex'), str(root / 'epub.tex'), directory)
                result = subprocess.run(
                    ['pandoc', str(root / 'epub.tex'), '-f', 'latex', '-t', 'html5',
                     '--number-sections', '--lua-filter', str(TOOLS / 'epub.lua')],
                    capture_output=True, text=True, check=True).stdout
                for level, title in [(4, 'A short heading'), (5, 'Why this works.')]:
                    heading = re.search(rf'<h{level}\b[^>]*>(.*?)</h{level}>', result, re.S).group(1)
                    self.assertEqual(visible_text(heading), title)
                    self.assertNotIn('header-section-number', heading)
                section = re.search(r'<h2\b[^>]*>(.*?)</h2>', result, re.S).group(1)
                self.assertIn('header-section-number', section)

    def test_text_in_math_has_native_mathml(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            (root/'main.tex').write_text(r'\documentclass{book}\begin{document}$P\quad\hbox{and}\quad Q$\end{document}')
            epub_prep.main(str(root/'main.tex'),str(root/'epub.tex'),directory)
            result=subprocess.run(['pandoc',str(root/'epub.tex'),'-f','latex','-t','html5','--mathml'],
                                  text=True,capture_output=True,check=True)
        self.assertNotIn('Could not convert',result.stderr)
        root = ET.fromstring(result.stdout)
        self.assertEqual(root.find('.//{http://www.w3.org/1998/Math/MathML}mtext').text,'and')

    def test_solution_runin_labels_separate_the_following_word(self):
        # Use the real macros: Pandoc discards a text-mode \quad, and the
        # whitespace after the invoking control word is consumed by TeX.
        preamble = (TOOLS.parent / 'common/epub-preamble.tex').read_text()
        source = (r'\documentclass{book}' + preamble +
                  r'\begin{document}\idea Start here.\writeup Run Euclid.'
                  r'\tools{Earlier arithmetic.}\leads Count primes.\end{document}')
        result = subprocess.run(
            ['pandoc', '-f', 'latex', '-t', 'html5', '--lua-filter', str(TOOLS / 'epub.lua')],
            input=source, text=True, capture_output=True, check=True).stdout
        text = visible_text(result)
        for phrase in ['How to find it. Start here.', 'Write-up. Run Euclid.',
                       'Tools used. Earlier arithmetic.', 'Where it leads. Count primes.']:
            self.assertIn(phrase, text)

    def test_portrait_alternative(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "main.tex"
            destination = Path(directory) / "epub.tex"
            source.write_text(r"\portrait{fermat}{Pierre de Fermat (1601--1665). Historical portrait.}" + "\n")
            epub_prep.main(str(source), str(destination), directory)
            result = subprocess.run(
                ["pandoc", "-f", "latex", "-t", "html5",
                 "--lua-filter", str(TOOLS / "epub.lua"), str(destination)],
                capture_output=True, text=True, check=True)
            tags = Tags()
            tags.feed(result.stdout)
            alternatives = [attrs.get("alt") for tag, attrs in tags.attributes if tag == "img"]
            self.assertEqual(alternatives, ["Portrait of Pierre de Fermat (1601–1665)."])

    def test_photograph_alternative_is_not_a_portrait(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "main.tex"
            destination = Path(directory) / "epub.tex"
            source.write_text(r"\photograph{rocket}{Rocket rising above the launch pad.}{SpaceX Photos, public domain.}" + "\n")
            epub_prep.main(str(source), str(destination), directory)
            result = subprocess.run(
                ["pandoc", "-f", "latex", "-t", "html5",
                 "--lua-filter", str(TOOLS / "epub.lua"), str(destination)],
                capture_output=True, text=True, check=True)
            tags = Tags()
            tags.feed(result.stdout)
            alternatives = [attrs.get("alt") for tag, attrs in tags.attributes if tag == "img"]
            self.assertEqual(alternatives, ["Rocket rising above the launch pad."])
            self.assertIn("SpaceX Photos", result.stdout)

    def test_portrait_alternative_survives_ignored_graphics_option(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "main.tex"
            destination = Path(directory) / "epub.tex"
            source.write_text(r"\portrait{fermat}{Pierre de Fermat (1601--1665). Historical portrait.}" + "\n")
            epub_prep.main(str(source), str(destination), directory)
            # Emulate the older LaTeX reader used by CI: no image alt option.
            text = destination.read_text()
            text = re.sub(r",alt=\{[^}]*\}", "", text)
            result = subprocess.run(
                ["pandoc", "-f", "latex", "-t", "html5", "--lua-filter", str(TOOLS / "epub.lua")],
                input=text, capture_output=True, text=True, check=True)
            tags = Tags()
            tags.feed(result.stdout)
            alternatives = [attrs.get("alt") for tag, attrs in tags.attributes if tag == "img"]
            self.assertEqual(alternatives, ["Portrait of Pierre de Fermat (1601–1665)."])
            self.assertNotIn("ocimagealt", result.stdout)
            self.assertEqual(result.stdout.count("Portrait of Pierre"), 1)

    def test_reader_index_has_unique_contents_ids(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "reader"
            (Path(directory) / "diagram.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"/>')
            self.convert("chunkedhtml", "--toc", "--split-level=1",
                         "--template", str(TOOLS / "reader-template.html"),
                         "--metadata", "booktitle=Arithmetic", "-o", str(output), cwd=directory)
            tags = Tags()
            tags.feed((output / "index.html").read_text())
            ids = [attrs["id"] for _, attrs in tags.attributes if "id" in attrs]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertIn("contents", ids)
            self.assertTrue(any(attrs.get("href") == "#contents"
                                for _, attrs in tags.attributes))

    def test_epub_math_and_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            book = Path(directory) / "sample.epub"
            (Path(directory) / "diagram.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20">'
                '<rect x="1" y="1" width="18" height="18"/></svg>')
            self.convert("epub3", "--toc", "--metadata", "title=Order and Chance. Volume 1: The Integers",
                         "--metadata", "subtitle=Primes, Patterns and Proofs",
                         "--metadata", "lang=en", "-o", str(book), cwd=directory)
            epub_fix.main(str(book), render_math=False)
            with zipfile.ZipFile(book) as archive:
                contents = {name: archive.read(name) for name in archive.namelist()}
                package_name = next(name for name in contents if name.endswith(".opf"))
                package = ET.fromstring(contents[package_name])
                dc = "http://purl.org/dc/elements/1.1/"
                metadata = package.find(f"{{{epub_fix.OPF}}}metadata")
                titles = metadata.findall(f"{{{dc}}}title")
                self.assertEqual([t.text for t in titles],
                                 ["Order and Chance. Volume 1: The Integers",
                                  "Proof, Problem Solving and Mathematical Thinking"])
                marker = metadata.find(f"{{{epub_fix.OPF}}}meta[@property='title-type'][.='subtitle']")
                self.assertEqual(marker.get("refines"), "#" + titles[1].get("id"))
                main = metadata.find(f"{{{epub_fix.OPF}}}meta[@property='title-type'][.='main']")
                self.assertEqual(main.get("refines"), "#" + titles[0].get("id"))
                items = package.findall(f"{{{epub_fix.OPF}}}manifest/{{{epub_fix.OPF}}}item")
                nav = next(item for item in items if "nav" in item.get("properties", "").split())
                self.assertIn("mathml", nav.get("properties", "").split())
                styles = []
                for name, data in contents.items():
                    if not name.endswith(".xhtml"):
                        continue
                    root = ET.fromstring(data)
                    ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
                    self.assertFalse([key for key, count in Counter(ids).items() if count > 1])
                    for node in root.iter():
                        self.assertNotIn("label", node.attrib)
                        if node.tag == f"{{{epub_fix.MATHML}}}mfrac":
                            self.assertNotIn("displaystyle", node.attrib)
                        if node.tag == f"{{{epub_fix.MATHML}}}mi":
                            self.assertNotIn("minsize", node.attrib)
                            self.assertNotIn("maxsize", node.attrib)
                        if node.tag == f"{{{epub_fix.MATHML}}}mstyle":
                            styles.append(node.get("displaystyle"))
                self.assertIn("true", styles)
                self.assertIn("false", styles)
            epub_fix.main(str(book), render_math=False)
            with zipfile.ZipFile(book) as archive:
                self.assertEqual(contents, {name: archive.read(name) for name in archive.namelist()})
            jar = os.environ.get("EPUBCHECK_JAR")
            if jar:
                subprocess.run(["java", "-jar", jar, str(book)], capture_output=True, check=True)

    def test_pandoc_svg_cover_page_is_removed(self):
        import struct
        import zlib
        def chunk(tag, data):
            return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        raw = b"\x00" + b"\x11\x22\x33" * 8
        ihdr = struct.pack(">IIBBBBB", 8, 1, 8, 2, 0, 0, 0)
        png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            (work / "cover.png").write_bytes(png)
            (work / "diagram.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20">'
                '<rect x="1" y="1" width="18" height="18"/></svg>')
            book = work / "sample.epub"
            subprocess.run(
                ["pandoc", "-f", "latex", "-t", "epub3", "--mathml", "--toc",
                 "--epub-cover-image", str(work / "cover.png"),
                 "--lua-filter", str(TOOLS / "epub.lua"),
                 "--metadata", "title=Order and Chance. Volume 1: First Principles",
                 "--metadata", "subtitle=Wrong subtitle that the catalog replaces",
                 "--metadata", "lang=en", "-o", str(book)],
                input=SAMPLE, text=True, capture_output=True, check=True, cwd=work)
            with zipfile.ZipFile(book) as archive:
                cover_name = next(name for name in archive.namelist() if name.endswith("cover.xhtml"))
                self.assertIn("<svg", archive.read(cover_name).decode("utf-8"))
            epub_fix.main(str(book), render_math=False)
            with zipfile.ZipFile(book) as archive:
                names = archive.namelist()
                self.assertFalse(any(name.endswith("cover.xhtml") for name in names))
                self.assertTrue(any(name.endswith("cover.png") for name in names))
                for name in names:
                    if name.endswith(".xhtml"):
                        self.assertNotIn("<svg", archive.read(name).decode("utf-8"))
                package = ET.fromstring(archive.read(next(name for name in names if name.endswith(".opf"))))
                metadata = package.find(f"{{{epub_fix.OPF}}}metadata")
                dc = "http://purl.org/dc/elements/1.1/"
                titles = metadata.findall(f"{{{dc}}}title")
                self.assertEqual(titles[0].text, "Order and Chance. Volume 1: First Principles")
                main = metadata.find(f"{{{epub_fix.OPF}}}meta[@property='title-type'][.='main']")
                self.assertEqual(main.get("refines"), "#" + titles[0].get("id"))
                cover_item = next(
                    item for item in package.findall(f"{{{epub_fix.OPF}}}manifest/{{{epub_fix.OPF}}}item")
                    if "cover-image" in item.get("properties", "").split())
                self.assertTrue(cover_item.get("href", "").endswith("cover.png"))
                guide_hrefs = [
                    ref.get("href") for ref in package.findall(f"{{{epub_fix.OPF}}}guide/{{{epub_fix.OPF}}}reference")
                    if ref.get("type") == "cover"]
                self.assertEqual(guide_hrefs, [])
                self.assertNotIn(b"cover.xhtml", b"".join(
                    archive.read(name) for name in names if name.endswith((".xhtml", ".opf", ".ncx"))))
                spine_ids = [ref.get("idref") for ref in package.findall(f"{{{epub_fix.OPF}}}spine/{{{epub_fix.OPF}}}itemref")]
                self.assertNotIn(cover_item.get("id"), spine_ids)
            again = book.read_bytes()
            epub_fix.main(str(book), render_math=False)
            self.assertEqual(book.read_bytes(), again)


class IndexPagePrep(unittest.TestCase):
    def test_index_page_commands_are_removed_before_pandoc(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "main.tex"
            destination = Path(directory) / "epub.tex"
            source.write_text(
                "\\newcommand{\\ocindexpage}[1]{, p.~\\csname pageref\\endcsname{#1}}\n"
                "Theorem~1.7\\ocindexpage{thm:ballot}.\n")
            epub_prep.main(str(source), str(destination), directory)
            text = destination.read_text()
            self.assertIn("Theorem~1.7", text)
            self.assertNotIn("ocindexpage", text)
            self.assertNotIn("pageref", text)



class ReferencePrep(unittest.TestCase):
    def prep(self, body):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "main.tex"
            destination = Path(directory) / "epub.tex"
            source.write_text(body)
            epub_prep.main(str(source), str(destination), directory)
            return destination.read_text()

    def test_page_references_become_links(self):
        text = self.prep("as in the example on page~\\pageref{a}, and $x$ on page~\\pageref{b}.\n")
        self.assertIn("\\hyperref[a]{example}", text)
        self.assertIn("(\\hyperref[b]{see it})", text)
        self.assertNotIn("pageref", text)

    def test_second_of_two_labels_is_folded_into_the_first(self):
        text = self.prep("\\chapter{A}\\chaptermark{B}\\label{ch:a}\\label{ch:b} Chapter~\\ref{ch:b}.\n")
        self.assertNotIn("chaptermark", text)
        self.assertNotIn("\\label{ch:b}", text)
        self.assertIn("\\ref{ch:a}", text)

    def test_dotless_i_with_diaeresis_is_precomposed(self):
        self.assertIn("Vorono\u00ef and A\u00efd", self.prep('Vorono\\"{\\i} and A\\"\\i d\n'))


if __name__ == "__main__":
    unittest.main()
