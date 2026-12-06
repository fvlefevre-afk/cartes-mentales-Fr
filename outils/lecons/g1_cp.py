"""Carte d'ESSAI de G1 du CP (« Qu'est-ce qu'une phrase ? » : une phrase commence par une majuscule, finit par un point et veut dire quelque chose) — idée 381 du tableau de bord, 02/12/2026.
Cahier des charges : `docs/cahier-des-charges-cartes-grammaire-cp-ce1.md` (dépôt `ressources`) : TEXTE GROS, très peu de mots, trois cadres, l'adulte lit (bouton 🔊 Écouter), réponses par choix (pas de saisie), phrases de 3 à 6 mots,
jamais une écriture fausse montrée. Les dessins sont ceux déjà utilisés par les autres cartes (la fille et le garçon) ; les images propres au CP viendront (à choisir avec l'enseignante).
Usage : python3 outils/lecons/g1_cp.py  puis  python3 outils/inserer.py G1-CP   (la classe CP est ajoutée au site par `outils/classes_cp_ce1.py`)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mapgen import build, TL, TC, TR
from lhelp import *

MAJ = lambda t: f'<span class="e" style="font-size:1.25em">{t}</span>'
PT = '<span class="e" style="font-size:1.4em">.</span>'
BAS = (330, 568, 740, 310)
boxes = [
 dict(id='maj', col='vert', geom=TL, title='Je commence', style='padding-top:62px', html=f'''
  <p class="txt" style="font-size:25px;text-align:center;margin:0 0 6px">par une <b>majuscule</b></p>
  <div class="ex" style="font-size:34px;line-height:1.5;text-align:center">{MAJ('L')}e chat dort.<br>{MAJ('L')}éa mange.</div>'''),
 dict(id='point', col='rouge', geom=TR, title='Je finis', style='padding-top:62px', avatar=('girl', 1255, 285), html=f'''
  <p class="txt" style="font-size:25px;text-align:center;margin:0 0 6px;padding-right:70px">par un <b>point</b></p>
  <div class="ex" style="font-size:34px;line-height:1.5;text-align:center;margin-right:118px">Le chat dort{PT}<br>Léa mange{PT}</div>'''),
 dict(id='sens', col='bleu', geom=BAS, title='Ça veut dire quelque chose', style='padding-top:60px', avatar=('boy', 392, 610), html='''
  <div style="display:flex;gap:22px;justify-content:center;margin-top:6px;padding-left:120px">
   <div class="ex" style="font-size:30px;line-height:1.5;text-align:center;flex:1;margin-top:0">Papa mange.<br><b style="color:#23845a;font-size:24px">✔ une phrase</b></div>
   <div class="ex" style="font-size:30px;line-height:1.5;text-align:center;flex:1;margin-top:0">une pomme rouge<br><b style="color:#c62828;font-size:24px">✘ pas une phrase</b></div></div>
  <p class="txt" style="font-size:24px;text-align:center;margin:12px 0 0">Il y a des <b>mots</b> qui disent <b>qui</b> et <b>ce qu'il fait</b>.</p>'''),
]
legend = ''
out, zones = build('G1-CP', 'Qu’est-ce<br>qu’une phrase ?', 'Grammaire — G1 — CP', legend, boxes, title_size=34)

sections = [
 {'id': 'maj', 'nom': 'Je commence', 'couleur': '#23845a'},
 {'id': 'point', 'nom': 'Je finis', 'couleur': '#c62828'},
 {'id': 'sens', 'nom': 'Ça veut dire quelque chose', 'couleur': '#1f5fc4'},
]
ecrans = [
 E('maj', 'loupe', 'La majuscule', 'girl', 'Une phrase commence par une majuscule.',
   ['Le chat dort.', ('*L*e chat dort.', 'Une grande lettre au début : la majuscule.'), ('*L*éa mange.', 'Une grande lettre au début de chaque phrase.')],
   Q('Papa lit un livre.', ['P', 'a', 'l'], 'La majuscule est la grande lettre, au début.', 'Où est la majuscule ?'),
   [Q('Tom joue au ballon.', ['T', 'j', 'b'], 'La grande lettre au début.', 'Où est la majuscule ?'),
    Q('Maman ouvre la porte.', ['M', 'o', 'p'], 'La grande lettre au début.', 'Où est la majuscule ?'),
    Q('Léa regarde la lune.', ['L', 'r', 'l'], 'La grande lettre au début.', 'Où est la majuscule ?')]),
 E('point', 'loupe', 'Le point', 'girl', 'Une phrase finit par un point.',
   ['Le chat dort.', ('Le chat dort*.*', 'Un petit rond à la fin : le point.'), ('Léa mange*.*', 'Chaque phrase finit par un point.')],
   Q('Le chat dort ___', ['.', '?', '!'], 'La phrase raconte : un point.', 'Quel signe à la fin ?', fill='v'),
   [Q('Léa mange une pomme ___', ['.', '?', '!'], 'La phrase raconte : un point.', 'Quel signe à la fin ?', fill='v'),
    Q('Tom joue au ballon ___', ['.', '?', '!'], 'La phrase raconte : un point.', 'Quel signe à la fin ?', fill='v'),
    Q('Papa lit un livre ___', ['.', '?', '!'], 'La phrase raconte : un point.', 'Quel signe à la fin ?', fill='v')]),
 E('sens', 'sv', 'Des mots qui disent quelque chose', 'boy', 'Une phrase dit qui fait quoi.',
   ['Papa mange.', ('[Papa] (mange).', 'Qui ? Papa. Que fait-il ? Il mange.'), ('une pomme rouge', 'Aucune action : ce n’est pas une phrase.')],
   Q('', ['Léa mange une pomme.', 'une pomme rouge'], 'Une phrase dit qui fait quoi.', 'Laquelle est une phrase ?'),
   [Q('', ['le petit chien', 'Le chien court.'], 'Il y a qui et ce qu’il fait.', 'Laquelle est une phrase ?'),
    Q('', ['dans le jardin', 'Tom joue dans le jardin.'], 'Il y a qui et ce qu’il fait.', 'Laquelle est une phrase ?'),
    Q('', ['Maman ouvre la porte.', 'mon grand frère'], 'Il y a qui et ce qu’il fait.', 'Laquelle est une phrase ?')]),
 E('sens', 'liste', 'Les trois choses d’une phrase', 'boy', 'Majuscule, point, et ça veut dire quelque chose.',
   [('*L*e chat dort.', '1. Je commence par une majuscule.'), ('Le chat dort*.*', '2. Je finis par un point.'), ('Le chat dort.', '3. Ça veut dire quelque chose.')],
   Q('', ['Le chat dort.', 'dort chat le'], 'Une phrase a une majuscule, un point et du sens.', 'Laquelle est une phrase ?'),
   [Q('', ['Tom saute.', 'saute le'], 'Une phrase a une majuscule, un point et du sens.', 'Laquelle est une phrase ?'),
    Q('', ['Léa chante.', 'la chante'], 'Une phrase a une majuscule, un point et du sens.', 'Laquelle est une phrase ?')]),
 E('sens', 'liste', 'Je remets en ordre', 'girl', 'Je remets les mots dans l’ordre : la phrase veut dire quelque chose.',
   ['chat · dort · Le', ('Le chat dort.', 'Je commence par la majuscule et je finis par le point.')],
   {'p': '', 'tasks': [{'ordre': 'Papa lit un livre.', 'hint': 'Le mot avec la majuscule d’abord, le mot avec le point à la fin.'}]},
   [{'p': '', 'tasks': [{'ordre': 'Léa mange une pomme.'}]}, {'p': '', 'tasks': [{'ordre': 'Tom joue au ballon.'}]}]),   # 05/12/2026 : étiquettes à toucher ou à glisser
]
for _e in ecrans:
    _e['cumul'] = True
save('G1-CP', {'id': 'G1-CP', 'f': 'G', 'ceinture': 'Blanche', 'titre': "Qu'est-ce qu'une phrase ?", 'sous': 'majuscule, point, sens', 'lesson': True, 'niveau': 'CP', 'code': 'G1'}, sections, ecrans, zones)
