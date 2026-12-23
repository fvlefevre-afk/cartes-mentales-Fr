"""Cartes du CE2 SANS les cadres qui ne sont pas travaillés au CE2 (23/12/2026, l'enseignante : « pourquoi laisser ces cadres s'ils ne sont pas au programme ? »).
Avant : la carte du CM1 (ou celle de ce2_sans_groupe2.py, g7_ce2.py) avec un voile pâle (« masque ») sur ces cadres. Maintenant : ils ne sont plus dessinés
et les autres sont remis en place. Le nombre de cadres d'une carte est libre.
Usage : python3 outils/lecons/g_cartes.py G4-CE2 C2-CE2 …  → images/<id>.jpg, cartes-html/<id>.html, zones dans ZONES_NIV."""
import re

DEUX_DEUX = [(18, 86, 660, 330), (722, 86, 660, 330), (18, 568, 660, 350), (722, 568, 660, 350)]
DEUX_UN = [(18, 86, 660, 330), (722, 86, 660, 330), (320, 568, 760, 350)]
TROIS_UN = [(18, 86, 430, 330), (485, 44, 430, 288), (952, 86, 430, 330), (250, 568, 900, 350)]

# carte : (script de base, identifiant dans ce script, cadres enlevés, places, titre du nuage ou None, [(texte, remplaçant)])
CARTES = {
 'G4-CE2': ('g4.py', 'G4', ('det', 'conj'), DEUX_DEUX, None, [('adverbe, conjonction', 'adverbe')]),
 'G5-CE2': ('ce2_sans_groupe2.py', 'G5-CE2', ('pieges',), DEUX_DEUX, None, []),
 'G7-CE2': ('g7_ce2.py', 'G7-CE2', ('etre',), DEUX_DEUX, None, []),
 'C1-CE2': ('ce2_sans_groupe2.py', 'C1-CE2', ('att',), TROIS_UN, None, []),
 'C2-CE2': ('ce2_sans_groupe2.py', 'C2-CE2', ('irr', 'att'), DEUX_UN, None, []),
 'C3-CE2': ('ce2_sans_groupe2.py', 'C3-CE2', ('radical',), DEUX_DEUX, None, [('<b>être</b> est le seul qui ne suit pas la règle de « nous » : j’<b>ét</b>ais.', 'Les terminaisons sont toujours les mêmes.')]),
 'C4-CE2': ('ce2_sans_groupe2.py', 'C4-CE2', ('neg',), DEUX_DEUX, None, []),
 'C5-CE2': ('c5.py', 'C5', ('accord', 'att'), DEUX_UN, None, []),
 'V3-CE2': ('v3.py', 'V3', ('att',), DEUX_DEUX, None, []),
 'V5-CE2': ('v5.py', 'V5', ('classe', 'reb'), DEUX_UN, None, []),
 'V6-CE2': ('v6.py', 'V6', ('reb',), DEUX_DEUX, None, []),
 'O6-CE2': ('o1_a_o6.py', 'O6', ('y', 'oy'), DEUX_UN, 'ill, oi', []),
}


def carte(lid, lire):
    """(cadres, arguments de build) de la carte CE2 ; les dessins des enfants suivent le bord droit de leur cadre"""
    fichier, base, sans, places, titre, textes = CARTES[lid]
    boxes, a, kw = lire(fichier, base)
    assert set(sans) <= {b['id'] for b in boxes}, (lid, [b['id'] for b in boxes])
    gardes = [dict(b) for b in boxes if b['id'] not in sans]
    assert len(gardes) == len(places), (lid, len(gardes))
    for b, g in zip(gardes, places):
        if b.get('avatar'):
            l, t, w, h = b['geom']; who, x, y = b['avatar']
            b['avatar'] = (who, g[0] + g[2] - (l + w - x), g[1] + (y - t))
        b['geom'] = g
        b.pop('hstyle', None)   # titres : leur taille est recalculée d'après la nouvelle largeur
        b['style'] = 'padding-top:52px'
    for x, y in textes:
        assert any(x in b['html'] for b in gardes), (lid, x)
        for b in gardes: b['html'] = b['html'].replace(x, y)
    a = list(a); a[0] = lid
    if titre: a[1] = titre
    a[2] = re.sub(r'—\s*CM1\s*$', '— CE2', a[2])
    return gardes, a, kw
