/* ---- niveaux de langue des mots proposés (écran « Familier », « Courant », « Soutenu ») ---- */
const FAMILIERS=new Set('balèze|bosser|casser la croûte|chialer|causer|des godasses|dingue|la bouffe|la trouille|le bahut|le boulot|marrant|moche|nickel|piger|piquer|rigoler|roupiller|se balader|se barrer|se grouiller|se marrer|se planter|trouillard|un flic|un pote|une baraque|une bécane|zieuter|bouffer|chouette|crevé|filer un coup de main|flipper|la bouille|la frousse|la tronche|le fric|les sous|mater|papoter|pioncer|rouspéter|se casser|se casser la figure|se gameller|se tirer|sympa|trimer|un bouquin|un canasson|un casse-croûte|un copain|un gamin|un môme|se fringuer|se saper|craignos|planquer|une bagnole|une bouffe|une boulette|une caisse|une gaffe'.split('|'));
const COURANTS=new Set('argent|chaussures|comprendre|des chaussures|dormir|drôle|enfant|fatigué|fort|fou|la nourriture|la paresse|la peur|laid|le collège|le travail|manger|peureux|pleurer|professeur|propre|rire|se dépêcher|se promener|s’amuser|travailler|un ami|un policier|un vélo|une voiture|une maison|un livre|voler|partir|regarder|se tromper|un cheval|s’habiller|aider|cacher'.split('|'));
const SOUTENUS=new Set('chuter|contempler|craindre|craintif|des souliers|discourir|divertissant|dérober|flâner|impeccable|insensé|l’effroi|l’établissement scolaire|le labeur|les mets|saisir|se divertir|se hâter|se restaurer|se retirer|sommeiller|un camarade|un compagnon|un gardien de la paix|un ouvrage|un destrier|se parer|se vêtir|se méprendre|secourir|s’esclaffer|dissimuler|disgracieux|une demeure|une méprise|vigoureux|œuvrer'.split('|'));
/* ---- homonymes : ce que veut dire le mot choisi ---- */
const HOMO={}; `sec|qui n’est pas mouillé
chant|ce que l’on chante
cou|ce qui porte la tête
tante|la sœur du père ou de la mère
encre|le liquide pour écrire
ancre|l’objet lourd qui retient un bateau
saut|l’action de sauter
pâte|un mélange avec de la farine
patte|la jambe d’un animal
sain|bon pour la santé
coup|un choc
pain|ce que l’on achète à la boulangerie
pin|un arbre
tente|l’abri du campeur
sel|ce qui donne du goût aux plats
selle|le siège du cavalier
signe|un geste ou une marque
cygne|un grand oiseau blanc
voie|un chemin ou des rails
voix|ce qui sert à parler
port|l’endroit où s’arrêtent les bateaux
porc|un animal de la ferme
bout|la fin ou le morceau de quelque chose
boue|de la terre mouillée
cœur|ce qui bat dans la poitrine
chœur|un groupe qui chante
pois|un petit légume rond
poids|ce que l’on mesure avec une balance
point|le petit rond qui finit une phrase
poing|la main fermée
court|qui n’est pas long
salle|une grande pièce
verre|ce dans quoi on boit
vers|une direction, ou une ligne de poème
vert|une couleur
sans|le contraire de « avec »
sang|le liquide rouge du corps
cent|un nombre
mai|un mois de l’année
mais|un mot qui oppose deux idées
tant|tellement
taon|un gros insecte qui pique
temps|la durée ou la météo
foie|une partie du corps
foi|la confiance ou la croyance
roue|ce qui tourne sous un vélo
rue|un chemin entre des maisons
roux|une couleur de cheveux
compte|un calcul, ou l’action de compter
comte|un titre de noblesse
conte|une histoire, ou l’action de raconter
toi|la personne à qui je parle
toit|le dessus d’une maison
père|un papa
pair|un nombre comme 2, 4 ou 6
paire|deux choses qui vont ensemble
perd|le contraire de « gagne »
lait|une boisson blanche
laid|qui n’est pas beau
cour|l’endroit où jouent les élèves
cours|une leçon
maux|des douleurs
mal|une douleur
vend|le contraire de « achète »
van|un petit camion
vent|l’air qui souffle`.split('\n').forEach(l=>{ const [m,s]=l.split('|'); HOMO[m]=`${q(m)}, c’est ${s}.`; });
HOMO.mais='« mais » oppose deux idées.'; HOMO.tant='« tant » veut dire « tellement ».'; HOMO.perd='« perd » vient du verbe perdre.'; HOMO.vend='« vend » vient du verbe vendre.'; HOMO.sec='« sec » veut dire « pas mouillé ».'; HOMO.sain='« sain » veut dire « bon pour la santé ».'; HOMO.court='« court » veut dire « pas long ».'; HOMO.laid='« laid » veut dire « pas beau ».'; HOMO.sans='« sans » est le contraire de « avec ».';
