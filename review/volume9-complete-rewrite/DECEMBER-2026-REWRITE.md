# Volume 9 rewrite to the Volume 1 standard (December 2026)

Base: `aec2eda`. Brief: `BRIEF-2026-12.md`. Per-unit checker: `check_unit.py`.

| | Before | After |
|---|---|---|
| Figures | 99 | 194 |
| Worked examples (`examplex`) | 0 | 134 |
| Pause-and-think boxes | 22 | 76 |
| Workshops | 0 | 22 |
| Chapter/appendix bridges | 0 | 22 |
| Exercises (with hints and solutions) | 288 | 343 |
| Portraits | 1 | 16 |
| Field guide | none | Field Guide to Shapes |

Fixed points: every numbered statement, existing exercise and label keeps its
environment, order and number (other volumes cite Thm 7.9, 8.3, 8.8, 8.13, 8.15,
Cor 8.16, Ex 8.5, Exercise 8.3, Prop 5.17, Lemma 6.2, Thm 10.5).

Checks run: `check_unit.py` on all 22 units (PASS); every
`review/volume9-rewrite/check_*.py` (all pass); `tools/cross_volume_citations.py`;
`python3 -m unittest discover -s tools`; `./build.sh --pdf-only volume9-shapes`
(711 pages, layout, print export and cover checks pass).

## Open for the author / next review round

- Portraits still wanted (marked `% PORTRAIT:` in the sources): Whitney, Stokes,
  Élie Cartan, Bonnet, Chern, Noether, Weyl, Koebe, Buffon, Klein, Steiner,
  Desargues, Poncelet, Witt, Bachet, Lobachevsky, Helly. Wikimedia throttled the
  container; several of these are not public domain.
- Dated claims added from memory that deserve a source check: Bonnet 1848,
  Foucault 1851 (Ch 4); Lhuilier 1813, Noether and Alexandroff/Hopf, Hall 1949,
  Kroto et al. 1985 (Chs 5–6); Buffon 1733/1777, Lazzarini 1901 (Ch 11).
- Appendix J: the boundary argument in the new Reuleaux-pentagon solution is brief.
