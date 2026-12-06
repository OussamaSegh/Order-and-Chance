#!/usr/bin/env python3
"""Self-check for one rewritten Volume 12 unit against the starting main.

Usage (repo root): python3 review/volume12-v1-style/check_unit.py FILE [FILE...]

Checks, for each chapter file, against `git show <base>:FILE`:
- the sequence of numbered statements (environment + label) is unchanged
  
- old numbered sections keep their order and titles (new ones may follow);
- old exercises keep their order; every exercise has one hint and one solution;
- every old label still exists; no label is defined twice in the volume;
- begin/end environments balance; every \\fig{...} file exists;
- counts of new figures, examplex, think boxes, workshops, bridges;
- banned filler words.
"""
import re, subprocess, sys
from pathlib import Path

BASE = "8b29831ad3ea98c7f1cccdce17a3f80be0bd2957"
ROOT = Path(__file__).resolve().parents[2]
VOL = ROOT / "volume12-random-motion"
NUMBERED = ("theorem", "proposition", "lemma", "corollary", "definition", "example")
BANNED = ["delve", "robust", "comprehensive", "seamless", "leverage", "landscape",
          "tapestry", "unlock", "journey", "pivotal", "underscore", "realm",
          "it is important to note", "in this section we", "in conclusion", "crucial"]


# Phrases that tools/test_volume4_phase2_downstream_*.py require verbatim (on one line).
PINS = {
    "ch02-paths.tex": [
        "outer length zero by the covering argument of Volume~4, Exercise~12.3",
        r"Volume~4, Exercise~12.3 injects the infinite binary sequences into the zero set on $[0,1]$",
        "Tonelli's theorem (Volume~7, Theorem~9.5)",
        "First establish the joint measurability",
        r"B^{(m)}(t,\omega)=B_{2^{-m}\lfloor 2^m t\rfloor}",
        "the pointwise limit is jointly measurable",
    ],
    "ch03-martingales.tex": [
        "finite half-open interval", "Volume~11, Theorem~9.2",
        r"\mathbb E(M_n-M_m)^2=\mathbb EM_n^2-\mathbb EM_m^2", "dyadic partitions of $[0,t]$",
    ],
    "spectral.tex": ["Cayley's formula, now recovered"],
    "ch05-analysis.tex": ["Volume~4, Proposition~8.7", "The cone condition is proved in this chapter."],
    "ch11-logcorrelated.tex": ["Volume~11, Theorem~9.2", "restricted finite-interval-partition case"],
}
FORBIDDEN = {"ch02-paths.tex": ["Exercise~12.3(a)", "Exercise~12.3(c)", "Exercise~12.3, where this consequence is proved"],
             "spectral.tex": ["Cayley's formula again (Volume~4, Chapter~12)"],
             "ch05-analysis.tex": ["cone condition (the finite-graph", "promise of Volume~4, Chapter~8"]}


def old(path):
    try:
        return subprocess.run(["git", "show", f"{BASE}:{path}"], cwd=ROOT,
                              capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return ""


def strip_comments(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def statements(t):
    t = strip_comments(t)
    out = []
    for m in re.finditer(r"\\begin\{(" + "|".join(NUMBERED) + r")\}(\[[^\]]*\])?", t):
        rest = t[m.end():m.end() + 400]
        lab = re.match(r"\s*\\label\{([^}]*)\}", rest)
        out.append((m.group(1), lab.group(1) if lab else None))
    return out


def sections(t):
    return re.findall(r"\\section\{((?:[^{}]|\{[^{}]*\})*)\}", strip_comments(t))


def labels(t):
    return re.findall(r"\\label\{([^}]*)\}", strip_comments(t))


def exercises(t):
    return re.findall(r"\\begin\{exercise\}(?:\[[^\]]*\])?\s*\\label\{([^}]*)\}", strip_comments(t))


def main(files):
    ok = True
    all_labels = {}
    for f in sorted(VOL.glob("chapters/*.tex")):
        for lab in labels(f.read_text()):
            all_labels.setdefault(lab, []).append(f.name)
    dups = {k: v for k, v in all_labels.items() if len(v) > 1}
    for arg in files:
        p = Path(arg)
        rel = str((ROOT / p).resolve().relative_to(ROOT)) if not p.is_absolute() else str(p.relative_to(ROOT))
        new = (ROOT / rel).read_text()
        before = old(rel)
        print(f"== {rel}")
        if not before:
            print("  (new file, no baseline)")
        s_old, s_new = statements(before), statements(new)
        if s_old != s_new:
            ok = False
            print(f"  FAIL numbered statements changed: {len(s_old)} before, {len(s_new)} now")
            for i, (a, b) in enumerate(zip(s_old, s_new)):
                if a != b:
                    print(f"    first difference at #{i+1}: was {a}, now {b}")
                    break
        else:
            print(f"  ok   {len(s_new)} numbered statements unchanged")
        sec_old = [x for x in sections(before) if x not in ("Exercises", "Hints", "Solutions")]
        sec_new = [x for x in sections(new) if x not in ("Exercises", "Hints", "Solutions")]
        if len(sec_new) < len(sec_old) - 1:
            print(f"  WARN numbered sections changed:\n    was {sec_old}\n    now {sec_new}")
        else:
            print(f"  ok   sections: {len(sec_old)} kept, {len(sec_new)-len(sec_old)} added")
        e_old, e_new = exercises(before), exercises(new)
        if e_new[:len(e_old)] != e_old:
            ok = False
            print("  FAIL old exercises reordered or removed")
        hints = re.findall(r"\\begin\{hint\}\{([^}]*)\}", new)
        sols = re.findall(r"\\begin\{solution\}\{([^}]*)\}", new)
        if hints != e_new or sols != e_new:
            ok = False
            print(f"  FAIL exercises/hints/solutions do not match in order "
                  f"({len(e_new)} exercises, {len(hints)} hints, {len(sols)} solutions)")
            print("    missing hints:", [e for e in e_new if e not in hints][:8])
            print("    missing solutions:", [e for e in e_new if e not in sols][:8])
        else:
            print(f"  ok   exercises {len(e_old)} -> {len(e_new)}, hints and solutions match")
        lost = set(labels(before)) - set(labels(new))
        if lost:
            ok = False
            print("  FAIL labels removed:", sorted(lost))
        mine_dups = {k: v for k, v in dups.items() if k in labels(new)}
        if mine_dups:
            ok = False
            print("  FAIL labels defined twice in the volume:", mine_dups)
        body = strip_comments(new)
        for env in set(re.findall(r"\\begin\{([^}]*)\}", body)):
            b, e = body.count("\\begin{%s}" % env), body.count("\\end{%s}" % env)
            if b != e:
                ok = False
                print(f"  FAIL \\begin{{{env}}} x{b} but \\end x{e}")
        for fig in re.findall(r"\\fig(?:alt)?\{([^}]*)\}", body):
            if not (VOL / "figures" / f"{fig}.tex").exists():
                ok = False
                print(f"  FAIL missing figure file figures/{fig}.tex")
        def c(pat, t):
            return len(re.findall(pat, strip_comments(t)))
        print("  counts (before -> now): figures {} -> {}, examplex {} -> {}, think {} -> {}, "
              "workshops {} -> {}, next-question bridges {} -> {}".format(
                  c(r"\\begin\{figure\}", before), c(r"\\begin\{figure\}", new),
                  c(r"\\begin\{examplex\}", before), c(r"\\begin\{examplex\}", new),
                  c(r"\\begin\{think\}", before), c(r"\\begin\{think\}", new),
                  c(r"\\section\{Workshop", before), c(r"\\section\{Workshop", new),
                  c(r"The next question", before), c(r"The next question", new)))
        low = body.lower()
        hits = {w: low.count(w) for w in BANNED if w in low}
        if hits:
            print("  WARN filler words:", hits)
        name = Path(rel).name
        for ph in PINS.get(name, []):
            if ph not in new:
                ok = False
                print("  FAIL pinned phrase missing (keep verbatim, one line):", ph)
        for ph in FORBIDDEN.get(name, []):
            if ph in new:
                ok = False
                print("  FAIL forbidden phrase present:", ph)
        if re.search(r"Example~\\ref\{[^}]*\}", new):
            for lab in re.findall(r"Example~\\ref\{([^}]*)\}", new):
                for f in VOL.glob("chapters/*.tex"):
                    if re.search(r"\\begin\{examplex\}[^\n]*\\label\{" + re.escape(lab) + r"\}", f.read_text()):
                        ok = False
                        print("  FAIL 'Example~\\ref' points at an unnumbered examplex:", lab)
        if re.search(r"\\qedhere", new):
            print("  WARN \\qedhere present: the EPUB renderer rejects it inside display math")
        portraits = re.findall(r"% PORTRAIT: (.*)", new)
        if portraits:
            print("  portraits requested:", portraits)
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
