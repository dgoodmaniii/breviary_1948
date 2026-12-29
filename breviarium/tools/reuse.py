#!/usr/bin/env python3
"""Fill in text already transcribed, after comparing it by eye with the new page.

reuse.py VOLUME-SRC-DIR FILE     (rewrites FILE)

A line  %% id | old=>new | ⟦54⟧Words  is replaced by the text that stands under
the heading #id: page marks and labels are dropped, each old=>new is applied, and
each ⟦n⟧Words puts a page mark before those words. A mark within a
sentence is written ⟦54⟧ words~~. Every change must fit exactly once.

A line  %> FILE :: first words :: last words | changes  is replaced by the run of
text from the first words to the last in the source file whose name contains FILE.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import expand

STOP = re.compile(r'(⟦[^⟧]+⟧)?\s*(?:@[\w-]+@)?(=|\{|℣|Ant[:>]|$)|\(\[|! ')


def body(blocks, ident):
    for i, b in enumerate(blocks):
        if re.sub(r'^⟦[^⟧]+⟧\s*', '', b).startswith('=') and re.search(rf'#{re.escape(ident)}$', b, re.M):
            out = []
            for c in blocks[i + 1:]:
                if re.fullmatch(r'⟦[^⟧]+⟧', c):
                    continue
                if STOP.match(c) and not (re.search(r'preces: ', b) and c[0] in '℣['):
                    break
                c = re.sub(r'\s*⟦[^⟧]+⟧\s*(?=\n)|^⟦[^⟧]+⟧', '', c)
                c = re.sub(r'\s*⟦[^⟧]+⟧\s*', ' ', c)
                out.append(re.sub(r'@[\w-]+@', '', c))
            return '\n\n'.join(out)


def unmark(t):
    t = re.sub(r'\n⟦[^⟧]+⟧(?=\n)|⟦[^⟧]+⟧(?=\n\n)', '', t)
    t = re.sub(r'(?<=\n)⟦[^⟧]+⟧|(?<=/ )⟦[^⟧]+⟧', '', t)
    t = re.sub(r'\s*⟦[^⟧]+⟧\s*', ' ', t)
    return re.sub(r'@[\w-]+@| #[\w-]+$', '', t, flags=re.M)


def run(src, spec):
    name, first, last = [p.strip().replace('\\n', '\n') for p in spec.split('::')]
    t = unmark(next(f for f in sorted(src.glob('*.txt')) if name in f.name).read_text())
    if first not in t:
        sys.exit(f'{name}: "{first}" not found')
    a = t.index(first)
    return t[a:t.index(last, a) + len(last)]


def main():
    src, target = Path(sys.argv[1]), Path(sys.argv[2])
    done, taken = [], set()
    for f in sorted(src.glob('*.txt')):
        if f.resolve() != target.resolve():
            done += expand(f.stem, f.read_text(), taken, False).split('\n\n')
    text, errors = target.read_text(), []
    while (m := re.search(r'^%([%>]) (.*)$', text, re.M)):
        ident, *changes = [p.strip() for p in m[2].split(' | ')]
        here = expand(target.stem, text[:m.start()], set(taken), False).split('\n\n')
        new = run(src, ident) if m[1] == '>' else body(here, ident) or body(done, ident)
        if not new:
            errors.append(f'nothing under #{ident}')
            new = '?'
        for c in changes:
            if '=>' in c:
                old, repl = c.split('=>')
            else:
                old = re.sub(r'^⟦[^⟧]+⟧\s?', '', c)
                repl = c
            if repl.endswith('~~'):
                repl, old = repl[:-2], re.sub(r'^⟦[^⟧]+⟧\s?|~~$', '', old)
            old, repl = old.replace('\\n', '\n'), repl.replace('\\n', '\n')
            if new.count(old) != 1:
                errors.append(f'{m[1]} {ident}: "{old}" found {new.count(old)} times')
                continue
            new = new.replace(old, repl)
        text = text[:m.start()] + new + text[m.end():]
    if errors:
        sys.exit('\n'.join(errors))
    target.write_text(text)


if __name__ == '__main__':
    main()
