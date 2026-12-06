#!/usr/bin/env python3
"""Rebuild the Volume 2 forward-reference register after the 6 Dec 2026 rewrite.

Rows whose (path, target, context) are unchanged keep their earlier review.
Every other forward use must appear, with a role and reason written by the
lead editor after reading it in context, in forward-reference-review-2026-12-06.json.
The script refuses to run if any forward use is missing from that file.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'review/volume2-independent'))
import check_dependencies as c

manual = json.loads((Path(__file__).parent / 'forward-reference-review-2026-12-06.json').read_text())
by_key = {(m['file'], m['line'], m['target']): m for m in manual}
data = c.inventory(); actual = c.forward_references(data)
review = json.loads(c.REVIEW.read_text())
old = {(r['path'], r['target'], r['context_sha256']): r for r in review['edge_reviews']}
rows, missing = [], []
for a in actual:
    r = old.get((a['path'], a['target'], a['context_sha256']))
    if r is None:
        r = by_key.get((a['path'].split('/')[-1], a['line'], a['target']))
    if r is None:
        missing.append(a); continue
    rows.append(dict(a, role=r['role'], reason=r['reason']))
if missing:
    sys.exit('Unreviewed forward uses: ' + json.dumps(missing, indent=1))
review['edge_reviews'] = rows
review['toolkit_rereview_2026_12_06_v1style'] = (
    'Volume 1-style rewrite of all eleven chapters (6 Dec 2026). The lead editor reread every new or changed '
    'forward use in context (review/volume2-v1-style/forward-reference-review-2026-12-06.json): figure pointers '
    'placed just before their figures, pointers to appended exercises, chapter outlooks, and two sentences that '
    'announce a result proved a few lines below (prop:ringZn, lem:best). None is a premise.')
c.REVIEW.write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n')
print(len(data['reference_edges']), 'references,', len(actual), 'forward uses')
