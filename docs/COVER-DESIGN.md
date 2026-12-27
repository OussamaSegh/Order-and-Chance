# Cover design: series family of 27 December 2026

This replaces the framed, centred family approved on 29 October 2026. The author asked
for a review of the covers and a better proposal on 27 December 2026; the review is in
`docs/reviews/design-review-2026-12-27.md`. The charcoal ground, the typefaces and all
fifteen illustrations are kept. To go back, revert the pull request that introduced
this file's present text: the generator, the plates and the checks return together.

`tools/series_cover.py` is the cover pipeline. It writes each illustration
(`cover-motif.tex`, unchanged), the lockup (`cover-lettering.tex`), the back-cover hooks
and series list (`common/cover-back-copy.tex`) and the cover notes. CI checks that those
files match the generator.

## Front

The canvas is 6 by 60/7 inches, the 7:10 trim, and print scales it uniformly onto the
7×10 panel. Ground is charcoal `#151516` with the restrained 35% paper grain. There is no
frame. Everything is flush left on a 0.5 in margin.

- Head: **ORDER AND CHANCE** in Fira Sans Light capitals, *The Hidden Architecture of
  Mathematics* in Cormorant Medium Italic under it, the volume numeral at the right in
  Cormorant Regular 46 pt in the accent, then a hairline at 7.36 in.
- The illustration, fitted to one window: at most 5.0 in wide, like the rules, and 4.05 in tall, centred
  at 4.97 in, never enlarged by more than 1.25 (`fit` in `tools/covergen/front.py`). The
  window leaves room for the padding of the press export, which may not reach type.
- The volume title in Cormorant Garamond SemiBold, 64 pt, baseline at 1.76 in. A long title
  takes two lines 0.80 in apart (`TWO_LINES`: Volumes 12 and 15), and its drawing then
  has a window 3.40 in tall centred at 5.30 in. *First Principles* is reduced by 6% to fit. The italic subtitle follows on one measure.
- Foot: a hairline at 0.86 in, **ELIAS SOREL** in Fira Sans Light capitals, and the part
  of the series at the right (`PART I · FOUNDATIONS`) in the accent, Fira Sans Book 8.5 pt.

## Accent colours

One accent per part of the series (`common/series-catalog.json`), set by
`\ocCoverAccentFor` in `tools/cover-colors.tex`. It colours the drawing, the numeral and
the rules.

| Part | Volumes | Accent |
|---|---|---|
| I Foundations | 1 to 4 | coral `#FF8A78` |
| II Bridges | 5, 6 | amber `#F2B84B` |
| III Analysis and Geometry | 7 to 10 | teal `#5FC4C0` |
| IV Randomness | 11, 12 | violet `#B79CF2` |
| V Number | 13, 14 | green `#8FCB7A` |
| VI Synthesis | 15 | ivory `#F3E9D8` |

Type is `#FDF8F5` (titles) and `#F9F8F8` (italics). The colours were chosen on screen;
order one printed proof of a volume that is not coral before a full release.

## Back

Same ground and grain. The series label, its italic subtitle and a hairline repeat the
head of the front. A two-line hook in Cormorant Medium Italic 23/28 pt comes from
`common/cover-hooks.json`; a hook never repeats a sentence of the blurb under it. The blurb is the
volume's `blurb.tex`, set ragged in Cormorant Medium at 10.4/14 pt on the shared
5.04 in measure, with the same height limit as before. Under a second hairline, the
fifteen titles are listed in three columns (Fira Sans Book 8.2 pt), this volume in the accent. The lower right,
next to the spine, stays clear for the barcode that KDP prints: a white box of
2 x 1.2 in, 0.25 in from the spine and the foot. The rows of the list start level with
the top of that box, and the last row shares the baseline of the author's name in front.

## Spine

On every book long enough for a spine line (80 pages): the volume numeral upright at the
head in the accent, the title reading top to bottom in Cormorant SemiBold 38 pt, the
author in Fira capitals, and the series name stacked at the foot. Hairlines continue
the rules of the two panels. The width still comes from the premium-colour coefficient
0.002347 in per even-rounded print page. Trim, bleed and paper are unchanged.

## Notes

`common/cover-notes.json` is the source for the copyright-page credit, the closing
colophon *About the Cover*, the library card and [COVER-NOTES.md](COVER-NOTES.md). The
title page of each book now shows the same drawing as line art in the interior coral.
