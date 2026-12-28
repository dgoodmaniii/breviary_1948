#!/usr/bin/env python3
"""Build Pandoc Markdown in text/ from the compact page sources in src/.

Usage: python3 breviarium/tools/build.py        (notation: see CONVENTIONS.md)
Fails if a link target is neither defined nor listed in the volume's
pending.tsv, if an id is defined twice, or if page markers are out of order.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLASS = dict(ant='antiphon', inv='invitatory', ps='psalm', ben='blessing', br='responsory')
LINK = re.compile(r'\[((?:[^\[\]])*)\]\(#([\w-]+)\)')
ANCHOR = re.compile(r'@([\w-]+)@ ?')
PAGE = re.compile(r'⟦([^⟧]+)⟧')


def pdf_of(pages, label):
    """Scan file and page inside it for a printed page label."""
    for prefix, first, pdf, pos in pages:
        m = re.fullmatch(re.escape(prefix) + r'(\d+)', label)
        if m:
            k = (int(pdf) - 1) * 50 + int(pos) - 1 + int(m.group(1)) - int(first)
            return k // 50 + 1, k % 50 + 1
    raise SystemExit(f'no scan page known for p. {label}')


def spans(s):
    """{rubric}, {key|label}, ^X^ lettrine, asterisks."""
    s = re.sub(r'(?<!\\)\*', r'\\*', s)
    s = re.sub(r'\^\^(\w)\^', lambda m: f'[{m[1]}]⦗.lettrine image="../../images/initials/{m[1]}.png"⦘', s)
    s = re.sub(r'\^(\w)\^', r'[\1]⦗.lettrine⦘', s)
    s = re.sub(r'\{(\w+)\|([^{}]*)\}', lambda m: f'⦃{m.group(2)}⦄{CLASS[m.group(1)]}⦆', s)
    s = re.sub(r'\{([^{}]*)\}', lambda m: f'⦃{m.group(1)}⦄rubric⦆', s)
    if '{' in s or '}' in s:
        raise SystemExit('unbalanced braces: ' + s[:90])
    return re.sub(r'⦄(\w+)⦆', r']{.\1}', s.replace('⦃', '[')).replace('⦗', '{').replace('⦘', '}')


def block(b):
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
    where, bad = {}, []
    for f in files:
        t = f.read_text()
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

        body = [b for b in re.split(r'\n\s*\n', f.read_text().strip())]
        labels = PAGE.findall('\n'.join(body))
        nums = [int(re.sub(r'\D', '', x)) for x in labels]
        if nums != list(range(nums[0], nums[0] + len(nums))):
            bad.append(f'{f.name}: page markers not consecutive: {nums}')
        done += len(nums)
        text = '\n\n'.join(b if b.startswith('<!--') else block(b) for b in body)
        text = ANCHOR.sub(r'[]{#\1}', LINK.sub(link, text))

        def page(m):
            a, b = pdf_of(pages, m.group(1))
            return f'<!-- brev_{name[0]}-{a}.pdf p. {b} = p. {m.group(1)} -->[]{{#pg-{m.group(1)}}}'

        (out_dir / me).write_text(PAGE.sub(page, text) + '\n')
    for i in pending:
        if i in where:
            bad.append(f'pending.tsv: #{i} now exists, remove it from the list')
    print(f'{name}: {done} pages, {len(where)} anchors, {links} links, {waiting} waiting for untranscribed pages')
    return bad


problems = []
for v in sorted((ROOT / 'src').iterdir()):
    if v.is_dir():
        problems += build(v)
print('\n'.join(problems) or 'no problems')
sys.exit(bool(problems))
