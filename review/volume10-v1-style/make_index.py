"""Regenerate volume10-abstraction/chapters/index.tex.

Run from the repository root: python3 review/volume10-v1-style/make_index.py
Named statements are indexed by their names. TERMS adds plain-language
entries for key definitions and results, keyed by label.
"""
import re, pathlib
VOL = pathlib.Path("volume10-abstraction/chapters")
order = ["ch01-categories", "linear-ch10-tensors", "ch02-tensors", "ch03-noetherian",
         "ch04-localisation", "ch05-dedekind", "ch06-homological", "ch07-groupcoh",
         "ch08-semisimple", "ch09-symmetric", "ch11-compact"]
kinds = {"theorem": "Theorem", "proposition": "Proposition", "lemma": "Lemma",
         "corollary": "Corollary", "definition": "Definition", "example": "Example"}
TERMS = {
    "def:category": ["category", "object and morphism"],
    "def:functor": ["functor", "contravariant functor"],
    "ex:functors": ["forgetful functor", "abelianisation"],
    "def:nat": ["natural transformation", "natural isomorphism"],
    "def:initial": ["initial object", "terminal object"],
    "prop:initialunique": ["universal objects are unique", "universal property"],
    "def:product": ["product, categorical", "coproduct"],
    "def:adjunction": ["adjoint functors"],
    "thm:yoneda": ["representable functor"],
    "linear:def:kronecker": ["Kronecker product"],
    "linear:def:tensorrank": ["tensor rank"],
    "linear:def:mmtensor": ["matrix multiplication tensor"],
    "linear:thm:bilinear": ["bilinear algorithm"],
    "linear:thm:strassen": ["Strassen's algorithm"],
    "def:exact": ["exact sequence", "short exact sequence"],
    "def:tensor": ["tensor product of modules"],
    "thm:tensorexists": ["pure tensor"],
    "ex:zmzn": ["$\\Z/m\\otimes\\Z/n$"],
    "def:projective": ["projective module", "injective module"],
    "cor:divisible": ["divisible group"],
    "thm:pidflat": ["flat module over a PID"],
    "prop:noetherian": ["Noetherian ring", "ascending chain condition"],
    "prop:noethmodules": ["Noetherian module"],
    "def:irreducible": ["irreducible space", "Noetherian space"],
    "prop:components": ["irreducible components"],
    "def:monomialorder": ["monomial order", "leading term"],
    "def:groebner": ["Gr\\\"obner basis"],
    "thm:nullstellensatz": ["Nullstellensatz"],
    "def:localisation": ["localisation", "ring of fractions"],
    "cor:localring": ["local ring"],
    "def:spec": ["spectrum of a ring", "Zariski topology on $\\operatorname{Spec}$"],
    "def:integral": ["integral element"],
    "cor:integralclosure": ["integral closure"],
    "thm:goingup": ["going up", "lying over"],
    "def:krulldim": ["Krull dimension", "dimension of a ring"],
    "thm:dimpoly": ["dimension of a polynomial ring"],
    "def:primary": ["primary ideal"],
    "thm:laskernoether": ["primary decomposition"],
    "thm:assprimes": ["associated primes"],
    "def:fractional": ["fractional ideal", "invertible ideal"],
    "def:dvr": ["discrete valuation ring", "uniformiser"],
    "def:dedekind": ["Dedekind domain"],
    "thm:dedekind": ["unique factorisation of ideals"],
    "ex:sixtwice": ["$6=2\\cdot3$ in $\\Z[\\sqrt{-5}]$"],
    "def:classgroup": ["class group", "class number"],
    "thm:fundid": ["ramification index", "residue degree"],
    "def:resolution": ["projective resolution"],
    "def:torext": ["Tor", "Ext"],
    "cor:torflat": ["flatness and Tor"],
    "thm:extclass": ["extensions and $\\operatorname{Ext}^1$"],
    "def:cochains": ["cochains, group", "group cohomology"],
    "prop:complements": ["complement of a normal subgroup", "crossed homomorphism"],
    "thm:hilbert90": ["Hilbert's Theorem~90"],
    "ex:pythagoras": ["Pythagorean triples from Theorem~90"],
    "thm:h2ext": ["group extension", "two-cocycle"],
    "thm:h2cyclic": ["cohomology of a cyclic group"],
    "ex:carry": ["carry as a cocycle"],
    "thm:sz": ["Schur--Zassenhaus theorem"],
    "def:semisimple": ["simple module", "semisimple module"],
    "thm:wedderburn": ["Wedderburn's theorem", "Artin--Wedderburn"],
    "cor:wedderburnCG": ["group algebra $\\C[G]$"],
    "def:induced": ["induced representation"],
    "thm:frobrecip": ["restriction and induction"],
    "thm:burnsidepq": ["$p^aq^b$ theorem"],
    "thm:frobeniuskernel": ["Frobenius kernel"],
    "def:partition": ["partition", "Young diagram"],
    "def:tabloid": ["tabloid"],
    "def:dominance": ["dominance order"],
    "thm:specht": ["Specht module"],
    "def:standard": ["standard tableau"],
    "thm:standardbasis": ["polytabloid", "dimension of a Specht module"],
    "lem:insertion": ["row insertion"],
    "thm:schensted": ["longest increasing subsequence"],
    "def:hook": ["hook of a cell"],
    "thm:hook": ["hook length formula"],
    "thm:transposition": ["character ratio at a transposition"],
    "prop:unitarytrick": ["unitary trick", "averaging an inner product"],
    "thm:peterweyl": ["Peter--Weyl theorem"],
    "def:schurpoly": ["Schur function"],
    "thm:weylchar": ["Weyl character formula"],
    "prop:powertraces": ["traces of powers of a random unitary"],
    "thm:traces": ["moments of $\\operatorname{tr}U$"],
    "cor:gaussiantrace": ["random unitary trace, Gaussian limit"],
}
# Named statements whose bare name is ambiguous get a gloss. Names that only
# repeat a TERMS entry for the same statement (with a date added) are dropped.
RENAME = {
    "Burnside": "Burnside's vanishing lemma",
    "Schreier": "Schreier's theorem on extensions",
    "universal property": "universal property of localisation",
}
DROP = {
    "carrying",
    "Hook length formula; Frame, Robinson and Thrall, 1954",
    "Peter--Weyl, 1927",
    "Strassen, 1969",
    "Wedderburn, 1908",
    "Weyl's character formula for $U(n)$, 1925",
    "Schur, 1904; Zassenhaus, 1937",
}
entries = {}
labels = {}
for f in order:
    t = (VOL / f"{f}.tex").read_text()
    pat = (r"\\begin\{(theorem|proposition|lemma|corollary|definition|example)\}"
           r"(\[(?:[^\[\]]|\{[^{}]*\})*\])?\s*\\label\{([^}]*)\}")
    for m in re.finditer(pat, t):
        k, name, lab = m.groups()
        labels[lab] = kinds[k]
        if name and name[1:-1].strip():
            n = name[1:-1].strip()
            if n in DROP:
                continue
            entries.setdefault(RENAME.get(n, n), []).append(lab)
for lab, terms in TERMS.items():
    assert lab in labels, lab
    for term in terms:
        if lab not in entries.get(term, []):
            entries.setdefault(term, []).append(lab)


def key(n):
    s = re.sub(r"\\[a-zA-Z]+|[{}\\$'`\"~]", "", n).lower()
    s = s.lstrip("-( ")
    return re.sub(r"^(a|an|the) ", "", s)


out = [r"\chapter*{Index}", r"\addcontentsline{toc}{chapter}{Index}",
       r"\newcommand{\ocindexpage}[1]{, p.~\csname pageref\endcsname{#1}}",
       r"\noindent Each entry points at a numbered statement in this volume, where the word is defined or the result is proved. The list is selective. The numbers are the printed ones. In the reading and print PDFs, a page number follows the statement.",
       "", r"\begin{description}"]
for n in sorted(entries, key=key):
    refs = "; ".join(f"{labels[l]}~\\ref{{{l}}}\\ocindexpage{{{l}}}" for l in entries[n])
    label = "{" + n + "}" if "[" in n or "]" in n else n
    out.append(f"\\item[{label}] {refs}.")
out.append(r"\end{description}")
(VOL / "index.tex").write_text("\n".join(out) + "\n")
print(len(entries))
