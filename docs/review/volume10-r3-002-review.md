# V10-R3-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `2b5abd6e80ad0e49bd5827880e117cf81dff231d`. Its parent is `685f62fe26044d49b3bd81bb48c7a915bab38343`. This note does not change that book text. It is the only file added after that commit.

## What was checked

Example `ex:dihedral` defines \(D_n=\langle r,s:r^n=s^2=1,\ srs^{-1}=r^{-1}\rangle\), of order \(2n\), with \(n\ge2\). A linear character is a homomorphism \(\chi:D_n\to\mathbb C^\times\). Then \(\chi(srs^{-1})=\chi(s)\chi(r)\chi(s)^{-1}\) and \(\chi(r^{-1})=\chi(r)^{-1}\). The values lie in \(\mathbb C^\times\), so they commute and \(\chi(srs^{-1})=\chi(r)\). The relation \(srs^{-1}=r^{-1}\) gives \(\chi(r)=\chi(r^{-1})=\chi(r)^{-1}\), hence \(\chi(r)^2=1\). The solutions in \(\mathbb C^\times\) are \(1\) and \(-1\). Since \(r^n=1\), \(\chi(r)^n=1\), and \((-1)^n=1\) only when \(n\) is even. For odd \(n\) the only remaining value is \(1\). From \(s^2=1\), \(\chi(s)^2=1\), so \(\chi(s)\) is \(1\) or \(-1\). In an abelian codomain the presentation imposes no further relation between those two signs, so each allowed value of \(\chi(r)\) occurs with both values of \(\chi(s)\). That is two linear characters for odd \(n\) and four for even \(n\). For \(n=3\), \(r^{-1}=r^2\neq r\), and both linear characters send \(r\) to \(1\).

The integers \(j\) with \(1\le j<n/2\) number \((n-1)/2\) when \(n\) is odd and \((n-2)/2\) when \(n\) is even. None of them satisfy \(2j\equiv0\pmod n\): for odd \(n\), \(2j\) lies strictly between \(0\) and \(n\), and for even \(n\) the solution \(j=n/2\) is excluded by the strict upper bound. Each such \(j\) contributes one irreducible of degree \(2\). The displayed sums are \(2+4(n-1)/2=2n\) and \(4+4(n-2)/2=2n\), both equal to \(|D_n|\). For \(n=2\) the range is empty and the four linear characters are the Klein four-group.

The diff against `685f62fe26044d49b3bd81bb48c7a915bab38343` is line 573 of `volume10-abstraction/chapters/ch08-semisimple.tex`. The file has 700 lines on both sides. The clause that \(r\) must equal its inverse is absent. The replacement is the computation above. The same line still contains the range \(1\le j<n/2\), the sentence “The value on \(s\) can independently be \(1\) or \(-1\).”, and the counts of two linear characters for odd \(n\) and four for even \(n\). The displayed square sums, the \(n=2\) sentence, the Mackey test \(2j\not\equiv0\pmod n\), the hint, the exercise statement, and Example `ex:dihedral` are outside that line. The changed line contains no label, caption, or diagram command. `git diff --check` on that range is clean. `ch04-localisation.tex`, `ch05-dedekind.tex`, and the tree `volume9-shapes/` are byte-identical at the two SHAs. The fix commit adds no file under `docs/`. This commit does not edit the other open Volume 10 fix: that fix changes only `ch05-dedekind.tex`.

On the same SHA, Build books run [46309376118](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46309376118) was read through the jobs API after the run reached a conclusion. The run status is `completed` and the run conclusion is `success`. Its head SHA is `2b5abd6e80ad0e49bd5827880e117cf81dff231d`.

| Job | Status | Conclusion |
| --- | --- | --- |
| `list` | completed | success |
| `debs` | completed | success |
| `build (volume9-shapes)` | completed | success |
| `build (volume10-abstraction)` | completed | success |
| `site` | completed | success |
| `publish` | completed | skipped |

`debs` and `build (volume9-shapes)` are not a Volume 10 compile. The Volume 10 compile is `build (volume10-abstraction)`, which completed with conclusion `success`. `publish` was skipped. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46309376118 was not read. No other solution in the chapter was recalculated. The other Volume 10 issue was not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
