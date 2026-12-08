"""Cartes de vocabulaire du CP (V1 à V6) et du CE1 (V7 à V14) (idée 381 du tableau de bord, 02/12/2026) : même démarche que `g_cp_ce1.py` (trois cadres, texte gros, réponses par choix, jamais une
écriture fausse, la fille et le garçon comme guides). Les exercices sont tirés des banques écrites pour le tableau de bord (dépôt voisin `edl` : outils/v/banques_v_cp.py et banques_v_ce1.py).
Usage : python3 outils/lecons/v_cp_ce1.py [V1-CP V7-CE1 …]   puis   python3 outils/inserer.py <ids>   (voir CLAUDE.md : cartes-html, integrer_images, classes_cp_ce1)."""
import os, sys, re, random, itertools
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
sys.path.insert(0, os.path.join(D, '..', '..', '..', 'edl', 'outils', 'v'))
from mapgen import build, TL, TC, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
import banques_v_cp as VCP, banques_v_ce1 as VCE

def net(s):
    """texte d'un écran : les marques des leçons ([ ] ( ) { } * # | ~ ^ < >) sont réservées"""
    s = s.replace("   ", " — ")
    s = re.sub(r"[\[\]{}*#|~^<>]", "", s).replace("(", ", ").replace(")", "")
    return re.sub(r"\s+", " ", s).strip()
def choix_de(i, reponses, rng):
    """[bonne réponse, mauvaises…] : les choix de la banque ; sinon ceux que la question propose déjà ; sinon l'ordre mélangé des mêmes mots ; sinon des réponses d'autres lignes"""
    a = i["a"]; q = i["q"]
    if i.get("opts"): return [net(a)] + [net(o) for o in i["opts"] if o != a][:2]
    m = re.match(r"^Quel mot est du langage \w+ \? (.*)$", q)
    if m:
        L = [x.strip() for x in m.group(1).split(",")]; return [net(a)] + [net(x) for x in L if x != a][:2]
    if q.startswith("Range dans l'ordre"):
        mots = [x.strip() for x in a.split(",")]; autres = [", ".join(p) for p in itertools.permutations(mots) if list(p) != mots]
        rng.shuffle(autres); return [net(a)] + [net(x) for x in autres[:2]]
    m = re.match(r"^(?:Intrus et mot-étiquette des autres) : (.*)$", q)
    if m:
        intrus, cat = [x.strip() for x in a.split("·")]; L = [x.strip() for x in m.group(1).split(",") if x.strip() != intrus]; rng.shuffle(L)
        return [net(a)] + [net(f"{x} · {cat}") for x in L[:2]]
    autres = [r for r in reponses if r != a]; rng.shuffle(autres); return [net(a)] + [net(x) for x in autres[:2]]
def questions(banque, x, rng, n, indice):
    L = list(banque[x]["base"]); rng.shuffle(L); reponses = sorted({i["a"] for i in banque[x]["base"]}); out = []; vus = set()
    for i in L:
        cle = i["a"] if len(reponses) >= 8 else i["q"]      # « sens propre / sens figuré » : deux réponses seulement
        if len(i["q"]) > 150 or cle in vus: continue
        c = choix_de(i, reponses, rng)
        if len(c) < 2 or len(set(c)) != len(c): continue
        vus.add(cle); out.append(Q('', c, indice, net(i["q"])))
        if len(out) == n: break
    return out

# ----- les cartes : (id, code, classe, ceinture, titre, sous-titre, titre du nuage, indice, cadres [(id, titre, couleur, texte, exemple)])
C = []
def carte(lid, belt, titre, sous, nuage, indice, cadres, titre_nuage=34):
    C.append(dict(lid=lid, belt=belt, titre=titre, sous=sous, nuage=nuage, indice=indice, cadres=cadres, tn=titre_nuage))
B = lambda t: f'<b>{t}</b>'
carte('V1-CP', 'Blanche', 'Ranger les mots', 'les boîtes à mots du même genre', 'Ranger<br>les mots', 'Ce sont tous des… quoi ?',
  [('a', 'Je range', 'vert', 'les mots qui vont ensemble', 'pomme, poire → les <b>fruits</b>'), ('b', 'L’intrus', 'rouge', 'le mot qui ne va pas', 'pomme, <span class="e">chat</span>, poire'), ('c', 'Je dis vite', 'bleu', 'le plus de mots possible', 'des <b>animaux</b> : chat, chien…')])
carte('V2-CP', 'Rose', 'Le sens d’un mot', 'deviner avec l’histoire', 'Que veut<br>dire<br>ce mot ?', 'J’écoute toute la phrase : les mots autour m’aident.',
  [('a', 'L’histoire m’aide', 'bleu', 'je regarde les mots autour', 'Le renard se cache dans son <b>terrier</b>.'), ('b', 'Plusieurs sens', 'orange', 'un mot, deux choses', 'Il <b>tombe</b>. La nuit <b>tombe</b>.'), ('c', 'Je vérifie', 'vert', 'ça va avec l’histoire ?', 'un trou sous la terre ✔')], titre_nuage=30)
carte('V3-CP', 'Jaune', 'Les familles de mots', 'le même début', 'Les familles<br>de mots', 'Je cherche le même début.',
  [('a', 'Le même début', 'vert', 'des mots de la même famille', '<b>dent</b> · <b>dent</b>iste · <b>dent</b>ifrice'), ('b', 'Nom et verbe', 'rouge', 'la même famille', 'un <b>chant</b> → <b>chant</b>er'), ('c', 'Je change le mot', 'violet', 'avec un petit morceau', 'coller → <b>dé</b>coller → <b>re</b>coller')])
carte('V4-CP', 'Orange', 'Contraires et mots de sens proche', 'l’inverse ou presque pareil', 'Contraire<br>ou presque<br>pareil ?', 'Je dis l’inverse, ou je remplace le mot.',
  [('a', 'Les contraires', 'rouge', 'l’inverse', '<b>lourd</b> ↔ <b>léger</b>'), ('b', 'Presque pareil', 'vert', 'le même sens', '<b>beau</b> ≈ <b>joli</b>'), ('c', 'Je choisis', 'bleu', 'dans ma phrase', 'Il est <b>content</b>. Il est <b>heureux</b>.')], titre_nuage=30)
carte('V5-CP', 'Verte', 'L’ordre alphabétique', 'pour utiliser un dictionnaire', 'L’ordre<br>alphabétique', 'Je regarde la première lettre : a avant b, b avant c.',
  [('a', 'L’alphabet', 'bleu', 'dans l’ordre', '<b>a b c d e f g</b> …'), ('b', 'La première lettre', 'vert', 'dit où chercher', '<span class="e">m</span>aison : à la lettre <b>m</b>'), ('c', 'Qui est avant ?', 'orange', 'je compare', '<b>arbre</b> vient avant <b>chat</b>')])
carte('V6-CP', 'Bleue', 'Les expressions et deux façons de dire', 'pour de faux, avec les copains, en classe', 'Pour de<br>faux, et deux<br>façons', 'Je me demande : c’est pour de vrai ?',
  [('a', 'Pour de faux', 'violet', 'une image', '<b>vert de peur</b> : avoir très peur'), ('b', 'Avec les copains', 'orange', 'je peux dire', '<b>rigoler</b>'), ('c', 'En classe', 'vert', 'je dis', '<b>rire</b>')], titre_nuage=28)
carte('V7-CE1', 'Violette', 'Le mot qui range', 'mots de base et mots précis', 'Le mot<br>qui range', 'Je cherche le mot qui réunit tous les autres.',
  [('a', 'Le mot qui range', 'vert', 'il réunit les autres', 'pomme, poire → les <b>fruits</b>'), ('b', 'L’intrus', 'rouge', 'il ne va pas avec les autres', 'pomme, <span class="e">robe</span>, poire'), ('c', 'Du général au précis', 'bleu', 'je range dans l’ordre', 'aliment → fromage → gruyère')])
carte('V8-CE1', 'Marron', 'Le sens d’un mot inconnu', 'la phrase et le mot caché', 'Un mot<br>inconnu ?', 'Je lis toute la phrase, puis je cherche un mot connu.',
  [('a', 'La phrase m’aide', 'bleu', 'les mots autour', 'Le renard est dans sa <b>tanière</b>.'), ('b', 'Un mot caché', 'orange', 'dans le mot inconnu', '<b>fourmi</b>lière : où vivent les fourmis'), ('c', 'Je vérifie', 'vert', 'ça va dans la phrase ?', 'je relis la phrase')])
carte('V9-CE1', 'Noire', 'Préfixes et suffixes', 'des morceaux avant et après', 'Avant<br>et après<br>le mot', 'Je cherche le mot de départ, puis ce qu’on a ajouté.',
  [('a', 'Avant : le préfixe', 'violet', 're-, dé-, in-', '<span class="e">re</span>faire · <span class="e">dé</span>coller'), ('b', 'Après : le suffixe', 'orange', '-eur, -ier, -ette', 'chant<span class="e">eur</span> · poir<span class="e">ier</span>'), ('c', 'Le contraire', 'rouge', 'avec in- ou dé-', 'visible → <span class="e">in</span>visible')], titre_nuage=30)
carte('V10-CE1', 'Blanche', 'Les familles de mots', 'le même morceau', 'Les familles<br>de mots', 'Je cherche le morceau qui revient et je vérifie le sens.',
  [('a', 'Le même morceau', 'vert', 'des mots de la famille', '<b>terr</b>e · <b>terr</b>ain · at<b>terr</b>ir'), ('b', 'Le faux ami', 'rouge', 'il ressemble seulement', '<span class="e">tarte</span> n’est pas de la famille'), ('c', 'Je complète', 'bleu', 'un mot de la famille', 'dent → <b>dent</b>iste')])
carte('V11-CE1', 'Rose', 'Mots de sens proche et contraires', 'pour ne pas répéter', 'Presque<br>pareil ou<br>contraire ?', 'Je remplace le mot dans la phrase.',
  [('a', 'Presque pareil', 'vert', 'pour ne pas répéter', 'le chien, <b>l’animal</b>'), ('b', 'Le contraire', 'rouge', 'l’inverse', 'chaud ↔ <b>froid</b>'), ('c', 'Fabriquer', 'violet', 'avec in- ou dé-', 'ranger ↔ <b>dé</b>ranger')], titre_nuage=30)
carte('V12-CE1', 'Jaune', 'Le dictionnaire', 'ordre alphabétique et article', 'Le<br>dictionnaire', 'Je regarde la première lettre, puis la deuxième.',
  [('a', 'L’ordre', 'bleu', 'lettre par lettre', 'la<b>m</b>pe avant la<b>p</b>in'), ('b', 'L’article', 'orange', 'il dit le sens', '<b>ruche</b> : maison des abeilles'), ('c', 'Je cherche', 'vert', 'vite et bien', 'à la lettre <b>r</b>')])
carte('V13-CE1', 'Orange', 'Sens propre et sens figuré', 'pour de vrai ou pour de faux', 'Pour de vrai<br>ou pour<br>de faux ?', 'Je me demande si l’image est vraie.',
  [('a', 'Les expressions', 'violet', 'le sens caché', '<b>avoir un cœur d’or</b> : être très gentil'), ('b', 'Sens propre', 'vert', 'le mot dit ce qu’il dit', 'Il boit un <b>verre</b> d’eau.'), ('c', 'Sens figuré', 'orange', 'une image', 'La <b>nuit tombe</b>.')], titre_nuage=28)
carte('V14-CE1', 'Verte', 'Les niveaux de langue', 'familier, courant, soutenu', 'Trois façons<br>de parler', 'Je choisis selon la personne à qui je parle.',
  [('a', 'Familier', 'orange', 'avec les copains', 'un <b>bouquin</b>'), ('b', 'Courant', 'vert', 'en classe', 'un <b>livre</b>'), ('c', 'Soutenu', 'violet', 'très soigné', 'un <b>ouvrage</b>')])

COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
GUIDE = {'a': 'girl', 'b': 'boy', 'c': 'girl'}
PICTO = {'a': 'loupe', 'b': 'etiquette', 'c': 'liste'}
# « Écoute le mot, touche la bonne image » (08/12/2026, idée 397 du tableau de bord) : le mot est dit, jamais écrit ; images IMG['MOTS-CP']
# (outils/images_mots_cp.py) ; mauvais choix proches par le son (chat, chien, cheval, chèvre). Réserve : outils/banques-ecrans/<id>.txt, sorte im.
IMAGE_ASK = 'Écoute le mot. Touche la bonne image.'
def QI(*mots, hint='J’écoute le mot jusqu’au bout.'):
    return {'p': '', 'tasks': [{'choose': list(mots), 'ok': 0, 'img': 1, 'ask': IMAGE_ASK, 'hint': hint}]}
IMAGES_ECOUTE = {
  'V1-CP': ('c', 'J’écoute et je touche l’image', [QI('chat', 'chien', 'cheval', 'chèvre'), QI('chèvre', 'cheval', 'chien', 'chat'), QI('cheval', 'chèvre', 'chat', 'canard'),
            QI('chien', 'chat', 'chèvre', 'abeille'), QI('canard', 'chat', 'cheval', 'abeille'), QI('abeille', 'canard', 'chèvre', 'chien')]),
}
def ecran_images(k, titre, qs):
    return E(k, 'loupe', titre, 'boy', 'J’écoute le mot jusqu’au bout.',
             [('J’écoute le mot.', 'Je touche 🔊 pour l’entendre encore.'), ('Je regarde toutes les images.', 'Des mots se ressemblent : j’écoute bien le début et la fin.')], qs[0], qs[1:], cumul=True)

def faire(c):
    lid = c['lid']; code, niv = lid.split('-'); n = int(code[1:])
    interne = 'V%d' % (100 + n); banque = (VCP.V_CP if niv == 'CP' else VCE.V_CE1)[interne]
    geoms = {'a': TL, 'b': TR, 'c': BAS}
    boxes = []
    for k, titre, col, texte, ex in c['cadres']:
        b = dict(id=k, col=col, geom=geoms[k], title=titre, style='padding-top:62px', html=P_(texte, 24) + EX(ex, 27))
        if k == 'b':
            b['avatar'] = ('girl', 1255, 285); b['html'] = P_(texte, 24, 'padding-right:70px') + EX(ex, 25, 'margin-right:118px')
        if k == 'c':
            b['avatar'] = ('boy', 392, 610); b['html'] = '<div style="padding-left:120px">' + P_(texte, 24) + EX(ex, 28) + '</div>'
        boxes.append(b)
    out, zones = build(lid, c['nuage'], f'Vocabulaire — {code} — {niv}', '', boxes, title_size=c['tn'])
    rng = random.Random(lid)
    q1 = questions(banque, 'x1', rng, 8, c['indice']); q2 = questions(banque, 'x2', rng, 8, c['indice'])
    assert len(q1) >= 6 and len(q2) >= 6, (lid, len(q1), len(q2))
    noms = {k: t for k, t, *_ in c['cadres']}
    exemples = {k: (re.sub(r'<[^>]+>', '', ex), t) for k, _, _, t, ex in c['cadres']}
    ecrans = []
    plans = [('a', noms['a'], q1[0:4]), ('b', noms['b'], q2[0:4]), ('c', noms['c'], [q1[4], q2[4], q1[5], q2[5]]), ('a', 'Je m’entraîne encore', (q1[6:8] + q2[6:8]) or q1[:2])]
    for k, titre, qs in plans:
        ex, t = exemples[k]
        ecrans.append(E(k, PICTO[k] if titre != 'Je m’entraîne encore' else 'coche', titre, GUIDE[k], c['indice'], [(net(ex), net(t.capitalize() + '.'))], qs[0], qs[1:], cumul=True))
    if lid in IMAGES_ECOUTE: ecrans.append(ecran_images(*IMAGES_ECOUTE[lid]))
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': 'V', 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)

if __name__ == '__main__':
    voulus = sys.argv[1:]
    for c in C:
        if not voulus or c['lid'] in voulus: faire(c)
