#!/usr/bin/env python3
"""Build walters-w111/*.md from src/*.txt.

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
        elif p.startswith("<"): out.append("[ed.: " + p[1:-1] + "]")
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
if __name__ == "__main__":
    have = []
    for f in sorted((HERE / "src").glob("*.txt")):
        build(f); have += re.findall(r"^=(\d+[rv])", f.read_text(), re.M)
    want = [f"{n}{s}" for n in range(1, 262) for s in "rv"]
    dup = {x for x in have if have.count(x) > 1}
    print(len(have), "sides;", "in order" if have == [w for w in want if w in set(have)] else "OUT OF ORDER", "; dup", dup, "; next missing", next((w for w in want if w not in have), None))
