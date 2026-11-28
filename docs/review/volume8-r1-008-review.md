# V8-R1-008 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `084fa079499d68893fbbe8b7d60b71e66a804d6b`.

## What was checked

In Volume 5, counting the shared counter gives Theorem 5.13 as `thm:reflection`: \(\Gamma(x)\Gamma(1-x)=\pi/\sin(\pi x)\) for real non-integral \(x\). Theorem 9.36 is `thm:gammac` in `volume5-calculation/chapters/ch09-complex.tex`.

Part (c) states \(\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)\) for every \(z\in\C\setminus\Z\). For real \(y\neq 0\), \(iy\) is not an integer, so \(\Gamma(iy)\Gamma(1-iy)=\pi/\sin(i\pi y)\). Part (b) gives \(\Gamma(z+1)=z\Gamma(z)\) off the poles, hence \(\Gamma(1-iy)=(-iy)\Gamma(-iy)\). With \(\sin(i\pi y)=i\sinh(\pi y)\),
\[
\Gamma(iy)\Gamma(-iy)=\frac{\pi}{(-iy)\cdot i\sinh(\pi y)}=\frac{\pi}{y\sinh(\pi y)},
\]
because \((-i)\cdot i=1\).

Part (a) is the integral on \(\operatorname{Re}z>0\). Conjugating the integrand in the real variable \(t>0\) gives \(\overline{\Gamma(z)}=\Gamma(\overline z)\) on that half-plane. The proof of part (d) records the same identity. Part (b) extends \(\Gamma\) holomorphically through \(iy\) and through \(-iy\). Letting the real part decrease to zero sends \(\overline{\Gamma(\varepsilon+iy)}=\Gamma(\varepsilon-iy)\) to \(\overline{\Gamma(iy)}=\Gamma(-iy)\). Therefore \(|\Gamma(iy)|^2=\pi/(y\sinh(\pi y))\).

For \(k\ge 1\) and \(y=2\pi k/\ln 2\), with \(q=e^{-\pi^2/\ln 2}\), one has \(\sinh(\pi y)=(q^{-2k}-q^{2k})/2\), and the square root of the identity is the displayed formula for \(\bigl|\Gamma(2\pi ik/\ln 2)\bigr|\).

The diff is that paragraph in `volume8-analysis/chapters/ch09-complex.tex`. No theorem environment was added.

## What was not checked

`./build.sh` was not run. Volume 5 and Volume 8 were not compiled. GitHub Actions was not opened. The rational certificate \(|P|<1.6\cdot 10^{-6}\) was not recomputed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
