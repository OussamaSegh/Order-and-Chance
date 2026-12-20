"""Reject ASCII control characters in LaTeX sources.

A Python string such as "\frac" written without a raw prefix turns into a form
feed followed by "rac"; LaTeX then fails with "Missing $ inserted".
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BAD = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f]')


class NoControlCharacters(unittest.TestCase):
    def test_tex_sources(self):
        hits = []
        for path in sorted(ROOT.glob('**/*.tex')):
            if '.git' in path.parts or 'build' in path.parts:
                continue
            for number, line in enumerate(path.read_text(errors='replace').splitlines(), 1):
                if BAD.search(line):
                    hits.append(f'{path.relative_to(ROOT)}:{number}')
        self.assertEqual(hits, [])


if __name__ == '__main__':
    unittest.main()
