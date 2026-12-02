"""Cartes de grammaire du CP (G2 à G5) et du CE1 (G6 à G10) (idée 381 du tableau de bord, 02/12/2026) : même démarche que `g1_cp.py` (carte d'essai G1 du CP) ; cahier des charges
`docs/cahier-des-charges-cartes-grammaire-cp-ce1.md` (dépôt `ressources`) : trois ou quatre cadres, TEXTE GROS, très peu de mots, réponses par choix, phrases de 3 à 6 mots (CP) ou 4 à 9 mots (CE1),
jamais une écriture fausse montrée, personnages existants (la fille et le garçon). Les phrases viennent des banques validées (`docs/banques-phrases-grammaire-cp-ce1.md`).
Usage : python3 outils/lecons/g_cp_ce1.py [G2-CP G6-CE1 …]   puis   python3 outils/inserer.py <ids>   (voir CLAUDE.md : cartes-html, integrer_images, classes_cp_ce1)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mapgen import build, TL, TC, TR
from lhelp import *

BAS = (330, 568, 740, 310)
EX = lambda h, fs=30, extra='': f'<div class="ex" style="font-size:{fs}px;line-height:1.5;text-align:center;{extra}">{h}</div>'
P_ = lambda t, fs=24, extra='': f'<p class="txt" style="font-size:{fs}px;text-align:center;margin:0 0 6px;{extra}">{t}</p>'
S_ = lambda t: f'<span class="s">{t}</span>'
V_ = lambda t: f'<span class="v">{t}</span>'
E_ = lambda t: f'<span class="e">{t}</span>'
CARTES = {}
def carte(lid):
    def deco(f): CARTES[lid] = f; return f
    return deco
def faire(lid, titre, chip_code, niv, boxes, sections, ecrans, trace_extra, title_size=34, legend=''):
    out, zones = build(lid, titre, f'Grammaire — {chip_code} — {niv}', legend, boxes, title_size=title_size)
    for e in ecrans: e['cumul'] = True
    save(lid, dict({'id': lid, 'f': 'G', 'lesson': True, 'niveau': niv, 'code': chip_code}, **trace_extra), sections, ecrans, zones)

# ------------------------------------------------------------------ CP
@carte('G2-CP')
def g2_cp():
    boxes = [
     dict(id='raconte', col='vert', geom=TL, title='Je raconte', style='padding-top:62px', html=P_('avec un <b>point</b>') + EX('Le chat dort<span class="e">.</span><br>Léa mange<span class="e">.</span>', 32)),
     dict(id='demande', col='bleu', geom=TC, title='Je demande', style='padding-top:62px', html=P_('avec un <b>?</b>') + EX('Où est le chat<span class="e">&nbsp;?</span><br>Tu viens<span class="e">&nbsp;?</span>', 30)),
     dict(id='ordonne', col='rouge', geom=TR, title='J’ordonne', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('un <b>ordre</b>', 24, 'padding-right:70px') + EX('Ferme la porte.<br>Regarde le chat.', 28, 'margin-right:118px')),
     dict(id='non', col='orange', geom=BAS, title='Je dis non', style='padding-top:60px', avatar=('boy', 392, 610), html=P_('Je mets <b>ne … pas</b> autour du verbe.', 24, 'padding-left:120px')
          + '<div style="display:flex;gap:22px;justify-content:center;padding-left:120px">' + EX('Le chat dort.', 28, 'flex:1;margin-top:0') + '<div style="font-size:34px;align-self:center">→</div>' + EX('Le chat <span class="e">ne</span> dort <span class="e">pas</span>.', 28, 'flex:1;margin-top:0') + '</div>')]
    sections = [{'id': 'raconte', 'nom': 'Je raconte', 'couleur': '#23845a'}, {'id': 'demande', 'nom': 'Je demande', 'couleur': '#1f5fc4'}, {'id': 'ordonne', 'nom': 'J’ordonne', 'couleur': '#c62828'}, {'id': 'non', 'nom': 'Je dis non', 'couleur': '#e67e22'}]
    ecrans = [
     E('raconte', 'loupe', 'Je raconte', 'girl', 'Je raconte avec un point.', ['Le chat dort.', ('Le chat dort*.*', 'Je raconte : un point à la fin.')],
       Q('Léa mange une pomme ___', ['.', '?', '!'], 'Je raconte : un point.', 'Quel signe à la fin ?', fill='v'),
       [Q('Papa lit un livre ___', ['.', '?', '!'], 'Je raconte : un point.', 'Quel signe à la fin ?', fill='v'), Q('Le soleil brille ___', ['.', '?', '!'], 'Je raconte : un point.', 'Quel signe à la fin ?', fill='v')]),
     E('demande', 'loupe', 'Je demande', 'boy', 'Je demande avec un point d’interrogation.', ['Où est le chat ?', ('Où est le chat*?*', 'Je demande : un point d’interrogation.')],
       Q('Où est mon livre ___', ['?', '.', '!'], 'Je demande : un point d’interrogation.', 'Quel signe à la fin ?', fill='v'),
       [Q('Qui mange une pomme ___', ['?', '.', '!'], 'Je demande : un point d’interrogation.', 'Quel signe à la fin ?', fill='v'), Q('Tu viens à l’école ___', ['?', '.', '!'], 'Je demande : un point d’interrogation.', 'Quel signe à la fin ?', fill='v')]),
     E('ordonne', 'attention', 'J’ordonne', 'girl', 'Je donne un ordre.', ['Ferme la porte.', ('Regarde le chat.', 'Un ordre : « fais quelque chose ! »')],
       Q('', ['Ferme la porte.', 'Le chat dort.'], 'Un ordre dit : « fais quelque chose ».', 'Laquelle donne un ordre ?'),
       [Q('', ['Regarde le chat.', 'Léa mange une pomme.'], 'Un ordre dit : « fais quelque chose ».', 'Laquelle donne un ordre ?'), Q('', ['Où est le chat ?', 'Ouvre le livre.'], 'Un ordre dit : « fais quelque chose ».', 'Laquelle donne un ordre ?')]),
     E('non', 'remplacer', 'Je dis non', 'boy', 'Pour dire non : ne … pas.', ['Le chat dort.', ('Le chat *ne* dort *pas*.', 'Ne … pas autour du verbe.')],
       Q('Le chat ___ dort ___.', ['ne … pas', 'pas … ne', 'ne … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :'),
       [Q('Léa ___ mange ___.', ['ne … pas', 'pas … ne', 'ne … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :'), Q('Papa ___ lit ___.', ['ne … pas', 'pas … ne', 'ne … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :')])]
    faire('G2-CP', 'Que fait<br>ma phrase ?', 'G2', 'CP', boxes, sections, ecrans, {'ceinture': 'Rose', 'titre': 'Les sortes de phrases', 'sous': 'je raconte, je demande, j’ordonne'})

@carte('G3-CP')
def g3_cp():
    boxes = [
     dict(id='genre', col='bleu', geom=TL, title='Masculin ou féminin', style='padding-top:62px', html=P_('un / une', 24) + EX('un petit garçon<br>une petite fille', 28)),
     dict(id='nombre', col='vert', geom=TR, title='Un ou plusieurs', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('un / des', 24, 'padding-right:70px') + EX('un chat<br>des chat<span class="e">s</span>', 28, 'margin-right:118px')),
     dict(id='ensemble', col='orange', geom=BAS, title='Les mots changent ensemble', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('Tous les mots du groupe changent.', 24)
          + EX('un petit garçon <span class="arrow">→</span> une petit<span class="e">e</span> fille', 26) + EX('un chat blanc <span class="arrow">→</span> des chat<span class="e">s</span> blanc<span class="e">s</span>', 26) + '</div>')]
    sections = [{'id': 'genre', 'nom': 'Masculin ou féminin', 'couleur': '#1f5fc4'}, {'id': 'nombre', 'nom': 'Un ou plusieurs', 'couleur': '#23845a'}, {'id': 'ensemble', 'nom': 'Les mots changent ensemble', 'couleur': '#e67e22'}]
    ecrans = [
     E('genre', 'loupe', 'Masculin ou féminin', 'girl', 'un, le, mon : masculin. une, la, ma : féminin.', ['un chat · le garçon', ('une fille · la maison', 'Une, la, ma : au féminin.')],
       Q('', ['masculin', 'féminin'], 'un : masculin.', 'un gros ballon : masculin ou féminin ?'),
       [Q('', ['féminin', 'masculin'], 'une : féminin.', 'une petite fleur : masculin ou féminin ?'), Q('', ['masculin', 'féminin'], 'mon : masculin.', 'mon livre : masculin ou féminin ?'), Q('', ['féminin', 'masculin'], 'la : féminin.', 'la maison : masculin ou féminin ?')]),
     E('nombre', 'loupe', 'Un ou plusieurs', 'boy', 'des, les, mes : il y en a plusieurs.', ['un lapin', ('des lapin*s*', 'Plusieurs : un s qu’on n’entend pas.')],
       Q('', ['pluriel', 'singulier'], 'des : plusieurs.', 'des pommes : un seul ou plusieurs ?'),
       [Q('', ['singulier', 'pluriel'], 'un : un seul.', 'un chat : un seul ou plusieurs ?'), Q('', ['pluriel', 'singulier'], 'les : plusieurs.', 'les maisons : un seul ou plusieurs ?'), Q('', ['singulier', 'pluriel'], 'ma : un seul.', 'ma table : un seul ou plusieurs ?')]),
     E('ensemble', 'remplacer', 'Tous les mots changent', 'girl', 'Le petit mot, le nom et l’adjectif changent.', ['un petit garçon', ('une petit*e* fille', 'Le petit mot, l’adjectif et le nom changent.')],
       Q('une petite ___', ['fille', 'garçon', 'chat'], 'une petite : au féminin.', 'une petite…'),
       [Q('un grand ___', ['arbre', 'maison', 'fleur'], 'un grand : au masculin.', 'un grand…'), Q('des pommes ___', ['rouges', 'rouge', 'rougent'], 'des pommes : plusieurs.', 'des pommes…')]),
     E('ensemble', 'liste', 'Les trois petits mots', 'boy', 'un, une, des : je regarde le petit mot.', [('un chat', 'masculin, un seul'), ('une chatte', 'féminin, un seul'), ('des chats', 'plusieurs')],
       Q('', ['des chats', 'un chat'], 'des : plusieurs.', 'Où y a-t-il plusieurs chats ?'),
       [Q('', ['une fleur', 'un arbre'], 'une : féminin.', 'Lequel est féminin ?'), Q('', ['des chiens', 'le chien'], 'des : plusieurs.', 'Lequel dit plusieurs ?')])]
    faire('G3-CP', 'Un ou plusieurs ?<br>Un garçon ou<br>une fille ?', 'G3', 'CP', boxes, sections, ecrans, {'ceinture': 'Jaune', 'titre': 'Genre et nombre', 'sous': 'masculin, féminin, un ou plusieurs'}, title_size=30)

@carte('G4-CP')
def g4_cp():
    boxes = [
     dict(id='noms', col='rose', geom=TL, title='Les noms', style='padding-top:62px', html=P_('une personne, un animal, une chose', 22) + EX('<b style="color:#c2185b">chat</b> · <b style="color:#c2185b">maison</b> · <b style="color:#c2185b">Léa</b>', 28)),
     dict(id='verbes', col='rouge', geom=TR, title='Les verbes', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('souvent une action', 24, 'padding-right:70px') + EX('<b style="color:#c62828">dort</b> · <b style="color:#c62828">mange</b><br><b style="color:#c62828">court</b>', 28, 'margin-right:118px')),
     dict(id='petits', col='ciel', geom=BAS, title='Les petits mots', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('devant le nom', 24) + EX('<b style="color:#0b8fd6">le</b> chat · <b style="color:#0b8fd6">une</b> maison · <b style="color:#0b8fd6">mon</b> livre', 28) + '</div>')]
    sections = [{'id': 'noms', 'nom': 'Les noms', 'couleur': '#c2185b'}, {'id': 'verbes', 'nom': 'Les verbes', 'couleur': '#c62828'}, {'id': 'petits', 'nom': 'Les petits mots', 'couleur': '#0b8fd6'}]
    ecrans = [
     E('noms', 'loupe', 'Les noms', 'girl', 'Un nom dit une personne, un animal ou une chose.', ['chat · maison · fleur', ('Je mets « un » devant : un chat, une maison.', 'Si ça marche, c’est un nom.')],
       Q('', ['chat', 'dort', 'le'], 'On dit : un chat.', 'Lequel est un nom ?'),
       [Q('', ['maison', 'mange', 'une'], 'On dit : une maison.', 'Lequel est un nom ?'), Q('', ['fleur', 'court', 'mon'], 'On dit : une fleur.', 'Lequel est un nom ?'), Q('', ['livre', 'saute', 'la'], 'On dit : un livre.', 'Lequel est un nom ?')]),
     E('verbes', 'horloge', 'Les verbes', 'boy', 'Un verbe dit souvent ce qu’on fait.', ['dort · mange · court', ('Hier, il dormait. Demain, il dormira.', 'Le verbe change : hier, demain.')],
       Q('', ['dort', 'chat', 'le'], 'Dormir : une action.', 'Lequel est un verbe ?'),
       [Q('', ['mange', 'maison', 'une'], 'Manger : une action.', 'Lequel est un verbe ?'), Q('', ['court', 'fleur', 'mon'], 'Courir : une action.', 'Lequel est un verbe ?'), Q('', ['joue', 'livre', 'la'], 'Jouer : une action.', 'Lequel est un verbe ?')]),
     E('petits', 'loupe', 'Les petits mots', 'girl', 'le, la, un, une, mon : ils sont devant le nom.', ['le chat · une maison', ('*le* chat · *une* maison', 'Le petit mot est devant le nom.')],
       Q('', ['le', 'chat', 'dort'], 'le, la, un, une : petits mots.', 'Lequel est un petit mot ?'),
       [Q('', ['une', 'maison', 'court'], 'le, la, un, une : petits mots.', 'Lequel est un petit mot ?'), Q('', ['mon', 'fleur', 'mange'], 'mon, ma, mes : petits mots.', 'Lequel est un petit mot ?')]),
     E('petits', 'liste', 'Je range dans la bonne boîte', 'boy', 'Un nom, un verbe ou un petit mot ?', [('le chat dort', 'le : petit mot · chat : nom · dort : verbe')],
       Q('', ['nom', 'verbe', 'petit mot'], 'On dit : un livre.', 'livre : nom, verbe ou petit mot ?'),
       [Q('', ['verbe', 'nom', 'petit mot'], 'Il y a une action : sauter.', 'saute : nom, verbe ou petit mot ?'), Q('', ['petit mot', 'nom', 'verbe'], 'Il est devant le nom.', 'une : nom, verbe ou petit mot ?')])]
    faire('G4-CP', 'Les boîtes<br>à mots', 'G4', 'CP', boxes, sections, ecrans, {'ceinture': 'Orange', 'titre': 'Les boîtes à mots', 'sous': 'noms, verbes, petits mots'})

@carte('G5-CP')
def g5_cp():
    boxes = [
     dict(id='un', col='bleu', geom=TL, title='Un seul', style='padding-top:62px', html=P_('le verbe ne change pas', 22) + EX(f'{S_("Le chat")} {V_("dort")}.<br>{S_("L’oiseau")} {V_("chante")}.', 28)),
     dict(id='plusieurs', col='rouge', geom=TR, title='Plusieurs', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('le verbe change', 24, 'padding-right:70px') + EX(f'{S_("Les chats")} {V_("dorm<span class=\"e\">ent</span>")}.<br>{S_("Les oiseaux")} {V_("chant<span class=\"e\">ent</span>")}.', 26, 'margin-right:118px')),
     dict(id='fins', col='vert', geom=BAS, title='La fin du verbe', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + EX('nous <b>mangeons</b> · vous <b>mangez</b><br>ils <b>mangent</b> · tu <b>manges</b>', 28) + P_('-ons · -ez · -ent · -s', 24, 'margin-top:8px') + '</div>')]
    sections = [{'id': 'un', 'nom': 'Un seul', 'couleur': '#1f5fc4'}, {'id': 'plusieurs', 'nom': 'Plusieurs', 'couleur': '#c62828'}, {'id': 'fins', 'nom': 'La fin du verbe', 'couleur': '#23845a'}]
    ecrans = [
     E('un', 'sv', 'Qui fait l’action ?', 'girl', 'Qui fait l’action ? Le sujet.', [('[Le chat] (dort).', 'Qui dort ? Le chat : un seul.'), ('[Le chien] (court).', 'Qui court ? Le chien : un seul.')],
       Q('Le chat ___.', ['dort', 'dorment'], 'Un seul chat.', 'Quelle forme du verbe ?', fill='v'),
       [Q('Le chien ___.', ['court', 'courent'], 'Un seul chien.', 'Quelle forme du verbe ?', fill='v'), Q('La fille ___.', ['joue', 'jouent'], 'Une seule fille.', 'Quelle forme du verbe ?', fill='v')]),
     E('plusieurs', 'sv', 'Plusieurs sujets', 'boy', 'Si le sujet change, le verbe change aussi.', [('[Le chat] (dort).', ''), ('[Les chats] (dorm*ent*).', 'Plusieurs chats : le verbe change.')],
       Q('Les chats ___.', ['dorment', 'dort'], 'Plusieurs chats.', 'Quelle forme du verbe ?', fill='v'),
       [Q('Les chiens ___.', ['courent', 'court'], 'Plusieurs chiens.', 'Quelle forme du verbe ?', fill='v'), Q('Les filles ___.', ['jouent', 'joue'], 'Plusieurs filles.', 'Quelle forme du verbe ?', fill='v')]),
     E('fins', 'tableau', 'La fin du verbe', 'girl', 'Je regarde le petit mot avant le verbe.', ['je mange · tu manges · il mange', ('nous mange*ons* · vous mang*ez* · ils mang*ent*', 'nous -ons, vous -ez, ils -ent.')],
       Q('Nous ___.', ['mangeons', 'mange', 'mangez'], 'Avec nous : -ons.', 'Quelle forme ?', fill='v'),
       [Q('Vous ___.', ['mangez', 'mange', 'mangeons'], 'Avec vous : -ez.', 'Quelle forme ?', fill='v'), Q('Ils ___.', ['mangent', 'mange', 'mangez'], 'Avec ils : -ent.', 'Quelle forme ?', fill='v'), Q('Tu ___.', ['manges', 'mange', 'mangent'], 'Avec tu : -s.', 'Quelle forme ?', fill='v')]),
     E('fins', 'remplacer', 'Je remplace le sujet', 'boy', 'Je change le sujet : le verbe change.', [('Le chat dort.', ''), ('Les chats dorment.', 'Un seul → plusieurs : le verbe change.')],
       Q('Les enfants ___.', ['jouent', 'joue'], 'Plusieurs enfants.', 'Quelle forme du verbe ?', fill='v'),
       [Q('Le bébé ___.', ['dort', 'dorment'], 'Un seul bébé.', 'Quelle forme du verbe ?', fill='v'), Q('Les poissons ___.', ['nagent', 'nage'], 'Plusieurs poissons.', 'Quelle forme du verbe ?', fill='v')])]
    faire('G5-CP', 'Le sujet<br>et son verbe', 'G5', 'CP', boxes, sections, ecrans, {'ceinture': 'Verte', 'titre': 'Le sujet et son verbe', 'sous': 'un seul ou plusieurs'})

# ------------------------------------------------------------------ CE1
@carte('G6-CE1')
def g6_ce1():
    boxes = [
     dict(id='sujet', col='bleu', geom=TL, title='Le groupe sujet', style='padding-top:62px', html=P_('Qui est-ce qui… ?', 24) + EX(f'{S_("Le petit chat")} dort sur la chaise.', 26)),
     dict(id='verbe', col='rouge', geom=TR, title='Le verbe', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('Qu’est-ce qu’il fait ?', 24, 'padding-right:70px') + EX(f'Le petit chat {V_("dort")} sur la chaise.', 24, 'margin-right:118px')),
     dict(id='complement', col='vert', geom=BAS, title='Les compléments', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('On peut les supprimer ou les déplacer.', 24) + EX(f'{S_("Léa")} {V_("mange")} une pomme <span class="barre">ce soir</span>.', 26) + EX(f'<b>Ce soir</b>, {S_("Léa")} {V_("mange")} une pomme.', 26) + '</div>')]
    sections = [{'id': 'sujet', 'nom': 'Le groupe sujet', 'couleur': '#1f5fc4'}, {'id': 'verbe', 'nom': 'Le verbe', 'couleur': '#c62828'}, {'id': 'complement', 'nom': 'Les compléments', 'couleur': '#23845a'}]
    ecrans = [
     E('verbe', 'loupe', 'Je cherche le verbe', 'girl', 'Qu’est-ce qu’il fait ?', ['Le petit chat dort sur la chaise.', ('Le petit chat (*dort*) sur la chaise.', 'Il fait quoi ? Il dort : c’est le verbe.')],
       V('Tom (joue) au ballon dans la cour.'), [V('Papa (lit) un livre le soir.'), V('Les enfants (regardent) le film.'), V('Le soleil (brille) sur la mer.')]),
     E('sujet', 'loupe', 'Je cherche le groupe sujet', 'boy', 'Qui est-ce qui dort ? Le petit chat.', [('Le petit chat (dort) sur la chaise.', ''), ('[Le petit chat] (dort) sur la chaise.', 'Qui est-ce qui dort ? Le groupe sujet.')],
       SV('[Le petit chat] (dort) sur la chaise.'), [SV('[Tom] (joue) au ballon.'), SV('[Mon frère] (lit) un livre.'), SV('[Les enfants] (regardent) le film.')]),
     E('complement', 'ciseaux', 'Je supprime un complément', 'girl', 'Un complément se supprime : la phrase reste une phrase.', ['Léa mange une pomme ce soir.', ('Léa mange une pomme {{ce soir}}.', 'Je barre ce soir : la phrase reste juste.')],
       Q('Papa lit un livre le soir.', ['le soir', 'Papa', 'lit'], 'On peut la supprimer sans casser la phrase.', 'Que peut-on supprimer ?'),
       [Q('Tom joue au ballon dans la cour.', ['dans la cour', 'Tom', 'joue'], 'Où ? On peut la supprimer.', 'Que peut-on supprimer ?'), Q('Maman prépare un gâteau pour la fête.', ['pour la fête', 'Maman', 'prépare'], 'On peut la supprimer.', 'Que peut-on supprimer ?')]),
     E('complement', 'deplacer', 'Je déplace un complément', 'boy', 'Un complément peut changer de place.', [('Léa mange une pomme ce soir.', ''), ('Ce soir, Léa mange une pomme.', 'Ce soir change de place.')],
       Q('Papa lit un livre le soir.', ['Le soir, Papa lit un livre.', 'Papa le soir lit un livre.'], 'Je déplace le soir au début.', 'Quelle phrase déplace le complément ?'),
       [Q('Tom joue au ballon dans la cour.', ['Dans la cour, Tom joue au ballon.', 'Tom dans la cour joue au ballon.'], 'Je déplace dans la cour au début.', 'Quelle phrase déplace le complément ?')])]
    faire('G6-CE1', 'La phrase<br>simple', 'G6', 'CE1', boxes, sections, ecrans, {'ceinture': 'Bleue', 'titre': 'La phrase simple', 'sous': 'groupe sujet, verbe, compléments'})

@carte('G7-CE1')
def g7_ce1():
    boxes = [
     dict(id='sortes', col='vert', geom=TL, title='Les trois sortes', style='padding-top:62px', html=EX('Léa chante<b class="e">.</b><br>Où est Léa<b class="e">&nbsp;?</b><br>Chante<b class="e">.</b>', 24)),
     dict(id='negation', col='rouge', geom=TR, title='Oui ou non', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('affirmative ou négative', 22, 'padding-right:70px') + EX('Léa chante.<br>Léa <span class="e">ne</span> chante <span class="e">pas</span>.', 24, 'margin-right:118px')),
     dict(id='emotion', col='orange', geom=BAS, title='Une émotion', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('exclamative : elle finit par <b>!</b>', 24) + EX('Quel beau jardin<span class="e">&nbsp;!</span><br>Comme il est gentil<span class="e">&nbsp;!</span>', 28) + '</div>')]
    sections = [{'id': 'sortes', 'nom': 'Les trois sortes', 'couleur': '#23845a'}, {'id': 'negation', 'nom': 'Oui ou non', 'couleur': '#c62828'}, {'id': 'emotion', 'nom': 'Une émotion', 'couleur': '#e67e22'}]
    ecrans = [
     E('sortes', 'loupe', 'Que fait la phrase ?', 'girl', 'Elle raconte, elle demande ou elle ordonne.', ['Léa chante.', 'Où est Léa ?', ('Chante !', 'Un ordre.')],
       Q('Où est mon livre ?', ['je demande', 'je raconte', 'j’ordonne'], 'Le point d’interrogation.', 'Que fait la phrase ?'),
       [Q('Ferme la porte.', ['j’ordonne', 'je raconte', 'je demande'], 'Un ordre.', 'Que fait la phrase ?'), Q('Le chat dort.', ['je raconte', 'je demande', 'j’ordonne'], 'Elle raconte.', 'Que fait la phrase ?'), Q('Qui a mon ballon ?', ['je demande', 'je raconte', 'j’ordonne'], 'Le point d’interrogation.', 'Que fait la phrase ?')]),
     E('negation', 'remplacer', 'Oui ou non', 'boy', 'Pour dire non : ne … pas.', ['Léa chante.', ('Léa *ne* chante *pas*.', 'Ne … pas autour du verbe.')],
       Q('Tom joue au ballon. → Tom ___ joue ___ au ballon.', ['ne … pas', 'pas … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :'),
       [Q('Papa lit. → Papa ___ lit ___.', ['ne … pas', 'pas … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :'), Q('Le chat dort. → Le chat ___ dort ___.', ['ne … pas', 'pas … ne'], 'ne avant le verbe, pas après.', 'Pour dire non :')]),
     E('emotion', 'attention', 'Une émotion', 'girl', 'Je montre une émotion avec un point d’exclamation.', ['Quel beau jardin !', ('Quel beau jardin*!*', 'Un point d’exclamation.')],
       Q('Comme il est gentil ___', ['!', '.', '?'], 'Une émotion : un point d’exclamation.', 'Quel signe à la fin ?', fill='v'),
       [Q('Quel grand jardin ___', ['!', '.', '?'], 'Une émotion.', 'Quel signe à la fin ?', fill='v'), Q('Quelle belle maison ___', ['!', '.', '?'], 'Une émotion.', 'Quel signe à la fin ?', fill='v')]),
     E('negation', 'liste', 'Je transforme', 'boy', 'Je peux dire oui ou non avec la même phrase.', [('Léa chante.', 'Je dis oui.'), ('Léa ne chante pas.', 'Je dis non.')],
       Q('', ['Papa ne lit pas.', 'Papa lit.'], 'ne … pas : je dis non.', 'Laquelle dit non ?'),
       [Q('', ['Le chat dort.', 'Le chat ne dort pas.'], 'Sans ne … pas : je dis oui.', 'Laquelle dit oui ?'), Q('', ['Tom ne joue pas.', 'Tom joue.'], 'ne … pas : je dis non.', 'Laquelle dit non ?')])]
    faire('G7-CE1', 'Les sortes et<br>les formes<br>de phrase', 'G7', 'CE1', boxes, sections, ecrans, {'ceinture': 'Violette', 'titre': 'Les sortes et les formes de phrase', 'sous': 'raconter, demander, ordonner, dire non'}, title_size=30)

@carte('G8-CE1')
def g8_ce1():
    boxes = [
     dict(id='chaine', col='bleu', geom=TL, title='Le groupe nominal', style='padding-top:62px', html=P_('déterminant, nom, adjectif', 22) + EX('<b style="color:#0b8fd6">les</b> <b style="color:#c2185b">chats</b> <b style="color:#23845a">noirs</b>', 28)),
     dict(id='feminin', col='rose', geom=TR, title='Le féminin', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('on ajoute un <b>e</b>', 24, 'padding-right:70px') + EX('petit <span class="arrow">→</span> petit<span class="e">e</span><br>grand <span class="arrow">→</span> grand<span class="e">e</span>', 26, 'margin-right:118px')),
     dict(id='pluriel', col='vert', geom=BAS, title='Le pluriel', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('on ajoute souvent un <b>s</b>', 24) + EX('une petite fille <span class="arrow">→</span> les petite<span class="e">s</span> fille<span class="e">s</span>', 26) + '</div>')]
    sections = [{'id': 'chaine', 'nom': 'Le groupe nominal', 'couleur': '#1f5fc4'}, {'id': 'feminin', 'nom': 'Le féminin', 'couleur': '#c2185b'}, {'id': 'pluriel', 'nom': 'Le pluriel', 'couleur': '#23845a'}]
    ecrans = [
     E('chaine', 'loupe', 'Le nom commande', 'girl', 'Le nom commande : le déterminant et l’adjectif s’accordent.', ['une petite fille', ('*une* petit*e* fille', 'Le nom est féminin : un e à l’adjectif.')],
       Q('une petite ___', ['fille', 'garçon'], 'une petite : au féminin.', 'une petite…'), [Q('un grand ___', ['arbre', 'maison'], 'un grand : au masculin.', 'un grand…'), Q('une jolie ___', ['fleur', 'ballon'], 'une jolie : au féminin.', 'une jolie…')]),
     E('feminin', 'remplacer', 'Le féminin', 'boy', 'Au féminin, j’ajoute un e.', ['un petit chat', ('une petit*e* chatte', 'Un e au féminin.')],
       Q('une petit___ fille', ['e', 's', 'x'], 'Au féminin : un e.', 'Quelle lettre ?', fill='hl'), [Q('une grand___ maison', ['e', 's', 'x'], 'Au féminin : un e.', 'Quelle lettre ?', fill='hl'), Q('une gentil___ fille', ['le', 's', 'x'], 'Au féminin : gentil → gentille.', 'Quelles lettres ?', fill='hl')]),
     E('pluriel', 'wagon', 'Le pluriel', 'girl', 'Au pluriel, j’ajoute souvent un s.', ['une pomme', ('des pomme*s*', 'Un s au pluriel.')],
       Q('des pomme___', ['s', 'e', 'x'], 'Au pluriel : un s.', 'Quelle lettre ?'), [Q('les chat___', ['s', 'e', 'x'], 'Au pluriel : un s.', 'Quelle lettre ?'), Q('des lapin___', ['s', 'e', 'x'], 'Au pluriel : un s.', 'Quelle lettre ?')]),
     E('pluriel', 'liste', 'Je devine', 'boy', 'Le sens et l’accord disent le mot.', [('Je suis bleue.', 'Je suis féminin : la mer ?'), ('Je suis bleue : suis-je la mer ?', 'Oui : la mer est féminin.')],
       Q('Je suis bleue.', ['la mer', 'le ciel'], 'bleue : au féminin.', 'Qui suis-je ?'), [Q('Je suis grand.', ['le chat', 'la souris'], 'grand : au masculin.', 'Qui suis-je ?'), Q('Elles sont rouges.', ['les pommes', 'le ballon'], 'Elles : plusieurs et féminin.', 'Qui sont-elles ?')])]
    faire('G8-CE1', 'La chaîne<br>d’accords', 'G8', 'CE1', boxes, sections, ecrans, {'ceinture': 'Marron', 'titre': 'La chaîne d’accords', 'sous': 'déterminant, nom, adjectif'})

@carte('G9-CE1')
def g9_ce1():
    boxes = [
     dict(id='noms', col='rose', geom=TL, title='Déterminant et nom', style='padding-top:62px', html=EX('<b style="color:#0b8fd6">le</b> <b style="color:#c2185b">chat</b> · <b style="color:#0b8fd6">une</b> <b style="color:#c2185b">fleur</b><br><b style="color:#c2185b">Léa</b> (nom propre)', 24)),
     dict(id='adjverbe', col='vert', geom=TR, title='Adjectif et verbe', style='padding-top:62px', avatar=('girl', 1255, 285), html=EX('un <b style="color:#23845a">petit</b> chat<br>il <b style="color:#c62828">dort</b>', 26, 'margin-right:118px')),
     dict(id='pronom', col='violet', geom=BAS, title='Le pronom sujet', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + P_('il, elle, ils, elles, je, tu, nous, vous', 22) + EX('<b style="color:#8e44c9">Elle</b> <b style="color:#c62828">chante</b>.', 28) + '</div>')]
    sections = [{'id': 'noms', 'nom': 'Déterminant et nom', 'couleur': '#c2185b'}, {'id': 'adjverbe', 'nom': 'Adjectif et verbe', 'couleur': '#23845a'}, {'id': 'pronom', 'nom': 'Le pronom sujet', 'couleur': '#7b3fa0'}]
    ecrans = [
     E('noms', 'loupe', 'Déterminant, nom, nom propre', 'girl', 'Le déterminant est devant le nom.', ['le chat · Léa', ('*le* chat · Léa', 'le : déterminant. chat : nom commun. Léa : nom propre.')],
       Q('', ['déterminant', 'nom commun', 'nom propre'], 'le, la, un, une, mon : devant le nom.', 'le : quelle classe ?'),
       [Q('', ['nom propre', 'nom commun', 'verbe'], 'Une majuscule : un nom propre.', 'Léa : quelle classe ?'), Q('', ['nom commun', 'déterminant', 'verbe'], 'On dit : un chat.', 'chat : quelle classe ?'), Q('', ['déterminant', 'adjectif', 'verbe'], 'Il est devant le nom.', 'une : quelle classe ?')]),
     E('adjverbe', 'loupe', 'L’adjectif', 'boy', 'L’adjectif dit comment est le nom.', ['un petit chat', ('un (*petit*) chat', 'petit : comment est le chat ?')],
       Q('', ['adjectif', 'verbe', 'nom commun'], 'Il dit comment est le nom.', 'petit : quelle classe ?'),
       [Q('', ['adjectif', 'verbe', 'nom commun'], 'Il dit comment est le nom.', 'joli : quelle classe ?'), Q('', ['adjectif', 'verbe', 'nom commun'], 'Il dit comment est le nom.', 'rouge : quelle classe ?')]),
     E('adjverbe', 'horloge', 'Le verbe', 'girl', 'Le verbe change avec je, tu, il.', ['il dort · tu dors · je dors', ('Hier, il dormait.', 'Le verbe change : c’est le verbe.')],
       Q('', ['verbe', 'nom commun', 'adjectif'], 'Il change avec je, tu, il.', 'dort : quelle classe ?'),
       [Q('', ['verbe', 'nom commun', 'adjectif'], 'Il change avec je, tu, il.', 'mange : quelle classe ?'), Q('', ['verbe', 'nom commun', 'adjectif'], 'Il change avec je, tu, il.', 'joue : quelle classe ?')]),
     E('pronom', 'remplacer', 'Le pronom sujet', 'boy', 'Un pronom remplace le sujet : il, elle, ils, elles.', [('[Léa] (chante).', ''), ('[*Elle*] (chante).', 'Elle remplace Léa.')],
       Q('', ['pronom personnel sujet', 'déterminant', 'nom propre'], 'Il remplace le sujet.', 'il : quelle classe ?'),
       [Q('', ['pronom personnel sujet', 'déterminant', 'nom propre'], 'Il remplace le sujet.', 'elle : quelle classe ?'), Q('', ['pronom personnel sujet', 'déterminant', 'nom propre'], 'Il remplace le sujet.', 'nous : quelle classe ?')])]
    faire('G9-CE1', 'Les classes<br>de mots', 'G9', 'CE1', boxes, sections, ecrans, {'ceinture': 'Noire', 'titre': 'Les classes de mots', 'sous': 'déterminant, nom, adjectif, verbe, pronom'})

@carte('G10-CE1')
def g10_ce1():
    boxes = [
     dict(id='trouve', col='bleu', geom=TL, title='Je trouve le sujet', style='padding-top:62px', html=P_('Qui est-ce qui… ?', 24) + EX(f'{S_("Les enfants")} {V_("jouent")}.', 28)),
     dict(id='change', col='rouge', geom=TR, title='Je change le sujet', style='padding-top:62px', avatar=('girl', 1255, 285), html=P_('le verbe change', 24, 'padding-right:70px') + EX('Tu parles.<br>Nous parl<span class="e">ons</span>.', 26, 'margin-right:118px')),
     dict(id='fin', col='vert', geom=BAS, title='Radical et terminaison', style='padding-top:60px', avatar=('boy', 392, 610), html='<div style="padding-left:120px">' + EX('chant<span class="e">ent</span> = <b>chant</b> + <b>-ent</b>', 28) + P_('l’infinitif : chanter', 24, 'margin-top:8px') + '</div>')]
    sections = [{'id': 'trouve', 'nom': 'Je trouve le sujet', 'couleur': '#1f5fc4'}, {'id': 'change', 'nom': 'Je change le sujet', 'couleur': '#c62828'}, {'id': 'fin', 'nom': 'Radical et terminaison', 'couleur': '#23845a'}]
    ecrans = [
     E('trouve', 'sv', 'Je trouve le sujet', 'girl', 'Qui est-ce qui joue ? Les enfants.', [('Les enfants (jouent).', ''), ('[Les enfants] (jouent).', 'Qui est-ce qui joue ? Les enfants.')],
       SV('[Les enfants] (jouent) dans la cour.'), [SV('[Léa] (chante) une chanson.'), SV('[Mes amis] (regardent) le film.'), SV('[Le chat] (dort) sur le lit.')]),
     E('change', 'remplacer', 'Je change le sujet', 'boy', 'Si le sujet change, le verbe change.', ['Tu parles.', ('Nous parl*ons*.', 'nous : -ons.')],
       Q('Nous ___.', ['chantons', 'chantez', 'chantent'], 'Avec nous : -ons.', 'Quelle forme ?', fill='v'),
       [Q('Vous ___.', ['jouez', 'jouons', 'jouent'], 'Avec vous : -ez.', 'Quelle forme ?', fill='v'), Q('Ils ___.', ['dansent', 'danse', 'dansez'], 'Avec ils : -ent.', 'Quelle forme ?', fill='v'), Q('Tu ___.', ['marches', 'marche', 'marchent'], 'Avec tu : -es.', 'Quelle forme ?', fill='v')]),
     E('change', 'tableau', 'Un seul ou plusieurs', 'girl', 'Un seul ou plusieurs : le verbe change.', ['Le chat dort.', ('Les chats dorment.', 'Plusieurs : -ent.')],
       Q('Les enfants ___.', ['jouent', 'joue'], 'Plusieurs enfants.', 'Quelle forme du verbe ?', fill='v'),
       [Q('Papa et Maman ___.', ['regardent', 'regarde'], 'Papa et Maman : plusieurs.', 'Quelle forme du verbe ?', fill='v'), Q('Léa ___.', ['dessine', 'dessinent'], 'Léa : une seule.', 'Quelle forme du verbe ?', fill='v')]),
     E('fin', 'ciseaux', 'Radical et terminaison', 'boy', 'Le radical ne change pas, la terminaison change.', ['chantent', ('chant + *ent*', 'Radical : chant. Terminaison : -ent. Infinitif : chanter.')],
       Q('', ['chant', 'chante', 'chantent'], 'On enlève la terminaison.', 'Le radical de chantent :'),
       [Q('', ['jou', 'joue', 'jouons'], 'On enlève -ons.', 'Le radical de jouons :'), Q('', ['regard', 'regarde', 'regardez'], 'On enlève -ez.', 'Le radical de regardez :')])]
    faire('G10-CE1', 'Le verbe<br>et son sujet', 'G10', 'CE1', boxes, sections, ecrans, {'ceinture': 'Blanche', 'titre': 'L’accord du verbe avec son sujet', 'sous': 'radical et terminaison'})

if __name__ == '__main__':
    for lid in (sys.argv[1:] or list(CARTES)):
        CARTES[lid]()
