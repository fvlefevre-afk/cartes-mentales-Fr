/* Vocabulaire : la raison dit ce que veut dire le mot choisi par l'élève (ESSAI du 25/12/2026, accord de l'enseignante : une seule carte, V18-CE1).
   Une définition par mot, réutilisée partout où le mot est proposé à tort ; elle ne donne jamais la bonne réponse (contrôle `donne`, regles-8). Mots simples, une ou deux phrases courtes. */
const DEFINITIONS={}; `
ruche | La ruche, c’est la maison des abeilles.
niche | La niche, c’est la maison du chien.
étable | L’étable, c’est la maison des vaches.
tanière | Une tanière, c’est l’abri d’un animal sauvage, comme le loup.
terrier | Un terrier, c’est un trou dans la terre. Le lapin y habite.
nid | Un nid, c’est la maison de l’oiseau.
poulailler | Le poulailler, c’est la maison des poules.
école | À l’école, on apprend à lire et à compter.
départ | Le départ, c’est le moment où l’on part.
valise, valises | Dans une valise, on range ses affaires pour partir.
gare, gares | Dans une gare, on prend le train.
route | Sur la route, les voitures roulent.
métal | Le métal est dur et froid. On en fait des clés.
tissu | Le tissu est souple. On en fait des habits.
laine | La laine est douce et chaude. On en fait des pulls.
papier | Le papier se plie et se déchire. On écrit dessus.
verre | Le verre est transparent et il casse. On en fait des bouteilles.
vétérinaire | Le vétérinaire soigne les animaux.
dentiste | Le dentiste soigne les dents.
maçon | Le maçon construit des murs.
facteur | Le facteur apporte le courrier.
coiffeur | Le coiffeur coupe les cheveux.
boucher | Le boucher vend de la viande.
boulanger | Le boulanger fait le pain.
pompier | Le pompier éteint les incendies.
policier | Le policier protège les gens.
fermier | Le fermier travaille à la ferme : il élève des animaux.
mécanicien | Le mécanicien répare les moteurs.
crie | Crier, c’est parler très fort.
chuchote | Chuchoter, c’est parler tout bas.
appelle | Appeler, c’est parler fort pour faire venir quelqu’un.
répond | Répondre, c’est parler après une question.
demande | Demander, c’est poser une question.
raconte | Raconter, c’est dire une histoire.
écoute | Écouter, c’est se taire et faire attention à ce qu’on entend.
traverse | Traverser, c’est aller de l’autre côté.
grimpe | Grimper, c’est monter en s’aidant des mains.
recule | Reculer, c’est aller en arrière.
descend | Descendre, c’est aller vers le bas.
saute | Quand on saute, les pieds quittent le sol.
galope | Le cheval galope quand il court très vite.
boulangerie | À la boulangerie, on achète du pain.
piscine | À la piscine, on nage.
marché | Au marché, on achète des fruits et des légumes.
stade | Au stade, on fait du sport.
musée | Au musée, on regarde des tableaux et des objets anciens.
port | Au port, on voit des bateaux.
garage | Dans un garage, on range ou on répare une voiture.
camping | Au camping, on dort sous une tente.
veau | Le veau, c’est le petit de la vache.
poulain | Le poulain, c’est le petit du cheval et de la jument.
chaton | Le chaton, c’est le petit du chat.
poussin | Le poussin, c’est le petit de la poule.
agneau | L’agneau, c’est le petit de la brebis.
genou | Le genou est au milieu de la jambe.
honte | On a honte quand on a fait une bêtise.
tristesse | La tristesse, c’est quand on a envie de pleurer.
soleil | Le soleil éclaire : avec lui, on voit bien.
écharpe | Une écharpe, c’est un tissu long. On la met autour du cou.
étoile | Une étoile brille dans le ciel, la nuit.
nuage | Un nuage flotte dans le ciel.
trottoir | Le trottoir est au bord de la rue. On marche dessus.
neige | La neige est blanche et froide.
chance | On a de la chance quand il nous arrive une bonne chose.
été | L’été, c’est la saison où il fait le plus chaud.
printemps | Au printemps, il fait plus doux et les fleurs poussent.
vacances | Les vacances, ce sont des jours sans école.
grêle | La grêle, ce sont des petites boules de glace qui tombent du ciel.
orage | Pendant un orage, il y a des éclairs et du tonnerre.
inondation | Pendant une inondation, l’eau couvre les rues et entre dans les maisons.
arc-en-ciel | Un arc-en-ciel, ce sont de belles couleurs dans le ciel.
fière | On est fier quand on est content de ce qu’on a réussi.
fatiguée | On est fatigué quand on a besoin de repos.
jalouse, jaloux | On est jaloux quand on veut ce que les autres ont.
timide | On est timide quand on n’ose pas parler aux autres.
bavard | On est bavard quand on parle beaucoup.
généreux | On est généreux quand on partage avec les autres.
peureux | On est peureux quand on a vite peur.
triste | On est triste quand on a envie de pleurer.
`.trim().split('\n').forEach(l=>{ const [m,d]=l.split(' | '); m.split(', ').forEach(z=>{ DEFINITIONS[z]=d; }); });
/* « C’est un poussin. », « Elle est fière. », « Il crie. » → le mot seul */
const motSeul=w=>bas(w).replace(/[.!?]$/,'').replace(/^c’est (?:un |une |le |la |l’|du |de la |de l’)?/,'').replace(/^(?:il|elle) (?:est )?/,'').trim();
function definition(x){ return x.id==='V18-CE1'&&/^Le mot (juste|précis)$/.test(x.titre)&&DEFINITIONS[motSeul(x.w)]||''; }
