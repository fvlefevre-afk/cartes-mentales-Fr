"""Cartes d'écriture du CP et du CE1 (R401-CP, R401-CE1 : compétence R4, le récit). Lues par ecriture.py (usage là-bas) ; exercices : outils/banques-ecrans/<id>.txt.
CP : quatre cadres, tout au présent, mêmes trois temps que l'atelier d'écriture de Boussole (« Un jour… », « Mais… », « À la fin… »). CE1 : cinq cadres, imparfait pour décrire, passé composé pour raconter.
Jamais de passé simple ni de verbe du 2e groupe à conjuguer."""
from ecriture_kit import *
HG, HD = (18, 86, 520, 290), (862, 86, 520, 290)      # CP : deux grands cadres en haut
BG, BD = (18, 568, 660, 350), (722, 568, 660, 350)    # CP : deux grands cadres en bas
Q_ = lambda *L: '<div style="display:flex;justify-content:center;gap:16px;margin-bottom:12px">' + ''.join(f'<b style="background:#fff;border-radius:20px;padding:2px 20px;font-size:32px;color:var(--c)">{x}</b>' for x in L) + '</div>'
PETITS = lambda L: ''.join(f'<div style="display:grid;grid-template-columns:190px 212px 1fr;gap:10px;align-items:center;margin-bottom:7px"><b style="background:#fff;border:2px dashed #23845a;border-radius:12px;padding:8px 4px;font-size:25px;text-align:center;color:#c62828">{a}</b><b style="color:#23845a;font-size:21px">{b}</b><span style="font-size:24px">{c}</span></div>' for a, b, c in L)
CARTES = {
 'R401-CP': dict(belt='Verte', titre='J’écris une petite histoire', sous='le début, le problème, la fin', nuage='J’écris<br>une petite<br>histoire', tn=36, essai=True,
  cadres=[('a', 'Le début', 'bleu', None, None), ('b', 'Le problème', 'orange', None, None), ('c', 'La fin', 'vert', None, None), ('d', 'Je relis', 'rouge', None, None)],
  boites=[dict(id='a', col='bleu', geom=HG, title='Le début', style='padding-top:54px', html=Q_('Qui ?', 'Où ?') + EX(_e('Un jour,') + '<br>Rosa est à la mer.', 36)),
          dict(id='b', col='orange', geom=HD, title='Le problème', style='padding-top:54px', html=Q_('Que se passe-t-il ?') + EX(_e('Mais') + ' la mer<br>prend son seau !', 36)),
          dict(id='c', col='vert', geom=BG, title='La fin', style='padding-top:58px', avatar=('girl', 552, 716), html=Q_('Comment cela finit-il ?') + EX(_e('À la fin,') + '<br>Rosa attrape son seau.', 38, 'margin-right:112px')),
          dict(id='d', col='rouge', geom=BD, title='Je relis', style='padding-top:54px', avatar=('boy', 1250, 634), html=COCHES(('On sait qui est là.', 'Il y a un problème.', 'Il y a une fin.', 'Majuscule au début, point à la fin.', 'Un espace entre les mots.'), 32))],
  ecrans=[('a', 'question', 'Qui ? Où ?', 'girl', 'Je dis qui est là et où.', ['Un jour, Rosa est à la mer.', ('Un jour, *Rosa* est à la mer.', 'Qui ? C’est Rosa.'), ('Un jour, Rosa est *à la mer*.', 'Où ? À la mer.')]),
          ('b', 'attention', 'Le problème', 'boy', 'Qu’est-ce qui ne va pas ?', ['Rosa est à la mer.', ('*Mais la mer prend son seau !*', 'Cela ne va pas : voilà le problème.')]),
          ('c', 'liste', 'La fin', 'girl', 'À la fin, le problème est réglé.', ['Mais la mer prend son seau !', ('À la fin, *Rosa attrape son seau*.', 'Rosa a son seau : c’est la fin.')]),
          ('d', 'etiquette', 'J’écris ma phrase', 'boy', 'Je dis ma phrase, je compte les mots, puis j’écris.', ['seau. · a · Rosa · un', ('*Rosa* a un seau*.*', 'La majuscule au début, le point à la fin.'), ('*Rosa* · *a* · *un* · *seau.*', 'Je compte : 4 mots.')]),
          ('d', 'coche', 'Je relis mon histoire', 'girl', 'Un début ? Un problème ? Une fin ?', ['Un jour, Rosa est à la mer. Mais la mer prend son seau.', ('Un jour, Rosa est à la mer. Mais la mer prend son seau. *À la fin, Rosa attrape son seau.*', 'Il manquait la fin.')])]),
 'R401-CE1': dict(belt='Verte', titre='J’écris un récit', sous='le plan, décrire, raconter, les petits mots, la relecture', nuage='J’écris<br>un récit', tn=38, essai=True,
  cadres=[('a', 'Le plan', 'bleu', None, None), ('b', 'Je décris', 'violet', None, None), ('c', 'Je raconte', 'orange', None, None), ('d', 'Les petits mots', 'vert', None, None), ('e', 'Je relis', 'rouge', None, None)],
  boites=[dict(id='a', col='bleu', geom=TL, title='Le plan', style='padding-top:52px', html='<div style="zoom:1.16">' + LIGNES([('1', 'Le début', 'Qui est là ? Où ?'), ('2', 'Le problème', 'Que se passe-t-il ?'), ('3', 'La fin', 'Comment cela finit-il ?')]) + '</div>'),
          dict(id='b', col='violet', geom=TC, title='Je décris', style='padding-top:42px', html=P_('Comment c’était ?<br><b>à l’imparfait</b>', 25) + EX('Le toit ét' + _e('ait') + ' vieux.<br>Les loups hurl' + _e('aient') + '.', 29)),
          dict(id='c', col='orange', geom=TR, title='Je raconte', style='padding-top:52px', html=P_('Que s’est-il passé ?<br><b>au passé composé</b>', 26) + EX('Le toit ' + _e('a craqué') + '.<br>Yuna ' + _e('est montée') + '.', 31) + P_('avoir ou être + participe passé', 22, 'margin-top:12px')),
          dict(id='d', col='vert', geom=BL, title='Les petits mots', style='padding-top:48px', avatar=('girl', 782, 772), html=PETITS([('d’abord', 'la première action', 'D’abord, Yuna a pris un marteau.'), ('puis, ensuite', 'l’action d’après', 'Puis elle a réparé le toit.'), ('soudain', 'une surprise', 'Soudain, il a neigé.'), ('enfin', 'la dernière action', 'Enfin, elle est rentrée.')])),
          dict(id='e', col='rouge', geom=BR, title='Je relis', style='padding-top:46px', html=COCHES(('On sait qui est là.', 'Il y a un problème.', 'Mon histoire a une fin.', 'Je reste au passé.', 'Une majuscule au début, un point à la fin.', 'Un espace entre les mots.')))],
  ecrans=[('a', 'liste', 'Début, problème ou fin ?', 'girl', 'Le début présente, le problème surprend, la fin règle tout.', ['Soudain, le toit a craqué.', ('*Soudain, le toit a craqué.*', 'Quelque chose ne va pas : c’est le problème.')]),
          ('b', 'loupe', 'Je décris', 'boy', 'Je dis comment c’était : à l’imparfait.', ['Ce soir-là, le plancher …', ('Ce soir-là, le plancher *grinçait*.', 'Je décris dans le passé : grincer à l’imparfait.')]),
          ('c', 'horloge', 'Je raconte', 'girl', 'Je dis ce qui s’est passé : au passé composé.', ['Yuna … le toit.', ('Yuna *a réparé* le toit.', 'C’est une action passée : avoir + réparé.')]),
          ('d', 'etiquette', 'Les petits mots', 'boy', 'Première action, action d’après, surprise ou dernière action ?', ['Yuna rêvait. …, le toit a craqué.', ('Yuna rêvait. *Soudain*, le toit a craqué.', 'C’est une surprise.')]),
          ('e', 'coche', 'Je relis mon récit', 'girl', 'Qui ? Un problème ? Une fin ? Toujours au passé ?', ['Yuna rêvait. Soudain, le toit a craqué.', ('Yuna rêvait. Soudain, le toit a craqué. *Enfin, elle a réparé le toit.*', 'Il manquait la fin.')])]),
}
# consigne, réponse ou petit mot de la carte : permis à la fois dans « Je regarde » et dans les exercices
LIBRE = {'R401-CP': {'jour', 'mots', 'phrases', 'problème', 'histoire'}, 'R401-CE1': {'soudain', 'enfin', 'soir', 'problème', 'début', 'histoire'}}
