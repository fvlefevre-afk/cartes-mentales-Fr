"""Cartes des cases du CP et du CE1 qui avaient des fiches mais pas de carte interactive (16/12/2026, accord de l'enseignante, idée 430 i et o de Boussole, dépôt `tableau-de-bord-competences`) :
G11-CE1 (pronom personnel sujet, compétence G6), O11-CE1 (suffixe -eur et préfixe re-, compétence O6), V18-CE1 et V9-CP (réemployer le vocabulaire, compétence V9).
Le code est l'IDENTITÉ de la case dans Boussole (`idLeconCartes`, 17zy), pas le code de compétence. Même démarche que `v_cp_ce1.py` et `o_cp_ce1.py` (trois cadres, texte gros, la fille et le garçon).
Les exercices sont écrits à la main dans `outils/banques-ecrans/<id>.txt` (source unique) ; les premiers « Avec aide » de chaque écran servent aussi d'exercices de départ de la leçon.
Usage : python3 outils/lecons/cases_cp_ce1.py [ids]  puis  python3 outils/inserer.py <ids>, copier outils/sortie/<id>map.html dans cartes-html/<id>.html, python3 outils/integrer_images.py,
python3 outils/classes_cp_ce1.py, python3 outils/banques_ecrans.py."""
import os, sys, pathlib
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
from mapgen import build, TL, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
from banques_ecrans import lire, mots
BANQUES = pathlib.Path(D).parent / 'banques-ecrans'
CONSIGNE = {'celui', 'école', 'suis', 'mets', 'petit', 'main', 'donne'}   # mots de la consigne ou de la réponse, pas du contenu montré
COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
FAM = {'G': 'Grammaire', 'O': 'Orthographe', 'V': 'Vocabulaire'}
PRON = lambda t: f'<b style="color:#8e44c9">{t}</b>'

# cadres : (id, titre, couleur, texte, exemple) ; écrans : (cadre, picto, titre, guide, bulle, étapes de « Je regarde »)
CARTES = {
 'G11-CE1': dict(belt='Rose', titre='Le pronom personnel sujet', sous='je, tu, il, elle, nous, vous, ils, elles', nuage='Le pronom<br>sujet', tn=34,
  cadres=[('a', 'Je le trouve', 'bleu', 'Qui fait l’action ?', PRON('Elle') + ' chante.<br>' + PRON('je · tu · il · elle<br>nous · vous · ils · elles')),
          ('b', 'Il remplace', 'violet', 'un groupe nominal sujet', f'Le chat dort.<br>{PRON("Il")} dort.'),
          ('c', 'Il va avec le verbe', 'rouge', 'je regarde la fin du verbe', f'{PRON("nous")} parl<span class="e">ons</span> · {PRON("vous")} parl<span class="e">ez</span>')],
  ecrans=[('a', 'loupe', 'Je trouve le pronom', 'girl', 'je, tu, il, elle, nous, vous, ils, elles : qui fait l’action ?', ['Elle chante une chanson.', ('*Elle* chante une chanson.', 'Qui chante ? Elle : c’est le pronom sujet.')]),
          ('b', 'remplacer', 'Il remplace le sujet', 'boy', 'Un seul ou plusieurs ? Masculin ou féminin ?', ['Le chat dort.', ('*Il* dort.', 'Le chat : masculin, un seul. Je dis il.'), ('Les chattes dorment. → *Elles* dorment.', 'Les chattes : féminin, plusieurs. Je dis elles.')]),
          ('c', 'tableau', 'Le pronom et le verbe', 'girl', 'Je regarde la fin du verbe.', [('nous parl*ons* · vous parl*ez*', 'nous : -ons. vous : -ez.'), ('tu parl*es* · ils parl*ent*', 'tu : -es. ils, elles : -ent.')]),
          ('b', 'loupe', 'Qui est-ce ?', 'boy', 'Je relis la première phrase.', ['La maîtresse arrive. Elle sourit.', ('La maîtresse arrive. *Elle* sourit.', 'Qui sourit ? La maîtresse. Elle évite de répéter.')])]),
 'O11-CE1': dict(belt='Orange', titre='Les mots avec -eur et re-', sous='bien écrire les mots fabriqués', nuage='Des mots<br>avec -eur<br>et re-', tn=32,
  cadres=[('a', 'J’ajoute -eur', 'vert', 'celui qui…', 'chanter → chant<span class="e">eur</span>'),
          ('b', 'Je cherche le verbe', 'orange', 'il m’aide à écrire', '<b>nag</b>eur → <b>nag</b>er'),
          ('c', 'J’ajoute re-', 'violet', 'de nouveau', 'lire → <span class="e">re</span>lire')],
  ecrans=[('a', 'etiquette', 'J’ajoute -eur', 'girl', 'Celui qui… : j’ajoute -eur.', ['Celui qui chante est un chanteur.', ('chant + *eur* = chanteur', 'Je garde le début du verbe et j’ajoute -eur.')]),
          ('b', 'loupe', 'Je cherche le verbe', 'boy', 'Je cache -eur et je cherche le verbe.', ['un nageur', ('un nag*eur* → nager', 'Que fait un nageur ? Il nage : le verbe est nager.')]),
          ('c', 'etiquette', 'J’ajoute re-', 'girl', 're- veut dire « de nouveau ».', ['Je lis le livre.', ('Je *re*lis le livre.', 'Je le lis de nouveau.')]),
          ('b', 'coche', 'J’écris comme dans le verbe', 'boy', 'Je garde les lettres du verbe.', [('do*nn*er', 'Dans donner, il y a deux n.'), ('un do*nn*eur', 'Je garde les deux n : donneur.')])]),
 'V18-CE1': dict(belt='Noire', titre='Je réutilise les mots appris', sous='le bon mot, la bonne expression', nuage='Les mots<br>que j’ai<br>appris', tn=34,
  cadres=[('a', 'Le thème du mot', 'vert', 'je range le mot', 'vague, plage, voile<br>→ <b>la mer</b>'),
          ('b', 'Le mot juste', 'bleu', 'je relis ma phrase', 'Le capitaine est sur le <b>bateau</b>.'),
          ('c', 'Les expressions', 'violet', 'au bon moment', '<b>donner un coup de main</b> : aider')],
  ecrans=[('a', 'etiquette', 'Le thème du mot', 'girl', 'De quoi parlent tous ces mots ?', ['vague, plage, voile', ('vague, plage, voile → *la mer*', 'Tous ces mots parlent de la mer.')]),
          ('b', 'loupe', 'Le mot juste', 'boy', 'Je relis toute la phrase avec le mot choisi.', ['Le capitaine est sur le…', ('Le capitaine est sur le *bateau*.', 'Je relis : la phrase a du sens.')]),
          ('c', 'bulle', 'Les expressions', 'girl', 'Je pense à ce qui se passe.', ['J’aide mon voisin.', ('Je lui *donne un coup de main*.', 'Donner un coup de main : aider.')]),
          ('b', 'liste', 'Le mot précis', 'boy', 'Je cherche un mot que j’ai appris.', ['Il fait un petit sourire.', ('Il *sourit*.', 'Un seul mot dit la même chose.')])]),
 'V9-CP': dict(belt='Noire', titre='J’utilise les mots appris', sous='je range, je choisis, je devine', nuage='Mes mots<br>appris', tn=38,
  cadres=[('a', 'Je range', 'vert', 'dans la bonne boîte', 'cahier, gomme → <b>l’école</b>'),
          ('b', 'Je choisis le mot', 'bleu', 'je dis la phrase', 'Je bois de l’<b>eau</b>.'),
          ('c', 'Je devine', 'orange', 'j’écoute bien', 'Il miaule : c’est <b>le chat</b>.')],
  ecrans=[('a', 'etiquette', 'Je range le mot', 'girl', 'À quoi ça sert ?', ['cahier, gomme', ('cahier, gomme → *l’école*', 'Je les ai en classe.')]),
          ('b', 'loupe', 'Je choisis le mot', 'boy', 'Je dis toute la phrase.', ['Je bois de l’…', ('Je bois de l’*eau*.', 'Je dis la phrase : ça va.')]),
          ('c', 'bulle', 'Je devine', 'girl', 'J’écoute toute la devinette.', ['Je miaule. Qui suis-je ?', ('*le chat*', 'Le chat miaule.')]),
          ('b', 'coche', 'La phrase qui va bien', 'boy', 'Est-ce possible pour de vrai ?', ['sucre', ('Je mets du *sucre* dans mon yaourt.', 'C’est possible : la phrase va bien.')])]),
}

def faire(lid):
    c = CARTES[lid]; code, niv = lid.split('-'); B = lire(BANQUES / f'{lid}.txt')
    assert list(B) == [e[2] for e in c['ecrans']], (lid, list(B))
    boxes = []
    for k, titre, col, texte, ex in c['cadres']:
        b = dict(id=k, col=col, geom={'a': TL, 'b': TR, 'c': BAS}[k], title=titre, style='padding-top:62px', html=P_(texte, 24) + EX(ex, 27))
        if k == 'b': b['avatar'] = ('girl', 1255, 285); b['html'] = P_(texte, 24, 'padding-right:70px') + EX(ex, 25, 'margin-right:118px')
        if k == 'c': b['avatar'] = ('boy', 392, 610); b['html'] = '<div style="padding-left:120px">' + P_(texte, 24) + EX(ex, 28) + '</div>'
        boxes.append(b)
    out, zones = build(lid, c['nuage'], f'{FAM[code[0]]} — {code} — {niv}', '', boxes, title_size=c['tn'])
    ecrans = []
    for k, picto, titre, guide, bulle, etapes in c['ecrans']:
        b = B[titre]; vus = mots(' '.join(e if isinstance(e, str) else e[0] for e in etapes)) - CONSIGNE
        for part, L in b.items():      # aucun mot de « Je regarde » dans les exercices (banques_ecrans.py ne le vérifie que pour les leçons du CM1)
            for x in L:
                r = vus & mots(x['p'] + ' ' + ' '.join(' '.join(t.get('choose', [])) + ' ' + t.get('ask', '') for t in x['tasks']))
                if r: print('⚠', lid, titre, part, 'mot de la démonstration :', ', '.join(sorted(r)), ':', x['p'] or x['tasks'][0].get('ask'))
        ecrans.append(E(k, picto, titre, guide, bulle, etapes, b['aide'][0], b['aide'][1:4], cumul=True))
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': code[0], 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)

if __name__ == '__main__':
    for lid in (sys.argv[1:] or list(CARTES)): faire(lid)
