"""Cartes de conjugaison du CE1 (C2 présent, C3 futur, C4 imparfait, C5 passé composé ; idée 381 du tableau de bord, 03/12/2026) : même démarche que `v_cp_ce1.py` (trois cadres, texte gros, réponses par choix,
jamais une écriture fausse, la fille et le garçon comme guides). Les formes viennent du moteur de conjugaison de l'enseignante (dépôt voisin `edl` : outils/c/conj.py) : aucune forme écrite à la main.
Verbes : être, avoir et seize verbes du 1er groupe très fréquents (les mêmes que les fiches du tableau de bord, banques_c_ce1.py).
Usage : python3 outils/lecons/c_ce1.py [C2-CE1 …]   puis   python3 outils/inserer.py <ids>   (voir CLAUDE.md : cartes-html, integrer_images, classes_cp_ce1)."""
import os, sys, re, random
from demos_encore import ENCORE
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
sys.path.insert(0, os.path.join(D, '..', '..', '..', 'edl', 'outils', 'c'))
from mapgen import build, TL, TC, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
import conj as CJ
from banques_c_ce1 import V1_CE1

SUJETS = [("je", 0), ("tu", 1), ("il", 2), ("elle", 2), ("nous", 3), ("vous", 4), ("ils", 5), ("elles", 5)]
PERS = {"je": 0, "tu": 1, "il": 2, "elle": 2, "nous": 3, "vous": 4, "ils": 5, "elles": 5}
VOY = "aeiouéèêâîôûh"
CUE = {"présent": "Aujourd’hui", "futur": "Demain", "imparfait": "Autrefois", "passé composé": "Hier"}
VERBES = [v for v in V1_CE1 if v[0] not in VOY] + ["être", "avoir"]
def forme(inf, temps, p, g="m", nb="s"):
    if temps == "passé composé": return CJ.passe_compose(inf, p, g, nb)
    return CJ.form(inf, temps, p)
def questions(temps, rng, n, mode):
    """n questions : mode « pers » (autres personnes du même temps), « temps » (autres temps, même personne), « verbe » (être ou avoir) ; « Aujourd’hui, nous ___ (chanter). »"""
    out, vus = [], set()
    for _ in range(400):
        if len(out) >= n: break
        inf = rng.choice(["être", "avoir"] if mode == "verbe" else VERBES[:-2]); suj, p = rng.choice([s for s in SUJETS if s[0] != "je"])
        bon = forme(inf, temps, p)
        if mode == "temps":
            autres = [t for t in ("présent", "futur", "imparfait", "passé composé") if t != temps]; rng.shuffle(autres); c = [temps] + autres[:2]
            cle = (inf, suj, "t")
            if cle in vus: continue
            vus.add(cle); out.append((f"{suj.capitalize()} {bon}.", c, inf, suj)); continue
        mal = [forme(inf, temps, q) for q in range(6) if q != p]
        mal = [m for i, m in enumerate(mal) if m != bon and m not in mal[:i]]; rng.shuffle(mal); c = [bon] + mal[:2]
        if len(c) < 3: continue
        cle = (inf, suj, tuple(c))
        if cle in vus: continue
        vus.add(cle)
        s = suj.capitalize() if False else suj
        out.append((f"{CUE[temps]}, {s} ___ ({inf}).", c, inf, suj))
    return out
def Qs(temps, rng, n, mode, indice, ask):
    return [Q(t, c, indice, ask, fill='v') for t, c, inf, suj in questions(temps, rng, n, mode)]

# ----- les cartes : (id, temps, ceinture, titre, sous-titre, titre du nuage, indice, cadres [(id, titre, couleur, texte, exemple)])
C = []
def carte(lid, temps, belt, titre, sous, nuage, indice, cadres, titre_nuage=34):
    C.append(dict(lid=lid, temps=temps, belt=belt, titre=titre, sous=sous, nuage=nuage, indice=indice, cadres=cadres, tn=titre_nuage))
carte('C2-CE1', 'présent', 'Blanche', 'Le présent', 'aujourd’hui : être, avoir et les verbes en -er', 'Le verbe<br>au présent', 'Je trouve le sujet : la fin du verbe change.',
  [('a', 'Je cherche l’infinitif', 'vert', 'puis le sujet', 'chanter → je <b>chante</b>'), ('b', 'La terminaison', 'bleu', 'elle suit le sujet', 'je chant<span class="e">e</span> · nous chant<span class="e">ons</span>'),
   ('c', 'Être et avoir', 'rouge', 'à connaître par cœur', 'je <b>suis</b> · nous <b>avons</b>')])
carte('C3-CE1', 'futur', 'Rose', 'Le futur', 'demain : j’écris l’infinitif, puis la terminaison', 'Le verbe<br>au futur', 'J’écris l’infinitif, puis je finis avec -ai, -as, -a, -ons, -ez, -ont.',
  [('a', 'L’infinitif d’abord', 'vert', 'puis la terminaison', 'chanter → je chanter<span class="e">ai</span>'), ('b', 'La terminaison', 'bleu', '-ai, -as, -a, -ons, -ez, -ont', 'tu chanter<span class="e">as</span> · ils chanter<span class="e">ont</span>'),
   ('c', 'Être et avoir', 'rouge', 'à connaître par cœur', 'je <b>serai</b> · j’<b>aurai</b>')])
carte('C4-CE1', 'imparfait', 'Jaune', 'L’imparfait', 'autrefois : -ais, -ais, -ait, -ions, -iez, -aient', 'Le verbe<br>à l’imparfait', 'Je pars de « nous », j’enlève -ons, j’ajoute la terminaison.',
  [('a', 'Autrefois', 'vert', 'une action du passé qui dure', 'Autrefois, il <b>chantait</b>.'), ('b', 'La terminaison', 'bleu', '-ais, -ais, -ait, -ions, -iez, -aient', 'je chant<span class="e">ais</span> · nous chant<span class="e">ions</span>'),
   ('c', 'Être et avoir', 'rouge', 'à connaître par cœur', 'j’<b>étais</b> · j’<b>avais</b>')])
carte('C5-CE1', 'passé composé', 'Orange', 'Le passé composé', 'hier : avoir + le participe passé', 'Le verbe<br>au passé<br>composé', 'J’écris avoir au présent, puis le participe passé.',
  [('a', 'Avoir + participe', 'vert', 'deux mots', 'il <b>a</b> <b>chanté</b>'), ('b', 'Le participe en -é', 'bleu', 'les verbes en -er', 'chanter → chant<span class="e">é</span>'),
   ('c', 'Être et avoir', 'rouge', 'à connaître par cœur', 'j’ai <b>été</b> · j’ai <b>eu</b>')], titre_nuage=30)

COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
GUIDE = {'a': 'girl', 'b': 'boy', 'c': 'girl'}
PICTO = {'a': 'loupe', 'b': 'etiquette', 'c': 'liste'}
ASK = {'pers': 'Quelle forme du verbe ?', 'temps': 'Quel temps ?', 'verbe': 'Quelle forme du verbe ?'}
def faire(c):
    lid = c['lid']; code, niv = lid.split('-'); temps = c['temps']
    geoms = {'a': TL, 'b': TR, 'c': BAS}; boxes = []
    for k, titre, col, texte, ex in c['cadres']:
        b = dict(id=k, col=col, geom=geoms[k], title=titre, style='padding-top:62px', html=P_(texte, 24) + EX(ex, 27))
        if k == 'b':
            b['avatar'] = ('girl', 1255, 285); b['html'] = P_(texte, 24, 'padding-right:70px') + EX(ex, 25, 'margin-right:118px')
        if k == 'c':
            b['avatar'] = ('boy', 392, 610); b['html'] = '<div style="padding-left:120px">' + P_(texte, 24) + EX(ex, 28) + '</div>'
        boxes.append(b)
    out, zones = build(lid, c['nuage'], f'Conjugaison — {code} — {niv}', '', boxes, title_size=c['tn'])
    rng = random.Random(lid); ind = c['indice']
    q_a = Qs(temps, rng, 8, 'pers', ind, ASK['pers']); q_b = Qs(temps, rng, 8, 'pers', ind, ASK['pers']); q_c = Qs(temps, rng, 8, 'verbe', ind, ASK['verbe'])
    q_t = Qs(temps, rng, 4, 'temps', ind, ASK['temps'])
    assert min(len(q_a), len(q_b), len(q_c), len(q_t)) >= 4, lid
    noms = {k: t for k, t, *_ in c['cadres']}
    exemples = {k: (re.sub(r'<[^>]+>', '', ex), t) for k, _, _, t, ex in c['cadres']}
    plans = [('a', noms['a'], q_a[:4]), ('b', noms['b'], q_b[:4]), ('c', noms['c'], q_c[:4]), ('a', 'Je m’entraîne encore', q_a[4:6] + q_t[:2])]
    ecrans = []
    for k, titre, qs in plans:
        ex, t = exemples[k]
        ecrans.append(E(k, PICTO[k] if titre != 'Je m’entraîne encore' else 'coche', titre, GUIDE[k], ind, (ENCORE[lid] if titre == 'Je m’entraîne encore' and lid in ENCORE else [(ex, t.capitalize() + '.')]), qs[0], qs[1:], cumul=True))
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': 'C', 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)

if __name__ == '__main__':
    voulus = sys.argv[1:]
    for c in C:
        if not voulus or c['lid'] in voulus: faire(c)
