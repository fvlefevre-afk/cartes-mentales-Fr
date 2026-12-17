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
LIBRE = {'V307-CE2': {'bonjour', 'madame', 'monsieur', 'excusez', 'moi', 'plaît', 'vous'}, 'V308-CE2': {'sens', 'page', 'nom', 'masculin'}, 'V406': {'sens', 'différents', 'deux', 'même'}, 'C6-CE1': {'faut'}, 'C206-CE2': {'faut', 'ions', 'issons'}, 'C306': {'présent', 'ions', 'iss', 'issons', 'ons', 'ont', 'ez', 'iez', 'ras'}, 'C6-CM2': {'futur', 'imparfait', 'parfait', 'plus', 'que', 'avait', 'tenir'}, 'C406-CM2': {'ons', 'ais'}, 'C1-CP': {'suis', 'est', 'sommes', 'êtes', 'sont', 'avons', 'avez', 'ont', 'nous', 'vous', 'ils', 'elles'}}   # consigne ou réponse propre à une carte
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
 'C1-CP': dict(belt='Blanche', titre='Être et avoir au présent', sous='je suis, j’ai…', nuage='Être<br>et<br>avoir', tn=36,
  cadres=[('a', 'Le verbe être', 'bleu', 'pour dire comment on est', 'je suis · tu es · il est<br>nous sommes · vous êtes<br>ils sont'),
          ('b', 'Le verbe avoir', 'violet', 'pour dire ce qu’on a', 'j’ai · tu as · il a<br>nous avons<br>vous avez · ils ont'),
          ('c', 'Qui est-ce ?', 'rouge', 'je regarde qui fait l’action', PRON('Nous') + ' sommes. ' + PRON('Nous') + ' avons.')],
  ecrans=[('a', 'liste', 'J’écris le verbe être', 'girl', 'Qui est-ce ? Je choisis la bonne forme de être.',
           ['Le hibou … perché.', ('Le hibou *est* perché.', 'Le hibou, c’est il : il est.')]),
          ('b', 'liste', 'J’écris le verbe avoir', 'boy', 'Qui est-ce ? Je choisis la bonne forme de avoir.',
           ['Le hibou … des plumes.', ('Le hibou *a* des plumes.', 'Le hibou, c’est il : il a.')]),
          ('c', 'question', 'Être ou avoir ?', 'girl', 'Je lis la phrase avec chaque mot : laquelle a du sens ?',
           ['Le hibou … perché.', ('Le hibou *est* perché.', 'Il est perché : c’est le verbe être.')]),
          ('c', 'doigt', 'Qui est-ce ?', 'boy', 'Je regarde le verbe : il me dit qui c’est.',
           ['… sommes perchés.', ('*Nous* sommes perchés.', 'sommes va avec nous.')])]),
 'C6-CE1': dict(belt='Verte', titre='Radical, terminaison, infinitif', sous='le verbe en deux morceaux', nuage='Radical<br>et<br>terminaison', tn=32,
  cadres=[('a', 'L’infinitif', 'bleu', 'le nom du verbe :<br>il finit par -er', 'il faut ' + _e('chanter')),
          ('b', 'Le radical', 'violet', 'l’infinitif sans -er :<br>il ne change pas', _e('chant') + 'er'),
          ('c', 'La terminaison', 'rouge', 'elle change avec la personne', 'nous chant' + _e('ons') + ' · vous chant' + _e('ez'))],
  ecrans=[('a', 'loupe', 'Je trouve l’infinitif', 'girl', 'Je dis « il faut… ».',
           ['Nous grimpons.', ('Il faut *grimper*.', 'grimpons → grimper.')]),
          ('b', 'etiquette', 'Je trouve le radical', 'boy', 'J’enlève -er à l’infinitif.',
           ['grimper', ('*grimp*er', 'Le radical : grimp.')]),
          ('c', 'etiquette', 'Je trouve la terminaison', 'girl', 'La fin du verbe change avec la personne.',
           ['Vous grimpez.', ('Vous grimp*ez*.', 'Avec vous : -ez.')]),
          ('a', 'question', 'Conjugué ou à l’infinitif ?', 'boy', 'L’infinitif ne change pas.',
           ['Il adore grimper.', ('Il *adore* grimper.', 'adore : conjugué ; grimper : infinitif.')])]),
 'C206-CE2': dict(belt='Rouge', titre='Radical, terminaison, infinitif', sous='les trois groupes de verbes', nuage='Radical<br>et<br>terminaison', tn=32,
  cadres=[('a', 'L’infinitif', 'bleu', 'le nom du verbe : il faut…', 'nous prenons → ' + _e('prendre')),
          ('b', 'Radical + terminaison', 'violet', 'la terminaison change avec<br>la personne et le temps', 'nous chant' + _e('ions')),
          ('c', 'Les trois groupes', 'rouge', '1er : -er · 2e : -ir (-issons)<br>3e : tous les autres', 'chanter · finir · prendre')],
  ecrans=[('a', 'loupe', 'Je trouve l’infinitif', 'girl', 'Je dis « il faut… ».',
           ['Ils lisaient.', ('Il faut *lire*.', 'lisaient → lire.')]),
          ('b', 'etiquette', 'Radical et terminaison', 'boy', 'Le radical vient de l’infinitif.',
           ['nous grimpions', ('nous grimp*ions*', 'grimper : radical grimp, terminaison -ions.')]),
          ('b', 'horloge', 'Quel temps ?', 'girl', 'La terminaison me dit le temps.',
           ['Tu grimperas.', ('Tu grimpe*ras*.', '-ras : futur.')]),
          ('c', 'tableau', 'Le groupe du verbe', 'boy', 'Je regarde l’infinitif, puis « nous ».',
           ['applaudir', ('nous applaud*issons*', '-ir et -issons : 2e groupe.')])]),
 'C306': dict(belt='Rouge', titre='Marque de temps, marque de personne', sous='ce que dit la terminaison', nuage='La<br>terminaison', tn=34,
  cadres=[('a', 'La marque de temps', 'bleu', 'imparfait : -ai- ou -i-<br>futur : -r- · présent : aucune', 'il chant' + _e('ai') + 't · il chante' + _e('r') + 'a'),
          ('b', 'La marque de personne', 'violet', 'tout à la fin :<br>-s, -t, -ons, -ez, -nt…', 'nous chant-i-' + _e('ons')),
          ('c', 'Le 2e groupe', 'rouge', '-iss- avec nous, vous, ils au présent,<br>et à toutes les personnes de l’imparfait', 'nous fin' + _e('iss') + 'ons')],
  ecrans=[('a', 'loupe', 'La marque de temps', 'girl', 'Je cherche entre le radical et la marque de personne.',
           ['vous grimpiez', ('vous grimp*i*ez', '-i- : marque de l’imparfait.')]),
          ('b', 'etiquette', 'La marque de personne', 'boy', 'Elle est tout à la fin du verbe.',
           ['ils grimperont', ('ils grimpe-r-*ont*', '-ont : marque de personne.')]),
          ('c', 'liste', 'Les verbes du 2e groupe', 'girl', 'Je pense à -iss-.',
           ['Nous … (applaudir)', ('Nous *applaudissons*.', '2e groupe : -iss- avec nous.')]),
          ('a', 'horloge', 'Je trouve le temps', 'boy', 'La marque de temps me dit le temps.',
           ['nous applaudirons', ('nous applaudi*r*ons', '-r- : futur.')])]),
 'C406-CM2': dict(belt='Rouge', titre='Le radical qui change', sous='verbes irréguliers ; verbes en -cer, -ger, -eler, -eter, -yer', nuage='Le radical<br>change', tn=34,
  cadres=[('a', 'Verbes irréguliers', 'bleu', 'le radical change selon<br>la personne ou le temps', 'je bois · nous buvons · je boirai'),
          ('b', '-cer et -ger', 'violet', 'devant a et o :<br>c → ç · g → ge', 'nous lan' + _e('ç') + 'ons · je man' + _e('ge') + 'ais'),
          ('c', '-eler, -eter, -yer', 'rouge', 'devant un e muet : ll, tt, è, i', 'j’appe' + _e('ll') + 'e · j’ach' + _e('è') + 'te · je netto' + _e('i') + 'e')],
  ecrans=[('a', 'loupe', 'Le radical change', 'girl', 'Je cherche le verbe qui se cache derrière.',
           ['ils peignent', ('ils peignent → *peindre*', 'Le radical change : je peins, ils peignent.')]),
          ('b', 'attention', 'Les verbes en -cer et en -ger', 'boy', 'Devant a et o, je garde le son.',
           ['nous … (bercer)', ('nous *berçons*', 'Devant o : ç.')]),
          ('c', 'attention', 'Les verbes en -eler et en -eter', 'girl', 'Devant un e muet, la lettre double ou prend un accent.',
           ['je … (ficeler)', ('je *ficelle*', 'Devant un e muet : ll.')]),
          ('c', 'attention', 'Les verbes en -yer', 'boy', 'Devant un e muet, y devient i.',
           ['il … (broyer)', ('il *broie*', 'Devant un e muet : i.')])]),
 'C6-CM2': dict(belt='Violette', titre='Les verbes irréguliers à tous les temps', sous='faire, aller, dire, venir, pouvoir, voir, vouloir, prendre', nuage='Les verbes<br>irréguliers', tn=34,
  cadres=[('a', 'Présent, futur, imparfait', 'bleu', 'le radical change :<br>je viens, nous venons, je viendrai', 'ils font · j’irai · nous disions'),
          ('b', 'Les temps composés', 'violet', 'passé composé : auxiliaire au présent<br>plus-que-parfait : à l’imparfait', 'j’ai pris · j’avais pris'),
          ('c', 'Le passé simple', 'rouge', 'dans les récits : il fit, il alla,<br>il vint, il prit, ils virent', 'Le roi ' + _e('vit') + ' le dragon.')],
  ecrans=[('a', 'liste', 'Au présent', 'girl', 'Le radical de ces verbes change au présent.',
           ['Ils … la corde. (tenir)', ('Ils *tiennent* la corde.', 'Comme venir : ils tiennent.')]),
          ('a', 'horloge', 'Au futur et à l’imparfait', 'boy', 'Au futur, le radical change souvent.',
           ['Je … la corde. (tenir, futur)', ('Je *tiendrai* la corde.', 'Comme venir : je tiendrai.')]),
          ('b', 'liste', 'Passé composé et plus-que-parfait', 'girl', 'L’auxiliaire me dit le temps.',
           ['Il … la corde. (tenir, plus-que-parfait)', ('Il *avait tenu* la corde.', 'avoir à l’imparfait + tenu.')]),
          ('c', 'bulle', 'Au passé simple', 'boy', 'Le passé simple sert à raconter.',
           ['Le seigneur … parole. (tenir)', ('Le seigneur *tint* parole.', 'Comme venir : il tint.')])]),
 'O404-CE2': dict(belt='Blanche', titre='Les mots fréquents', sous='chaque son s’écrit', nuage='Les mots<br>fréquents', tn=34,
  cadres=[('a', 'Chaque son s’écrit', 'bleu', 'je dis le mot lentement,<br>son par son', 'un ca · na · pé'),
          ('b', 'Un son, plusieurs lettres', 'violet', 'ai, ei, au, eau, ain, oir, eil…', 'un rid' + _e('eau')),
          ('c', 'Je mémorise le mot', 'rouge', 'je le regarde, je le cache, je l’écris, je vérifie', 'la m' + _e('ai') + 'son · le sol' + _e('eil'))],
  ecrans=[('a', 'loupe', 'J’écris chaque son', 'girl', 'Je dis le mot lentement : quel son manque ?',
           ['un ca_apé', ('un ca*n*apé', 'J’entends [n].')]),
          ('b', 'mots', 'Les sons à plusieurs lettres', 'boy', 'Quel son entends-tu ? Comment s’écrit-il dans ce mot ?',
           ['un rid___', ('un rid*eau*', 'Le son [o] à la fin : eau.')]),
          ('c', 'coche', 'La bonne écriture', 'girl', 'Je regarde le mot dans ma tête.',
           ['un rideau · un ridau · un rido', ('un *rideau*', 'eau, comme dans « seau ».')]),
          ('a', 'liste', 'Le mot dans la phrase', 'boy', 'Je relis toute la phrase.',
           ['Je tire le ___ de la fenêtre.', ('Je tire le *rideau* de la fenêtre.', 'Le mot a du sens et il est bien écrit.')])]),
 'O305-CE2': dict(belt='Jaune', titre='Les mots irréguliers', sous='je les apprends un par un', nuage='Les mots<br>irréguliers', tn=34,
  cadres=[('a', 'La lettre muette', 'bleu', 'je ne l’entends pas : sept, doigt, temps, pied', 'le cor' + _e('ps')),
          ('b', 'Le œ', 'violet', 'o et e collés', 'un n' + _e('œ') + 'ud'),
          ('c', 'Je les apprends par cœur', 'rouge', 'je regarde, je cache, j’écris, je vérifie', 'femme · monsieur · toujours')],
  ecrans=[('a', 'loupe', 'La lettre qu’on n’entend pas', 'girl', 'Ces mots ne suivent pas de règle : je les mémorise.',
           ['le cor___s', ('le cor*p*s', 'Un p qu’on n’entend pas.')]),
          ('b', 'mots', 'Les mots avec œ', 'boy', 'o et e sont collés.',
           ['un n___ud', ('un n*œ*ud', 'œu : o et e collés, puis u.')]),
          ('c', 'coche', 'Je les écris de mémoire', 'girl', 'Je regarde le mot dans ma tête.',
           ['le mois d’août', ('le mois d’*août*', 'Un accent sur le u : je le mémorise.')]),
          ('a', 'liste', 'Le mot dans la phrase', 'boy', 'Je relis toute la phrase.',
           ['J’habite au ___ étage.', ('J’habite au *second* étage.', 'second : le c se lit [g].')])]),
 'O406-CE2': dict(belt='Orange', titre='Le mot de la même famille m’aide', sous='mot de base, début et fin ajoutés', nuage='La famille<br>du mot', tn=32,
  cadres=[('a', 'Le mot de base', 'bleu', 'il garde son écriture', 'beau → ' + _e('beau') + 'té'),
          ('b', 'La lettre muette', 'violet', 'un mot de la famille la fait entendre', 'un po' + _e('t') + ' → un potier'),
          ('c', 'Début et fin ajoutés', 'rouge', 're-, dé-, dés- · -eur, -ette, -ier, -té', _e('re') + 'faire · fill' + _e('ette'))],
  ecrans=[('a', 'loupe', 'Je trouve le mot de base', 'girl', 'J’enlève le début ou la fin ajoutés.',
           ['un skieur', ('un *ski*eur', 'ski + eur.')]),
          ('b', 'mots', 'La lettre muette de la fin', 'boy', 'Je cherche un mot de la même famille.',
           ['hau___', ('hau*t*', 'haute : j’entends [t].')]),
          ('c', 'etiquette', 'Le début ajouté', 'girl', 'Je garde l’écriture du mot de base.',
           ['re + charger', ('*recharger*', 're + charger.')]),
          ('c', 'etiquette', 'La fin ajoutée', 'boy', 'Je garde l’écriture du mot de base.',
           ['rouge + eur', ('*rougeur*', 'rouge + eur.')])]),
 'O405': dict(belt='Jaune', titre='Les mots irréguliers et les mots à ne pas rater', sous='je les apprends un par un', nuage='Les mots<br>à mémoriser', tn=32,
  cadres=[('a', 'Les mots irréguliers', 'bleu', 'une lettre muette ou<br>qui se lit autrement', 'second · femme · doigt'),
          ('b', 'Le œ', 'violet', 'o et e collés', 'cœur · nœud · œuvre'),
          ('c', 'Les mots à ne pas rater', 'rouge', 'invariables et surprenants', 'aujourd’hui · peut-être · beaucoup')],
  ecrans=[('a', 'loupe', 'Les lettres qui surprennent', 'girl', 'Une lettre ne s’entend pas ou se lit autrement.',
           ['le corps', ('le cor*ps*', 'On dit [kɔʁ] : p et s ne s’entendent pas.')]),
          ('b', 'mots', 'Les mots avec œ', 'boy', 'o et e sont collés.',
           ['le ch___ur', ('le ch*œ*ur', 'On dit [kœʁ].')]),
          ('c', 'coche', 'Les mots à ne pas rater', 'girl', 'Je regarde le mot dans ma tête.',
           ['quelquefois', ('*quelquefois*', 'quelque + fois, collés.')]),
          ('a', 'liste', 'Le mot dans la phrase', 'boy', 'Je relis toute la phrase.',
           ['Le ___ du colis', ('Le *poids* du colis', 'poids : d et s muets.')])]),
 'O505-CM2': dict(belt='Jaune', titre='Les mots irréguliers et invariables', sous='je les apprends un par un', nuage='Les mots<br>à mémoriser', tn=32,
  cadres=[('a', 'Les mots irréguliers', 'bleu', 'des lettres muettes ou<br>qui se lisent autrement', 'oignon · poêle · plomb'),
          ('b', 'Le œ', 'violet', 'o et e collés', 'chœur · manœuvre · rancœur'),
          ('c', 'Les mots invariables', 'rouge', 'ni s au pluriel, ni e au féminin', 'volontiers · lorsque · parmi')],
  ecrans=[('a', 'loupe', 'Les mots irréguliers', 'girl', 'Des lettres muettes ou qui se lisent autrement.',
           ['le sculpteur', ('le scul*p*teur', 'Le p ne s’entend pas.')]),
          ('b', 'mots', 'Les mots avec œ', 'boy', 'o et e sont collés.',
           ['un ___illet', ('un *œ*illet', 'œ au début, puis illet.')]),
          ('c', 'coche', 'Les mots invariables', 'girl', 'Ces mots ne changent jamais.',
           ['malgré', ('*malgré*', 'Il ne change jamais.')]),
          ('c', 'tableau', 'Invariable ou pas ?', 'boy', 'J’essaie de le mettre au pluriel ou au féminin.',
           ['tellement', ('*tellement*', 'Invariable : je ne peux pas dire « des tellements ».')])]),
 'V306-CE2': dict(belt='Orange', titre='Sens propre, sens figuré', sous='le mot fait une image', nuage='Sens propre,<br>sens figuré', tn=32,
  cadres=[('a', 'Le sens propre', 'bleu', 'le sens premier, concret', 'Le renard a une ' + _e('queue') + ' rousse.'),
          ('b', 'Le sens figuré', 'violet', 'le mot fait une image', 'Il fait la ' + _e('queue') + ' à la caisse.'),
          ('c', 'Le lien entre les deux', 'rouge', 'le sens figuré ressemble au sens propre', 'une file longue, comme une queue')],
  ecrans=[('a', 'tableau', 'Propre ou figuré ?', 'girl', 'Le mot dit-il la chose vraie, ou fait-il une image ?',
           ['Il fait la queue à la caisse.', ('Il fait la *queue* à la caisse.', 'Ce n’est pas une vraie queue : sens figuré.')]),
          ('b', 'ampoule', 'Ce que veut dire l’expression', 'boy', 'Je ne prends pas les mots au pied de la lettre.',
           ['Il a le cafard.', ('Il a le *cafard*.', 'Il est triste : il n’y a pas d’insecte, c’est une image.')]),
          ('c', 'question', 'Le lien entre les deux sens', 'girl', 'Qu’est-ce qui se ressemble ?',
           ['l’aiguille de l’horloge', ('l’*aiguille* de l’horloge', 'Fine et pointue, comme une aiguille à coudre.')]),
          ('c', 'loupe', 'Je choisis le bon sens', 'boy', 'La phrase m’aide à choisir le sens.',
           ['La grue soulève un bloc.', ('La *grue* soulève un bloc.', 'Ici, c’est la machine, pas l’oiseau.')])]),
 'V307-CE2': dict(belt='Jaune', titre='Les niveaux de langue', sous='familier, courant, soutenu', nuage='Les niveaux<br>de langue', tn=32,
  cadres=[('a', 'Familier', 'bleu', 'entre copains, à la maison', 'un pote · une bagnole'),
          ('b', 'Courant', 'violet', 'avec tout le monde, à l’école', 'un ami · une voiture'),
          ('c', 'Soutenu', 'rouge', 'dans les livres, les lettres, les discours', 'un compagnon · un véhicule')],
  ecrans=[('a', 'tableau', 'Familier, courant ou soutenu ?', 'girl', 'Où dit-on ce mot ? À qui ?',
           ['un bahut', ('un *bahut*', 'Familier : on le dit entre copains pour « le collège ».')]),
          ('b', 'remplacer', 'Je le dis en langage courant', 'boy', 'Je remplace le mot familier.',
           ['Je mets mon falzar.', ('Je mets mon *pantalon*.', 'falzar : familier ; pantalon : courant.')]),
          ('c', 'bulle', 'Le bon niveau pour la situation', 'girl', 'À qui je parle ? Où ?',
           ['Au gardien d’un château :', ('*Bonjour, Monsieur, où est l’escalier, s’il vous plaît ?*', 'Un adulte que je ne connais pas : je parle poliment.')]),
          ('c', 'etiquette', 'Je trouve le mot soutenu', 'boy', 'Un mot plus recherché.',
           ['commencer', ('*débuter*', 'Plus recherché que « commencer ».')])]),
 'V308-CE2': dict(belt='Jaune', titre='J’utilise le dictionnaire', sous='ordre alphabétique, mots repères, article', nuage='Le<br>dictionnaire', tn=34,
  cadres=[('a', 'L’ordre alphabétique', 'bleu', 'je compare lettre par lettre', 'ba' + _e('l') + 'le · ba' + _e('n') + 'ane'),
          ('b', 'Les mots repères', 'violet', 'le premier et le dernier mot<br>de la page', 'lampe – lavabo'),
          ('c', 'L’article', 'rouge', 'le mot, sa nature, son genre, ses sens', 'luge, n. f. Petit traîneau.')],
  ecrans=[('a', 'liste', 'L’ordre alphabétique', 'girl', 'Je compare la première lettre, puis la suivante.',
           ['kiwi · koala · kayak', ('*kayak* · kiwi · koala', 'ka, ki, ko : a, i, o.')]),
          ('b', 'loupe', 'Les mots repères', 'boy', 'Mon mot doit être entre les deux mots repères.',
           ['quille (question – quitter)', ('question · *quille* · quitter', 'ques, quil, quit : quille est entre les deux.')]),
          ('c', 'question', 'Je lis l’article', 'girl', 'Le mot, sa nature, puis son sens.',
           ['yaourt, n. m. Lait caillé.', ('yaourt, *n. m.* Lait caillé.', 'n. m. : nom masculin.')]),
          ('a', 'coche', 'Le bon sens', 'boy', 'Je lis tous les sens, puis je choisis.',
           ['La botte de foin. (botte : 1. Chaussure haute. 2. Paquet lié.)', ('La botte de foin : *sens 2*', 'Un paquet de foin lié.')])]),
 'V409-CE2': dict(belt='Orange', titre='J’emploie le mot juste', sous='mots précis, univers, émotions', nuage='Le mot<br>juste', tn=34,
  cadres=[('a', 'Le mot précis', 'bleu', 'je remplace dire, faire, mettre…', 'faire un mur → ' + _e('bâtir') + ' un mur'),
          ('b', 'Les mots d’un univers', 'violet', 'les mots qu’on emploie pour un sujet', 'la mer : vague, phare, marée'),
          ('c', 'Les mots des émotions', 'rouge', 'je dis précisément ce que je ressens', 'fier · inquiet · jaloux')],
  ecrans=[('a', 'remplacer', 'Le mot précis', 'girl', 'Quel verbe dit exactement ce qui se passe ?',
           ['Le sculpteur … une statue.', ('Le sculpteur *taille* une statue.', 'tailler : plus précis que « faire ».')]),
          ('b', 'mots', 'Les mots d’un même univers', 'boy', 'Je pense aux mots de ce sujet.',
           ['À la montagne', ('À la montagne : *un sommet*', 'On le voit à la montagne.')]),
          ('c', 'liste', 'Le mot juste dans la phrase', 'girl', 'Le contexte m’aide.',
           ['L’âne …', ('L’âne *brait*.', 'C’est le cri de l’âne.')]),
          ('c', 'bulle', 'Les mots des émotions', 'boy', 'Je me mets à sa place.',
           ['Ma tour de cubes s’écroule encore.', ('*Découragé* !', 'Il a envie d’abandonner.')])]),
 'V406': dict(belt='Orange', titre='Les mots polysémiques', sous='un mot, plusieurs sens', nuage='Un mot,<br>plusieurs sens', tn=32,
  cadres=[('a', 'Un mot, plusieurs sens', 'bleu', 'le mot est polysémique', 'tourner : le lait, la voiture, un film'),
          ('b', 'Le contexte choisit', 'violet', 'je lis tout le contexte', 'Il ' + _e('souffle') + ' la réponse.'),
          ('c', 'Même sens ou pas ?', 'rouge', 'je compare les deux phrases', 'la clé de la porte · la clé du mystère')],
  ecrans=[('a', 'loupe', 'Quel sens ici ?', 'girl', 'Le contexte me dit quel sens.',
           ['Le serveur apporte la note.', ('Le serveur apporte la *note* : l’addition.', 'Au restaurant, la note est ce qu’on paie.')]),
          ('b', 'mots', 'Un mot pour deux phrases', 'boy', 'Le même mot, deux sens.',
           ['La … de musique. · La … du restaurant.', ('*note*', 'Un son ; ce qu’on paie.')]),
          ('c', 'tableau', 'Même sens ou pas ?', 'girl', 'Je cherche le sens dans chaque phrase.',
           ['La note de musique. · La note du restaurant.', ('*Non* : un son ; ce qu’on paie.', 'Le mot change de sens.')]),
          ('b', 'coche', 'J’emploie le bon sens', 'boy', 'Je cherche la phrase où le mot a ce sens.',
           ['note = addition', ('*Le serveur apporte la note.*', 'Ici, la note est ce qu’on paie.')])]),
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
