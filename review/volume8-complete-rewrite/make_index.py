import re, pathlib
order=["ch01-banach","ch02-hilbert","linear-ch05-spectral","linear-ch06-svd","linear-ch08-graphs","spectral-expansion","ch09-expanders","ch03-operators","ch04-spectral","ch05-fourier","ch06-distributions","ch07-finite","ch08-haar","ch09-complex","ch10-tauberian","ch11-harder","linear-ch01-duality","linear-ch02-volume","linear-ch03-eigen","linear-ch04-inner","linear-ch11-inequalities","linear-ch12-dynamics"]
kinds={"theorem":"Theorem","proposition":"Proposition","lemma":"Lemma","corollary":"Corollary","definition":"Definition","example":"Example"}
entries={}
for f in order:
    t=pathlib.Path(f"volume8-analysis/chapters/{f}.tex").read_text()
    for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|corollary|definition|example)\}\[((?:[^\[\]]|\{[^{}]*\})*)\]\s*\\label\{([^}]*)\}",t):
        k,name,lab=m.groups()
        name=name.strip()
        if not name: continue
        entries.setdefault(name,[]).append((kinds[k],lab))
def key(n):
    s=re.sub(r"\\[a-zA-Z]+|[{}\\$'`\"]","",n).lower()
    s=s.lstrip("-( "); return re.sub(r"^(a|an|the) ","",s)
out=[r"\chapter*{Index}",r"\addcontentsline{toc}{chapter}{Index}",r"\newcommand{\ocindexpage}[1]{, p.~\csname pageref\endcsname{#1}}",
r"\noindent Each name points at a numbered statement in this volume. The list is selective. The numbers are the printed ones. In the reading and print PDFs, a page number follows the statement.","",r"\begin{description}"]
for n in sorted(entries,key=key):
    refs="; ".join(f"{k}~\\ref{{{l}}}\\ocindexpage{{{l}}}" for k,l in entries[n])
    out.append(f"\\item[{n}] {refs}.")
out.append(r"\end{description}")
pathlib.Path("volume8-analysis/chapters/index.tex").write_text("\n".join(out)+"\n")
print(len(entries))
