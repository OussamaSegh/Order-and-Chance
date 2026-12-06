# Volume 4 photograph and figure provenance

Photographs are files downloaded from a named source. Computed diagrams are
TikZ. Neither kind is a generated scene. A writer's check of a diagram is not
an independent review.

## Photograph used

| Local file | What it shows | Source | Licence | SHA256 |
| --- | --- | --- | --- | --- |
| `galton-box.jpg` | A physical Galton board: pins, and one load of balls sitting in the bins. 1920×2880 JPEG, resized only in the sense that Wikimedia's 1800-pixel thumbnail service returned 1920×2880; no crop and no redraw. Saved 6 November 2026. | Rodrigo Tetsuo Argenton, 19 December 2016, for the Matemateca, Institute of Mathematics and Statistics, University of São Paulo. Wikimedia Commons file `Galton_box.jpg`. Page: https://commons.wikimedia.org/wiki/File:Galton_box.jpg . Download: `https://commons.wikimedia.org/wiki/Special:FilePath/Galton_box.jpg?width=1800` | Creative Commons Attribution-ShareAlike 4.0 International, https://creativecommons.org/licenses/by-sa/4.0/ . The required credit is Matemateca (IME/USP) / Rodrigo Tetsuo Argenton. Share-alike applies to this photograph, not to the text of the book. No endorsement is implied. | Downloaded bytes `1ab6ce4420f678ff05bc46b653e482f52dd83ea585668aaf26417bda06e2c697`. File in the tree `6f150151d4b80d3bab60dba1bc0edeb8cc4b6f30af8201e3c79b3ac43ecf7e78` after a JPEG re-save at quality 92 with no pixel resize. |

The pile is the balls that were in the machine when the photograph was taken.
It is not a computed binomial histogram and it is not an observation used in a
proof.

## Photograph considered and not used

Wikimedia file `Galton_Quincunx,_1933_-_Museum_of_Science_and_Industry_(Chicago)_-_DSC06712.JPG`,
by Daderot, 22 August 2014, CC0 1.0, https://commons.wikimedia.org/wiki/File:Galton_Quincunx,_1933_-_Museum_of_Science_and_Industry_(Chicago)_-_DSC06712.JPG .
Original SHA256 `e8af9e3ef9fbe8d8da61b33dc1ffd951c2053994a02d7d6627b75a2f120c6f32`.
The museum plaque in the frame reads “The Galton Quincunx, 1933”, but the
painted curve labels on the glass are reversed relative to that plaque, and
the case does not show a bin of balls. It was not placed in the chapter.
The file is not in the tree.

`File:Brownian_motion_gamboge.jpg` was not used. The Commons page describes a
1985 textbook sketch of a density gradient, not a photograph of paths, and the
public-domain claim there is not a clean licence for that plate.

## New computed diagrams

| File | Claim | Check |
| --- | --- | --- |
| `figures/ch01-digits.tex` | The first binary digit splits \([0,1)\) into two intervals of length \(1/2\). The next digit splits the left one into two intervals of length \(1/4\). | The lengths are \(2^{-n}\), as in Proposition `prop:bits`. |
| `figures/ch02-poissonbars.tex` | Masses of \(\mathrm{Bin}(20,1/10)\) and \(\mathrm{Poisson}(2)\) at \(k=0,\ldots,8\). | Direct evaluation, 6 November 2026. At \(k=0,1,2\): binomial \(0.12158\), \(0.27017\), \(0.28518\); Poisson \(0.13534\), \(0.27067\), \(0.27067\). Not a sample. |
| `figures/ch08-reflectstep.tex` | One walk of length 8, first hit of height 2 at time 2, and the path with only that initial segment reflected. | Heights \(0,1,2,3,2,1,2,1,2\) and \(4,3,2,3,2,1,2,1,2\). This is the first step of the proof of Theorem `thm:rwreflect`, not the later translation and sign flip. |

Older plates already in `figures/` were not redrawn.

## Portraits

Ten portraits are copies of files already in the series, with the same
credits; each chapter caption repeats the credit. No scene was edited. Print
height is the series cap of 1.65 in, or pixel-height/300 when that is shorter.

| Local file | Copied from | Credit (as printed) |
| --- | --- | --- |
| `pascal.jpg` | `volume1-first-principles/photos/` | Blaise Pascal (1623–1662). Anonymous copy of a portrait by François Quesnel, c. 1690, Palace of Versailles. Public domain, via Wikimedia Commons. |
| `fermat.jpg` | `volume1-first-principles/photos/` | Pierre de Fermat (c. 1607–1665). Portrait, seventeenth century, artist unknown. Public domain, via Wikimedia Commons. |
| `demoivre.jpg` | `volume1-first-principles/photos/` | Abraham de Moivre (1667–1754). Portrait, 1736, artist unknown. Public domain, via Wikimedia Commons. |
| `chebyshev.jpg` | `volume1-first-principles/photos/` | Pafnuty Chebyshev (1821–1894). Photograph, c. 1890. Public domain, via Wikimedia Commons. |
| `erdos.jpg` | `volume1-first-principles/photos/` | Paul Erdős (1913–1996) in Budapest, 1992. Photograph by Topsy Kretts, CC BY 3.0, via Wikimedia Commons. |
| `poisson.jpg` | `volume5-calculation/photos/` | Siméon Denis Poisson (1781–1840). Lithograph by François-Séraphin Delpech, after Nicolas Eustache Maurin. Public domain. |
| `borel.jpg` | `volume7-spaces/photos/` | Émile Borel (1871–1956). Autochrome by Auguste Léon, Boulogne, 6 January 1918. Public domain, via Wikimedia Commons. |
| `vitali.jpg` | `volume7-spaces/photos/` | Giuseppe Vitali (1875–1932). Photograph, about 1920, author unknown. Public domain, via Wikimedia Commons. |
| `kolmogorov.jpg` | `volume7-spaces/photos/` | Andrey Kolmogorov (1903–1987). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 7493. CC BY-SA 2.0 de. |
| `lyapunov.jpg` | `volume8-analysis/photos/` | Aleksandr Lyapunov (1857–1918). Photographer unknown, published by 1908. Public domain, via Wikimedia Commons. |

## Added 4 December 2026

These portraits were downloaded from Wikimedia Commons on 4 December 2026 (Einstein from the Library of Congress). No scene was edited. Files larger than 1500 pixels tall were scaled down to 1500; all were re-saved as JPEG. Print height is capped at pixel-height/300 so the short side stays at least 300 ppi.

| File | What it is | Licence | Pixels | SHA256 |
| --- | --- | --- | --- | --- |
| `doob.jpg` | Joseph L. Doob (1910–2004), 1969. Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 919. [File:Joseph Doob.jpg](https://commons.wikimedia.org/wiki/File:Joseph_Doob.jpg). | [CC BY-SA 2.0 de](https://creativecommons.org/licenses/by-sa/2.0/de/deed.en) | 270×400 | `df9e1ba660d89bc18ba326c39f04bd6e2c630ee348361b4176ff368a77c02845` |
| `markov.jpg` | Andrey Markov (1856–1922). Photograph, 1886, photographer unknown. [File:Andrei Markov.jpg](https://commons.wikimedia.org/wiki/File:Andrei_Markov.jpg). | Public domain | 1048×1500 | `6f3f3e3e64e1b135a0cf89a099626e4a683e11afb560106961deb144d8a1e2cc` |
| `erlang.jpg` | Agner Krarup Erlang (1878–1929). Photograph, photographer unknown. [File:Erlang.jpg](https://commons.wikimedia.org/wiki/File:Erlang.jpg). | Public domain | 254×406 | `c0e95ce9d8887168f9621e8253df2cf9fc52ef6d4c27bde303c6e1c2e9f018c4` |
| `polya.jpg` | George Pólya (1887–1985). Photograph, before 1935. ETH-Bibliothek Zürich, Bildarchiv. [File:ETH-BIB-Polya, Georg (1887-1985)-Portrait-Portr 13887-19-AL.tif](https://commons.wikimedia.org/wiki/File:ETH-BIB-Polya,_Georg_(1887-1985)-Portrait-Portr_13887-19-AL.tif). | Public domain | 965×1500 | `c6bfae90db7743574b0a5942f701f5c9ffec063082fb0eeb7a637ee95c7d4de3` |
| `laplace.jpg` | Pierre-Simon Laplace (1749–1827). Coloured engraving, nineteenth century. [File:Laplace, Pierre-Simon, marquis de.jpg](https://commons.wikimedia.org/wiki/File:Laplace,_Pierre-Simon,_marquis_de.jpg). | Public domain | 256×300 | `72ebb0e5057824ced6a52ed4a8c52f420d7eba83c88e705268086e3bf56f6ff3` |
| `bertrand.jpg` | Joseph Bertrand (1822–1900). Portrait, artist unknown. [File:Bertrand.jpg](https://commons.wikimedia.org/wiki/File:Bertrand.jpg). | Public domain | 622×742 | `9f7fe6e55f3eb929e2f11cd65593340f7121eb31d2fa4ca7a756e898249995e1` |
| `brown.jpg` | Robert Brown (1773–1858). After a painting by Henry William Pickersgill. [File:Robert brown botaniker.jpg](https://commons.wikimedia.org/wiki/File:Robert_brown_botaniker.jpg). | Public domain | 400×552 | `b51da2c08fbc972686ddc9f5fcf774ab864c17e0dea1d5d81be2fc85890702ab` |
| `einstein.jpg` | Albert Einstein (1879–1955), 1947. Photograph by Orren Jack Turner. Library of Congress, Prints and Photographs Division. Library of Congress, Prints and Photographs Division, digital file [cph.3b46036](https://hdl.loc.gov/loc.pnp/cph.3b46036). | Public domain | 827×1024 | `c5b1b225c9471ff5bb0d4208f447852c123a44627a7f59c79ee640341e9d7aee` |
| `wiener.jpg` | Norbert Wiener (1894–1964). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 4520. [File:Norbert wiener.jpg](https://commons.wikimedia.org/wiki/File:Norbert_wiener.jpg). | [CC BY-SA 2.0 de](https://creativecommons.org/licenses/by-sa/2.0/de/deed.en) | 289×400 | `41c94d3422b3dccd2cad564e8d07155bd73f02c1238c262e807548cd729ef0f9` |
| `levy.jpg` | Paul Lévy (1886–1971). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 2531. [File:Paul Pierre Levy 1886-1971.jpg](https://commons.wikimedia.org/wiki/File:Paul_Pierre_Levy_1886-1971.jpg). | [CC BY-SA 2.0 de](https://creativecommons.org/licenses/by-sa/2.0/de/deed.en) | 290×370 | `fc5db6600b2312b8883ed5bdba87e677425951a973e84cd41f61b5e19403293d` |
| `renyi.jpg` | Alfréd Rényi (1921–1970), right, with his wife, the mathematician Kató Rényi, 1966. Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 3492. [File:Alfred Kato Renyi.jpg](https://commons.wikimedia.org/wiki/File:Alfred_Kato_Renyi.jpg). | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | 400×292 | `c44c3039e2a85df7d3b67fb492a6a0e31ffa1f062d32a1b1f4df0df9bc0bb9cd` |

The share-alike terms apply to the Creative Commons photographs above, not to the text of the book.

## Portraits added on 6 December 2026

Fetched from Wikimedia Commons. Files taller than 900 pixels were scaled down to 900 pixels tall, and PNG or GIF originals were saved as JPEG. Nothing else was edited.

| File | What it is | Licence | Pixels | SHA256 |
| --- | --- | --- | --- | --- |
| `galton.jpg` | Francis Galton (1822–1911), 1850s. Photographer unknown; from Karl Pearson's *Life, Letters and Labours of Francis Galton*. Public domain, via Wikimedia Commons. [File:Francis Galton 1850s.jpg](https://commons.wikimedia.org/wiki/File:Francis_Galton_1850s.jpg). | Public domain | 630×900 | `ab4705b82378b2780b4392f5001aeb04641852fa6bb19677769294c04bdfc69e` |
| `bernstein.jpg` | Sergei Bernstein (1880–1968), 18 April 1947. Photograph by Boris Velyashev. Public domain, via Wikimedia Commons. [File:Математик Сергей Натанович Бернштейн. 1947 г.jpg](https://commons.wikimedia.org/wiki/File:Математик_Сергей_Натанович_Бернштейн._1947_г.jpg). | Public domain (PD-Russia) | 668×900 | `6eba1ab3dae890a7d74ca8a7ab7353e65ba83ae9b1d331e3bd9b257be23774a7` |
| `shannon.jpg` | Claude Shannon (1916–2001), about 1956. Bell Telephone Laboratories; Tekniska museet, Stockholm. Public domain, via Wikimedia Commons. [File:C.E. Shannon. Tekniska museet 43069 (2x3 crop).jpg](https://commons.wikimedia.org/wiki/File:C.E._Shannon._Tekniska_museet_43069_(2x3_crop).jpg). | Public domain (PD-US-no-notice) | 600×900 | `fc5e525da5a377f7e16d6882aaf705e6ef95a907ba871194f16682f68e09688d` |
| `turan.jpg` | Pál Turán (1910–1976), Leipzig, 29 September 1955. Bundesarchiv, Bild 183-33149-0001. CC BY-SA 3.0 DE. [File:Bundesarchiv Bild 183-33149-0001, Leipzig, Universität, Professor Turan.jpg](https://commons.wikimedia.org/wiki/File:Bundesarchiv_Bild_183-33149-0001,_Leipzig,_Universität,_Professor_Turan.jpg). | CC BY-SA 3.0 DE | 597×800 | `d35060104c585b08a9677358446230ee1649dfeb01a1bf9d57293fce7b00858d` |
| `buffon.jpg` | Georges-Louis Leclerc, Comte de Buffon (1707–1788). Portrait by François-Hubert Drouais, 1753, Musée Buffon, Montbard. [File:François Hubert Drouais - Portrait of Buffon.jpg](https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_Hubert_Drouais_-_Portrait_of_Buffon.jpg). | Public domain | 580×900 | `ca089859e570c7312fdc8b26ede5af9b0b2425d947ee5de1611c1294c05bac78` |
| `lindeberg.jpg` | Jarl Waldemar Lindeberg (1876–1932), cropped from his obituary portrait in *Helsingin Sanomat* no. 350, 27 December 1932, p. 3, National Library of Finland ([digitised page](https://digi.kansalliskirjasto.fi/sanomalehti/binding/1830420/image/3)). Photographer unknown. An ordinary photograph in Finland is protected for 50 years, so this one has been public domain since 1983. | Public domain | 365×475 | `10bed33b7369a0b4e21a674a2e64d196dd9c2795ad8799e3314bce1f9b6e226e` |
