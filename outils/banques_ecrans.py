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
Écrit le bloc /*BANQUE-ECRANS*/…/*BANQUE-ECRANS-FIN*/ d'index.html (ne pas le modifier à la main). Rejouable.
Vérifie : titre d'écran existant, nombre de phrases, pas de doublon, aucun mot de la démonstration (« Je regarde ») repris dans les exercices.
"""
import json, re, sys, pathlib
ICI = pathlib.Path(__file__).resolve().parent
INDEX = ICI.parent / 'index.html'
NB = {'aide': 6, 'seul': 20, 'corrige': 6}
PRON = ['il', 'elle', 'ils', 'elles']
VIDES = set('le la les un une des de du d l au aux et à a en dans sur sous pour par avec ce cet cette ces mon ma mes ton ta tes son sa ses nos notre vos votre leur leurs il elle ils elles on nous vous je tu qui que est sont très plus pas ne n hier demain aujourd tous toutes'.split())

def exo(sorte, ligne):
    if sorte == 'json': return json.loads(ligne)
    if sorte in ('sv', 'v', 's'):
        t = {'sv': [{'click': 's'}, {'click': 'v'}], 'v': [{'click': 'v'}], 's': [{'click': 's'}]}[sorte]
        if ('s' in sorte and not re.search(r'\[[^\]]+\]', ligne)) or ('v' in sorte and not re.search(r'\([^)]+\)', ligne)):
            raise ValueError('marques [sujet] / (verbe) manquantes')
        return {'p': ligne, 'tasks': t}
    if sorte == 'cq':
        p, bon, *faux = [x.strip() for x in ligne.split('|')]
        if len(faux) < 2: raise ValueError('il faut la phrase, le sujet et deux mauvaises réponses')
        return {'p': p, 'tasks': [{'choose': [bon] + faux, 'ok': 0, 'hint': 'Encadre avec « c’est… qui ».', 'ask': 'Quel est le sujet ?'}]}
    if sorte == 'pr':
        p, pron, ind = [x.strip() for x in ligne.split('|')]
        return {'p': p, 'tasks': [{'click': 's'}, {'choose': PRON, 'ok': PRON.index(pron), 'hint': ind, 'ask': 'Je remplace le sujet par :'}]}
    raise ValueError('sorte inconnue : ' + sorte)

def lire(f):
    out, ecran, sorte, part = {}, None, None, None
    for n, l in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        l = l.strip()
        if not l or l.startswith('#'): continue
        if l.startswith('=='):
            titre, sorte = [x.strip() for x in l[2:].rsplit('|', 1)]
            ecran = out.setdefault(titre, {'aide': [], 'seul': [], 'corrige': []}); part = None; continue
        if l.startswith('--'):
            part = l[2:].strip(); assert part in NB, f'{f.name}:{n} : partie inconnue « {part} »'; continue
        try: ecran[part].append(exo(sorte, l))
        except Exception as e: sys.exit(f'{f.name}:{n} : {e}\n  {l}')
    return out

def mots(x):
    return {m for m in re.findall(r"[a-zàâçéèêëîïôûùüœ]+", re.sub(r'[\[\](){}<>^~%#|*§]', ' ', x.lower())) if len(m) > 3 and m not in VIDES}

def cles(titre):
    return ["titre:'" + titre + "'", '"titre": ' + json.dumps(titre, ensure_ascii=False)]

def demo(html, id_, titre):
    """Texte des étapes « Je regarde » de l'écran (lu dans LESSONS ; écran écrit en JS ou en JSON)."""
    d = html.find('\n' + id_ + ':{sections:') if '-' not in id_ else -1
    if d < 0: return None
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
            if not any(c in html for c in cles(titre)): sys.exit(f'{f.name} : écran introuvable dans index.html : « {titre} »')
            vus = {}
            for part, L in E.items():
                if len(L) != NB[part]: print(f'⚠ {id_} « {titre} » {part} : {len(L)} phrases (prévu {NB[part]})'); alertes += 1
                for x in L:
                    k = json.dumps(x, ensure_ascii=False)
                    if k in vus: sys.exit(f'{id_} « {titre} » : exercice en double ({vus[k]} et {part}) : {x.get("p")}')
                    vus[k] = part
            dm = demo(html, id_, titre)
            if dm:
                md = mots(dm)
                for part, L in E.items():
                    for x in L:
                        c = md & mots(json.dumps(x, ensure_ascii=False))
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
