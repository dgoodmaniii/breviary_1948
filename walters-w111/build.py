#!/usr/bin/env python3
"""Build walters-w111/*.md and walters-w111/reading/*.md from src/*.txt.

The files here show each expansion in italics; those in reading/ are the
same text with the abbreviations written out silently, the lines run on across
page turns, and notes on decoration left out.

Source markup (one manuscript verse or item per line):
  =13r          start of a folio side        %Psalm 26   editorial heading
  (xy)          expanded abbreviation        {xy}        rubric (red)
  <xy>          editorial note               &           Tironian et
  |a|b|         calendar table row           [?]         doubtful reading
  word~         stock abbreviation, see AB below
"""
import re, sys, pathlib
HERE = pathlib.Path(__file__).parent
SCAN = "https://www.thedigitalwalters.org/Data/WaltersManuscripts/W111/data/W.111/sap/W111_%06d_sap.jpg"
AB = {"dns":"d(omi)n(u)s","dne":"d(omi)ne","dnm":"d(omi)n(u)m","dni":"d(omi)ni","dno":"d(omi)no",
 "ds":"d(eu)s","qm":"q(uonia)m","gla":"gl(ori)a","glam":"gl(ori)am","sps":"sp(iritu)s","spm":"sp(iritu)m",
 "spu":"sp(irit)u","xps":"(Christu)s","xpm":"(Christu)m","xpe":"(Christ)e","xpi":"(Christ)i","xpo":"(Christ)o",
 "scs":"s(an)c(tu)s","sca":"s(an)c(t)a","sco":"s(an)c(t)o","scm":"s(an)c(tu)m","sci":"s(an)c(t)i",
 "oms":"om(ne)s","mia":"m(isericord)ia","miam":"m(isericord)iam","isrl":"isr(ae)l","ierlm":"ier(usa)l(e)m",
 "nr":"n(oste)r","nra":"n(ost)ra","nri":"n(ost)ri","nrm":"n(ost)r(u)m","nro":"n(ost)ro","nris":"n(ost)ris",
 "nre":"n(ost)re","nram":"n(ost)ram","nros":"n(ost)ros","nras":"n(ost)ras","aia":"a(n)i(m)a","aiam":"a(n)i(m)am",
 "ppls":"p(o)p(u)l(u)s","pplm":"p(o)p(u)l(u)m","ppli":"p(o)p(u)li","pplo":"p(o)p(u)lo","scla":"s(e)c(u)la","sclm":"s(e)c(u)l(u)m"}
def ab(m):
    w = m.group(1); k = w.lower()
    if k not in AB: sys.exit(f"unknown abbreviation {w}~")
    e = AB[k]
    if w[0].isupper(): e = e.replace(e.strip("(")[0], e.strip("(")[0].upper(), 1)
    return e
def conv(s):
    s = re.sub(r"([A-Za-z]+)~", ab, s).replace("&", "(et)")
    out, bold, ital, note = [], False, False, False
    # HTML-free emphasis: rubric = **..**, expansion = *..*
    def seg(t, b):
        t = re.sub(r"\(([^()]*)\)", r"*\1*", t)
        if not b: return t
        lead = t[:len(t)-len(t.lstrip())]; tail = t[len(t.rstrip()):]
        return f"{lead}**{t.strip()}**{tail}"
    for p in re.split(r"(\{[^}]*\}|<[^>]*>)", s):
        if p.startswith("{"): out.append(seg(p[1:-1], True))
        elif p.startswith("<"): out.append("[ed.: " + re.sub("[{}]", "", p[1:-1]) + "]")
        else: out.append(seg(p, False))
    return "".join(out)
def build(f):
    o = []; tab = False
    title = None
    lines = f.read_text().splitlines()
    for n, l in enumerate(lines, 1):
        l = l.strip()
        if not l: o.append(""); continue
        for a, b in ("()", "{}", "<>"):
            if l.count(a) != l.count(b): sys.exit(f"{f.name}:{n}: unbalanced {a}{b}: {l}")
        if l.startswith("|"):
            if not tab: o += ["", "| Date | Golden no. | Letter | Entry | Grade |", "|---|---|---|---|---|"]
            tab = True; o.append(conv(l)); continue
        if tab: o.append("")
        tab = False
        if l.startswith("#"): o += [l, ""]
        elif l.startswith("="):
            fo = l[1:]; num = 8 + (int(fo[:-1]) - 1) * 2 + (fo[-1] == "v")
            num = {"101v": 210, "102r": 211, "102v": 209}.get(fo, num)  # misordered on the site
            o += ["", f'<a id="f{fo}"></a>', "", f'### Fol. {fo} ([scan]({SCAN % num}))', ""]
        elif l.startswith("%"): o += ["", f"*[{l[1:]}]*", ""]
        else: o.append(conv(l) + "  ")
    (HERE / (f.stem + ".md")).write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(o)) + "\n")
# --- reading version ---
DROP = re.compile(r"^written |^Space is left|^Historiated initial|^A man blowing a horn|^A dog in the top margin|^small o above|in the upper margin(, smudged|; the face rubbed)?\.$")
def plain(s):
    """Write abbreviations out: drop the parentheses that mark expansions."""
    s = re.sub(r"([A-Za-z]+)~", ab, s).replace("&", "et")
    return re.sub("[(){}]", "", s)
def reading(f):
    L = [l.strip() for l in f.read_text().splitlines() if l.strip()]
    # finish at the foot of the page any word divided over a page turn
    for i, l in enumerate(L):
        m = re.search(r"-(\s*<[^>]*>)?$", l)
        if not m: continue
        j = next(k for k in range(i + 1, len(L)) if L[k][0] not in "=%<#")
        w, _, rest = L[j].partition(" ")
        L[i] = l[:m.start()] + w + (m.group(1) or ""); L[j] = rest
    o, notes, refs, mark, opened = [], [], [], "", True   # opened: last line is complete
    def fn(t):
        notes.append(t); return f"[^{len(notes)}]"
    def text(s):
        out = []
        for p in re.split(r"(\{[^}]*\}|<[^>]*>)", s):
            if re.fullmatch(r"\{\w\}", p): out.append(p[1])   # a lone red initial
            elif p.startswith("{"):
                out.append("**" + plain(p[1:-1]).strip() + "**")
            elif p.startswith("<"):
                t = plain(p[1:-1])
                if DROP.search(t): continue
                if t.startswith("German") or t.endswith(":"): out.append(f"*[{t}]*")
                else:
                    while out and not out[-1].strip(): out.pop()
                    if out: out[-1] = out[-1].rstrip()
                    out.append(fn(t))
            else: out.append(plain(p))
        s = re.sub(r" +([.,:;])", r"\1", re.sub(r"  +", " ", "".join(out))).strip()
        return re.sub(r"((?:\[\^\d+\])+)([.,:;])", r"\2\1", s)  # note marks follow the stop
    cal = f.stem.startswith("01"); tab = False; pend = ""
    for l in L:
        if not l: continue
        if l.startswith("#"): o += [l, ""]; continue
        if l.startswith("="):
            fo = l[1:]; num = 8 + (int(fo[:-1]) - 1) * 2 + (fo[-1] == "v")
            num = {"101v": 210, "102r": 211, "102v": 209}.get(fo, num)
            if cal: o += ["", f"### Fol. {fo} ([scan]({SCAN % num}))", ""]; tab = False
            else: mark += f"<sup>[{fo}]</sup> "; refs.append(f"[{fo}]: {SCAN % num}")
            continue
        if l.startswith("%"):
            pend += f"\n*[{l[1:]}]*\n\n"; opened = True; continue
        if l.startswith("|"):
            if not tab: o += ["", "| Date | Golden no. | Letter | Entry | Grade |", "|---|---|---|---|---|"]
            tab = True; o.append("|".join(text(c) for c in l.split("|"))); continue
        if tab: o.append("")
        tab = False
        if re.fullmatch(r"<[^>]*>", l):
            t = plain(l[1:-1])
            if DROP.search(t): continue
            if o and not opened: o[-1] = o[-1].rstrip() + fn(t) + "  "
            else: o += ["", mark + pend + f"*[{t}]*", ""]; mark = pend = ""
            continue
        t = text(l)
        if not t: continue
        bare = re.sub(r"<[^>]*>", "", l).strip()
        if not opened and not l.startswith("{"):
            o[-1] = o[-1].rstrip() + " " + mark + t + "  "; mark = ""
        else:
            o.append(pend + mark + t + "  "); mark = pend = ""
        opened = cal or bool(re.search(r"[.?!}]$", bare))
    if mark: o.append(mark)
    o += [""] + [f"[^{i}]: {t}" for i, t in enumerate(notes, 1)] + [""] + refs
    (HERE / "reading").mkdir(exist_ok=True)
    (HERE / "reading" / (f.stem + ".md")).write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(o)).strip() + "\n")
if __name__ == "__main__":
    have = []
    for f in sorted((HERE / "src").glob("*.txt")):
        build(f); reading(f); have += re.findall(r"^=(\d+[rv])", f.read_text(), re.M)
    want = [f"{n}{s}" for n in range(1, 262) for s in "rv"]
    dup = {x for x in have if have.count(x) > 1}
    print(len(have), "sides;", "in order" if have == [w for w in want if w in set(have)] else "OUT OF ORDER", "; dup", dup, "; next missing", next((w for w in want if w not in have), None))
