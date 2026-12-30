#!/usr/bin/env python3
"""Baut das Thema nach ./Retrosymbole. Liest das Basisthema nur, ändert es nie."""
import os, shutil, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
import menue
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/Retrosymbole'
ICONS = os.path.expanduser('~/.local/share/icons'); BASE = f'{ICONS}/KDE-Modern-Classic'; ORIG = f'{ICONS}/kde-classic-icons'
SIZES = (16, 22, 24, 32, 48, 64, 128); SYM = '-symbolic'
from gnome_symbole import EXTRA, EXTRA_ALIAS

if os.path.exists(OUT): sys.exit(f'{OUT} existiert schon, erst umbenennen')
src = {}      # Name -> {Verzeichnis: SVG-Text}
def add(name, d, text): src.setdefault(name, {})[d] = text
for d in ('scalable', '16x16', '22x22'):
    for p, _, fs in os.walk(f'{BASE}/{d}'):
        for f in fs:
            if f.endswith('.svg'): add(f[:-4], d, open(os.path.realpath(f'{p}/{f}')).read())
base = set(src)
for n, fn in menue.ALL.items(): src[n] = {'scalable': menue.render(fn)}
for n, t in menue.ALIAS.items(): src[n] = src[t]
for n, fn in EXTRA.items():
    if n not in base: src[n] = {'scalable': menue.render(fn)}
for n, t in EXTRA_ALIAS.items():
    if n not in src: src[n] = src[t]
want = set()  # alle bekannten -symbolic-Namen
for t in ('/usr/share/icons/breeze', '/usr/share/icons/Adwaita', '/usr/share/icons/AdwaitaLegacy', '/usr/share/icons/hicolor'):
    for _, _, fs in os.walk(t): want |= {os.path.splitext(f)[0] for f in fs if os.path.splitext(f)[0].endswith(SYM)}
for n in want:
    if n not in src and n[:-len(SYM)] in src: src[n] = src[n[:-len(SYM)]]
for n in [n for n in src if not n.endswith(SYM)]: src.setdefault(n + SYM, src[n])

for d in ['scalable/icons', '16x16/icons', '22x22/icons', '32x32/classic', '48x48/classic'] + [f'{s}x{s}/symbolic' for s in SIZES]: os.makedirs(f'{OUT}/{d}')
jobs = []; first = {}
for n in sorted(src):
    v = src[n]
    if n.endswith(SYM):   # als PNG: GTK übermalt -symbolic.svg einfarbig, PNG nicht
        for s in SIZES:
            t = v.get(f'{s}x{s}') or v['scalable'] if 'scalable' in v else next(iter(v.values())); o = f'{OUT}/{s}x{s}/symbolic/{n}.png'
            if (s, t) in first: os.symlink(first[s, t], o)
            else: first[s, t] = n + '.png'; jobs.append((t, s, o))
    else:
        for d, t in v.items():
            o = f'{OUT}/{d}/icons/{n}.svg'
            if (d, t) in first: os.symlink(first[d, t], o)
            else: first[d, t] = n + '.svg'; open(o, 'w').write(t)
def png(j): subprocess.run(['rsvg-convert', '-w', str(j[1]), '-h', str(j[1]), '-o', j[2]], input=j[0].encode(), check=True)
with ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(png, jobs))
classic = 0
for p, _, fs in os.walk(ORIG):
    s = os.path.basename(p)
    if s in ('32', '48'):
        for f in fs:
            if f.endswith('.png') and f[:-4] not in src: shutil.copyfile(f'{p}/{f}', f'{OUT}/{s}x{s}/classic/{f}'); classic += 1
for f in ('COPYING', 'COPYING.LESSER', 'LICENSE-KDE-Classic.txt'): shutil.copyfile(f'{BASE}/{f}', f'{OUT}/{f}')
shutil.copyfile(f'{HERE}/NACHWEISE.txt', f'{OUT}/README.txt')
dirs = [('scalable/icons', 64, 'Scalable'), ('16x16/icons', 16, 'Fixed'), ('22x22/icons', 22, 'Fixed'), ('32x32/classic', 32, 'Threshold'), ('48x48/classic', 48, 'Threshold')] + [(f'{s}x{s}/symbolic', s, 'Threshold') for s in SIZES]
with open(f'{OUT}/index.theme', 'w') as f:
    f.write('[Icon Theme]\nName=Retrosymbole\nComment=KDE-Classic-Stil, auf Basis von KDE Modern Classic (LGPL-3.0-or-later)\nInherits=breeze,hicolor\nExample=folder\nDisplayDepth=32\nDirectories=' + ','.join(d for d, _, _ in dirs) + '\n')
    for d, s, t in dirs: f.write(f'\n[{d}]\nSize={s}\nType={t}\n' + ('MinSize=8\nMaxSize=512\n' if t == 'Scalable' else ''))
n = sum(1 for x in src if x.endswith(SYM)); print('Namen', len(src) - n, 'farbige -symbolic', n, 'Originale', classic, 'PNG gerendert', len(jobs))
subprocess.run(['tar', '-C', HERE, '--sort=name', '--owner=0', '--group=0', '--numeric-owner', '-czf', f'{HERE}/Retrosymbole.tar.gz', 'Retrosymbole'], check=True)
