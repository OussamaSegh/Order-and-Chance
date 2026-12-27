# Design review — 27 December 2026

The author asked for a review of the cover and interior design and a better proposal.
This note records what was found and what was changed. Before-and-after pictures were
shown to the author on the same day.

## Covers

What was weak:

- The series name was the largest line. In a shop grid all fifteen books read
  "Order and Chance", and the book title, 42 pt, came second.
- All fifteen covers were coral on charcoal. Nothing showed the six parts of the series.
- The volume number was 9.5 pt text and the author name 10.5 pt light type.
- The drawing sat in about a third of the cover inside a double frame. A frame close
  to the trim shows any drift at the printer.
- Spines are 1.1 to 1.8 in wide and carried one line of 7 pt type.
- The back was one block of text with an empty lower third.

What changed: see `docs/COVER-DESIGN.md`. The charcoal ground, the typefaces and all
fifteen drawings are kept.

One limit: the press export composites the drawing as one 600 ppi patch and refuses a
patch that reaches type. The drawing's window is therefore only a little taller than it
was, and a drawing grows by 9 to 25 percent, depending on its shape.

## Interior

What was weak:

- Theorems, definitions and examples shared one grey box.
- The chapter opener was centred while every other heading is flush left, and the
  chapter number was 8 pt.
- A section heading spent a line on a `SECTION 1.1` label.
- The cover drawing never appeared inside the book.
- The index was one entry per line in one column.

What changed: see `docs/design/interior.md`.

Considered and left alone: lines run to about 87 characters. A narrower column adds
roughly 8 percent more pages, and Volumes 8 and 9 would pass KDP's 828-page limit.
Formal boxes still never split; a breakable example was tried and the layout guard
rejected it, as it should.
