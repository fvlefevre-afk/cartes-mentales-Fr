#!/usr/bin/env python3
"""Réserves de phrases par écran (04/12/2026, demande de l'enseignante : 6 « Avec aide », 20 « Seul », 6 « Je corrige »).

Source : outils/banques-ecrans/<ID>.txt (une leçon par fichier, ID = id de la leçon : G1 = CM1, G1-CM2, G1-CE2…).
  == Titre exact de l'écran | sorte
  -- aide | -- seul | -- corrige
  une ligne par exercice
Sortes :
  sv  [sujet] (verbe)            → clic sur le sujet puis sur le verbe
  v   (verbe)                    → clic sur le verbe
  s   [sujet]                    → clic sur le sujet
  cq  phrase | sujet | faux | faux   → « Quel est le sujet ? » (encadrer avec « c’est… qui »)
  pr  [sujet] (verbe) | il/elle/ils/elles | indice   → clic sur le sujet, puis le pronom
  json {"p":…,"tasks":[…]}       → exercice écrit tel quel (toute autre forme)
  ch  phrase | clé=valeur… | bonne réponse | autre | autre   → question à choix (phrase vide : —) ; clés : ask (consigne, {x} remplacé par x=…), hint, fill, x
  ty  phrase | déclarative / interrogative / impérative      → « Quel est le type de cette phrase ? »
  forme  phrase | affirmative / négative                     → « Quelle est sa forme ? »
  enc  phrase | bonne | autre                                → « … la négation encadre… »
  ordre  ___ phrase | tu / nous / vous | bonne | autre | autre → ordre donné à tu, nous ou vous
  nn  phrase avec ___ | n’ / ne                              → « Quel mot faut-il écrire ? »
  x   phrase avec <mots à cliquer> | clé=valeur… (ask, hint, n) → clic sur les mots marqués
  mo  Le chat dort. | clé=valeur… (hint)                     → étiquettes (une par mot) à remettre dans l'ordre (05/12/2026, CP : toucher ou glisser) ;
                                                               « Avec aide » : le premier mot est déjà posé ; jamais dans « Je corrige »
  im  chat | chien | cheval | chèvre                         → « Écoute le mot. Touche la bonne image. » (08/12/2026, CP) : le mot est dit (🔊), jamais écrit ;
                                                               la bonne réponse en premier ; 2 à 4 mots, chacun avec une image dans IMG['MOTS-CP'] (outils/images_mots_cp.py)
L'en-tête d'écran peut donner des valeurs par défaut : == Titre | sorte | ask=… | hint=… | fill=…
Une ligne peut changer de sorte avec un préfixe : « ch: », « x: », « ty: », « enc: »…
« Je corrige » : seulement des exercices à choix dont tous les choix sont bien écrits (pas de signe, de tiret, de n’ / ne à compléter), jamais « x ».
Écrit le bloc /*BANQUE-ECRANS*/…/*BANQUE-ECRANS-FIN*/ d'index.html (ne pas le modifier à la main). Rejouable.
Vérifie : titre d'écran existant, nombre de phrases, pas de doublon, aucun mot de la démonstration (« Je regarde ») repris dans les exercices.
"""
import json, re, sys, pathlib
ICI = pathlib.Path(__file__).resolve().parent
INDEX = ICI.parent / 'index.html'
NB = {'aide': 6, 'seul': 20, 'corrige': 6}
PRON = ['il', 'elle', 'ils', 'elles']
VIDES = set('ment le la les un une des de du d l au aux et à a en dans sur sous pour par avec ce cet cette ces mon ma mes ton ta tes son sa ses nos notre vos votre leur leurs il elle ils elles on nous vous je tu qui que est sont très plus pas ne n hier demain aujourd tous toutes jamais rien personne plus quand comment pourquoi combien quel quelle quels quelles avons surprise joie colère peur déclarative interrogative impérative affirmative négative verbe sujet mais ou or ni car donc lui me te moi toi eux'.split())

TYPES = ['déclarative', 'interrogative', 'impérative']
FORMES = ['affirmative', 'négative']
DEF = {
    'ty': {'ask': 'Quel est le type de cette phrase ?', 'hint': 'Est-ce qu’elle raconte, pose une question ou donne un ordre ?'},
    'forme': {'ask': 'Quelle est sa forme ?', 'hint': 'Y a-t-il une négation autour du verbe ?'},
    'enc': {'ask': 'Dans cette phrase à la forme négative, la négation encadre…', 'hint': 'La négation encadre le verbe ; devant une voyelle : n’.'},
    'nn': {'ask': 'Quel mot faut-il écrire ?', 'fill': 'neg'},
    'ordre': {'fill': 'v'},
    'x': {},
    'ch': {},
    'mo': {},
    'im': {},
}
def mots_images():
    """mots qui ont une image (clé MOTS-CP de l'objet IMG d'index.html)"""
    for l in INDEX.read_text(encoding='utf-8').split('\n'):
        if l.startswith('const IMG='): return set(json.loads(l[len('const IMG='):].rstrip().rstrip(';')).get('MOTS-CP', {}))
    return set()
MOTS_IMG = None
ORDRE = {'tu': 'Avec « tu », le verbe est écrit sans sujet : Prends, Écoute…', 'nous': 'Avec « nous » : la terminaison -ons.', 'vous': 'Avec « vous » : la terminaison -ez.'}
VOY = 'aeiouyàâéèêëîïôûùœ'

def champs(ligne):
    """Coupe la ligne : phrase, clés (clé=valeur), réponses."""
    morceaux = [x.strip() for x in ligne.split(' | ')]
    p = morceaux[0]
    p = '' if p == '—' else p
    cles = {}; rep = []
    for m in morceaux[1:]:
        k = re.match(r'^(ask|hint|fill|x|n)=(.*)$', m)
        if k: cles[k.group(1)] = k.group(2)
        else: rep.append(m)
    return p, cles, rep

def tache_choix(rep, opt):
    if len(rep) < 2: raise ValueError('il faut au moins deux réponses (la bonne en premier)')
    if len(set(rep)) != len(rep): raise ValueError('réponse en double')
    t = {'choose': rep, 'ok': 0}
    for k in ('hint', 'ask', 'fill'):
        if opt.get(k): t[k] = opt[k]
    if '{x}' in t.get('ask', ''):
        if 'x' not in opt: raise ValueError('consigne avec {x} mais pas de x=…')
        t['ask'] = t['ask'].replace('{x}', opt['x'])
    return t

def exo(sorte, ligne, tete=None):
    m = re.match(r'^(ch|x|ty|forme|enc|ordre|nn|sv|v|s|cq|pr|json|mo|im):\s*(.*)$', ligne)
    if m: sorte, ligne = m.group(1), m.group(2)
    tete = tete if (tete and tete.get('_sorte') == sorte) else {}
    if sorte == 'json': return json.loads(ligne)
    if sorte == 'mo':
        p, opt, rep = champs(ligne)
        if rep: raise ValueError('mo : une phrase seule (et hint=…)')
        if not re.match(r'^[A-ZÀÂÇÉÈÊÎÔ]', p) or not re.search(r'[.!?]$', p): raise ValueError('mo : une phrase avec majuscule et point')
        if not 2 <= len(p.split()) <= 7: raise ValueError('mo : 2 à 7 mots')
        if re.search(r'[\[\](){}<>^~%#|*§_]', p): raise ValueError('mo : pas de marque dans la phrase')
        t = {'ordre': p}
        h = opt.get('hint') or tete.get('hint')
        if h: t['hint'] = h
        return {'p': '', 'tasks': [t]}
    if sorte == 'im':
        global MOTS_IMG
        if MOTS_IMG is None: MOTS_IMG = mots_images()
        p, opt, rep = champs(ligne)
        rep = [p] + rep
        if not 2 <= len(rep) <= 4: raise ValueError('im : 2 à 4 mots, le bon en premier')
        if len(set(rep)) != len(rep): raise ValueError('im : mot en double')
        sans = [m for m in rep if m not in MOTS_IMG]
        if sans: raise ValueError('im : pas d’image pour ' + ', '.join(sans) + ' (outils/images_mots_cp.py)')
        t = {'choose': rep, 'ok': 0, 'img': 1}
        for k in ('ask', 'hint'):
            v = opt.get(k) or tete.get(k)
            if v: t[k] = v
        return {'p': '', 'tasks': [t]}
    if sorte in ('sv', 'v', 's'):
        t = {'sv': [{'click': 's'}, {'click': 'v'}], 'v': [{'click': 'v'}], 's': [{'click': 's'}]}[sorte]
        if ('s' in sorte and not re.search(r'\[[^\]]+\]', ligne)) or ('v' in sorte and not re.search(r'\([^)]+\)', ligne)):
            raise ValueError('marques [sujet] / (verbe) manquantes')
        for k in ('ask', 'hint'):
            if tete.get(k): t[0][k] = tete[k]
        return {'p': ligne, 'tasks': t}
    if sorte == 'cq':
        p, bon, *faux = [x.strip() for x in ligne.split('|')]
        if len(faux) < 2: raise ValueError('il faut la phrase, le sujet et deux mauvaises réponses')
        return {'p': p, 'tasks': [{'choose': [bon] + faux, 'ok': 0, 'hint': 'Encadre avec « c’est… qui ».', 'ask': 'Quel est le sujet ?'}]}
    if sorte == 'pr':
        p, pron, ind = [x.strip() for x in ligne.split('|')]
        return {'p': p, 'tasks': [{'click': 's'}, {'choose': PRON, 'ok': PRON.index(pron), 'hint': ind, 'ask': 'Je remplace le sujet par :'}]}
    p, cles, rep = champs(ligne)
    opt = dict(DEF.get(sorte, {})); opt.update({k: v for k, v in tete.items() if not k.startswith('_')}); opt.update(cles)
    if sorte == 'x':
        if len(re.findall(r'<[^>]+>', p)) < 1: raise ValueError('aucun mot à cliquer <…>')
        t = {'click': 'x', 'ask': opt.get('ask', 'Clique sur les mots demandés.'), 'hint': opt.get('hint', '')}
        if opt.get('n'): t['n'] = int(opt['n'])
        if t.get('n') and len(re.findall(r'<[^>]+>', p)) != t['n']: raise ValueError('nombre de mots <…> différent de n')
        return {'p': p, 'tasks': [t]}
    if sorte == 'ty':
        if len(rep) != 1 or rep[0] not in TYPES: raise ValueError('type attendu : ' + ' / '.join(TYPES))
        rep = rep + [x for x in TYPES if x != rep[0]]
    elif sorte == 'forme':
        if len(rep) != 1 or rep[0] not in FORMES: raise ValueError('forme attendue : affirmative / négative')
        rep = rep + [x for x in FORMES if x != rep[0]]
    elif sorte == 'nn':
        if len(rep) != 1 or rep[0] not in ('n’', 'ne'): raise ValueError('réponse attendue : n’ / ne')
        apres = p.split('___', 1)[1].strip().lower()
        if (apres[:1] in VOY) != (rep[0] == 'n’'): raise ValueError('n’ / ne ne correspond pas à la première lettre du mot suivant')
        opt.setdefault('hint', 'Le mot suivant commence par une voyelle.' if rep[0] == 'n’' else 'Le mot suivant commence par une consonne.')
        rep = rep + [x for x in ('n’', 'ne') if x != rep[0]]
    elif sorte == 'ordre':
        pers, rep = rep[0], rep[1:]
        if pers not in ORDRE: raise ValueError('personne attendue : tu / nous / vous')
        opt.setdefault('ask', 'Je donne un ordre à « ' + pers + ' » :'); opt.setdefault('hint', ORDRE[pers])
    if opt.get('fill') and p.count('___') != 1: raise ValueError('il faut un seul trou ___')
    return {'p': p, 'tasks': [tache_choix(rep, opt)]}

def lire(f):
    out, ecran, sorte, part, tete = {}, None, None, None, {}
    for n, l in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('#'): continue
        if l.startswith('=='):
            m = [x.strip() for x in l[2:].split(' | ')]
            titre, sorte = m[0], m[1]
            tete = {'_sorte': sorte}
            for kv in m[2:]:
                k, _, v = kv.partition('='); tete[k.strip()] = v.strip()
            ecran = out.setdefault(titre, {'aide': [], 'seul': [], 'corrige': []}); part = None; continue
        if l.startswith('--'):
            part = l[2:].strip(); assert part in NB, f'{f.name}:{n} : partie inconnue « {part} »'; continue
        try: ecran[part].append(exo(sorte, l, tete))
        except Exception as e: sys.exit(f'{f.name}:{n} : {e}\n  {l}')
    return out

def mots(x):
    return {m for m in re.findall(r"[a-zàâçéèêëîïôûùüœ]+", re.sub(r'[\[\](){}<>^~%#|*§]', ' ', x.lower())) if len(m) > 3 and m not in VIDES}

def cles(titre):
    return ["titre:'" + titre + "'", '"titre": ' + json.dumps(titre, ensure_ascii=False)]

def demo(html, id_, titre):
    """Texte des étapes « Je regarde » de l'écran (lu dans LESSONS ; écran écrit en JS ou en JSON)."""
    m = re.search(r'\n"?' + re.escape(id_) + r'"?:\{"?sections"?:', html) if '-' not in id_ else None
    if not m: return None
    d = m.start()
    for c in cles(titre):
        k = html.find(c, d)
        if k < 0: continue
        a = html.find('steps', k); b = html.find('atoi', a)
        return ' '.join(re.findall(r"""p['"]?:\s?['"]((?:[^'"\\]|\\.)*)['"]""", html[a:b]))
    return None

def main():
    html = INDEX.read_text(encoding='utf-8')
    tout, alertes = {}, 0
    for f in sorted((ICI / 'banques-ecrans').glob('*.txt')):
        id_ = f.stem; B = lire(f); tout[id_] = B
        for titre, E in B.items():
            if not any(c in html for t in {titre, titre.replace('nom', 'noyau')} for c in cles(t)): sys.exit(f'{f.name} : écran introuvable dans index.html : « {titre} »')
            vus = {}
            for part, L in E.items():
                if len(L) != NB[part]: print(f'⚠ {id_} « {titre} » {part} : {len(L)} phrases (prévu {NB[part]})'); alertes += 1
                for x in L:
                    k = json.dumps(x, ensure_ascii=False)
                    if k in vus: sys.exit(f'{id_} « {titre} » : exercice en double ({vus[k]} et {part}) : {x.get("p")}')
                    vus[k] = part
            for x in E['corrige']:
                k0 = x['tasks'][0]
                if 'choose' not in k0 and k0.get('click') not in ('s', 'v'): sys.exit(f'{id_} « {titre} » corrige : seulement des exercices à choix (ou clic sur sujet / verbe) : {x.get("p")}')
                if k0.get('fill') == 'hl' or set(k0.get('choose', [])) == {'n’', 'ne'}: print(f'⚠ {id_} « {titre} » corrige : trou à compléter, l’élève verrait une forme fausse : {x.get("p")}'); alertes += 1
            dm = demo(html, id_, titre)
            if dm:
                md = mots(dm)
                for part, L in E.items():
                    for x in L:
                        # une phrase : ses mots ; sans phrase (mots isolés) : les réponses proposées
                        c = md & mots(x.get('p', '') or ' '.join(' '.join(k.get('choose', [])) + ' ' + k.get('ordre', '') for k in x['tasks']))
                        if c: print(f'⚠ {id_} « {titre} » {part} : mot de la démonstration repris ({", ".join(sorted(c))}) : {x.get("p")}'); alertes += 1
            n = sum(len(L) for L in E.values())
            print(f'{id_} « {titre} » : {len(E["aide"])} + {len(E["seul"])} + {len(E["corrige"])} = {n}')
    bloc = '/*BANQUE-ECRANS*/const BANQUE_ECRANS=' + json.dumps(tout, ensure_ascii=False, separators=(',', ':')) + ';/*BANQUE-ECRANS-FIN*/'
    html2, n = re.subn(r'/\*BANQUE-ECRANS\*/const BANQUE_ECRANS=[^\n]*?;/\*BANQUE-ECRANS-FIN\*/', lambda m: bloc, html)
    if n != 1: sys.exit('bloc /*BANQUE-ECRANS*/ introuvable dans index.html')
    if html2 != html: INDEX.write_text(html2, encoding='utf-8'); print('index.html mis à jour.')
    else: print('index.html déjà à jour.')
    if alertes: print(f'{alertes} alerte(s) à relire.')

if __name__ == '__main__':
    main()
