#!/usr/bin/env python3
"""Write the LaTeX sources in latex/ from the compact page sources in src/.

Usage: python3 breviarium/tools/latex.py [volume ...]     (then latex/make.sh)

The page numbers in cross-references are those of the 1948 edition; here they
become \\pref{id}, the page of the target in the new setting.
"""
import re
import sys
from collections import Counter

import build
from build import ANCHOR, LINK, PAGE, ROOT

OUT = ROOT / 'latex'
PARS = {'1-hiemalis': 'Pars Hiemalis', '2-verna': 'Pars Verna', '3-aestiva': 'Pars Aestiva', '4-autumnalis': 'Pars Autumnalis'}
ACUTE = str.maketrans('áéíóúýǽǿÁÉÍÓÚÝñâè', 'aeiouyæœAEIOUYnae')
ESC = {'&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '~': r'\textasciitilde{}'}
NOT_HEADS = ('rank', 'rubric', 'citation', 'subtitle')
MARKED = dict(part=0, section=1, title=1, season=1, order=1, day=2, feast=2, office=2, hour=3)
SMALL = set('ac ad alia aliæ ante cum communi de die dies disposita dispositum et ex extra in infra inter juxta omnes per '
            'persolvendi post pro proximo singulos ultima utrisque vel faciendæ classis ordinis simplici'.split())
seen = Counter()
ERR = []


def lower(t):
    """AD MATUTINUM -> Ad Matutinum: whole words in capitals cannot be read in Gothic."""
    first = True

    def word(m):
        nonlocal first
        w, start = m[0], first
        first = False
        if len(w) < 2 or not w.isupper() or re.fullmatch('[IVXLC]+', w):
            return w
        if w == 'SS':
            return 'Ss'
        return w.lower() if w.lower() in SMALL and not start else w.capitalize()

    return re.sub(r'[^\W\d_]+', word, t)


def pages(t, old):
    """Replace the old page number in the text of each link by the new page of its target."""
    def link(m):
        text, i = m.groups()
        where = old.get(i)
        put = f'⟪{i}⟫'
        if not where:
            seen['page of target unknown'] += 1
            return m[0]
        nums = []
        if where[0] == 'C':
            w = int(re.match(r'C(\d+)', where)[1])
            nums = [x for x in re.finditer(r'\[(\d+)[³²¹]?\]', text)]
        elif where.isdigit():
            w = int(where)
            nums = [x for x in re.finditer(r'(?<![\d\[])(\d+)(?![\d\]])', text)
                    if not re.search(r'(Ps|Psalm\w*|n|num|numer\w+|Cap|Die|cap|_Psalmus|Tit|tit)\.? *$', text[:x.start()])
                    and not (x.start() < 2 and re.match(r'\d+\}? [A-ZÆ]', text[x.start():]))]
        elif text == where:
            seen['roman page'] += 1
            return f'[{put}](#{i})'
        if r := re.search(r'(\d+)-(\d+)', text):           # "55-70": from the first part to the last
            last = [k for k, q in old.items() if k.startswith(i.rsplit('-', 1)[0] + '-') and q.isdigit() and int(r[1]) < int(q) <= int(r[2])]
            if r[1] == where and last:
                seen['page number'] += 1
                return f'[{text[:r.start()]}{put}–⟪{last[-1]}⟫{text[r.end():]}](#{i})'
            print(f'  range not understood: {text} -> #{i}')
        if nums:
            x = nums[-1]
            tail = re.fullmatch(r'[\s.,;:}\])]*', text[x.end():])
            if x[1] and (abs(int(x[1]) - w) <= 5 or tail and x.start() and int(x[1]) > 20):
                seen['page number'] += 1
                if abs(int(x[1]) - w) > 5:
                    print(f'  page far from target: "{text}" -> #{i} on {where}')
                return f'[{text[:x.start()]}{put}{text[x.end():]}](#{i})'
            seen['number kept'] += 1
            kept[(text[-40:], where)] += 1
        return f'[{text}](#{i})'
    return LINK.sub(link, t)


kept = Counter()


def inline(s, gothic=False):
    """One run of source text as LaTeX."""
    s = re.sub(r'\s*<!--.*?-->', '', s, flags=re.S)
    return Run(s, gothic).go()


class Run:
    def __init__(self, s, gothic):
        self.s, self.g = s, gothic

    def go(self):
        s, out, i = self.s, [], 0
        while i < len(s):
            c, rest = s[i], s[i:i + 700]
            if c == '⟦':
                m = PAGE.match(s, i)
                out.append(rf'\oldpage{{{m[1]}}}')
            elif c == '⟪':
                m = re.compile(r'⟪([^⟫]+)⟫').match(s, i)
                out.append(rf'\pref{{{m[1]}}}')
            elif c == '@' and (m := ANCHOR.match(s, i)):
                out.append(rf'\target{{{m[1]}}}')
            elif c == '[' and (m := LINK.match(s, i)):
                out.append(rf'\xref{{{m[2]}}}{{{Run(m[1], self.g).go()}}}')
            elif rest.startswith('^['):
                j = self.close(i + 1, '[', ']')
                out.append(rf'\footnote{{{Run(s[i + 2:j], self.g).go()}}}')
                i = j + 1
                continue
            elif c == '{':
                j = self.close(i, '{', '}')
                t = s[i + 1:j]
                m = re.match(r'(\w+)\|', t)
                if m:
                    body = Run(t[m.end():], self.g).go()
                    k = m[1]
                    out.append(rf'\nigra{{{body}}}' if k == 'n' else rf'\quoted{{{body}}}' if k == 'q'
                               else rf'\lbl{{{build.CLASS[k]}}}{{{body}}}')
                else:
                    out.append(rf'\rub{{{Run(t, False).go()}}}' if not self.g else rf'\beside{{rubric}}{{{Run(t, False).go()}}}')
                i = j + 1
                continue
            elif c == '_' and (m := re.compile(r'_([^_]+)_').match(s, i)):
                out.append(rf'\emph{{{Run(m[1], self.g).go()}}}')
            elif c in '℣℟':
                n = 'Vbar' if c == '℣' else 'Rbar'
                m = re.compile(r'(.\.) ?|.').match(s, i)
                out.append(rf'\{n}~' if m[1] and m[0][-1] == ' ' else rf'\{n}{{}}' if m[1] else rf'\{n[0]}sign{{}}')
            elif c == '✠':
                out.append(r'\crux{}')
                i += 1
                continue
            elif m := re.compile(r' ([:;!?»*†])').match(s, i):
                out.append(('~' if m[1] in '*†' else r'\,') + m[1])
            elif c == '«' and s[i + 1:i + 2] == ' ':
                m = re.compile('« ').match(s, i)
                out.append(r'«\,')
            elif c in '^{}\\⟦⟧@_':
                if s[i:i + 2] == r'\*':
                    out.append('*')
                    i += 2
                    continue
                ERR.append(f'cannot read "{c}" in: {s[max(0, i - 40):i + 60]}'); i += 1; continue
            else:
                out.append(ESC.get(c) or (c.translate(ACUTE) if self.g else c))
                i += 1
                continue
            i = m.end()
        return ''.join(out)

    def close(self, i, a, b):
        n = 0
        for j in range(i, len(self.s)):
            n += (self.s[j] == a) - (self.s[j] == b)
            if n == 0:
                return j
        raise SystemExit('unbalanced: ' + self.s[i:i + 80])


INIT = re.compile(r'((?:⟦[^⟧]+⟧|@[\w-]+@|\s)*)(\*\s*)?\^(\^)?(\w)(-minor)?\^')


def initial(b):
    """(before, LaTeX of the initial or '', rest)"""
    m = INIT.match(b)
    if not m:
        return '', '', b
    seen['initial'] += 1
    cmd = rf'\CutInitial{{{m[4]}}}{{{m[4]}{m[5] or ""}}}' if m[3] else rf'\Initial{{{m[4]}}}'
    return m[1], cmd + ('*~' if m[2] else ''), b[m.end():]


def heading(lines, top=True):
    out = []
    for ln in lines:
        out += [rf'\oldpage{{{p}}}' for p in PAGE.findall(ln)]
        ln = re.sub(r'\s*<!--.*?-->', '', PAGE.sub('', ln)).strip()
        m = re.fullmatch(r'= (.*?)(?: #([\w-]+))?', ln)
        parts = [p.split(': ', 1) for p in m[1].split(' ; ')]
        cls = parts[0][0]
        seen['= ' + cls] += 1
        label = rf'\label{{{m[2]}}}' if m[2] else ''
        if cls in NOT_HEADS:
            text = ' '.join(rf'\beside{{{c}}}{{{inline(t)}}}' for c, t in parts)
            out.append(rf'\under{{{(rf"\target{{{m[2]}}}" if m[2] else "") + text}}}')
            continue
        title = [inline(lower(parts[0][1]) if '](#' not in parts[0][1] else parts[0][1], True)]
        for c, t in parts[1:]:
            title.append(rf'\beside{{{c}}}{{{inline(t)}}}' if c in NOT_HEADS or '](#' in t else inline(lower(t), True))
        keys = ''
        if cls in MARKED:
            text = LINK.sub(r'\1', parts[0][1])
            text = re.sub(r'\{(?:\w+\|)?([^{}]*)\}|_', lambda x: x[1] or '', re.sub('⟪[^⟫]*⟫', '', text)).strip(' ¶[]():,;')
            text = lower(text)
            keys = f'[bookmark={{{inline(text)}}}'
            if MARKED[cls] < 3:
                short = text if len(text) <= 58 else re.sub(r'[ ,;(]+[^ ]*$', '', text[:58]) + ' …'
                keys += f',running={{{inline(short, True)}}}'
            keys += ',placement=normal' if cls == 'part' and not top else ''
            keys += ']'
        sep = '\n  '
        out.append(rf'\heading{{{cls}}}{keys}{{{sep.join(title)}{label}}}')
    return '\n'.join(out)


def table(lines, stem, k):
    rows = [[c.strip() for c in re.split(r'(?<!\\)\|(?![^{}]*\})', ln.strip()[1:-1])] for ln in lines]
    n = len(rows[0])
    if any(len(r) != n for r in rows):
        raise SystemExit(f'uneven table in {stem}: {lines[0][:80]} {[len(r) for r in rows]}')
    cells = [[inline(c) for c in r] for r in rows]
    body = lambda rs: ' \\\\\n'.join(' & '.join(r) for r in rs) + r' \\'
    head = r'\tagpdfsetup{table/header-rows={1}}'
    if 'kalendarium' in stem:
        return ('{\\small\\tabcolsep=5pt\\noindent' + head + '\n\\begin{tabular}{@{}rcrr>{\\raggedright\\arraybackslash}p{236pt}@{}}\n'
                + body(cells) + '\n\\end{tabular}\\par}')
    if len(rows) < 6:                                   # golden numbers, epacts, letters
        if n == 20:                                     # nineteen years: two rows of ten and nine
            a = [r[:11] for r in cells]
            b = [[r[0], *r[11:], ''] for r in cells]
            return '\n'.join('\\begin{smalltable}' + head + '\n\\begin{tabular}{@{}l*{10}{c}@{}}\n' + body(x) + '\n\\end{tabular}\n\\end{smalltable}' for x in (a, b))
        return ('\\begin{smalltable}\\small\\tabcolsep=5pt' + head + f'\n\\begin{{tabular}}{{*{{{n}}}{{c}}}}\n' + body(cells) + '\n\\end{tabular}\n\\end{smalltable}')
    if 'tabellae' in stem:
        up = [cells[0][0]] + [rf'\upright{{{c}}}' for c in cells[0][1:]]
        return ('\\begin{widetable}\\scriptsize' + head + f'\n\\begin{{tabular}}{{@{{}}>{{\\raggedright\\arraybackslash}}p{{78pt}}*{{{n - 1}}}{{c}}@{{}}}}\n'
                + body([up]) + '\n' + body(cells[1:]) + '\n\\end{tabular}\n\\end{widetable}')
    up = [rf'\upright{{{c}}}' for c in cells[0]] if n > 10 else cells[0]
    if n == 10:
        spec = r'@{}c>{\raggedright\arraybackslash}p{88pt}llllllcl@{}'
        up = [rf'\upright{{{c}}}' for c in cells[0]]
    elif n == 14:
        up = [rf'\parbox[b]{{28pt}}{{\centering {c}}}' if k in (0, 1, 2, 10, 11, 13) else c for k, c in enumerate(cells[0])]
        spec = 'cccc' + 'llllll' + 'cclc'
    else:
        spec = r'@{}c>{\raggedright\arraybackslash}p{44pt}*{' + str(n - 2) + '}{c}@{}'
    tab = f'\\begin{{tabular}}{{{spec}}}\n' + body([up]) + '\n' + body(cells[1:]) + '\n\\end{tabular}'
    if n == 14:
        tab = '\\rotatebox{90}{' + tab + '}'
    return '\\begin{widetable}' + (r'\scriptsize' if n == 10 else r'\tabcolsep=2.1pt' if n == 14 else '') + head + '\n' + tab + '\n\\end{widetable}'


PIC = dict(headpiece='headpiece', tailpiece='tailpiece', ornament='ornament', picture='illustration')


def block(b, stem, k, top=True):
    b = re.sub(r'\s*<!--.*?-->', '', b, flags=re.S).strip()
    if not b:
        return ''
    b = re.sub(r'^\{(\^\w\^)', r'\1{', b)              # an initial that opens a rubric
    lead = ''
    while m := re.match(r'⟦([^⟧]+)⟧\s*(?=$|[=/|!-] )', b):
        lead += rf'\oldpage{{{m[1]}}}' + '\n'
        b = b[m.end():]
    if not b:
        return lead.rstrip()
    lines = b.split('\n')
    if lines[0].startswith('= '):
        return lead + heading(lines, top)
    if lines[0].startswith('! '):
        name, cls, alt = lines[0][2:].split(' | ')
        if len(lines) > 1:
            raise SystemExit('text after a picture: ' + b[:80])
        return lead + rf'\{PIC[cls]}{{{name}}}{{{inline(alt)}}}'
    if lines[0].startswith('/ ') or lines[0] == '/':
        lines = [re.sub(r'^(⟦[^⟧]+⟧)?/ ?', r'\1', ln) for ln in lines]
        pre, init, lines[0] = initial(lines[0])
        body = '\\\\\n'.join(inline(ln) for ln in lines)
        return lead + '\\begin{verse*}\n' + inline(pre) + (init or r'\versestart ') + body + ('\\EndInitial' if init else '') + '\n\\end{verse*}'
    if lines[0].startswith('| '):
        return lead + table(lines, stem, k)
    if lines[0].startswith('- '):
        return lead + '\n'.join(rf'\entry{{{inline(ln[2:])}}}' for ln in lines)
    pre, init, rest = initial(' '.join(lines))
    return lead + inline(pre) + init + inline(rest) + (r'\EndInitial' if init else '')


def wide(b):
    return b.startswith('| ') and b.count('\n') > 5


def page_blocks(t, stem):
    """Blocks as LaTeX; wide tables and their titles go across the page, not into a column."""
    src = [b for b in re.split(r'\n\s*\n', t.strip()) if re.sub(r'<!--.*?-->|\s', '', b, flags=re.S)]
    out, single = [], 'kalendarium' in stem
    one = single
    for k, b in enumerate(src):
        if not single:
            # text between two such tables, notes for instance, stays with them
            now = wide(b) or b.startswith('= ') and any(wide(x) for x in src[k + 1:k + 2]) \
                or one and any(wide(x) for x in src[k + 1:k + 13])
            if now != one:
                out.append(r'\singlepages' if now else r'\doublepages')
                one = now
        # a headpiece stands on the same page as the title of its part
        if b.startswith('! ') and '| headpiece |' in b and any('= part: ' in x for x in src[k + 1:k + 2]):
            out.append(r'\clearpage')
        after = k and '| headpiece |' in src[k - 1]
        out.append(block(b, stem, k, not after))
    if one and not single:
        out.append(r'\doublepages')
    return out


def volume(vol):
    name = vol.name
    taken, old, page = set(), {}, None
    files = sorted(vol.glob('*.txt'))
    src = {f: build.expand(f.stem, f.read_text(), taken) for f in files}
    for t in src.values():                              # printed page of every target
        for m in re.finditer(r'⟦([^⟧]+)⟧|@([\w-]+)@|^(?:⟦[^⟧]+⟧)?= .* #([\w-]+)$', re.sub(r'<!--.*?-->', '', t, flags=re.S), re.M):
            if m[1]:
                page = m[1]
            else:
                p = PAGE.findall(m[0])
                old[m[2] or m[3]] = page = p[0] if p else page
    out = OUT / name
    out.mkdir(parents=True, exist_ok=True)
    main, style = [], 'roman'
    for f in files:
        t = pages(src[f], old)
        blocks = page_blocks(t, f.stem)
        (out / f'{f.stem}.tex').write_text('\n\n'.join(b for b in blocks if b) + '\n')
        first = PAGE.search(t)
        now = 'bracketed' if first and first[1][0] == 'C' else 'arabic' if first and first[1].isdigit() else style
        if now != style:
            main.append(rf'\start{now}')
            style = now
        single = 'kalendarium' in f.stem
        main.append((r'\singlepages' + '\n' if single else '') + rf'\input{{{name}/{f.stem}}}' + ('\n' + r'\doublepages' if single else ''))
    title = PARS[name]
    (OUT / f'{name}.tex').write_text(rf'''% Written by tools/latex.py; the text is in {name}/, the typography in breviarium.sty.
\DocumentMetadata{{lang=la,pdfversion=2.0,pdfstandard=ua-2,tagging=on}}
\documentclass[10pt,twoside,twocolumn]{{book}}
\usepackage{{breviarium}}
\hypersetup{{pdftitle={{Breviarium Romanum: {title}}}}}
\begin{{document}}
\onecolumn
\thispagestyle{{empty}}
\vspace*{{\stretch{{1}}}}
\heading{{volume}}[start-code=\relax]{{Breviarium Romanum}}
\under{{\gothic\fontsize{{22}}{{26}}\selectfont {title}}}
\vspace*{{\stretch{{2}}}}
\twocolumn
\startroman
''' + '\n'.join(main) + '\n\\end{document}\n')


if __name__ == '__main__':
    for v in sorted((ROOT / 'src').iterdir()):
        if v.is_dir() and (len(sys.argv) < 2 or v.name in sys.argv[1:]):
            print(v.name)
            volume(v)
    print(dict(seen))
    print('numbers kept:', kept.most_common(60))
    if ERR:
        raise SystemExit('\n'.join(ERR))
