"""Cartes des cases de Boussole du CE2 au CM2 qui n'avaient pas de carte interactive (17/12/2026, accord de l'enseignante : « 35 cases sans carte interactive : faut-il les créer ? » → « oui » ;
dépôt `tableau-de-bord-competences`). Même démarche et même apparence que `cases_cp_ce1.py` (trois cadres, la fille et le garçon), texte adapté au CE2, au CM1 ou au CM2.
Le nom de la carte est celui que Boussole cherche pour la case (`idLeconCartes`, 17zy) : le code de la banque de fiches de la case (G306 pour la case G18 « Pronoms personnels » du CE2), suivi de
« -CE2 » ou « -CM2 » ; rien au CM1 (G406). Cases du CP et du CE1 sans carte : nom de la case suivi du niveau (C1-CP), inscrit dans LECONS_CASES (17zy de Boussole).
Le code AFFICHÉ est celui de la compétence (G6) : outils/codes_affiches.py. Ouverture aux élèves : tout de suite (décision de l'enseignante du 17/12/2026 ; OUVERTURE_PREVUE, posée par ce script).
Les exercices sont écrits à la main dans `outils/banques-ecrans/<id>.txt` (source unique) ; les premiers « Avec aide » de chaque écran servent aussi d'exercices de départ de la leçon.
Usage : python3 outils/lecons/cases_ce2_cm2.py [ids]  puis  python3 outils/inserer.py <ids>, copier outils/sortie/<id>map.html dans cartes-html/<id>.html,
python3 outils/lecons/cases_ce2_cm2.py --dates, python3 outils/banques_ecrans.py, python3 outils/codes_affiches.py (il intègre aussi les images)."""
import json, os, re, sys, pathlib
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
from mapgen import build, TL, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
from banques_ecrans import lire, mots
BANQUES = pathlib.Path(D).parent / 'banques-ecrans'
INDEX = pathlib.Path(D).parent.parent / 'index.html'
OUVERTURE = '2026-12-17'      # ouvertes dès leur création (décision de l'enseignante, 17/12/2026)
CONSIGNE = {'celui', 'groupe', 'nominal', 'pronom', 'sujet', 'phrase', 'verbe'}   # mots de la consigne ou de la réponse, pas du contenu montré
COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
FAM = {'G': 'Grammaire', 'C': 'Conjugaison', 'O': 'Orthographe', 'V': 'Vocabulaire'}
PRON = lambda t: f'<b style="color:#8e44c9">{t}</b>'
LIBRE = {}   # consigne ou réponse propre à une carte
_e = lambda t: f'<span class="e">{t}</span>'   # morceau surligné
# cadres : (id, titre, couleur, texte, exemple) ; écrans : (cadre, picto, titre, guide, bulle, étapes de « Je regarde »)
CARTES = {
 'G306-CE2': dict(belt='Bleue', titre='Les pronoms personnels sujets', sous='il, elle, ils, elles remplacent le groupe sujet', nuage='Le pronom<br>remplace<br>le sujet', tn=34,
  cadres=[('a', 'Le pronom sujet', 'bleu', 'Il remplace le groupe nominal sujet.', 'Le facteur passe.<br>' + PRON('Il') + ' passe.'),
          ('b', 'Je choisis le pronom', 'violet', 'masculin ou féminin ?<br>un seul ou plusieurs ?', PRON('il · elle<br>ils · elles')),
          ('c', 'Je retrouve le groupe', 'rouge', 'qui est-ce ? je relis la phrase d’avant', 'Les enfants sortent. ' + PRON('Ils') + ' jouent.')],
  ecrans=[('a', 'loupe', 'Je trouve le pronom sujet', 'girl', 'Qui fait l’action ? Ce petit mot remplace le groupe sujet.',
           ['La fermière appelle. Elle siffle.', ('La fermière appelle. *Elle* siffle.', '« Elle » remplace « la fermière » : c’est le pronom sujet.')]),
          ('b', 'remplacer', 'Je remplace le groupe sujet', 'boy', 'Je regarde le nom : masculin ou féminin, un seul ou plusieurs ?',
           ['Les vélos roulent.', ('*Ils* roulent.', 'Les vélos : masculin, plusieurs. Je dis ils.')]),
          ('c', 'tableau', 'Je retrouve qui c’est', 'girl', 'Je relis la phrase d’avant : qui est-ce ?',
           ['Mes cousines arrivent. Elles sonnent.', ('*Mes cousines* arrivent. Elles sonnent.', '« Elles » remplace « mes cousines ».')]),
          ('b', 'coche', 'Je remplace le pronom par un groupe', 'boy', 'Le groupe doit aller avec le pronom : même genre, même nombre.',
           ['Elles chantent.', ('*Les chorales* chantent.', 'Elles : féminin, plusieurs. « Les chorales » va.')])]),
 'G406': dict(belt='Bleue', titre='Les pronoms personnels', sous='sujets et compléments', nuage='Les<br>pronoms<br>personnels', tn=34,
  cadres=[('a', 'Le pronom sujet', 'bleu', 'Il remplace le groupe sujet : il fait l’action.', 'Le chien court.<br>' + PRON('Il') + ' court.'),
          ('b', 'Le pronom complément', 'violet', 'Il remplace un complément.<br>Il se place devant le verbe.', 'Je lave le chien.<br>Je ' + PRON('le') + ' lave.'),
          ('c', 'Sujet ou complément ?', 'rouge', 'qui fait l’action ? c’est le sujet', PRON('Nous') + ' ' + PRON('les') + ' écoutons.')],
  ecrans=[('a', 'loupe', 'Je trouve le pronom sujet', 'girl', 'Qui fait l’action ? Ce pronom remplace le groupe sujet.',
           ['Le pêcheur lance sa ligne. Il attend.', ('Le pêcheur lance sa ligne. *Il* attend.', 'Qui attend ? Il : le pronom sujet.')]),
          ('b', 'remplacer', 'Je remplace le complément', 'boy', 'Le pronom complément se met devant le verbe.',
           ['Je ferme la porte.', ('Je *la* ferme.', 'la porte : féminin, un seul. Je dis la.')]),
          ('c', 'tableau', 'Sujet ou complément ?', 'girl', 'Qui fait l’action ? C’est le sujet. L’autre pronom est complément.',
           ['Nous les écoutons.', ('*Nous* les écoutons.', 'Qui écoute ? Nous : pronom sujet. « les » est complément.')]),
          ('b', 'coche', 'Je remplace les deux groupes', 'boy', 'D’abord le sujet, puis le complément devant le verbe.',
           ['Le pilote conduit l’avion.', ('*Il le* conduit.', 'Le pilote → il ; l’avion → le.')])]),
 'G506-CM2': dict(belt='Bleue', titre='Les pronoms personnels', sous='sujets, COD et COI', nuage='Les<br>pronoms<br>personnels', tn=34,
  cadres=[('a', 'Deux sortes de pronoms', 'bleu', 'Le pronom sujet fait l’action.<br>Le pronom complément la reçoit.', PRON('Tu') + ' ' + PRON('m’') + 'appelles.'),
          ('b', 'COD ou COI ?', 'violet', 'sans « à » : COD (le, la, les)<br>avec « à » : COI (lui, leur)', 'Je ' + PRON('la') + ' vois. Je ' + PRON('lui') + ' parle.'),
          ('c', 'Le pronom change', 'rouge', 'même personne, forme différente selon la fonction', PRON('il') + ' · ' + PRON('le') + ' · ' + PRON('lui'))],
  ecrans=[('a', 'tableau', 'Sujet ou complément ?', 'girl', 'Je trouve le verbe : qui fait l’action ?',
           ['Ils me guettent.', ('*Ils* me guettent.', 'Qui guette ? Ils : sujet. « me » est complément.')]),
          ('b', 'loupe', 'COD ou COI ?', 'boy', 'Je remets le groupe à la place du pronom : y a-t-il « à » ?',
           ['Je lui chuchote un secret.', ('Je chuchote un secret *à Zoé*.', 'Il y a « à » : « lui » est COI.')]),
          ('c', 'remplacer', 'Le pronom change de forme', 'girl', 'Sujet, COD ou COI : la forme du pronom change.',
           ['Zoé chuchote.', ('*Elle* chuchote. Je *la* croise. Je *lui* souris.', 'Sujet : elle ; COD : la ; COI : lui.')]),
          ('b', 'coche', 'Je remplace par le bon pronom', 'boy', 'Je remplace le sujet, puis le complément devant le verbe.',
           ['Le jardinier taille la haie.', ('*Il la* taille.', 'Le jardinier → il ; la haie (COD) → la.')])]),
 'G207-CM2': dict(belt='Violette', titre='Phrase simple, phrase complexe', sous='je compte les verbes conjugués', nuage='Phrase<br>simple ou<br>complexe ?', tn=32,
  cadres=[('a', 'La phrase simple', 'bleu', 'un seul verbe conjugué', 'Le volcan ' + _e('gronde') + '.'),
          ('b', 'La phrase complexe', 'violet', 'deux verbes conjugués ou plus<br>= deux propositions ou plus', 'Le volcan ' + _e('gronde') + ' et la lave ' + _e('coule') + '.'),
          ('c', 'L’infinitif ne compte pas', 'rouge', 'un verbe à l’infinitif n’est pas conjugué', 'Le marin ' + _e('va') + ' hisser la voile.')],
  ecrans=[('a', 'loupe', 'Je trouve les verbes conjugués', 'girl', 'Le verbe conjugué change avec le temps : hier, demain…',
           ['Le volcan gronde et la lave coule.', ('Le volcan *gronde* et la lave *coule*.', 'Deux verbes conjugués : gronde, coule.')]),
          ('b', 'tableau', 'Simple ou complexe ?', 'boy', 'Je compte les verbes conjugués.',
           ['Le clown jongle avec trois quilles.', ('Le clown *jongle* avec trois quilles.', 'Un seul verbe conjugué : la phrase est simple.')]),
          ('c', 'coche', 'L’infinitif ne compte pas', 'girl', 'Un verbe à l’infinitif n’est pas conjugué.',
           ['Le marin va hisser la voile.', ('Le marin *va* hisser la voile.', '« hisser » est à l’infinitif : un seul verbe conjugué.')]),
          ('b', 'point', 'Les propositions', 'boy', 'Autant de verbes conjugués, autant de propositions.',
           ['Le hibou hulule, la chouette répond.', ('Le hibou *hulule*, la chouette *répond*.', 'Deux verbes conjugués : deux propositions.')])]),
}

def niveau(lid):
    m = re.fullmatch(r'([A-Z]+\d+)(?:-(CP|CE1|CE2|CM2))?', lid); return m.group(1), m.group(2) or 'CM1'

def faire(lid):
    c = CARTES[lid]; code, niv = niveau(lid); B = lire(BANQUES / f'{lid}.txt')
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
        b = B[titre]; vus = mots(' '.join(e if isinstance(e, str) else e[0] for e in etapes)) - CONSIGNE - LIBRE.get(lid, set())
        for part, L in b.items():      # aucun mot de « Je regarde » dans les exercices
            for x in L:
                r = vus & mots(x['p'] + ' ' + ' '.join(' '.join(t.get('choose', [])) + ' ' + t.get('ask', '') for t in x['tasks']))
                if r: print('⚠', lid, titre, part, 'mot de la démonstration :', ', '.join(sorted(r)), ':', x['p'] or x['tasks'][0].get('ask'))
        ecrans.append(E(k, picto, titre, guide, bulle, etapes, b['aide'][0], b['aide'][1:4], cumul=True))
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': code[0], 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)

def dates():
    """OUVERTURE_PREVUE : chaque carte de ce script est ouverte dès maintenant (rejouable)."""
    s = INDEX.read_text(encoding='utf-8'); m = re.search(r'const OUVERTURE_PREVUE=(\{.*?\});', s); O = json.loads(m.group(1))
    for lid in CARTES:
        code, niv = niveau(lid); O.setdefault(niv, {})[code] = OUVERTURE
    s2 = s[:m.start()] + 'const OUVERTURE_PREVUE=' + json.dumps(O, ensure_ascii=False, separators=(',', ':')) + ';' + s[m.end():]
    if s2 != s: INDEX.write_text(s2, encoding='utf-8')
    print('dates d’ouverture :', len(CARTES), 'cartes au', OUVERTURE, '(modifié)' if s2 != s else '(déjà posées)')

if __name__ == '__main__':
    if sys.argv[1:] == ['--dates']: dates()
    else:
        for lid in (sys.argv[1:] or list(CARTES)): faire(lid)
