"""Cartes d'ÉCRITURE (famille R) : une carte par genre de texte et par classe. R401 = compétence R4, le récit (R401-CP, R401-CE1, R401-CE2, R401 = CM1, R401-CM2).
Essai du 23/12/2026 (« fais l'essai avec un entraînement et une carte »), les autres classes le 24/12/2026 (idée 439 g de Boussole). Contenu : CM1 ici, CP et CE1 dans ecriture_cp_ce1.py, CE2 et CM2 dans ecriture_ce2_cm2.py ;
exercices dans outils/banques-ecrans/<id>.txt. Le nombre de cadres suit le contenu (demande de l'enseignante) : `boites`, cadres écrits en entier (outils : ecriture_kit.py).
`essai` : carte absente du sommaire tant que l'enseignante ne l'a pas ouverte ; pas de date d'ouverture.
Usage : python3 outils/lecons/ecriture.py [ids]  (n'écrit que dans outils/sortie/)  puis  python3 outils/inserer.py <ids>, copier outils/sortie/<id>map.html dans cartes-html/<id>.html,
python3 outils/banques_ecrans.py, python3 outils/codes_affiches.py, python3 outils/integrer_images.py."""
import sys
from ecriture_kit import *
import cases_ce2_cm2 as base

CARTES = {
 # ÉCRITURE, ESSAI du 23/12/2026 (accord de l'enseignante : « fais l'essai avec un entraînement et une carte » ; idée 439 g de Boussole) : une carte par genre de texte, R401 = compétence R4, le récit.
 # Cinq cadres (le nombre de cadres suit le contenu : demande de l'enseignante). `essai` : absente du sommaire tant que l'enseignante ne l'a pas ouverte ; pas de date d'ouverture.
 'R401': dict(belt='Verte', titre='J’écris un récit', sous='le plan, le décor, les mots, la relecture', nuage='J’écris<br>un récit', tn=38, essai=True,
  cadres=[('a', 'Le plan', 'bleu', None, None), ('b', 'Le décor', 'violet', None, None), ('c', 'Les mots du temps', 'orange', None, None), ('d', 'Les mots qui font voir', 'vert', None, None), ('e', 'Je relis', 'rouge', None, None)],
  boites=[dict(id='a', col='bleu', geom=TL, title='Le plan', style='padding-top:44px', html=LIGNES([('1', 'Le début', 'Qui ? Où ? Quand ?'), ('2', 'Le problème', 'Quelle surprise arrive ?'), ('3', 'Les actions', 'Que fait le personnage ?'), ('4', 'La fin', 'Comment tout est-il réglé ?')])),
          dict(id='b', col='violet', geom=TC, title='Le décor', style='padding-top:44px', html=P_('Pour décrire dans le passé :<br><b>l’imparfait</b>', 25) + EX('Il fais' + _e('ait') + ' nuit.<br>Les volets grinç' + _e('aient') + '.', 30)),
          dict(id='c', col='orange', geom=TR, title='Les mots du temps', hstyle='font-size:27px;padding:2px 18px', style='padding-top:46px', html=TEMPS([('commencer', 'un matin, d’abord'), ('continuer', 'puis, ensuite'), ('surprendre', 'soudain, tout à coup'), ('finir', 'enfin, finalement')])),
          dict(id='d', col='vert', geom=BL, title='Les mots qui font voir', style='padding-top:46px', avatar=('girl', 782, 772), html=P_('Je remplace « il y a », « une chose », « il va », « il a peur »…', 28)
               + EX('Il y a une chose. → Une ombre ' + _e('glisse') + ' sur le mur.<br>Il va vers la porte. → Il ' + _e('se faufile') + ' vers la porte.<br>Il a peur. → Son cœur ' + _e('bat à toute vitesse') + '.', 28, 'margin-right:112px;text-align:left')),
          dict(id='e', col='rouge', geom=BR, title='Je relis', style='padding-top:46px', html=COCHES(('On sait qui, où et quand.', 'Il y a un problème.', 'Les actions se suivent.', 'Mon histoire a une fin.', 'Je reste au passé.', 'Mes phrases ont une majuscule et un point.')))],
  ecrans=[('a', 'liste', 'Où est-ce dans l’histoire ?', 'girl', 'Le début présente, le problème surprend, les actions se suivent, la fin règle tout.',
           ['Une ombre a glissé sur le mur du dortoir.', ('*Une ombre a glissé* sur le mur du dortoir.', 'C’est inattendu : voilà le problème.')]),
          ('b', 'loupe', 'Je plante le décor', 'boy', 'Pour décrire dans le passé, j’écris mes verbes à l’imparfait.',
           ['Le gardien … des clés.', ('Le gardien *agitait* des clés.', 'On décrit dans le passé : agiter à l’imparfait.')]),
          ('c', 'question', 'Les mots du temps', 'girl', 'Que fait la phrase : elle commence, elle continue, elle surprend, elle finit ?',
           ['Le gardien bâillait. …, l’ombre s’est arrêtée.', ('Le gardien bâillait. *Soudain*, l’ombre s’est arrêtée.', 'C’est une surprise.')]),
          ('d', 'remplacer', 'Le mot précis', 'boy', 'Le lecteur doit pouvoir voir la scène dans sa tête.',
           ['Le gardien a peur.', ('Le *cœur* du gardien *bat* à toute vitesse.', 'On montre la peur au lieu de la nommer.')]),
          ('e', 'coche', 'Je relis mon récit', 'girl', 'Qui, où, quand ? Un problème ? Dans l’ordre ? Une fin ? Toujours au passé ?',
           ['Le gardien a allumé sa torche. L’ombre a grandi.', ('Le gardien a allumé sa torche. L’ombre a grandi. *Un petit hérisson est apparu !*', 'Il manquait la fin.')])]),
}
# consigne ou réponse propre à ces cartes : mots permis à la fois dans « Je regarde » et dans les exercices
LIBRE = {'R401': {'soudain', 'd', 'abord', 'puis', 'enfin', 'problème', 'début', 'fin', 'personnage', 'récit', 'personne', 'histoire', 'ajouter', 'peur'}}
import glob, os
# récit des autres classes, puis un fichier par genre : ecriture_g_<genre>.py (CARTES, LIBRE)
for m in ['ecriture_cp_ce1', 'ecriture_ce2_cm2'] + sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ecriture_g_*.py'))):
    try: M = __import__(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
        continue
    CARTES.update(M.CARTES); LIBRE.update(M.LIBRE)
base.CARTES.update(CARTES); base.LIBRE.update(LIBRE)

if __name__ == '__main__':
    for lid in (sys.argv[1:] or list(CARTES)): base.faire(lid)
