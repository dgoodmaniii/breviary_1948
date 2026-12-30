#!/usr/bin/env python3
"""Write the LaTeX sources in latex/ from the compact page sources in src/.

Usage: python3 breviarium/tools/latex.py [volume ...]     (then latex/make.sh)

The page numbers in cross-references are those of the 1948 edition; here they
become \\pref{id}, the page of the target in the new setting.
"""
import re
import sys
from collections import Counter
from difflib import SequenceMatcher

import build
from build import ANCHOR, LINK, PAGE, ROOT

OUT = ROOT / 'latex'
PARS = {'0-praeliminaria': 'Præliminaria', '1-hiemalis': 'Pars Hiemalis', '2-verna': 'Pars Verna', '3-aestiva': 'Pars Aestiva', '4-autumnalis': 'Pars Autumnalis'}
ACUTE = str.maketrans('áéíóúýǽǿÁÉÍÓÚÝñâè', 'aeiouyæœAEIOUYnae')
ESC = {'&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '~': r'\textasciitilde{}'}
NOT_HEADS = ('rank', 'rubric', 'citation', 'subtitle')
MARKED = dict(part=0, section=1, title=1, season=1, order=1, day=2, feast=2, office=2, hour=3)
ORDER = ['0-praeliminaria', '1-hiemalis', '2-verna', '3-aestiva', '4-autumnalis']   # 0: the front matter of volume 1
SMALL = set('privilegiata ac ad alia aliæ ante cum communi de die dies disposita dispositum et ex extra in infra inter juxta omnes per '
            'persolvendi post pro proximo singulos ultima utrisque vel faciendæ classis ordinis simplici'.split())
seen = Counter()
ERR = []


def lower(t, start=True):
    """AD MATUTINUM -> Ad Matutinum: titling capitals for words printed all in capitals."""
    first = start

    def word(m):
        nonlocal first
        w, start = m[0], first
        first = False
        if len(w) < 2 or not w.isupper() or re.fullmatch('[IVXLCM]+', w):
            return w
        if w == 'SS':
            return 'Ss'
        if not re.search('[AEIOUYÆŒÁÉÍÓÚÝǼ]', w):       # DD., an abbreviation
            return w
        return w.lower() if w.lower() in SMALL and not start else w.capitalize()

    return re.sub(r'[^\W\d_]+', word, t)


def clean(t):
    """The bare words of a heading, for bookmarks and running heads."""
    t = LINK.sub('', re.sub(r'<!--.*?-->|⟦[^⟧]*⟧|⟪[^⟫]*⟫|\(\[[^\]]*\]\(#[^)]*\)\)', '', t))
    t = re.sub(r'\{(?:\w+\|)?([^{}]*)\}|_', lambda x: x[1] or '', t)
    return lower(re.sub(r'\s+', ' ', re.sub(r'\[\s*\]', '', t)).strip(' ¶[]():,;'))


class Place:
    """Where we are in the book: what the running heads say, and which headings are minor ones."""
    OWN = re.compile(r'\d+-(officium-|psalmi-|septem|ordo-|benedict|itiner|preces|litaniae|index)')
    WEEKDAY = re.compile(r'(FERIA (SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)|SABBATO|DOMINICA)$')

    def __init__(self):
        self.part = self.major = self.sunday = ''
        self.stem = ''
        self.clear()

    def clear(self):
        self.sect = self.day = self.feast = self.hour = ''

    @property
    def mode(self):
        for k in ('Ordinarium', 'Psalterium', 'Proprium de', 'Proprium Sanctorum', 'Commune'):
            if self.part.startswith(k):
                return 'own' if self.OWN.match(self.stem) else k
        return 'own' if self.OWN.match(self.stem) else 'front' if not self.part else 'Proprium Sanctorum'

    def minor(self, cls, text):
        """Headings of parts within an Hour are no larger than those of the psalms."""
        if self.mode in ('Ordinarium', 'Psalterium'):
            if cls == 'title':
                return text.startswith(('Suffragium', 'Commemoratio'))
            return cls in ('season', 'day', 'feast', 'office', 'section', 'order') and not (cls == 'day' and self.WEEKDAY.match(text))
        return (cls == 'season' and not re.match('[IVX]+ ', text) or cls == 'section' and text.startswith('¶')
                or cls == 'office' and text.startswith('In Officio') or cls == 'feast' and text.startswith('Pro '))

    def see(self, cls, raw):
        if cls not in ('part', 'section', 'title', 'season', 'day', 'feast', 'office', 'hour') or self.minor(cls, raw):
            return
        text, mode = clean(raw), self.mode
        if cls == 'part':
            self.clear()
            self.part = self.major = text
            self.sunday = ''
            self.part = {'Psalterium Breviarii Romani': 'Psalterium'}.get(text, text)
            self.major = self.part
        elif raw.startswith('FESTA'):
            self.clear()
            self.sect = text
        elif cls == 'hour':
            self.hour = text
        elif cls == 'section' or cls == 'office' and mode == 'own':
            self.clear()
            if mode in ('own', 'front') and not text.startswith('Pius'):
                self.major = text
            self.sect = text
        elif cls in ('title', 'season'):
            if mode == 'Ordinarium':
                self.hour = '' if raw.isupper() else text
            elif mode != 'Psalterium':
                self.clear()
                self.sect = text
        elif cls == 'day':
            self.day, self.feast, self.hour = text, '', ''
            if text.startswith('Dominica'):
                self.sunday = 'Dom.' + text[8:]
            elif text.startswith('Die'):
                self.sunday = ''
            elif mode == 'Proprium de' and self.WEEKDAY.match(raw) and self.sunday:
                self.day += ' post ' + self.sunday
        else:
            self.feast, self.hour = (self.feast + ' ' + text).strip() if cls == 'feast' and self.feast and not self.hour else text, ''

    def recto(self):
        hour = self.hour[:1].lower() + self.hour[1:]
        if self.mode in ('Ordinarium',):
            out = self.hour
        elif self.mode == 'Proprium Sanctorum':
            out, hour = ' — '.join(x for x in (self.day, self.feast) if x) or self.sect, ''
        elif self.mode == 'Proprium de':
            out = ' — '.join(x for x in (self.day, self.feast) if x)
        else:
            out = self.sect or self.day
            if self.mode == 'Psalterium':
                out = self.day
        full = f'{out} {hour}'.strip() if hour and self.mode != 'Ordinarium' else out
        if len(full) > 68:
            full = out
        if len(full) > 68 and self.feast and self.day:
            full = self.feast
        if len(full) > 68:
            full = re.sub(r'[ ,;(—]+[^ ]*$', '', full[:66]) + ' …'
        return full or self.major


at = Place()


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


# Crosses where he who prays signs himself.  The print has none in these places; its general rubrics
# ask for one on the lips and for the great one (XIII, 1; XV, 2); the rest are from use: on the heart,
# at the canticles from the Gospel, and at the blessing of Compline.
SIGNS = {'☩': r'\signself{}', '✚': r'\signlips{}', '☨': r'\signheart{}'}
ADJUTORIUM = re.compile(r'\d+-(ordinarium|psalterium|sabbato-sancto|dominica-resurrectionis)')   # at Prime and Compline

BLESSINGS = re.compile(r'\d+-(benedictiones|ordo-commendationis|benedictio-mensae)')


def signs(b, stem):
    n = [0] * 7
    # not where the verse is part of a responsory, said to be left out, or among the Preces
    b, n[0] = re.subn(r'((?:^\^D\^|^@domine-labia-mea@\^D\^|℣\. \[?D)ómine, lábia mea)(?=\.| apéries\.)', r'\1 ✚', b, flags=re.M)
    b, n[1] = re.subn(r'(℣\. \[?Deus,?) (?=in adjutórium(?:\.| meum inténde\. ℟\. (?:⟦\d+⟧ ?)?Dómine, ad adjuvándum me (?:⟦\d+⟧ ?)?festína\.(?! \{Et dicitur ter| ℣\. Sanctus Deus)))', r'\1 ☩ ', b)
    if ADJUTORIUM.match(stem):
        b, n[2] = re.subn(r'(℣\. Adjutórium) (?=nostrum(?:\.| in nómine Dómini))', r'\1 ☩ ', b)
    b, n[3] = re.subn(r'(℣\. Convérte nos,) (?=Deus(?:\.|, salutáris))', r'\1 ☨ ', b)
    b, n[4] = re.subn(r'(^\^(?:M\^agníficat|N\^unc dimíttis|B\^enedíctus)) (?=\* |servum tuum, Dómine|(?:† )?Dóminus, Deus Israël, \* quia visitávit)', r'\1 ☩ ', b, flags=re.M)
    b, n[5] = re.subn(r'(Benedícat et custódiat nos omnípotens et miséricors Dóminus,) (?=Pater, et Fílius)', r'\1 ☩ ', b)
    if BLESSINGS.match(stem):                       # the crosses of the print; those by a signature or seal stay
        n[6] = b.count('✠')
        b = b.replace('✠', '☩')
    for k, x in zip(('labia', 'Deus in adj.', 'Adjutorium', 'Converte', 'canticles', 'Compline', 'blessings'), n):
        seen['cross: ' + k] += x
    return b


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
            elif c in SIGNS:
                out.append(SIGNS[c])
                i += 1
                continue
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
    cmd = rf'\Initial{{{m[4]}}}'                        # woodcuts of the 1948 edition too
    return m[1], cmd + ('*~' if m[2] else ''), b[m.end():]


def heading(lines, span=False):
    out, todo = [], []
    for ln in lines:
        out += [rf'\oldpage{{{p}}}' for p in PAGE.findall(ln)]
        ln = re.sub(r'\s*<!--.*?-->', '', PAGE.sub('', ln)).strip()
        m = re.fullmatch(r'= (.*?)(?: #([\w-]+))?', ln)
        parts = [p.split(': ', 1) for p in m[1].split(' ; ')]
        todo.append((parts, m[2], at.minor(*parts[0])))
        at.see(*parts[0])
    split = []
    for parts, ident, minor in todo:                    # each name keeps its own rubric under it:
        group, first = [], True                         # Ss. Nazarii et Celsi | Mm., || Victoris I | Papæ et Mart.
        for c, x in parts:
            if group and group[-1][0] == 'rubric' and group[0][0] not in NOT_HEADS and c != 'rubric':
                split.append((group, ident, minor, first))
                group, ident, first = [], None, False
                seen['heading in two'] += 1
            group.append((c, x))
        split.append((group, ident, minor, first))
    for parts, ident, minor, first in split:            # the running head is that of the whole block
        cls, raw = parts[0]
        seen['= ' + cls] += 1
        label = rf'\label{{{ident}}}' if ident else ''
        if cls in NOT_HEADS:
            text = ' '.join(rf'\beside{{{c}}}{{{inline(lower(t, not k))}}}' for k, (c, t) in enumerate(parts))
            out.append(rf'\under{{{(rf"\target{{{ident}}}" if ident else "") + text}}}')
            continue
        title, below = [inline(lower(raw), True)], []
        for c, t in parts[1:]:
            if c == 'rubric':                           # a rubric has a line to itself
                below.append(rf'\beside{{{c}}}{{{inline(lower(t))}}}')
            elif c == 'subtitle' and cls in ('section', 'title'):  # and so has a subtitle
                below.append(rf'\undertitle{{{inline(lower(t), True)}}}')
            else:
                title.append(rf'\beside{{{c}}}{{{inline(lower(t))}}}' if c in NOT_HEADS or '](#' in t else inline(lower(t), True))
        keys = []
        if cls in MARKED and not minor and first:
            keys.append(f'bookmark={{{inline(clean(raw))}}}')
            if span:
                keys.append('placement=normal') if cls == 'part' else None
            else:
                keys.append(f'running={{{inline(at.recto(), True)}}}')
                if cls in ('part', 'section', 'office', 'title', 'season'):
                    out.append(major())
        sep = '\n  '
        if cls == 'capitulum':                          # printed also as Capit.: a line across the column
            title[0], sep = 'Capitulum', '\\hfill\n  '
        out.append(rf'\heading{{{"minor-" * minor}{cls}}}{"[" + ",".join(keys) + "]" if keys else ""}{{{sep.join(title)}{label}}}')
        if below:
            out.append(rf'\under{{{" ".join(below)}}}')
    return '\n'.join(out)


def major():
    return rf'\majorpart{{{inline(at.major, True)}}}'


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
        up = [cells[0][0]] + [rf'\slanted{{{c}}}' for c in cells[0][1:]]
        pitch, room = ('11.8pt', '62pt') if n > 12 else ('16pt', '64pt')
        return ('\\begin{widetable}\\scriptsize\\tabcolsep=0pt' + head + f'\n\\begin{{tabular}}{{@{{}}>{{\\raggedright\\arraybackslash}}p{{78pt}}@{{\\hskip4pt}}*{{{n - 1}}}{{w{{c}}{{{pitch}}}}}@{{\\hskip{room}}}}}\n'
                + body([up]) + '\n' + body(cells[1:]) + '\n\\end{tabular}\n\\end{widetable}')
    up = [rf'\slanted{{{c}}}' for c in cells[0]] if n > 10 else cells[0]
    if n == 10:
        spec = r'@{}w{c}{14pt}>{\raggedright\arraybackslash}p{88pt}llllllw{c}{14pt}l@{}'
        up = [rf'\slanted{{{c}}}' for c in cells[0]]
    elif n == 14:
        up = [rf'\parbox[b]{{28pt}}{{\centering {c}}}' if k in (0, 1, 2, 10, 11, 13) else c for k, c in enumerate(cells[0])]
        spec = 'cccc' + 'llllll' + 'cclc'
    else:
        spec = r'@{}w{c}{19pt}>{\raggedright\arraybackslash}p{44pt}*{' + str(n - 2) + r'}{w{c}{19pt}}@{\hskip20pt}'
    tab = f'\\begin{{tabular}}{{{spec}}}\n' + body([up]) + '\n' + body(cells[1:]) + '\n\\end{tabular}'
    if n == 14:
        tab = '\\rotatebox{90}{' + tab + '}'
    return '\\begin{widetable}' + (r'\scriptsize\tabcolsep=2.1pt' if n == 10 else r'\tabcolsep=2.1pt' if n == 14 else '') + head + '\n' + tab + '\n\\end{widetable}'


PIC = dict(headpiece='headpiece', picture='illustration')
SIZE = {'2-27-40.png': '[.5]'}               # the Crucifixion, at half the width of the column
RULES = ('tailpiece', 'ornament')          # decorative rules: in the text, but not typeset


def block(b, stem, k):
    b = re.sub(r'\s*<!--.*?-->', '', b, flags=re.S).strip()
    if not b:
        return ''
    b = signs(b, stem)
    b = re.sub(r'^\{(\^\w\^)', r'\1{', b)              # an initial that opens a rubric
    lead = ''
    while m := re.match(r'⟦([^⟧]+)⟧\s*(?=$|[=/|!-] )', b):
        lead += rf'\oldpage{{{m[1]}}}' + '\n'
        b = b[m.end():]
    if not b:
        return lead.rstrip()
    lines = b.split('\n')
    if lines[0].startswith('= '):
        return lead + heading(lines)
    if lines[0].startswith('! '):
        name, cls, alt = lines[0][2:].split(' | ')
        if len(lines) > 1:
            raise SystemExit('text after a picture: ' + b[:80])
        if cls in RULES:
            seen['rule left out'] += 1
            return lead.rstrip()
        return lead + rf'\{PIC[cls]}{SIZE.get(name, "")}{{{name}}}{{{inline(alt)}}}'
    if lines[0].startswith('/ ') or lines[0] == '/':
        lines = [re.sub(r'^(⟦[^⟧]+⟧)?/ ?', r'\1', ln) for ln in lines]
        pre, init, lines[0] = initial(lines[0])
        body = [inline(lower(ln) if k else body1(ln, init)) for k, ln in enumerate(lines)]
        if len(lines) <= 12 and 'eléison' not in b:     # a stanza is one paragraph; litanies keep their lines
            seen['stanza'] += 1
            text = re.sub(r'\\versebar\n(?=(\\oldpage\{[^}]*\})?Amen\b)', '\n', '\\versebar\n'.join(body))    # no bar before Amen
            return lead + inline(pre) + init + text + ('\\EndInitial' if init else '')
        body = '\\\\\n'.join(body)
        return lead + '\\begin{verse*}\n' + inline(pre) + (init or r'\versestart ') + body + ('\\EndInitial' if init else '') + '\n\\end{verse*}'
    if lines[0].startswith('| '):
        return lead + table(lines, stem, k)
    if lines[0].startswith('- '):
        return lead + '\n'.join(rf'\entry{{{inline(ln[2:])}}}' for ln in lines)
    pre, init, rest = initial(' '.join(lines))
    return lead + inline(pre) + init + inline(body1(rest, init)) + (r'\EndInitial' if init else '')


def body1(t, init):
    """The word after an initial in small letters: H|ÆC dicit -> H|æc dicit."""
    if init:
        t = re.sub(r'^[^\W\d_]+', lambda m: m[0].lower() if m[0].isupper() else m[0], t)
    return lower(t)


def wide(b):
    return b.startswith('| ') and b.count('\n') > 5


def split_span(src, k):
    """A headpiece or a great division at block k: (blocks that go across the page, blocks left over)."""
    lead = [src[k]] if '| headpiece |' in src[k] else []
    n = k + len(lead)
    lines = [ln for ln in src[n].split('\n')] if n < len(src) and '= ' in src[n][:12] else []
    head = []
    great = bool(lines) and any(re.match(r'(⟦[^⟧]+⟧)?= part: ', x) for x in lines)
    stop = r'(⟦[^⟧]+⟧)?= (?!part|title|subtitle|rubric)' if great else r'(⟦[^⟧]+⟧)?= (hour|nocturn|psalm|oration|lesson)'
    while lines and not re.match(stop, lines[0]):
        head.append(lines.pop(0))
    n += 1 if head or lines else 0
    more = []
    if great and not lines and n < len(src) and re.match(r'= title: [A-Z ÆŒ]+( #\S+)?$', src[n]):
        more.append(src[n])
        n += 1
    if great and not lines and n < len(src) and src[n].startswith('! ') and '| ornament |' in src[n]:
        more.append(src[n])
        n += 1
    return lead, '\n'.join(head), more, (['\n'.join(lines)] if lines else []) + src[n:]


def page_blocks(t, stem):
    """Blocks as LaTeX.  Across both columns go headpieces with their headings, the great
    divisions, and wide tables with their titles."""
    at.stem = stem
    src = [b.strip() for b in re.split(r'\n\s*\n', t.strip()) if re.sub(r'<!--.*?-->|\s', '', b, flags=re.S)]
    out, single = [], 'kalendarium' in stem
    one, k = single, 0
    while k < len(src):
        b = src[k]
        bare = PAGE.sub('', b).strip()
        near = any(wide(x) for x in src[k + 1:k + 4])
        if not single:
            # text between two such tables, notes for instance, stays with them
            now = wide(b) or bare.startswith('= title') and any(wide(x) for x in src[k + 1:k + 2]) \
                or at.mode == 'front' and bare.startswith('= section') and near \
                or one and any(wide(x) for x in src[k + 1:k + 13])
            if now != one:
                out.append(r'\singlepages' if now else r'\doublepages')
                one = now
        if not one and ('| headpiece |' in b or bare.startswith('= part: ')
                        or bare.startswith('= office: ') and k == 0 and 'officium-parvum' in stem
                        or at.mode == 'front' and bare.startswith('= section: ') and 'Pius' not in bare):
            if bare.startswith('= part: ') and '\n' not in bare and k + 1 < len(src) and '| headpiece |' in src[k + 1]:
                src[k:k + 2] = [src[k + 1], src[k]]     # the headpiece stands over the title, as in the other parts
            lead, head, more, rest = split_span(src, k)
            inner = [block(x, stem, k) for x in lead]
            if head:
                inner.append(heading(head.split('\n'), True))
            inner += [heading(x.split('\n'), True) if x.startswith('= ') else block(x, stem, k) for x in more]
            out.append(major() + '\n\\spanhead{%\n' + '\n'.join(x for x in inner if x) + f'}}{{{inline(at.recto(), True)}}}')
            src, k = rest, 0
            continue
        out.append(block(b, stem, k))
        k += 1
    if one and not single:
        out.append(r'\doublepages')
    return out


# Offices and prayers at the end of all four volumes: once only, after the front matter.
SHARED = re.compile(r'\d+-(officium-parvum|officium-defunctorum|psalmi-graduales|septem-psalmi|ordo-commendationis|preces-ante|litaniae-et|benedictiones-variae)')
WHOLE = re.compile(r'\d+-(benedictio-mensae|itinerarium)')     # these stay as printed in every volume


def sources():
    """{volume: {file: text}}.  Volume 0 is made of the front matter of volume 1 and of the
    offices and prayers common to all; psalms outside the Psalter become references to it."""
    vols, end, places = {v: {} for v in ORDER}, {}, {}
    for name in ORDER[1:]:
        taken = set()
        files = {f.stem: build.expand(f.stem, f.read_text(), taken) for f in sorted((ROOT / 'src' / name).glob('*.txt'))}
        old = ids(files)
        files = refer({s: pages(x, old) for s, x in files.items()}, name)
        for s, x in files.items():
            if SHARED.match(s):
                end.setdefault(re.sub(r'^\d+-', '', s), {})[name[0]] = (s, x)
            else:
                vols[ORDER[0] if s.startswith('00') else name][s] = x
    vols[ORDER[0]].update(shared(end))
    return vols


def words(blocks):
    t = re.sub(r'\^+(\w)[^\^]*\^+', r'\1', ' '.join(blocks))
    return build.plain(t)


def same(a, b):
    """The same words, but for a spelling or two (prœlio, prælio)."""
    if abs(len(a) - len(b)) > 1:
        return False
    return a == b or sum(max(j - i, n - m) for op, i, j, m, n in SequenceMatcher(None, a, b, False).get_opcodes() if op != 'equal') <= 2


def opening(verse, more=0):
    """The first words of a psalm, to the end of a phrase; `more' words where that is not enough."""
    v = re.sub(r'<!--.*?-->|⟦[^⟧]*⟧|[*†]|@[\w-]+@', '', verse, flags=re.S)
    v = ' '.join(re.sub(r'\^+(\w)[^\^]*\^+', r'\1', v).split())
    v = re.sub(r' (?=[:;!?])', '', v)
    if more:
        return ' '.join(v.split()[:more]).rstrip(' ,:;.')
    least = 2 if len(' '.join(v.split()[:2])) > 8 else 4
    return ' '.join(re.match(rf'(?:\W*\w+){{1,{least}}}[^,:;.!?]*', v)[0].split()[:6]).rstrip(' ,:;')


def index(files):
    """Index of the psalms that are printed in full, by their opening words."""
    head = re.compile(r'(?:⟦[^⟧]+⟧)?= psalm: (?:Vel )?Psalmus (\d+)(?:, (\w+))?(?: ; .*?)? #([\w-]+)$')
    found = {}                                          # (number, part) -> [first verse, ids]
    for s, x in files.items():
        if 'novum-officium' in s:                       # another translation
            continue
        bs = [b.strip() for b in re.split(r'\n\s*\n', x) if b.strip()]
        for k, b in enumerate(bs[:-1]):
            m = head.match(b.split('\n')[-1])
            if m:
                n = k + 1
                while re.match(r'(\{[^{}]*\}|⟦[^⟧]*⟧|Ant[:>].*)$', bs[n]):
                    n += 1
                found.setdefault((int(m[1]), m[2] or ''), [bs[n], []])[1].append(m[3])
    name = {k: opening(v[0]) for k, v in found.items()}
    for more in range(3, 10):                           # Dóminus regnávit, decórem | exsúltet | irascántur
        n = Counter(clean(x) for x in name.values())
        for k, x in name.items():
            if n[clean(x)] > 1 and more > len(x.split()):
                name[k] = opening(found[k][0], more)
    n = Counter(clean(x) for x in name.values())
    for k, x in name.items():                           # one line each, where that is enough to tell them apart
        w = x.split()
        while len(' '.join(w)) > 29 and len(w) > 3:
            w.pop()
        short = ' '.join(w).rstrip(' ,:;')
        short = re.sub(r'( (a|ad|de|et|ex|in|me|qui|quæ|sunt|cum|ejus:))+$', '', short)
        if len(short.split()) > 2 and n[clean(x)] > 1 or len(short.split()) > 2 and not any(j != k and clean(y).startswith(clean(short)) for j, y in name.items()):
            name[k] = short
    out = [r'\opensection', heading(['= section: Index Psalmorum #index-psalmorum'])]
    letter = ''
    for k in sorted(name, key=lambda k: (build.plain(name[k]), k)):
        first = build.plain(name[k])[0][0]
        if letter and first != letter:
            out.append(r'\indexspace')
        letter = first
        number = f'{k[0]}, {k[1]}' if k[1] else str(k[0])
        out.append(rf'\psalmentry{{\xref{{{found[k][1][0]}}}{{{inline(name[k])}}}}}{{{number}}}{{' +
                   ', '.join(rf'\xref{{{i}}}{{\pref{{{i}}}}}' for i in found[k][1]) + '}')
    seen['psalms in an index'] += len({k[0] for k in name})
    return '\n\n'.join(out) + '\n'


def refer(files, name):
    """Outside the Psalter, a psalm that stands there word for word is a reference to it."""
    head = re.compile(r'(?:⟦[^⟧]+⟧)?= psalm: Psalmus (\d+)(?:, (\w+))?(?: #([\w-]+))?$')
    stop = re.compile(r'Ant[:>]|†?\s*\{|= |! |[℣℟|/\[@]|(Glória Patri|Réquiem ætérnam)\b')
    cut = {s: [b.strip() for b in re.split(r'\n\s*\n', x) if b.strip()] for s, x in files.items()}

    def verses(bs, k):
        n = k + 1
        while n < len(bs) and not stop.match(re.sub(r'<!--.*?-->|⟦[^⟧]*⟧', '', bs[n], flags=re.S).strip()):
            n += 1
        return bs[k + 1:n]

    psalter = {}                                        # number -> [(part, id, verses)]
    for s, bs in cut.items():
        for k, b in enumerate(bs):
            m = head.match(b.split('\n')[-1])
            if m and '-psalterium-' in s and m[3]:
                v = verses(bs, k)
                if len(words(v)) > 8:
                    psalter.setdefault(m[1], []).append((m[2], m[3], v))
    alias = {}
    for s, bs in cut.items():
        if '-psalterium-' in s or SHARED.match(s) or WHOLE.match(s):
            continue
        for k, b in enumerate(bs):
            m = head.match(b.split('\n')[-1])
            if not m or m[1] not in psalter:
                continue
            v = verses(bs, k)
            parts = {}
            for x in psalter[m[1]]:
                parts.setdefault(x[0], x)
            tries = [[x] for x in psalter[m[1]] if x[0] == m[2]]
            if not m[2] and None not in parts:
                tries.append([parts[x] for x in ('i', 'ii', 'iii', 'iv', 'v', 'vi') if x in parts])
            to = next((x for x in tries if same(words(sum((q[2] for q in x), [])), words(v))), None)
            if not to:
                left[f'{name}/{s}: Psalmus {m[1]}'] += len(v) > 3
                continue
            seen['psalm by reference'] += 1
            if m[3]:
                alias[m[3]] = to[0][1]
            first = opening(to[0][2][0])
            if len(to) == 1:
                line = f'{{ps|Psalmus {m[1]}{", " + m[2] if m[2] else ""}}} [{first}. {{⟪{to[0][1]}⟫}}](#{to[0][1]})'
            else:
                line = f'{{ps|Psalmus {m[1]}}} [{first}, {{{to[0][0]}. ⟪{to[0][1]}⟫}}](#{to[0][1]}){{;}} ' + '{;} '.join(
                    f'[{{{q[0]}. ⟪{q[1]}⟫}}](#{q[1]})' for q in to[1:])
            above = b.split('\n')[:-1]
            marks = PAGE.findall(b.split('\n')[-1]) + PAGE.findall(' '.join(v))
            text = ''.join(f'⟦{x}⟧' for x in marks) + line
            bs[k] = '\n'.join(above) + '\n\n' + text if above else text
            bs[k + 1:k + 1 + len(v)] = [''] * len(v)
    for s, bs in cut.items():
        t = '\n\n'.join(b for b in bs if b)
        files[s] = re.sub(r'(⟪|\(#)([\w-]+)(?=[⟫)])', lambda m: m[1] + alias.get(m[2], m[2]), t)
    return files


left = Counter()


def change(t, *pairs):
    for a, b in pairs:
        if t.count(a) != 1:
            raise SystemExit(f'{t.count(a)} times in the text: {a}')
        t = t.replace(a, b)
    return t


def between(t, a, b=None):
    i = t.index(a)
    return t[i:t.index(b, i) if b else None].strip()


def shared(end):
    """The common offices, from volume 1; what the others have for their own seasons is put in."""
    out = {}
    for n, by in end.items():
        stem, t = by['1']
        v2 = by['2'][1]
        if n.startswith('officium-parvum'):
            lent = '{Quod dicitur extra Festum Annuntiationis a Matutino Dominicæ I Quadragesimæ usque ad Nonam Sabbati sancti inclusive.}'
            assert lent in v2
            t = change(t, ('usque ad Nonam Sabbati post Cineres inclusive.}', 'usque ad Nonam Sabbati post Cineres inclusive.}\n\n' + lent),
                       ('{Ante Septuagesimam et in Festis B. Mariæ Virg. :}', '{Ante Septuagesimam, post Pascha et in Festis B. Mariæ Virg. :}'),
                       ('{Ante Septuagesimam et in Festis B. Mariæ Virg., omisso', '{Ante Septuagesimam, post Pascha et in Festis B. Mariæ Virg., omisso'))
            more = change(between(v2, '= season: II In Festo'), ('= season: II In', '= season: IV In'), ('= season: III Temp', '= season: V Temp'),
                          ('I Extra Tempus Paschale', 'I Per Annum'))
            t += '\n\n' + re.sub(r'officium-parvum-extra-tempus-paschale', 'officium-parvum-per-annum', more)
        elif n.startswith('preces-ante'):
            t = v2                                      # with the Allelúja of Paschal time
        out[stem] = t
    return out


def ids(files):
    """Printed page of every target."""
    old, page = {}, None
    for t in files.values():
        for m in re.finditer(r'⟦([^⟧]+)⟧|@([\w-]+)@|^(?:⟦[^⟧]+⟧)?= .* #([\w-]+)$', re.sub(r'<!--.*?-->', '', t, flags=re.S), re.M):
            if m[1]:
                page = m[1]
            else:
                p = PAGE.findall(m[0])
                old[m[2] or m[3]] = page = p[0] if p else page
    return old


def outside(tex, here, others):
    """Links into another book go to its PDF; its name stands before the page."""
    def swap(m):
        cmd, i = m.groups()
        if i in here:
            return m[0]
        v = next((v for v, there in others if i in there), None)
        if not v:
            raise SystemExit('no target ' + i)
        seen['link to another volume'] += 1
        return rf'\{cmd}out{{{v}}}{{{i}}}'
    tex = re.sub(r'\\(xref|pref)\{([^{}]+)\}', swap, tex)
    return re.sub(r'(\\prefout\{[^{}]+\}\{[^{}]+\}–)\\prefout', r'\1\\prefoutnum', tex)


def volume(name, vols):
    global at
    at = Place()
    here = ids(vols[name])
    others = [(v, ids(vols[v])) for v in (ORDER if name == ORDER[0] else ORDER[:1]) if v != name]
    out = OUT / name
    out.mkdir(parents=True, exist_ok=True)
    main, style, written = [], '', set()
    for stem, t in vols[name].items():
        first = PAGE.search(t)
        now = 'bracketed' if first and first[1][0] == 'C' else 'arabic' if first and first[1].isdigit() else style or 'roman'
        if name == ORDER[0] and SHARED.match(stem):
            now = 'arabic'
        if now != style:
            main.append(rf'\start{now}')
            style = now
        tex = '\n\n'.join(b for b in page_blocks(t, stem) if b) + '\n'
        written.add(out / f'{stem}.tex')
        (out / f'{stem}.tex').write_text(outside(tex, here, others))
        single = 'kalendarium' in stem
        main.append((r'\singlepages' + '\n' if single else '') + rf'\input{{{name}/{stem}}}' + ('\n' + r'\doublepages' if single else ''))
    at.stem = '99-index-psalmorum'
    written.add(out / f'{at.stem}.tex')
    (out / f'{at.stem}.tex').write_text(index(vols[name]))
    main.append(rf'\input{{{name}/{at.stem}}}')
    for f in set(out.glob('*.tex')) - written:             # moved to another volume
        f.unlink()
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
''' + '\n'.join(main) + '\n\\end{document}\n')


if __name__ == '__main__':
    vols = sources()
    for v in sys.argv[1:] or ORDER:
        print(v)
        volume(v, vols)
    print(dict(seen))
    print('psalms left in full:', dict(+left))
    print('numbers kept:', kept.most_common(60))
    if ERR:
        raise SystemExit('\n'.join(ERR))
