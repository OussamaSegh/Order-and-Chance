# V8-R2-005 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `043e88d1d2f9c2597b34089bf1be7d0a52513b20`. Its parent is `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. This note is the only addition, so the branch head that contains this note is the reviewed head.

## What was checked

The diff against the parent is one sentence in the proof of Lemma `lem:chebotarev`, in `volume8-analysis/chapters/ch07-finite.tex`. `git diff --check 257b78fae7f5d35fdfb6ba1686806424cfdcc8b7 043e88d1d2f9c2597b34089bf1be7d0a52513b20` is clean. The hunk contains no `\label`, `\caption`, `\fig`, or `\begin`. No numbered environment was added.

The sentence at line 210 is outside the hunk. It still says that \(G(1;n)=\varepsilon_n\sqrt n\) was proved analytically by Poisson summation. That sentence is V8-R2-006 and was left as it stands.

Volume 3 numbers chapters in `main.tex` order, with no chapter-counter offset. Field Extensions is Chapter 8. Galois Theory is Chapter 10. Theorem, proposition, lemma, corollary, definition, and example share one counter. Counting that counter puts `prop:minpoly` at Proposition 8.5 and `prop:cyclo` at Proposition 10.9. The same count puts `cor:classical` at Corollary 8.18.

Proposition 8.5 states that if \(\alpha\) is algebraic over \(K\), there is a unique monic \(m_\alpha\in K[X]\) such that \(P(\alpha)=0\) if and only if \(m_\alpha\) divides \(P\). That polynomial is irreducible, and it is the only monic irreducible in \(K[X]\) with root \(\alpha\).

Proposition 10.9 states that \(K(\zeta_n)/K\) is Galois and that \(\sigma\mapsto a_\sigma\) is an injective homomorphism into \((\Z/n\Z)^*\). For \(K=\Q\) and \(n=p\) prime, the map is an isomorphism and \(\operatorname{Gal}(\Q(\zeta_p)/\Q)\) is cyclic of order \(p-1\). The statement does not mention \(\Phi_p\). Its proof says that for \(K=\Q\) and prime \(p\), the cyclotomic polynomial \(\Phi_p\) is irreducible, and that this is part (b) of the Eisenstein exercise in Volume 1, Chapter 6, with the same shift \(X\mapsto X+1\) written again in the proof of Corollary 8.18.

Volume 1 sets the chapter counter to \(-1\). In that order the polynomials file is Chapter 6. Exercise `ex:eisen`(b) asks for the irreducibility of \(\Phi_p=1+X+\cdots+X^{p-1}\) over \(\Q\). The solution proves it: \(\Phi_p(X+1)\) is Eisenstein at \(p\), and the shift preserves irreducibility. The proof of Corollary 8.18 writes the same polynomial, runs the same shift, and identifies it as the minimal polynomial of \(e^{2\pi i/p}\).

In this chapter \(e(t)=e^{2\pi it}\), and the lemma sets \(\zeta=e(1/p)\). Thus \(\zeta^p=1\) and \(\zeta\neq 1\). The displayed sum is the sum of the \(p\)th roots of unity. Volume 1, Proposition 5.5, the orthogonality proposition in the roots-of-unity chapter, gives that sum the value \(0\). The polynomial is monic. The proof of Proposition 10.9 records that it is irreducible. Proposition 8.5 then makes it the minimal polynomial of \(\zeta\), and \(D(\zeta)=0\) makes it divide \(D\) in \(\Q[x]\).

The rest of the paragraph is the parent text. \(\Phi_p(1)=p\neq 0\), so \(\Phi_p\) shares no root with \((x-1)^m\). Irreducibility makes the two polynomials coprime in \(\Q[x]\), and \(\Phi_p\) divides \(Q\). Monic division keeps the quotient in \(\Z[x]\). Then \(c=pR(1)\). The preceding sentence has \(p\nmid c\), which is the contradiction. The lemma still concludes that the minor is nonzero.

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker confirms that a cited number exists and has the cited kind. It does not test whether the statement is the fact the sentence names. The two statements were read.

The new sentence was read aloud. It names the polynomial, the irreducibility recorded in the proof, and the division from Proposition 8.5, in that order. It has no stock opener and no hollow intensifier.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. The Taylor expansion of the determinant, the appeal to Cauchy--Binet, and the proof that \(c\) is an integer not divisible by \(p\) were not re-derived. V8-R2-006 was not reviewed. No figure file was opened.

The Actions log for `043e88d1` was not re-opened. The coordinator recorded Build books run 46216820810 on that commit: `list`, `debs`, `build (volume8-analysis)`, and `site` success; `publish` skipped.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
