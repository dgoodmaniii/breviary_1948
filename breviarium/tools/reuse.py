#!/usr/bin/env python3
"""Fill in text already transcribed, after comparing it by eye with the new page.

reuse.py VOLUME-SRC-DIR FILE     (rewrites FILE)

A line  %% id | old=>new | ⟦54⟧Words  is replaced by the text that stands under
the heading #id: page marks and labels are dropped, each old=>new is applied, and
each ⟦n⟧Words puts a page mark before those words. Every change must fit exactly once.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import expand

STOP = re.compile(r'(⟦\d+⟧)?\s*(=|\{|℣|Ant[:>]|$)|\(\[|! ')


def body(blocks, ident):
    for i, b in enumerate(blocks):
        if b.lstrip('⟦0123456789⟧').startswith('=') and re.search(rf'#{re.escape(ident)}$', b, re.M):
            out = []
            for c in blocks[i + 1:]:
                if STOP.match(c):
                    break
                c = re.sub(r'\s*⟦\d+⟧\s*(?=\n)|^⟦\d+⟧', '', c)
                c = re.sub(r'\s*⟦\d+⟧\s*', ' ', c)
                out.append(re.sub(r'@[\w-]+@', '', c))
            return '\n\n'.join(out)


def main():
    src, target = Path(sys.argv[1]), Path(sys.argv[2])
    done, taken = [], set()
    for f in sorted(src.glob('*.txt')):
        if f.resolve() != target.resolve():
            done += expand(f.stem, f.read_text(), taken, False).split('\n\n')
    text = target.read_text()
    while (m := re.search(r'^%% (.*)$', text, re.M)):
        ident, *changes = [p.strip() for p in m[1].split(' | ')]
        here = expand(target.stem, text[:m.start()], set(taken), False).split('\n\n')
        new = body(here, ident) or body(done, ident)
        if not new:
            sys.exit(f'nothing under #{ident}')
        for c in changes:
            if '=>' in c:
                old, repl = c.split('=>')
            else:
                old = re.sub(r'^⟦\d+⟧\s?', '', c)
                repl = c
            if new.count(old) != 1:
                sys.exit(f'#{ident}: "{old}" found {new.count(old)} times')
            new = new.replace(old, repl)
        text = text[:m.start()] + new + text[m.end():]
    target.write_text(text)


if __name__ == '__main__':
    main()
