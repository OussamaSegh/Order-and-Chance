# Volume 8 complete rewrite, round 1

Base: `aec2eda`. Brief: `BRIEF.md`. Per-unit checker: `check_unit.py`.

| | Before | After | Volume 1 |
|---|---|---|---|
| Figures | 90 | 201 | 119 |
| Worked examples (`examplex`) | 0 | 146 | 63 |
| Numbered examples (frozen) | 21 | 21 | |
| Pause-and-think boxes | 27 | 83 | |
| Workshops | 0 | 22 | |
| "What this chapter prepares" bridges | 0 | 22 | |
| Exercises (each with hint and solution) | 300 | 366 | |
| Portraits | 17 | 19 | 31 |
| Field guide / index | no / no | yes / yes | yes / yes |
| Pages (7 × 10) | | 729 | |

Fixed points: every numbered statement, label, section order and exercise
position is unchanged (`check_unit.py`, all 22 units PASS), so citations from
other volumes still resolve (`tools/cross_volume_citations.py`).

Also in this round:
- `check_unnumbered_refs.py`: a `\ref` to an unnumbered worked example prints
  the section number; such references now read "the worked example in
  Section~\ref{...}".
- `make_index.py` regenerates `chapters/index.tex` from the named statements.
- Chapter 16's `\ocExName{Problem}` no longer leaks into the appendices.
- Corrections found by the writers: the low-rank figure caption in Chapter 4
  quoted the errors of the wrong matrix; a missing p! in the Hadamard
  factorisation tail bound (Chapter 14); a harmonic-number/Hilbert-matrix
  notation clash (Appendix E); missing steps in the planar lemma (Appendix B)
  and the mixing proposition (Chapter 7).

Portraits requested by the writers and not yet added (Wikimedia Commons
throttles this container): Weyl, F. Riesz, von Neumann, Hensel, Plancherel,
L. Schwartz, Chebotarev, Hoffman, Fiedler, Beltrami, Gelfand, Gram, Schur,
H. Bohr, Maxwell. They are marked `% PORTRAIT:` in the chapters.

# Round 2: hostile review (`ROUND2.md`)

Six reviewers read every unit cold and fixed in place. Every printed number
was recomputed; round-2 checks were added to the unit scripts. Main fixes:
- Mathematics: a false "about four times worse" claim on Lebesgue constants
  (Ch1); a backwards step to Gelfand's formula (Ch9); "exactly 1/2 for every
  epsilon" at the jump of the damped inverse (Ch10); a wrong 45 per cent
  contraction (App F, now 0.552); an "unfair" equation over F_2 that was fair
  (App C, now F_3); missing steps in the separation theorem, LGV involution,
  Chebotarev's lemma and Dunford uniqueness.
- Apparatus: about twenty think boxes now answered right after the box;
  every bridge's next question now matches the next chapter's opening; the
  preface's typed chapter numbers are now \ref.
- History: Schwenk's three-Petersens solution citation corrected (AMM 94,
  1987); Phragmén/Poincaré wording; unconfirmed dates removed (Jacobi 1833,
  "12 August", Pellegrino year).
- Figures: all 201 compiled and viewed; about 30 fixed for overlapping or
  illegible labels and off-palette colours.

# Round 3: read each Part as a book (`ROUND3.md`)

Four reviewers read Parts I–III and the appendices in order. Fixes:
- Mathematics: a missing complex conjugate in the shift adjoint (Ch8).
- Notation: Λ for both the Fejér triangle and von Mangoldt (Ch15, now Δ as
  in Ch10); Bass roots renamed η to avoid Ch6's Laplacian μ; the change from
  the 2π circle (Ch1–2) to e(x)=e^{2πix} stated where it happens; Fourier
  normalisations of Ch10, 12, 13 and 16 tied together; Ch5→Ch6 degree and
  Laplacian notation stated once.
- Repetition: Ramanujan-graph history told three times (now once, in Ch7);
  Ch5 and Ch9 exercises that repeated Ch3 and Ch6 rewritten; K_n and star
  spectra now back-references.
- Flow: each opening picks up the previous chapter's closing object; wrong
  forward references fixed (Ch1→Alaoglu, App B→triangularisation, App C
  readable after Volume 1 alone); every appendix bridge hands back to the
  chapters that use it.
