#!/usr/bin/env python3
"""Code AFFICHÉ des cartes du CP et du CE1 = code de COMPÉTENCE de Boussole (16/12/2026, accord de l'enseignante) : G4 = le groupe nominal, partout.
Le nom interne ne change JAMAIS (id « G4-CP », code « G4 », adresse « #G4&niveau=CP », dates d'ouverture, résultats enregistrés, liens de Boussole) : seul ce que l'élève lit change (codeAff, index.html).
CE2, CM1, CM2 : anciens codes jusqu'à la rentrée 2027 (leurs classes ne passent pas à Boussole avant) ; il suffira d'ajouter leurs cartes à CODES (clé = id de la leçon : « G3 », « G3-CE2 »…) et de relancer.
Source de la correspondance : Boussole, outils/competences/rapprochements-cp-ce1-fr.json, LECONS_CASES et LECONS_BANQUE (17zy).
Usage : python3 outils/codes_affiches.py      (rejouable ; à relancer après une nouvelle carte : écrit la table dans index.html, refait l'étiquette des cartes-html et leur image, puis intègre les images)"""
import json, os, pathlib, re, subprocess, sys, tempfile
R = pathlib.Path(__file__).resolve().parent.parent
CODES = {
 'G1-CP': 'G1', 'G2-CP': 'G2', 'G4-CP': 'G3', 'G204-CP': 'G4', 'G3-CP': 'G8', 'G5-CP': 'G9',
 'V1-CP': 'V1', 'V2-CP': 'V2', 'V3-CP': 'V3', 'V204-CP': 'V4', 'V4-CP': 'V5', 'V6-CP': 'V6-7', 'V5-CP': 'V8', 'V9-CP': 'V9',   # V6-CP : une carte pour deux compétences (sens figuré, niveaux de langue)
 'O1-CP': 'O1', 'O3-CP': 'O1', 'O4-CP': 'O1', 'O2-CP': 'O2', 'O5-CP': 'O3', 'O204-CP': 'O4', 'O206-CP': 'O6',
 'G6-CE1': 'G1', 'G7-CE1': 'G2', 'G9-CE1': 'G3', 'G304-CE1': 'G4', 'G11-CE1': 'G6', 'G8-CE1': 'G8', 'G10-CE1': 'G9',
 'V7-CE1': 'V1', 'V8-CE1': 'V2', 'V10-CE1': 'V3', 'V9-CE1': 'V4', 'V11-CE1': 'V5', 'V13-CE1': 'V6', 'V14-CE1': 'V7', 'V12-CE1': 'V8', 'V18-CE1': 'V9',
 'O6-CE1': 'O1', 'O8-CE1': 'O1', 'O9-CE1': 'O1', 'O7-CE1': 'O2', 'O10-CE1': 'O3', 'O304-CE1': 'O4', 'O205-CE1': 'O5', 'O11-CE1': 'O6',
 'C2-CE1': 'C1', 'C3-CE1': 'C2', 'C4-CE1': 'C3', 'C5-CE1': 'C4',
 # CE2 au CM2 : seulement les cartes écrites pour Boussole (outils/lecons/cases_ce2_cm2.py, 17/12/2026) ; les autres gardent l'ancien code jusqu'à la rentrée 2027
 'G306-CE2': 'G6',
    'V408': 'V8', 'V509': 'V9', 'V506-CM2': 'V6', 'V508-CM2': 'V8', 'V609-CM2': 'V9',
 'G406': 'G6', 'G506-CM2': 'G6', 'G207-CM2': 'G7',
 'C1-CP': 'C1', 'C6-CE1': 'C6', 'C206-CE2': 'C6', 'C306': 'C6', 'C406-CM2': 'C6', 'C6-CM2': 'C5',
 'O404-CE2': 'O4', 'O305-CE2': 'O5', 'O406-CE2': 'O6', 'O405': 'O5', 'O505-CM2': 'O5',
 'V306-CE2': 'V6', 'V307-CE2': 'V7', 'V308-CE2': 'V8', 'V409-CE2': 'V9', 'V406': 'V6',
 'R401-CP': 'R4', 'R401-CE1': 'R4', 'R401-CE2': 'R4', 'R401-CM2': 'R4',
 'R401': 'R4',   # écriture (essai du 23/12/2026) : le récit
 **{f'R40{k}{n}': 'R4' for k in range(2, 8) for n in ('', '-CP', '-CE1', '-CE2', '-CM2')},   # conte, suite, portrait, lettre, documentaire, poème (24/12/2026)
}
def chip(lid, texte):
    """Étiquette en haut de la carte : « Grammaire — G4 — CP » (appelé aussi par mapgen.build)."""
    if lid not in CODES: return texte
    m = [x.strip() for x in texte.split('—')]
    return f'{m[0]} — {CODES[lid]} — {m[-1]}'

def main():
    P = R / 'index.html'; s = P.read_text(encoding='utf-8')
    ids = set(re.findall(r'^\{"id": "([A-Z]+\d+-(?:CP|CE1))"', s, re.M)); sans = ids - set(CODES); trop = {i for i in CODES if re.search(r'-(CP|CE1)$', i)} - ids
    if sans or trop: sys.exit(f'codes_affiches.py : cartes sans code affiché {sorted(sans)} ; codes sans carte {sorted(trop)}')
    bloc = '/*CODES-AFFICHES*/const CODE_AFFICHE=' + json.dumps(CODES, ensure_ascii=False, separators=(',', ':')) + ';/*CODES-AFFICHES-FIN*/'
    s2, n = re.subn(r'/\*CODES-AFFICHES\*/.*?/\*CODES-AFFICHES-FIN\*/', lambda m: bloc, s)
    if n != 1: sys.exit('bloc /*CODES-AFFICHES*/ introuvable dans index.html')
    if s2 != s: P.write_text(s2, encoding='utf-8')
    faits = []
    for lid in CODES:
        f = R / 'cartes-html' / f'{lid}.html'; h = f.read_text(encoding='utf-8')
        h2, n = re.subn(r'<div class="chip">([^<]*)</div>', lambda m: f'<div class="chip">{chip(lid, m.group(1))}</div>', h)
        if n != 1: sys.exit(f'{f.name} : étiquette introuvable')
        if h2 == h: continue
        f.write_text(h2, encoding='utf-8')
        with tempfile.TemporaryDirectory() as d:      # chemins des images : ceux de cet ordinateur (certaines cartes ont été faites ailleurs)
            t = os.path.join(d, 'c.html'); open(t, 'w', encoding='utf-8').write(re.sub(r'file://[^"\')]*?/(outils/img|polices)/', lambda m: f'file://{R}/{m.group(1)}/', h2))
            subprocess.run([sys.executable, str(R / 'outils' / 'shot.py'), t, str(R / 'images' / f'{lid}.jpg')], check=True)
        faits.append(lid)
    print(len(faits), 'étiquettes refaites :', ' '.join(faits))
    if faits: subprocess.run([sys.executable, str(R / 'outils' / 'integrer_images.py')], check=True)
if __name__ == '__main__': main()
