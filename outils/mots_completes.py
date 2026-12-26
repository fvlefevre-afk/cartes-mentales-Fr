#!/usr/bin/env python3
"""Complète chaque trou des exercices avec la bonne réponse et vérifie que le mot obtenu existe (« c___ur » + œu = « cœuur » : faute). Lancé à la main après tout changement de trous.
Usage : python3 outils/mots_completes.py      (dictionnaire du système : /usr/share/dict/french ; banques d'écrans d'index.html)"""
import json, pathlib, re, sys
MOTS = {l.strip().lower() for l in open('/usr/share/dict/french', encoding='utf-8', errors='ignore')} | set('aujourd presqu kung week pon kebab quiz rebloque rebranche redessine anorak sudoku nounou assidument goulument'.split())
ligne = next(l for l in (pathlib.Path(__file__).resolve().parent.parent / 'index.html').read_text(encoding='utf-8').split('\n') if l.startswith('/*BANQUE-ECRANS*/'))
B = json.JSONDecoder().raw_decode(ligne[ligne.index('{'):])[0]
n, faux = 0, {}
for lecon, ecrans in B.items():
    for parts in ecrans.values():
        for x in (y for serie in parts.values() if isinstance(serie, list) for y in serie):
            p, R = x.get('p') or '', [t['choose'][t['ok']] for t in x.get('tasks') or [] if t.get('choose')]
            if '___' not in p or not R: continue
            n += 1
            for r in R[:p.count('___')]: p = p.replace('___', '\0' + str(r) + '\0', 1)
            for m in re.findall(r"[^\W\d_]*\0[^\0]*\0[^\W\d_]*", re.sub(r'[\[\](){}<>^~%#|*§]', '', p)):
                for z in re.findall(r"[^\W\d_]+", m.replace('\0', '')):
                    if not z[0].isupper() and z.lower() not in MOTS and z.lower().replace('œ', 'oe') not in MOTS: faux.setdefault(z, set()).add(lecon + ' : ' + x['p'])
for z, s in sorted(faux.items()): print('✗', z, '|', ' ; '.join(sorted(s)[:3]))
print(n, 'phrases à trous :', f'{len(faux)} mot(s) à revoir' if faux else 'TOUT EST BON'); sys.exit(bool(faux))
