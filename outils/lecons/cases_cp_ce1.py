"""Cartes des cases du CP et du CE1 qui avaient des fiches mais pas de carte interactive (16/12/2026, accord de l'enseignante, idée 430 i et o de Boussole, dépôt `tableau-de-bord-competences`) :
G11-CE1 (pronom personnel sujet, compétence G6), O11-CE1 (suffixe -eur et préfixe re-, compétence O6), V18-CE1 et V9-CP (réemployer le vocabulaire, compétence V9).
Le code est l'IDENTITÉ de la case dans Boussole (`idLeconCartes`, 17zy), pas le code de compétence. Même démarche que `v_cp_ce1.py` et `o_cp_ce1.py` (trois cadres, texte gros, la fille et le garçon).
Sept autres le même jour (demande de l'enseignante) : G204-CP et G304-CE1 (groupe nominal, cases G4 du CP et G10 du CE1), V204-CP (préfixes et suffixes, case V4), O204-CP et O304-CE1 (mots réguliers et
fréquents, cases O4 et O9), O206-CP (refaire, défaire, fermette, case O5), O205-CE1 (mots invariables, case O10). L'identité de ces cases (G4-CP, O9-CE1…) est DÉJÀ le nom d'une autre carte (« Les boîtes à mots »,
« Le g ») : elles prennent le code interne de la banque de fiches de la case (RCC_PROPRE, `edl/outils/c`), relié par LECONS_BANQUE (17zy). Le code AFFICHÉ (page et image) est celui de la compétence : outils/codes_affiches.py.
Les exercices sont écrits à la main dans `outils/banques-ecrans/<id>.txt` (source unique) ; les premiers « Avec aide » de chaque écran servent aussi d'exercices de départ de la leçon.
Usage : python3 outils/lecons/cases_cp_ce1.py [ids]  puis  python3 outils/inserer.py <ids>, copier outils/sortie/<id>map.html dans cartes-html/<id>.html, python3 outils/integrer_images.py,
python3 outils/classes_cp_ce1.py, python3 outils/banques_ecrans.py."""
import os, sys, pathlib
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
from mapgen import build, TL, TR
from lhelp import *
from g_cp_ce1 import BAS, EX, P_
from banques_ecrans import lire, mots
BANQUES = pathlib.Path(D).parent / 'banques-ecrans'
CONSIGNE = {'celui', 'école', 'suis', 'mets', 'petit', 'main', 'donne'}   # mots de la consigne ou de la réponse, pas du contenu montré
COUL = {'vert': '#23845a', 'rouge': '#c62828', 'bleu': '#1f5fc4', 'orange': '#e67e22', 'violet': '#7b3fa0'}
FAM = {'G': 'Grammaire', 'O': 'Orthographe', 'V': 'Vocabulaire'}
PRON = lambda t: f'<b style="color:#8e44c9">{t}</b>'

LIBRE = {'V6-CP': set(), 'V207-CP': {'classe'}, 'G204-CP': {'plusieurs', 'seul', 'seule', 'féminin', 'masculin'}, 'G304-CE1': {'déterminant', 'adjectif', 'nominal', 'groupe'}, 'V204-CP': {'encore', 'fois', 'contraire', 'petite', 'ette'}, 'O206-CP': {'encore', 'fois', 'contraire', 'petite', 'puis'},
         'O204-CP': set(), 'O304-CE1': set(), 'O205-CE1': {'quand', 'combien', 'invariable'}}   # consigne ou réponse propre à ces cartes
_e = lambda t: f'<span class="e">{t}</span>'   # morceau surligné
# cadres : (id, titre, couleur, texte, exemple) ; écrans : (cadre, picto, titre, guide, bulle, étapes de « Je regarde »)
CARTES = {
 'G11-CE1': dict(belt='Rose', titre='Le pronom personnel sujet', sous='je, tu, il, elle, nous, vous, ils, elles', nuage='Le pronom<br>sujet', tn=34,
  cadres=[('a', 'Je le trouve', 'bleu', 'Qui fait l’action ?', PRON('Elle') + ' chante.<br>' + PRON('je · tu · il · elle<br>nous · vous · ils · elles')),
          ('b', 'Il remplace', 'violet', 'un groupe nominal sujet', f'Le chat dort.<br>{PRON("Il")} dort.'),
          ('c', 'Il va avec le verbe', 'rouge', 'je regarde la fin du verbe', f'{PRON("nous")} parl<span class="e">ons</span> · {PRON("vous")} parl<span class="e">ez</span>')],
  ecrans=[('a', 'loupe', 'Je trouve le pronom', 'girl', 'je, tu, il, elle, nous, vous, ils, elles : qui fait l’action ?', ['Elle chante une chanson.', ('*Elle* chante une chanson.', 'Qui chante ? Elle : c’est le pronom sujet.')]),
          ('b', 'remplacer', 'Il remplace le sujet', 'boy', 'Un seul ou plusieurs ? Masculin ou féminin ?', ['Le chat dort.', ('*Il* dort.', 'Le chat : masculin, un seul. Je dis il.'), ('Les chattes dorment. → *Elles* dorment.', 'Les chattes : féminin, plusieurs. Je dis elles.')]),
          ('c', 'tableau', 'Le pronom et le verbe', 'girl', 'Je regarde la fin du verbe.', [('nous parl*ons* · vous parl*ez*', 'nous : -ons. vous : -ez.'), ('tu parl*es* · ils parl*ent*', 'tu : -es. ils, elles : -ent.')]),
          ('b', 'loupe', 'Qui est-ce ?', 'boy', 'Je relis la première phrase.', ['La maîtresse arrive. Elle sourit.', ('La maîtresse arrive. *Elle* sourit.', 'Qui sourit ? La maîtresse. Elle évite de répéter.')])]),
 'O11-CE1': dict(belt='Orange', titre='Les mots avec -eur et re-', sous='bien écrire les mots fabriqués', nuage='Des mots<br>avec -eur<br>et re-', tn=32,
  cadres=[('a', 'J’ajoute -eur', 'vert', 'celui qui…', 'chanter → chant<span class="e">eur</span>'),
          ('b', 'Je cherche le verbe', 'orange', 'il m’aide à écrire', '<b>nag</b>eur → <b>nag</b>er'),
          ('c', 'J’ajoute re-', 'violet', 'de nouveau', 'lire → <span class="e">re</span>lire')],
  ecrans=[('a', 'etiquette', 'J’ajoute -eur', 'girl', 'Celui qui… : j’ajoute -eur.', ['Celui qui chante est un chanteur.', ('chant + *eur* = chanteur', 'Je garde le début du verbe et j’ajoute -eur.')]),
          ('b', 'loupe', 'Je cherche le verbe', 'boy', 'Je cache -eur et je cherche le verbe.', ['un nageur', ('un nag*eur* → nager', 'Que fait un nageur ? Il nage : le verbe est nager.')]),
          ('c', 'etiquette', 'J’ajoute re-', 'girl', 're- veut dire « de nouveau ».', ['Je lis le livre.', ('Je *re*lis le livre.', 'Je le lis de nouveau.')]),
          ('b', 'coche', 'J’écris comme dans le verbe', 'boy', 'Je garde les lettres du verbe.', [('do*nn*er', 'Dans donner, il y a deux n.'), ('un do*nn*eur', 'Je garde les deux n : donneur.')])]),
 'V18-CE1': dict(belt='Noire', titre='Je réutilise les mots appris', sous='le bon mot, la bonne expression', nuage='Les mots<br>que j’ai<br>appris', tn=34,
  cadres=[('a', 'Le thème du mot', 'vert', 'je range le mot', 'vague, plage, voile<br>→ <b>la mer</b>'),
          ('b', 'Le mot juste', 'bleu', 'je relis ma phrase', 'Le capitaine est sur le <b>bateau</b>.'),
          ('c', 'Les expressions', 'violet', 'au bon moment', '<b>donner un coup de main</b> : aider')],
  ecrans=[('a', 'etiquette', 'Le thème du mot', 'girl', 'De quoi parlent tous ces mots ?', ['vague, plage, voile', ('vague, plage, voile → *la mer*', 'Tous ces mots parlent de la mer.')]),
          ('b', 'loupe', 'Le mot juste', 'boy', 'Je relis toute la phrase avec le mot choisi.', ['Le capitaine est sur le…', ('Le capitaine est sur le *bateau*.', 'Je relis : la phrase a du sens.')]),
          ('c', 'bulle', 'Les expressions', 'girl', 'Je pense à ce qui se passe.', ['J’aide mon voisin.', ('Je lui *donne un coup de main*.', 'Donner un coup de main : aider.')]),
          ('b', 'liste', 'Le mot précis', 'boy', 'Je cherche un mot que j’ai appris.', ['Il fait un petit sourire.', ('Il *sourit*.', 'Un seul mot dit la même chose.')])]),
 'V9-CP': dict(belt='Noire', titre='J’utilise les mots appris', sous='je range, je choisis, je devine', nuage='Mes mots<br>appris', tn=38,
  cadres=[('a', 'Je range', 'vert', 'dans la bonne boîte', 'cahier, gomme → <b>l’école</b>'),
          ('b', 'Je choisis le mot', 'bleu', 'je dis la phrase', 'Je bois de l’<b>eau</b>.'),
          ('c', 'Je devine', 'orange', 'j’écoute bien', 'Il miaule : c’est <b>le chat</b>.')],
  ecrans=[('a', 'etiquette', 'Je range le mot', 'girl', 'À quoi ça sert ?', ['cahier, gomme', ('cahier, gomme → *l’école*', 'Je les ai en classe.')]),
          ('b', 'loupe', 'Je choisis le mot', 'boy', 'Je dis toute la phrase.', ['Je bois de l’…', ('Je bois de l’*eau*.', 'Je dis la phrase : ça va.')]),
          ('c', 'bulle', 'Je devine', 'girl', 'J’écoute toute la devinette.', ['Je miaule. Qui suis-je ?', ('*le chat*', 'Le chat miaule.')]),
          ('b', 'coche', 'La phrase qui va bien', 'boy', 'Est-ce possible pour de vrai ?', ['sucre', ('Je mets du *sucre* dans mon yaourt.', 'C’est possible : la phrase va bien.')])]),
 'G204-CP': dict(belt='Orange', titre='Le groupe du nom', sous='le petit mot, le nom, le mot qui dit comment', nuage='Les mots<br>vont<br>ensemble', tn=36,
  cadres=[('a', 'Le petit mot et le nom', 'orange', 'je dis les deux mots', f'{_e("un")} chien · {_e("des")} chiens'),
          ('b', 'Je trie', 'bleu', 'un seul ou plusieurs ?<br>masculin ou féminin ?', 'un roi · une reine<br>des rois'),
          ('c', 'Le mot qui dit comment', 'vert', 'Comment est-il ?', f'le loup <b style="color:#23845a">noir</b> · la vache <b style="color:#23845a">noire</b>')],
  ecrans=[('a', 'etiquette', 'Le petit mot et le nom', 'girl', 'Je dis le petit mot et le nom ensemble.', ['un chien', ('*un* chien', 'Le petit mot « un » va avec « chien ».'), ('*des* chiens', 'Il y en a plusieurs : je dis « des ».')]),
          ('b', 'loupe', 'Un seul ou plusieurs', 'boy', 'J’écoute le petit mot.', ['une étoile', ('*une* étoile', '« une » : une seule étoile.'), ('*des* étoiles', '« des » : plusieurs étoiles.')]),
          ('b', 'etiquette', 'Masculin ou féminin', 'girl', 'un, le : masculin. une, la : féminin.', ['un roi · une reine', ('*un* roi', '« un » : c’est masculin.'), ('*une* reine', '« une » : c’est féminin.')]),
          ('c', 'bulle', 'Le mot qui dit comment', 'boy', 'Comment est-il ? Comment est-elle ?', ['le loup', ('le loup *noir*', '« noir » dit comment est le loup.'), ('la vache *noire*', '« la vache » : féminin, je dis « noire ».')])]),
 'G304-CE1': dict(belt='Orange', titre='Le groupe nominal', sous='déterminant, nom, adjectif', nuage='Le groupe<br>nominal', tn=36,
  cadres=[('a', 'Déterminant + nom', 'bleu', 'les deux mots obligatoires', '<b style="color:#d9730d">le</b> <b style="color:#1f5fc4">chat</b>'),
          ('b', 'Avec un adjectif', 'vert', 'il dit comment c’est', 'le <b style="color:#23845a">petit</b> chat<br>le chat <b style="color:#23845a">noir</b>'),
          ('c', 'Je le trouve', 'orange', 'je cherche le déterminant, puis le nom', '<u>Le petit chat</u> dort.')],
  ecrans=[('a', 'loupe', 'Groupe nominal ou pas ?', 'girl', 'Il faut un déterminant et un nom.', ['le chat', ('*le chat*', 'le : déterminant. chat : nom. C’est un groupe nominal.'), ('il dort', 'Pas de nom, mais un verbe : ce n’est pas un groupe nominal.')]),
          ('a', 'etiquette', 'Le rôle de chaque mot', 'boy', 'Je regarde chaque mot du groupe.', ['le chat noir', ('*le* chat noir', 'le : le déterminant, devant le nom.'), ('le *chat* noir', 'chat : le nom.'), ('le chat *noir*', 'noir : l’adjectif, il dit comment est le chat.')]),
          ('b', 'remplacer', 'J’ajoute un adjectif', 'girl', 'L’adjectif dit comment c’est.', ['un cheval', ('un cheval *rapide*', 'rapide : il dit comment est le cheval.')]),
          ('c', 'liste', 'Dans la phrase', 'boy', 'Je cherche le déterminant, puis le nom.', ['Le petit chat dort.', ('*Le petit chat* dort.', 'Le : déterminant. petit : adjectif. chat : nom.')])]),
 'V204-CP': dict(belt='Verte', titre='Ce qu’on ajoute au mot', sous='re-, dé-, -ier, -eur, -ette', nuage='J’ajoute un<br>morceau,<br>le sens<br>change', tn=30,
  cadres=[('a', 'Au début : re-, dé-', 'violet', 'encore une fois, le contraire', f'{_e("re")}faire : encore une fois<br>{_e("dé")}faire : le contraire'),
          ('b', 'À la fin : -ier, -eur', 'vert', 'un arbre, une personne', f'un ros{_e("ier")}<br>un ferm{_e("ier")}<br>un march{_e("eur")}'),
          ('c', 'À la fin : -ette', 'orange', 'c’est petit', f'une fille → une fill{_e("ette")}')],
  ecrans=[('a', 'etiquette', 'Encore une fois', 'girl', 're- au début : encore une fois.', ['refaire', ('*re*faire', 'Je fais encore une fois.')]),
          ('a', 'remplacer', 'Encore ou le contraire ?', 'boy', 're- : encore une fois. dé- : le contraire.', ['refaire · défaire', ('*re*faire', 'Faire encore une fois.'), ('*dé*faire', 'Le contraire de faire.')]),
          ('b', 'loupe', 'Une personne ou un arbre ?', 'girl', 'Je cherche le petit mot caché.', ['un fermier', ('un ferm*ier*', 'Il travaille à la ferme : c’est une personne.'), ('un palm*ier*', 'Il a des palmes : c’est un arbre.')]),
          ('c', 'bulle', 'Plus petit', 'boy', '-ette à la fin : petit.', ['une fillette', ('une fill*ette*', 'C’est une petite fille.')])]),
 'O204-CP': dict(belt='Verte', titre='Les mots que je sais écrire', sous='j’épelle, je cache, j’écris', nuage='Je sais<br>écrire ces<br>mots', tn=36,
  cadres=[('a', 'J’épelle le mot', 'vert', 'je lis, j’épelle, je cache, j’écris', '<b>papa</b> : p · a · p · a'),
          ('b', 'J’écris chaque son', 'bleu', 'je dis le mot tout doucement', 'la p · i · l · e'),
          ('c', 'Un mot qui ressemble', 'orange', 'je regarde la fin', f'j{_e("our")} → f{_e("our")}')],
  ecrans=[('a', 'loupe', 'Je lis et j’épelle', 'girl', 'Je dis les lettres une par une.', ['papa', ('*p, a, p, a*', 'Quatre lettres : je les dis dans l’ordre.')]),
          ('b', 'etiquette', 'J’écris chaque son', 'boy', 'Je dis le mot tout doucement.', ['une pile', ('une p*i*le', 'J’entends [p], [i], [l] : j’écris chaque son. Le e est muet.')]),
          ('c', 'remplacer', 'Un mot qui ressemble', 'girl', 'Je regarde la fin des mots.', ['jour', ('j*our*', 'Je sais écrire « jour ».'), ('f*our*', 'Je sais aussi écrire « four » : c’est la même fin.')]),
          ('a', 'coche', 'Le mot dans la phrase', 'boy', 'Je lis toute la phrase.', ['Le bateau est sur l’…', ('Le bateau est sur l’*eau*.', 'Je relis : la phrase va bien.')])]),
 'O206-CP': dict(belt='Bleue', titre='refaire, défaire, fermette', sous='bien écrire re-, dé- et -ette', nuage='Des mots<br>avec re-, dé-<br>et -ette', tn=32,
  cadres=[('a', 'J’ajoute re- ou dé-', 'violet', 'au début du mot', f'faire → {_e("re")}faire<br>faire → {_e("dé")}faire'),
          ('b', 'J’ajoute -ette', 'orange', 'à la fin du mot : petit', f'ferme → ferm{_e("ette")}'),
          ('c', 'Le petit mot caché', 'vert', 'il m’aide à écrire', 're<b>copier</b> → copier')],
  ecrans=[('a', 'etiquette', 'J’ajoute re-', 'girl', 're- : encore une fois.', ['Je fais encore une fois.', ('Je *re*fais.', 'J’écris re- devant « fais ».')]),
          ('a', 'remplacer', 'J’ajoute dé-', 'boy', 'dé- : le contraire.', ['Je fais un nœud, puis je le…', ('Je *dé*fais le nœud.', 'J’écris dé- devant « fais ».')]),
          ('b', 'etiquette', 'J’ajoute -ette', 'girl', '-ette à la fin : petit.', ['une petite ferme', ('une ferm*ette*', 'J’écris -ette à la fin : e, t, t, e.')]),
          ('c', 'loupe', 'Le petit mot caché', 'boy', 'Je cache le début ou la fin.', ['recopier', ('re*copier*', 'Je cache re- : je vois « copier ».')])]),
 'O304-CE1': dict(belt='Blanche', titre='Les mots les plus employés', sous='j’écoute chaque son', nuage='Je sais<br>écrire ces<br>mots', tn=36,
  cadres=[('a', 'J’écris chaque son', 'vert', 'je dis le mot lentement', 'une v · a · l · i · s · e'),
          ('b', 'Ils se ressemblent', 'orange', 'je range les mots', f's{_e("oir")} · n{_e("oir")}<br>p{_e("eur")} · coul{_e("eur")}'),
          ('c', 'Dans la phrase', 'bleu', 'je relis ma phrase', 'La <b>neige</b> tombe en hiver.')],
  ecrans=[('a', 'loupe', 'J’écris chaque son', 'girl', 'Je dis le mot lentement, son par son.', ['une valise', ('une *v*alise', 'J’entends [v] : j’écris v.'), ('une va*l*ise', 'J’entends [l] : j’écris l.')]),
          ('b', 'etiquette', 'Les sons à deux ou trois lettres', 'boy', 'J’écoute le son et je choisis les lettres.', ['un tiroir', ('un tir*oi*r', 'J’entends « oi » : j’écris o, i.'), ('la p*eu*r', 'J’entends [eu] : j’écris e, u.')]),
          ('b', 'liste', 'Les mots qui se ressemblent', 'girl', 'Je regarde la fin des mots.', ['un balai', ('un bal*ai*', 'Je sais écrire « balai ».'), ('un ess*ai*', '« essai » a la même fin.')]),
          ('c', 'coche', 'Le mot dans la phrase', 'boy', 'Je relis toute la phrase.', ['En hiver, il tombe de la…', ('En hiver, il tombe de la *neige*.', 'Je relis : la phrase a du sens.')])]),
 'O205-CE1': dict(belt='Jaune', titre='Les mots invariables', sous='ils ne changent jamais', nuage='Les mots<br>invariables', tn=34,
  cadres=[('a', 'Il ne change jamais', 'rouge', 'toujours écrit pareil', 'un chat <b>dessus</b><br>des chats <b>dessus</b>'),
          ('b', 'Où, quand, combien', 'bleu', 'je pose la question', 'où ? <b>ailleurs</b><br>quand ? <b>demain</b><br>combien ? <b>tellement</b>'),
          ('c', 'La fin du mot', 'vert', 'je le range avec ceux qui lui ressemblent', f't{_e("ôt")} · plut{_e("ôt")} · sou{_e("s")} · dessou{_e("s")}')],
  ecrans=[('b', 'bulle', 'Où, quand ou combien ?', 'girl', 'Où ? Quand ? Combien ?', ['ailleurs, demain, tellement', ('*ailleurs*', 'Où est-il ? Ailleurs.'), ('*demain*', 'Quand vient-il ? Demain.'), ('*tellement*', 'Combien en a-t-il ? Tellement !')]),
          ('a', 'loupe', 'Invariable ou pas ?', 'boy', 'Est-ce que ce mot peut changer ?', ['Le livre est dessus.', ('Les livres sont *dessus*.', '« dessus » ne change pas : il est invariable.'), ('Les livre*s* sont dessus.', '« livre » a pris un s : il peut changer.')]),
          ('b', 'coche', 'Le mot dans la phrase', 'girl', 'Je relis toute la phrase.', ['Je viendrai…', ('Je viendrai *demain*.', 'Quand ? Demain : la phrase a du sens.')]),
          ('c', 'etiquette', 'La fin du mot', 'boy', 'Je pense aux mots qui lui ressemblent.', ['tôt', ('t*ôt*', 'Je sais écrire « tôt ».'), ('plut*ôt*', '« plutôt » a la même fin.')])]),
 # V6 et V7 du CP : une carte pour deux compétences (« V6-7 ») coupée en deux le 25/12/2026 (règle de l'enseignante : une ceinture = une carte = un numéro)
 'V6-CP': dict(belt='Bleue', titre='Pour de vrai ou façon de parler', sous='les expressions, les mots à deux sens', nuage='Pour de vrai<br>ou façon<br>de parler ?', tn=30,
  cadres=[('a', 'Pour de faux', 'violet', 'une image', '<b>vert de peur</b><br>= avoir très peur'),
          ('b', 'Pour de vrai ?', 'vert', 'est-ce possible ?', 'Il pleut.<br>Il pleut<br><b>des cordes</b>.'),
          ('c', 'Un mot, deux sens', 'orange', 'la phrase m’aide', 'la <b>glace</b> à la fraise<br>la <b>glace</b> sur la mare')],
  ecrans=[('a', 'bulle', 'Pour de faux', 'girl', 'Je me demande : c’est pour de vrai ?', ['Il est vert de peur.', ('Il est *vert de peur*.', 'Il n’est pas vert pour de vrai : il a très peur.')]),
          ('b', 'loupe', 'Pour de vrai ou façon de parler ?', 'boy', 'Est-ce que ça se passe pour de vrai ?', ['Zoé a un collier en or.', ('Zoé a un collier *en or*.', 'Je peux voir le collier : c’est pour de vrai.'), ('Zoé a un cœur *d’or*.', 'Son cœur n’est pas en or : elle est très gentille.')]),
          ('c', 'etiquette', 'Un mot, deux sens', 'girl', 'Je lis toute la phrase : elle m’aide.', ['un bouchon', ('Je remets le *bouchon* de la bouteille.', 'Le bouchon ferme la bouteille.'), ('Nous attendons dans un *bouchon*.', 'Il y a trop de voitures : elles n’avancent plus.')]),
          ('a', 'coche', 'Je m’entraîne encore', 'boy', 'Je me demande : c’est pour de vrai ?', ['Il est tombé du lit.', ('Il est *tombé du lit*.', 'Il s’est levé très tôt : c’est une façon de parler.')])]),
 'V207-CP': dict(belt='Violette', titre='Deux façons de parler', sous='avec les copains, en classe', nuage='Deux façons<br>de parler', tn=34,
  cadres=[('a', 'Avec les copains', 'orange', 'je peux dire', '<b>rigoler</b><br>un <b>gars</b>'),
          ('b', 'En classe', 'vert', 'je dis', '<b>rire</b><br>un <b>garçon</b>'),
          ('c', 'À qui je parle ?', 'bleu', 'je choisis selon la personne', 'un copain : « <b>Salut !</b> »<br>une dame : « <b>Bonjour, madame.</b> »')],
  ecrans=[('a', 'bulle', 'Avec les copains', 'girl', 'Avec les copains, je peux dire des mots familiers.', ['rire · rigoler', ('*rigoler*', 'Je le dis avec les copains.')]),
          ('b', 'loupe', 'En classe', 'boy', 'En classe, je choisis le mot que tout le monde emploie.', ['rire · rigoler', ('*rire*', 'Je le dis en classe.')]),
          ('c', 'etiquette', 'Je choisis selon la personne', 'girl', 'À qui est-ce que je parle ?', ['Je croise un voisin.', ('« *Bonsoir*, monsieur Dubois. »', 'Je parle à un adulte que je connais peu : je suis poli.')])]),
}

def faire(lid):
    c = CARTES[lid]; code, niv = lid.split('-'); B = lire(BANQUES / f'{lid}.txt')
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
        for part, L in b.items():      # aucun mot de « Je regarde » dans les exercices (banques_ecrans.py ne le vérifie que pour les leçons du CM1)
            for x in L:
                r = vus & mots(x['p'] + ' ' + ' '.join(' '.join(t.get('choose', [])) + ' ' + t.get('ask', '') for t in x['tasks']))
                if r: print('⚠', lid, titre, part, 'mot de la démonstration :', ', '.join(sorted(r)), ':', x['p'] or x['tasks'][0].get('ask'))
        ecrans.append(E(k, picto, titre, guide, bulle, etapes, b['aide'][0], b['aide'][1:4], cumul=True))
    sections = [{'id': k, 'nom': t, 'couleur': COUL[col]} for k, t, col, *_ in c['cadres']]
    save(lid, {'id': lid, 'f': code[0], 'lesson': True, 'niveau': niv, 'code': code, 'ceinture': c['belt'], 'titre': c['titre'], 'sous': c['sous']}, sections, ecrans, zones)

if __name__ == '__main__':
    for lid in (sys.argv[1:] or list(CARTES)): faire(lid)
