#!/usr/bin/env python3
"""Find \\ref to labels that sit inside unnumbered environments (examplex, think,
theoremx, ...) in Volume 8. Such a \\ref prints whatever counter was stepped last. Write
"the worked example on page~\\pageref{...}" instead."""
import re, sys
from pathlib import Path
UN = ("examplex", "theoremx", "propositionx", "lemmax", "corollaryx", "definitionx", "think")
vol = Path(__file__).resolve().parents[2] / "volume8-analysis" / "chapters"
bad = set()
for f in vol.glob("*.tex"):
    t = f.read_text()
    for env in UN:
        for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), t, re.S):
            for lab in re.findall(r"\\label\{([^}]*)\}", m.group(1)):
                # a label inside a nested numbered env (equation) is fine only if equation
                bad.add(lab)
n = 0
for f in sorted(vol.glob("*.tex")):
    for i, line in enumerate(f.read_text().splitlines(), 1):
        for lab in re.findall(r"(?<!Section~)\\(?:ref|eqref|autoref|cref)\{([^}]*)\}", line):
            if lab in bad:
                n += 1
                print(f"{f.name}:{i}: \\ref{{{lab}}}")
print(f"{n} reference(s) to unnumbered labels")
sys.exit(1 if n else 0)
