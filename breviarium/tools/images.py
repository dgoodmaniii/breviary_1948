#!/usr/bin/env python3
"""Cut a picture out of a scan page at native resolution and clean it.

images.py REPO OUT < list      each line: name, volume-pdf, page, x, y, w, h (150 dpi), kind
Paper tone and show-through go to white, ink to black, specks are removed, the
picture is straightened and trimmed to its ink. Nothing is redrawn or enlarged.
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np


def score(ink, a, both):
    h, w = ink.shape
    r = cv2.warpAffine(ink, cv2.getRotationMatrix2D((w / 2, h / 2), a, 1), (w, h))
    s = np.square(np.diff(r.sum(1))).sum()
    return s + np.square(np.diff(r.sum(0))).sum() if both else s


def skew(gray, both):
    ink = np.clip((200. - gray) / 200, 0, 1).astype('float32')
    return max(np.arange(-1.6, 1.61, .1), key=lambda a: score(ink, a, both) * (1 - 1e-6 * abs(a)))


def cut(job):
    repo, out, name, vol, page, x, y, w, h, kind = job
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-cropbox', '-r', '300', '-gray', '-singlefile', '-f', page, '-l', page,
                        f'{repo}/brev_{vol}.pdf', t + '/p'], check=True)
        g = cv2.imread(t + '/p.pgm', 0)
    x, y, w, h = (2 * int(v) for v in (x, y, w, h))
    m = 26
    y0, y1, x0, x1 = max(0, y - m), min(g.shape[0], y + h + m), max(0, x - m), min(g.shape[1], x + w + m)
    c = g[y0:y1, x0:x1]
    # paper level, then straighten (framed blocks by their own edges, the rest by the lines of the page)
    a = skew(c, True) if kind in ('frame', 'initial') else skew(cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), False)
    if kind in ('ornament', 'faint'):
        a = skew(c, False)
    H, W = c.shape
    c = cv2.warpAffine(c, cv2.getRotationMatrix2D((W / 2, H / 2), a, 1), (W, H), flags=cv2.INTER_CUBIC, borderValue=235)
    # a faintly printed ornament takes its levels from its own ink and paper
    lo, hi = (np.percentile(c, .3), np.median(c) - 14) if kind == 'faint' else (70, 178)
    c = np.clip((c.astype('float32') - lo) * 255 / (hi - lo), 0, 255).astype('uint8')
    # keep only ink that belongs to the block found by the detector; drop specks
    ink = (c < 170).astype('uint8')
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    keep = np.zeros(n, bool)
    s = 6
    fx0, fy0, fx1, fy1 = x - x0 - s, y - y0 - s, x - x0 + w + s, y - y0 + h + s
    for i in range(1, n):
        cx, cy, cw, ch, area = st[i]
        inside = cx + cw / 2 > fx0 and cx + cw / 2 < fx1 and cy + ch / 2 > fy0 and cy + ch / 2 < fy1
        keep[i] = inside and area >= (2 if kind in ('picture', 'frame') else 7)
    mask = cv2.dilate(keep[lab].astype('uint8'), np.ones((3, 3), 'uint8'))
    c[mask == 0] = 255
    ys, xs = np.nonzero(c < 170)
    c = c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(f'{out}/{name}.png', c, [cv2.IMWRITE_PNG_COMPRESSION, 9])
    return f'{name}\t{c.shape[1]}x{c.shape[0]}\t{a:+.1f}'


if __name__ == '__main__':
    repo, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    jobs = [(repo, out, *ln.split()) for ln in sys.stdin if ln.strip()]
    with ProcessPoolExecutor() as ex:
        for r in ex.map(cut, jobs):
            print(r)
