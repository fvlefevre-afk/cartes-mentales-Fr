"""Cartes d'écriture du CE2 et du CM2, compétence R4 : le récit (déclinaison de R401, voir ecriture.py qui les réunit et les génère).
CE2 : une dizaine de lignes, décor à l'imparfait, actions au passé composé (jamais de passé simple, aucun verbe du 2e groupe à conjuguer).
CM2 : péripéties, imparfait et passé simple, court dialogue, reprises sans répétition, sentiments montrés. Mêmes critères que l'atelier d'écriture de Boussole."""
from ecriture_kit import *
import cases_ce2_cm2 as base
base.COUL.setdefault('turquoise', '#00838f')   # sixième couleur : ces cartes ont six cadres (même teinte que PAL, mapgen.py)

B1, B2, B3 = (18, 568, 430, 350), (485, 568, 430, 350), (952, 568, 430, 350)   # trois cadres en bas
H = 'padding-top:44px'
def FLECHES(L, fs=25, g=142, m=9):   # à gauche ce qu'on remplace, à droite ce qu'on écrit
    return ''.join(f'<div style="display:grid;grid-template-columns:{g}px 26px 1fr;gap:6px;align-items:center;margin-bottom:{m}px;font-size:{fs}px;line-height:1.25;white-space:nowrap"><span>{a}</span><span style="color:#5f6b7a">→</span><span>{_e(b)}</span></div>' for a, b in L)
def DEUX(L):   # nom du temps, à quoi il sert, exemple
    return ''.join(f'<div style="text-align:center;font-size:23px;line-height:1.3;margin-bottom:12px"><b>{a}</b> : {b}<div class="ex" style="font-size:28px;line-height:1.4;margin-top:5px;padding:7px 8px">{x}</div></div>' for a, b, x in L)

CARTES = {
 'R401-CE2': dict(belt='Verte', titre='J’écris un récit', sous='le plan, le décor, les actions, les mots, la relecture', nuage='J’écris<br>un récit', tn=38, essai=True,
  cadres=[('a', 'Le plan', 'bleu', None, None), ('b', 'Le décor', 'violet', None, None), ('c', 'Les actions', 'vert', None, None), ('d', 'Les mots du temps', 'orange', None, None), ('e', 'Les mots précis', 'turquoise', None, None), ('f', 'Je relis', 'rouge', None, None)],
  boites=[dict(id='a', col='bleu', geom=TL, title='Le plan', style=H, html=LIGNES([('1', 'Le début', 'Qui ? Où ? Quand ?'), ('2', 'Le problème', 'Qu’est-ce qui arrive ?'), ('3', 'Les actions', 'Que fait le personnage ?'), ('4', 'La fin', 'Comment cela finit-il ?')])),
          dict(id='b', col='violet', geom=TC, title='Le décor', style=H, html=P_('Pour dire comment c’était :<br><b>l’imparfait</b>', 25) + EX('La lune brill' + _e('ait') + '.<br>Les loups hurl' + _e('aient') + '.', 30)),
          dict(id='c', col='vert', geom=TR, title='Les actions', style='padding-top:46px', html=P_('Pour raconter ce qui arrive :<br><b>le passé composé</b>', 25) + EX('Lou ' + _e('a ouvert') + ' la porte.<br>Elle ' + _e('est sortie') + '.', 30) + P_('avoir ou être + le participe passé', 22, 'margin-top:14px')),
          dict(id='d', col='orange', geom=B1, title='Les mots du temps', hstyle='font-size:27px;padding:2px 18px', style='padding-top:50px', html=TEMPS([('commencer', 'un jour, d’abord'), ('continuer', 'puis, ensuite'), ('surprendre', 'mais, soudain'), ('finir', 'enfin, à la fin')])),
          dict(id='e', col='turquoise', geom=B2, title='Les mots précis', hstyle='font-size:29px;padding:2px 18px', style='padding-top:48px', avatar=('girl', 796, 798), html=P_('Je remplace les mots vagues.', 25, 'margin-bottom:14px')
               + FLECHES([('grand', 'immense'), ('il va', 'il court'), ('il dit', 'il crie'), ('une chose', 'une clé')], 27, 136, 15)),
          dict(id='f', col='rouge', geom=B3, title='Je relis', style='padding-top:46px', html=COCHES(('On sait qui, où et quand.', 'Il y a un problème.', 'Les actions se suivent.', 'Mon histoire a une fin.', 'Je reste au passé.', 'Je ne répète pas les noms.', 'Majuscules et points.'), 25))],
  ecrans=[('a', 'liste', 'À quel moment de l’histoire ?', 'girl', 'Le début présente, le problème surprend, les actions se suivent, la fin règle tout.',
           ['Mais les noisettes ont disparu.', ('*Mais les noisettes ont disparu.*', 'Quelque chose ne va pas : voilà le problème.')]),
          ('b', 'loupe', 'Je décris le décor', 'boy', 'Pour dire comment c’était, j’écris mes verbes à l’imparfait.',
           ['Un écureuil … sur la branche.', ('Un écureuil *sautillait* sur la branche.', 'On décrit dans le passé : sautiller à l’imparfait.')]),
          ('c', 'remplacer', 'Je raconte les actions', 'girl', 'Pour raconter une action passée : avoir ou être, puis le participe passé.',
           ['L’écureuil … une pomme de pin.', ('L’écureuil *a rongé* une pomme de pin.', 'On raconte une action : ronger au passé composé.')]),
          ('d', 'question', 'Je relie mes phrases', 'boy', 'La phrase commence, continue, surprend ou finit l’histoire ?',
           ['L’écureuil dormait. …, un gland est tombé.', ('L’écureuil dormait. *Soudain*, un gland est tombé.', 'C’est une surprise.')]),
          ('e', 'tableau', 'Je choisis un mot précis', 'girl', 'Avec un mot précis, le lecteur voit mieux la scène.',
           ['L’écureuil va dans l’arbre.', ('L’écureuil *grimpe* dans l’arbre.', '« grimpe » dit comment il avance.')]),
          ('f', 'coche', 'Je relis mon histoire', 'boy', 'Qui, où, quand ? Un problème ? Dans l’ordre ? Une fin ? Toujours au passé ?',
           ['L’écureuil a creusé un trou. La neige est arrivée.', ('L’écureuil a creusé un trou. La neige est arrivée. *Au printemps, un noisetier a poussé !*', 'Il manquait la fin.')])]),

 'R401-CM2': dict(belt='Verte', titre='J’écris un récit', sous='les péripéties, les temps du récit, le dialogue, les sentiments', nuage='J’écris<br>un récit', tn=38, essai=True,
  cadres=[('a', 'Le plan', 'bleu', None, None), ('b', 'Décor et actions', 'violet', None, None), ('c', 'Le dialogue', 'orange', None, None), ('d', 'Sans répéter', 'vert', None, None), ('e', 'Ce qu’il ressent', 'turquoise', None, None), ('f', 'Je relis', 'rouge', None, None)],
  boites=[dict(id='a', col='bleu', geom=TL, title='Le plan', style=H, html=LIGNES([('1', 'La situation', 'Qui ? Où ? Quelle vie, avant ?'), ('2', 'L’événement', 'Qu’est-ce qui change tout ?'), ('3', 'Les péripéties', 'Quels obstacles, un à un ?'), ('4', 'Le dénouement', 'Comment tout se règle-t-il ?')])),
          dict(id='b', col='violet', geom=TC, title='Décor et actions', hstyle='font-size:28px;padding:2px 18px', style='padding-top:40px', html=DEUX([('l’imparfait', 'le décor, ce qui dure', 'La nuit tomb' + _e('ait') + '.'), ('le passé simple', 'les actions', 'Soudain, la porte grinç' + _e('a') + '.')])),
          dict(id='c', col='orange', geom=TR, title='Le dialogue', style='padding-top:42px', html=EX(_e('«') + ' Qui est là ? ' + _e('murmura') + ' Zoé.<br>' + _e('—') + ' C’est moi, ' + _e('répondit') + ' Tom. ' + _e('»'), 24, 'text-align:left;padding:8px 10px')
               + '<div style="font-size:23px;line-height:1.45;margin-top:14px"><b style="color:#b85c00">« »</b> : le dialogue s’ouvre, se ferme<br><b style="color:#b85c00">—</b> : un autre personnage parle<br><b style="color:#b85c00">verbe de parole</b> : le ton de la voix<br><span style="font-size:22px">demanda, cria, chuchota…</span></div>'),
          dict(id='d', col='vert', geom=B1, title='Sans répéter', hstyle='font-size:29px;padding:2px 18px', style='padding-top:48px', html=P_('<b>Le renard</b> flaira le piège.', 26, 'margin-bottom:8px')
               + EX(_e('Il') + ' recula.<br>' + _e('L’animal') + ' recula.', 28, 'line-height:1.6') + P_('un <b>pronom</b> : il, elle, le, lui…<br>un autre <b>groupe nominal</b>', 24, 'margin-top:12px') + P_('On sait toujours de qui je parle.', 23, 'margin-top:8px')),
          dict(id='e', col='turquoise', geom=B2, title='Ce qu’il ressent', hstyle='font-size:28px;padding:2px 18px', style='padding-top:48px', avatar=('boy', 797, 798), html=P_('Je montre au lieu de nommer.', 25, 'margin-bottom:10px')
               + FLECHES([('corps', 'Son cœur cogna.'), ('geste', 'Il serra les poings.'), ('voix', 'Il bégaya.'), ('pensée', '« Et si… ? »')], 25, 90, 18)),
          dict(id='f', col='rouge', geom=B3, title='Je relis', style='padding-top:46px', html=COCHES(('Un événement change tout.', 'Il y a des obstacles, puis un dénouement.', 'Décor à l’imparfait, actions au passé simple.', 'On sait qui parle.', 'Je ne répète pas.', 'On devine ce qu’il ressent.'), 23))],
  ecrans=[('a', 'liste', 'Où en est le récit ?', 'girl', 'La situation présente, l’événement change tout, les péripéties font durer, le dénouement règle tout.',
           ['Alors que le funambule saluait, le fil céda.', ('Alors que le funambule saluait, *le fil céda*.', 'C’est inattendu et tout change : voilà l’événement.')]),
          ('b', 'loupe', 'Imparfait ou passé simple ?', 'boy', 'Le décor et ce qui dure : imparfait. L’action qui fait avancer le récit : passé simple.',
           ['Le funambule avançait. Soudain, il … .', ('Le funambule avançait. Soudain, il *vacilla*.', 'Une action brusque : vaciller au passé simple.')]),
          ('c', 'question', 'Je fais parler mes personnages', 'girl', 'Guillemets, tirets, et un verbe de parole qui fait entendre le ton.',
           ['« Attention ! » … le funambule.', ('« Attention ! » *cria* le funambule.', 'Il prévient d’un danger : il parle très fort.')]),
          ('d', 'remplacer', 'J’évite les répétitions', 'boy', 'Un pronom ou un autre groupe nominal, et on sait toujours de qui je parle.',
           ['Le funambule salua. Le funambule recula.', ('Le funambule salua. *L’acrobate* recula.', 'Un autre groupe nominal désigne le même personnage.')]),
          ('e', 'tableau', 'Je montre ce qu’il ressent', 'girl', 'Le corps, un geste, la voix, une pensée : le lecteur devine le sentiment.',
           ['Le funambule a le trac.', ('Ses *genoux flageolent*, sa *gorge se noue*.', 'On voit le trac sans le nommer.')]),
          ('f', 'coche', 'J’améliore mon récit', 'boy', 'Les étapes ? Les temps ? Qui parle ? Des répétitions ? Des sentiments ?',
           ['Le funambule tomba. Le public se tut.', ('Le funambule tomba. Le public se tut. *Dans le filet, il éclata de rire !*', 'Il manquait le dénouement.')])]),
}
# consigne ou réponse propre à ces cartes : mots permis à la fois dans « Je regarde » et dans les exercices
LIBRE = {'R401-CE2': {'soudain'}, 'R401-CM2': {'soudain'}}
