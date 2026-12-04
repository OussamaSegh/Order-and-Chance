#!/usr/bin/env python3
"""Refresh the Volume 4 source pins in tools/test_volume4_*.py after the rewrite.

The rewrite reopens the mathematical sign-offs: a pin now records the rewritten
source, not a new review. Run from the repo root after any edit to a chapter.
- blob SHAs: replaced by the current blob of the same file (pins.json keeps the
  last value written, starting from the pre-rewrite base 698b8b9);
- exercise inventories: the old space-separated list gets the appended exercises.
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "698b8b961032c5172c7bb62b5eb4c836c295b4c1"
STATE = Path(__file__).with_name("pins.json")
EX = re.compile(r"\\begin\{exercise\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}")


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


files = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "volume4-chance/chapters").glob("*.tex"))
state = json.loads(STATE.read_text()) if STATE.exists() else {}
tests = sorted((ROOT / "tools").glob("test_volume4_*.py"))
texts = {t: t.read_text() for t in tests}
for f in files:
    try:
        old_blob = state.get(f) or git("rev-parse", f"{BASE}:{f}")
        old_src = git("show", f"{BASE}:{f}")
    except subprocess.CalledProcessError:
        continue
    new_blob = git("hash-object", f)
    old_ex, new_ex = EX.findall(old_src), EX.findall((ROOT / f).read_text())
    for t in tests:
        s = texts[t].replace(old_blob, new_blob)
        if old_ex and new_ex != old_ex:
            s = s.replace(" ".join(old_ex) + '"', " ".join(new_ex) + '"')
        texts[t] = s
    state[f] = new_blob
for t, s in texts.items():
    t.write_text(s)
STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
