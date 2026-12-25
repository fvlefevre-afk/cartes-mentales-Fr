"""Ajoute les classes CP et CE1 au site des cartes interactives (idée 381 du tableau de bord, 02/12/2026) : `NIVEAUX`, les adresses `#niveau=…` et `…&niveau=…`, les boutons de classe de la barre.
Les classes CP et CE1 restent CACHÉES aux élèves tant que l'enseignante ne les montre pas (⚙ Réglages des cartes : `CLASSES_VISIBLES` n'est PAS modifié) : le site se comporte exactement comme avant pour la classe actuelle.
Rejouable sans effet (rien à faire si c'est déjà posé). Usage : python3 outils/classes_cp_ce1.py"""
import os, re
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
s = open(P, encoding='utf-8').read(); n0 = len(s)
def remplacer(a, b, fois=1):
    global s
    if b in s and a not in s: return
    assert s.count(a) == fois, (a[:60], s.count(a))
    s = s.replace(a, b)
remplacer("const NIVEAUX=['CE2','CM1','CM2'];", "const NIVEAUX=['CP','CE1','CE2','CM1','CM2'];")
remplacer("location.hash.match(/^#niveau=(CE2|CM1|CM2)$/)", "location.hash.match(/^#niveau=(CP|CE1|CE2|CM1|CM2)$/)")
remplacer("h.match(/^#([A-Z]\\d+)(?:&niveau=(CE2|CM1|CM2))?(&seance)?$/)", "h.match(/^#([A-Z]\\d+)(?:&niveau=(CP|CE1|CE2|CM1|CM2))?(&seance)?$/)")
remplacer('<button type="button" data-classe="CE2">CE2</button><button type="button" data-classe="CM1">CM1</button><button type="button" data-classe="CM2">CM2</button>',
          '<button type="button" data-classe="CP">CP</button><button type="button" data-classe="CE1">CE1</button><button type="button" data-classe="CE2">CE2</button><button type="button" data-classe="CM1">CM1</button><button type="button" data-classe="CM2">CM2</button>')
# dates d'ouverture des leçons du CP et du CE1 (calendrier du dispositif : CP une ceinture par période ; CE1 deux en période 1, deux en période 2, une en période 3) : `node outils/ouvertures_site.mjs` réécrit OUVERTURE_PREVUE d'après le fichier du CE2-CM2 et efface ces lignes : relancer ce script ensuite
import json
m = re.search(r'const OUVERTURE_PREVUE=(\{.*?\});', s)
O = json.loads(m.group(1)); DATES_CP_CE1 = {'CP': {'G1': '2026-09-01', 'G2': '2026-11-02', 'G3': '2027-01-04', 'G4': '2027-03-08', 'G5': '2027-05-03',
                       'V1': '2026-09-01', 'V2': '2026-11-02', 'V3': '2027-01-04', 'V4': '2027-03-08', 'V5': '2027-05-03', 'V6': '2027-05-03', 'V9': '2027-05-03',
                       'O5': '2026-09-01', 'O2': '2026-11-02', 'O1': '2027-01-04', 'O3': '2027-03-08', 'O4': '2027-05-03',
                       'G204': '2027-03-08', 'V204': '2027-03-08', 'V207': '2027-05-03', 'O204': '2026-11-02', 'O206': '2027-05-03'},
                'CE1': {'C2': '2026-09-01', 'C3': '2026-11-02', 'C4': '2027-01-04', 'C5': '2027-03-08', 'G6': '2026-09-01', 'G7': '2026-09-01', 'G8': '2026-11-02', 'G9': '2026-11-02', 'G10': '2027-01-04', 'G11': '2027-01-04',
                        'V7': '2026-09-01', 'V8': '2026-09-01', 'V9': '2026-11-02', 'V10': '2026-11-02', 'V11': '2027-01-04', 'V12': '2027-01-04', 'V13': '2027-03-08', 'V14': '2027-03-08', 'V18': '2027-05-03',
                        'O7': '2026-09-01', 'O10': '2026-09-01', 'O8': '2026-11-02', 'O9': '2026-11-02', 'O6': '2027-01-04', 'O11': '2027-05-03',
                        'G304': '2026-11-02', 'O304': '2026-09-01', 'O205': '2027-01-04'}}
for niv, d in DATES_CP_CE1.items():
    O.setdefault(niv, {}).update(d)
s = s[:m.start()] + 'const OUVERTURE_PREVUE=' + json.dumps(O, ensure_ascii=False, separators=(',', ':')) + ';' + s[m.end():]
open(P, 'w', encoding='utf-8').write(s)
print('classes CP et CE1 posées' if len(s) != n0 else 'déjà posées', len(s) - n0, 'caractères')
