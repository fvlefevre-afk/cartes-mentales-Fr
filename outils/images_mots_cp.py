#!/usr/bin/env python3
"""Images des mots du CP pour les exercices « Écoute le mot, touche la bonne image » (08/12/2026, idée 397 du tableau de bord).

Source : les dessins déposés par l'enseignante (dossier « images » de sa clé), rangés dans le dépôt voisin
`../ressources/images-cp-dessins/<mot>.png` (nom du fichier = le mot ; « _ » = espace ; même image en double avec et sans accent : on garde le nom accentué).
Écrit `images/mot-<nom sans accent>.jpg` (fond blanc, 300 px au plus) et la clé `MOTS-CP` de l'objet IMG d'index.html ({mot: chemin}),
puis lance `integrer_images.py` (les images entrent dans la page). Rejouable : à relancer quand l'enseignante dépose de nouvelles images.
Une réserve d'écran de sorte `im` (banques_ecrans.py) ne peut citer qu'un mot de cette liste.

Usage : python3 outils/images_mots_cp.py [dossier des dessins]"""
import hashlib, json, os, subprocess, sys, unicodedata
from PIL import Image

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ICI, '..', 'ressources', 'images-cp-dessins')
INDEX = os.path.join(ICI, 'index.html')

def sans_accent(m):
    return ''.join(c for c in unicodedata.normalize('NFD', m) if unicodedata.category(c) != 'Mn')
def ascii_(m):
    return sans_accent(m).replace(' ', '-')

fichiers = sorted(f for f in os.listdir(SRC) if f.lower().endswith('.png'))
empreintes = {}
for f in fichiers:          # même dessin sous deux noms : le nom avec accent gagne
    mot = unicodedata.normalize('NFC', f[:-4]).replace('_', ' ')
    h = hashlib.md5(open(os.path.join(SRC, f), 'rb').read()).hexdigest()
    if h not in empreintes or sans_accent(empreintes[h][0]) == empreintes[h][0] and sans_accent(mot) != mot:
        empreintes[h] = (mot, f)

mots = {}
for mot, f in sorted(empreintes.values()):
    im = Image.open(os.path.join(SRC, f)).convert('RGBA')
    fond = Image.new('RGBA', im.size, (255, 255, 255, 255)); fond.alpha_composite(im)
    im = fond.convert('RGB'); im.thumbnail((300, 300))
    chemin = f'images/mot-{ascii_(mot)}.jpg'
    im.save(os.path.join(ICI, chemin), 'JPEG', quality=88)
    mots[mot] = chemin

texte = open(INDEX, encoding='utf-8').read()
L = texte.split('\n')
k = next(i for i, l in enumerate(L) if l.startswith('const IMG='))
IMG = json.loads(L[k][len('const IMG='):].rstrip().rstrip(';'))
IMG['MOTS-CP'] = mots
L[k] = 'const IMG=' + json.dumps(IMG, ensure_ascii=False) + ';'
open(INDEX, 'w', encoding='utf-8').write('\n'.join(L))
print(len(mots), 'images de mots :', ', '.join(mots))
subprocess.run([sys.executable, os.path.join(ICI, 'outils', 'integrer_images.py')], check=True)
