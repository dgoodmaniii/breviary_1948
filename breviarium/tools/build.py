#!/usr/bin/env python3
"""Build Pandoc Markdown in text/ from the compact page sources in src/.

Usage: python3 breviarium/tools/build.py        (notation: see CONVENTIONS.md)
Fails if a link target is neither defined nor listed in the volume's
pending.tsv, if an id is defined twice, or if page markers are out of order.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLASS = dict(ant='antiphon', inv='invitatory', ps='psalm', ben='blessing', br='responsory', abs='absolution', cap='capitulum', hymn='hymn', ver='versicle', sea='season', q='quotation', n='nigra')
# the text of a link may itself hold one level of brackets: a Commune page [29], or a span [355]{.rubric}
LINK = re.compile(r'\[((?:[^\[\]]|\[(?:[^\[\]]|\[[^\[\]]*\])*\](?!\())*)\]\(#([\w-]+)\)')
ANCHOR = re.compile(r'@([\w-]+)@ ?')
PAGE = re.compile(r'⟦([^⟧]+)⟧')


def printed(label):
    """C12 -> [12], C28-3 -> [28³]: the pages numbered in brackets from the Commune on."""
    if label == 'C33-4':
        return '[33⁴] (not numbered in print)'
    if re.fullmatch(r'[AH]\d+', label):   # volume 3: the two inserted booklets
        return f"{label[1:]} (booklet of {'the Assumption' if label[0] == 'A' else 'the Immaculate Heart'})"
    m = re.fullmatch(r'C(\d+)(?:-(\d))?', label)
    return f"[{m.group(1)}{'⁰¹²³⁴⁵⁶⁷⁸⁹'[int(m.group(2))] if m.group(2) else ''}]" if m else label


def roman(label):
    v = [dict(i=1, j=1, v=5, x=10, l=50, c=100)[c] for c in label]
    return sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))


def pdf_of(pages, label):
    """Scan file and page inside it for a printed page label (front matter: roman, row prefix r)."""
    if re.fullmatch('[ijvxlc]+', label):
        label = f'r{roman(label)}'
    m = re.fullmatch(r'(.*?)(\d+)', label)
    n = int(m.group(2))
    rows = [r for r in pages if r[0] == m.group(1) and int(r[1]) <= n]
    if rows:
        _, first, pdf, pos = max(rows, key=lambda r: int(r[1]))
        k = (int(pdf) - 1) * 50 + int(pos) - 1 + n - int(first)
        return k // 50 + 1, k % 50 + 1
    raise SystemExit(f'no scan page known for p. {label}')


def plain(t):
    t = re.sub(r'<!--.*?-->|⟦[^⟧]*⟧|@[\w-]+@|\{[^{}]*\}', '', t).replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('Æ', 'Ae')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower()
    return re.findall(r'[a-z]+', t)


def expand(name, text, taken, cues=True):
    """Psalm ids, and links from an antiphon's opening words to its full text.

    Ant: text    an antiphon        Ant> words    its opening words, printed before the psalm
    """
    code = re.sub(r'^\d+-(psalterium-)?', '', name)
    blocks = re.split(r'\n\s*\n', text.strip())
    for i, b in enumerate(blocks):
        m = re.match(r'(⟦[^⟧]+⟧)?= (?:psalm: )Psalmus (\d+)(?:, (\w+))?', b)
        if m and '#' not in b.split('\n')[0]:
            ident = 'psalmus-' + m[2] + ('-' + m[3] if m[3] else '')
            if ident in taken:
                ident += '-' + code
            k = 2
            base = ident
            while ident in taken:
                ident, k = f'{base}-{k}', k + 1
            first, *rest = b.split('\n')
            blocks[i] = '\n'.join([f'{first} #{ident}', *rest])
        taken.update(re.findall(r'#([\w-]+)$', blocks[i], re.M))
    if not cues:
        return '\n\n'.join(blocks)
    n = 0
    for i, b in enumerate(blocks):
        m = re.search(r'Ant> (.*?)( †.*)?$', b, re.S)
        if not m:
            continue
        cue = plain(m[1])
        for j in range(i + 1, len(blocks)):
            t = re.search(r'Ant: (.*)', blocks[j], re.S)
            if t and plain(t[1])[:len(cue)] == cue:
                break
        else:
            raise SystemExit(f'{name}: no antiphon for cue "{m[1]}"')
        old = re.search(r'Ant: @([\w-]+)@', blocks[j])
        if old:
            ident = old[1]
        else:
            n += 1
            ident = f'ant-{code}-{n}-' + '-'.join(cue[:3])
            blocks[j] = blocks[j].replace('Ant: ', f'Ant: @{ident}@', 1)
        blocks[i] = b[:m.start()] + f'{{ant|Ant.}} [{m[1]}](#{ident}){m[2] or ""}'
    return re.sub(r'Ant: ', '{ant|Ant.} ', '\n\n'.join(blocks))


def spans(s):
    """{rubric}, {key|label}, ^X^ lettrine, ^^X^ and ^^X-minor^ cut initials, asterisks."""
    s = re.sub(r'(?<!\\)\*', r'\\*', s)
    s = re.sub(r'\^\^(\w)(-minor)?\^', lambda m: f'[{m[1]}]⦗.lettrine image="../../images/initials/{m[1]}{m[2] or ""}.png"⦘', s)
    s = re.sub(r'\^(\w)\^', r'[\1]⦗.lettrine⦘', s)
    s = re.sub(r'\{(\w+)\|([^{}]*)\}', lambda m: f'⦃{m.group(2)}⦄{CLASS[m.group(1)]}⦆', s)
    s = re.sub(r'\{([^{}]*)\}', lambda m: f'⦃{m.group(1)}⦄rubric⦆', s)
    if '{' in s or '}' in s:
        raise SystemExit('unbalanced braces: ' + s[:90])
    return re.sub(r'⦄(\w+)⦆', r']{.\1}', s.replace('⦃', '[')).replace('⦗', '{').replace('⦘', '}')


def block(b):
    m = re.match(r'(⟦[^⟧]+⟧) ?(?=/ )', b)               # a page beginning with a stanza
    if m:
        return m[1] + block(b[m.end():])
    lines = b.split('\n')
    if lines[0].startswith('= '):                       # heading block
        out = []
        for ln in lines:
            page = ''.join(PAGE.findall(ln) and [f'⟦{p}⟧' for p in PAGE.findall(ln)])
            m = re.fullmatch(r'= (.*?)(?: #([\w-]+))?', PAGE.sub('', ln))
            if not m:
                raise SystemExit('bad heading: ' + ln)
            parts = []
            for i, p in enumerate(m.group(1).split(' ; ')):
                cls, text = p.split(': ', 1)
                ident = f'#{m.group(2)} ' if m.group(2) and i == 0 else ''
                parts.append(f'[{text}]{{{ident}.{cls}}}')
            out.append(page + ' '.join(parts))
        return '::: heading\n' + '\n\n'.join(out) + '\n:::'
    if lines[0].startswith('! '):                       # picture
        name, cls, alt = lines[0][2:].split(' | ')
        if not (ROOT / 'images' / name).exists():
            raise SystemExit('no image ' + name)
        return f'![{alt}](../../images/{name}){{.{cls}}}'
    if lines[0].startswith('/ ') or lines[0] == '/':     # hymn stanza
        return ' \\\n'.join(spans(ln[2:]) for ln in lines)
    if lines[0].startswith('| '):                       # table: pipe rows, the first one its heads
        rows = [spans(ln) for ln in lines]
        n = rows[0].count(' |')
        if any(x.count(' |') != n for x in rows):
            raise SystemExit('uneven table: ' + lines[0])
        return '\n'.join([rows[0], '|---' * n + '|', *rows[1:]])
    if lines[0].startswith('- '):                       # list: one entry a line
        return '\n'.join(spans(ln) for ln in lines)
    return spans(' '.join(lines))


def build(vol):
    name = vol.name
    pages = [ln.split('\t') for ln in (vol / 'pages.tsv').read_text().splitlines() if ln and ln[0] != '#']
    pending = {}
    for ln in (vol / 'pending.tsv').read_text().splitlines():
        if ln and ln[0] != '#':
            i, page, desc = ln.split('\t')
            pending[i] = (page, desc)
    files = sorted(vol.glob('*.txt'))
    where, bad, taken = {}, [], set()
    source = {}
    for f in files:
        source[f] = expand(f.stem, f.read_text(), taken)
    for f in files:
        t = source[f]
        for ln in re.findall(r'^%[%>].*', t, re.M):
            bad.append(f'{f.name}: reuse.py has not filled in "{ln[:60]}"')
        for i in ANCHOR.findall(t) + re.findall(r'^= .* #([\w-]+)$', t, re.M) + ['pg-' + p for p in PAGE.findall(t)]:
            if i in where:
                bad.append(f'{f.name}: duplicate id {i}')
            where[i] = f.stem + '.md'
    done = links = waiting = 0
    out_dir = ROOT / 'text' / name
    out_dir.mkdir(parents=True, exist_ok=True)
    for f in files:
        me = f.stem + '.md'

        def link(m):
            nonlocal links, waiting
            text, i = m.groups()
            if i in where:
                links += 1
                return f'[{text}]({"" if where[i] == me else where[i]}#{i})'
            if i in pending:
                waiting += 1
                return f'{text}<!-- ref pending: #{i}, p. {pending[i][0]} -->'
            bad.append(f'{f.name}: no target #{i} for "{text}"')
            return text

        body = [b for b in re.split(r'\n\s*\n', source[f].strip())]
        labels = PAGE.findall('\n'.join(body))
        nums = [(a - 1) * 50 + b for a, b in (pdf_of(pages, x) for x in labels)]
        # one page may be scanned twice, so consecutive printed numbers also pass
        pnos = [int(re.search(r'\d+$', x)[0]) if re.search(r'\d+$', x) else -9 for x in labels]
        if any(b - a != 1 and q - p != 1 for a, b, p, q in zip(nums, nums[1:], pnos, pnos[1:])):
            bad.append(f'{f.name}: page markers not consecutive: {labels}')
        done += len(nums)
        plain = [PAGE.sub('', ANCHOR.sub('', b)).strip() for b in body]
        bad += [f'{f.name}: printed twice running: {y[:60]}' for x, y in zip(plain, plain[1:]) if y and x == y]
        text = '\n\n'.join(b if b.startswith('<!--') else block(b) for b in body)
        text = ANCHOR.sub(r'[]{#\1}', LINK.sub(link, text))

        def page(m):
            a, b = pdf_of(pages, m.group(1))
            return f'<!-- brev_{name[0]}-{a}.pdf p. {b} = p. {printed(m.group(1))} -->[]{{#pg-{m.group(1)}}}'

        text = PAGE.sub(page, text)
        bad += [f'{me}: broken page marker: {x.strip()}' for x in text.split('\n') if '⟦' in x or '⟧' in x]
        bad += [f'{me}: link left unresolved: #{i}' for i in re.findall(r'\]\(#([\w-]+)\)', text) if where.get(i) != me]
        (out_dir / me).write_text(text + '\n')
    for i in pending:
        if i in where:
            bad.append(f'pending.tsv: #{i} now exists, remove it from the list')
    print(f'{name}: {done} pages, {len(where)} anchors, {links} links, {waiting} waiting for untranscribed pages')
    return bad


if __name__ == '__main__':
    problems = []
    for v in sorted((ROOT / 'src').iterdir()):
        if v.is_dir():
            problems += build(v)
    print('\n'.join(problems) or 'no problems')
    sys.exit(bool(problems))
